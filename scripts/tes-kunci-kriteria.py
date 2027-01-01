#!/usr/bin/env python3
"""Regression tests for scripts/kunci-kriteria.py.

Each case uses a temp directory. A reverted or broken sealer must fail
these tests.

Run:  python3 scripts/tes-kunci-kriteria.py
"""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/kunci-kriteria.py"
CRITERIA = "K1. File exists.\nK2. File has 3 lines.\n"


def run(args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True)


class KunciKriteriaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.criteria = self.dir / "kriteria.md"
        self.lock = self.dir / "kriteria.lock.json"
        self.criteria.write_text(CRITERIA, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def seal(self, *extra):
        result = run(["kunci", "--kriteria", str(self.criteria),
                      "--kunci", str(self.lock), *extra])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_seal_then_verify_passes(self):
        sealed = self.seal()
        self.assertIn("criteria_sha256=", sealed.stdout)
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock)])
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        self.assertIn("ok criteria_sha256=", checked.stdout)

    def test_tampered_criteria_fail_verify(self):
        self.seal()
        self.criteria.write_text(CRITERIA + "K3. Extra.\n", encoding="utf-8")
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock)])
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("without a logged amendment", checked.stderr)

    def test_amendment_with_reason_then_verify_passes(self):
        self.seal()
        original = json.loads(self.lock.read_text(encoding="utf-8"))
        self.criteria.write_text(
            CRITERIA + "K3. Conflict recorded.\n", encoding="utf-8")
        amended = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--alasan", "owner content conflicts with line count"])
        self.assertEqual(amended.returncode, 0, amended.stdout + amended.stderr)
        payload = json.loads(self.lock.read_text(encoding="utf-8"))
        self.assertEqual(payload["criteria_sha256"], original["criteria_sha256"])
        self.assertEqual(len(payload["amendments"]), 1)
        self.assertEqual(payload["amendments"][0]["reason"],
                         "owner content conflicts with line count")
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock)])
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)

    def test_amendment_without_reason_fails(self):
        self.seal()
        self.criteria.write_text(CRITERIA + "K3. Extra.\n", encoding="utf-8")
        amended = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock), "--alasan", "   "])
        self.assertEqual(amended.returncode, 1, amended.stdout + amended.stderr)
        self.assertIn("reason is required", amended.stderr)

    def test_reseal_existing_lock_fails(self):
        self.seal()
        again = run(["kunci", "--kriteria", str(self.criteria),
                     "--kunci", str(self.lock)])
        self.assertEqual(again.returncode, 1, again.stdout + again.stderr)
        self.assertIn("refuse to reseal", again.stderr)

    def test_empty_criteria_fails(self):
        self.criteria.write_text("\n", encoding="utf-8")
        sealed = run(["kunci", "--kriteria", str(self.criteria),
                      "--kunci", str(self.lock)])
        self.assertEqual(sealed.returncode, 1, sealed.stdout + sealed.stderr)
        self.assertIn("file empty", sealed.stderr)

    def test_artefact_mismatch_fails(self):
        artefact = self.dir / "hasil.txt"
        artefact.write_text("satu\ndua\n", encoding="utf-8")
        self.seal("--artefak", str(artefact))
        artefact.write_text("satu\ndua\ntiga\n", encoding="utf-8")
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--artefak", str(artefact)])
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("artefact hash mismatch", checked.stderr)

    def test_unnumbered_criteria_fails(self):
        self.criteria.write_text("File exists and looks fine.\n", encoding="utf-8")
        sealed = run(["kunci", "--kriteria", str(self.criteria),
                      "--kunci", str(self.lock)])
        self.assertEqual(sealed.returncode, 1, sealed.stdout + sealed.stderr)
        self.assertIn("must be numbered", sealed.stderr)

    def test_mixed_unnumbered_criteria_fails(self):
        self.criteria.write_text(CRITERIA + "Looks done.\n", encoding="utf-8")
        sealed = run(["kunci", "--kriteria", str(self.criteria),
                      "--kunci", str(self.lock)])
        self.assertEqual(sealed.returncode, 1, sealed.stdout + sealed.stderr)
        self.assertIn("must be numbered", sealed.stderr)

    def test_subset_cek_cannot_skip_tampered_artefact(self):
        first = self.dir / "a.txt"
        second = self.dir / "b.txt"
        first.write_text("A\n", encoding="utf-8")
        second.write_text("B\n", encoding="utf-8")
        self.seal("--artefak", str(first), "--artefak", str(second))
        second.write_text("TAMPER\n", encoding="utf-8")
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--artefak", str(first)])
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("omitted recorded artefact", checked.stderr)

    def test_amend_cannot_drop_recorded_artefacts(self):
        first = self.dir / "a.txt"
        second = self.dir / "b.txt"
        first.write_text("A\n", encoding="utf-8")
        second.write_text("B\n", encoding="utf-8")
        self.seal("--artefak", str(first), "--artefak", str(second))
        self.criteria.write_text(CRITERIA + "K3. Extra.\n", encoding="utf-8")
        amended = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--alasan", "clarify K3",
                       "--artefak", str(first)])
        self.assertEqual(amended.returncode, 0, amended.stdout + amended.stderr)
        payload = json.loads(self.lock.read_text(encoding="utf-8"))
        recorded = {item["path"] for item in payload["artefacts"]}
        self.assertEqual(recorded, {str(first), str(second)})

    def test_dropping_criteria_without_longgar_fails(self):
        self.criteria.write_text(CRITERIA + "K3. Keep me.\n", encoding="utf-8")
        self.seal()
        self.criteria.write_text(CRITERIA, encoding="utf-8")
        amended = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--alasan", "drop K3"])
        self.assertEqual(amended.returncode, 1, amended.stdout + amended.stderr)
        self.assertIn("drops numbered criteria", amended.stderr)
        allowed = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--alasan", "owner approved drop",
                       "--longgar"])
        self.assertEqual(allowed.returncode, 0, allowed.stdout + allowed.stderr)

    def test_deleted_lock_fails_verify(self):
        self.seal()
        self.lock.unlink()
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock)])
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("lock missing", checked.stderr)

    def test_post_work_artefact_record_then_verify(self):
        self.seal()
        artefact = self.dir / "hasil.txt"
        artefact.write_text("alpha\nisi tepat 2 baris\nomega\n", encoding="utf-8")
        recorded = run(["artefak", "--kriteria", str(self.criteria),
                        "--kunci", str(self.lock),
                        "--artefak", str(artefact)])
        self.assertEqual(recorded.returncode, 0, recorded.stdout + recorded.stderr)
        checked = run(["cek", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock)])
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        artefact.write_text("changed\n", encoding="utf-8")
        mismatch = run(["cek", "--kriteria", str(self.criteria),
                        "--kunci", str(self.lock)])
        self.assertEqual(mismatch.returncode, 1, mismatch.stdout + mismatch.stderr)
        self.assertIn("artefact hash mismatch", mismatch.stderr)
        rerecord = run(["artefak", "--kriteria", str(self.criteria),
                        "--kunci", str(self.lock),
                        "--artefak", str(artefact)])
        self.assertEqual(rerecord.returncode, 1, rerecord.stdout + rerecord.stderr)
        self.assertIn("already recorded", rerecord.stderr)

    def test_unchanged_amendment_fails(self):
        self.seal()
        amended = run(["amendemen", "--kriteria", str(self.criteria),
                       "--kunci", str(self.lock),
                       "--alasan", "no actual change"])
        self.assertEqual(amended.returncode, 1, amended.stdout + amended.stderr)
        self.assertIn("refuse empty amendment", amended.stderr)


if __name__ == "__main__":
    unittest.main()
