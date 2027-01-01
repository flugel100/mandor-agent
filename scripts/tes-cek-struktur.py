#!/usr/bin/env python3
"""Regression tests for scripts/cek-struktur.py.

Each case copies the repository to a temp dir, plants one defect, and
expects the gate to fail. Secret-shaped strings are built at runtime so
the gate does not flag this file.

Run:  python3 scripts/tes-cek-struktur.py
"""
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
VALUE = "x1" * 12


def run_gate(mutate=None):
    with tempfile.TemporaryDirectory() as tmp:
        repo = pathlib.Path(tmp) / "repo"
        shutil.copytree(ROOT, repo,
                        ignore=shutil.ignore_patterns(".git", "__pycache__"))
        if mutate:
            mutate(repo)
        return subprocess.run(
            [sys.executable, str(repo / "scripts/cek-struktur.py")],
            capture_output=True, text=True)


def write(rel, text):
    return lambda repo: (repo / rel).write_text(text, encoding="utf-8")


def append(rel, text):
    def mutate(repo):
        with (repo / rel).open("a", encoding="utf-8") as handle:
            handle.write(text)
    return mutate


def empty_item(rel, number):
    """Keep the bold title of one numbered item and delete its body."""
    def mutate(repo):
        path = repo / rel
        text, count = re.subn(
            rf"(^{number}\. \*\*[^*]+\*\*).*\n(?:(?:[ \t]+.*)?\n)*",
            r"\1\n\n", path.read_text(encoding="utf-8"), flags=re.M)
        assert count == 1, f"item {number} not found in {rel}"
        path.write_text(text, encoding="utf-8")
    return mutate


class GateTest(unittest.TestCase):
    def assert_fails(self, mutate, expected):
        result = run_gate(mutate)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(expected, result.stdout)

    def test_clean_repo_passes(self):
        result = run_gate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_env_files_rejected(self):
        for name in (".env", ".env.local", ".envrc"):
            with self.subTest(name=name):
                self.assert_fails(write(name, "A=1\n"), "forbidden file type")

    def test_prefixed_and_quoted_secrets_rejected(self):
        for line in ("DB_PASS" + "WORD=" + VALUE,
                     "GITHUB_TO" + "KEN=" + VALUE,
                     "APP_SEC" + "RET: " + VALUE,
                     '{"pass' + 'word": "' + VALUE + '"}',
                     "gho" + "_" + "a1" * 12):
            with self.subTest(line=line):
                self.assert_fails(write("notes.txt", line + "\n"),
                                  "secret-shaped string")

    def test_secret_inside_gate_script_rejected(self):
        self.assert_fails(
            append("scripts/cek-struktur.py", "# gh" + "p_" + "a1" * 12 + "\n"),
            "secret-shaped string")

    def test_last_rule_cannot_be_emptied(self):
        self.assert_fails(empty_item("SKILL.md", 26), "rule 26")

    def test_rule_before_heading_cannot_be_emptied(self):
        self.assert_fails(empty_item("SKILL.md", 19), "rule 19")

    def test_last_topic_cannot_be_emptied(self):
        self.assert_fails(empty_item("references/lampiran-coding.md", 18),
                          "appendix topic 18")

    def test_bare_and_camelcase_secrets_rejected(self):
        for line in ("TO" + "KEN=" + VALUE,
                     "SEC" + "RET=" + VALUE,
                     "myPass" + "word=" + VALUE):
            with self.subTest(line=line):
                self.assert_fails(write("notes.txt", line + "\n"),
                                  "secret-shaped string")

    def test_invalid_utf8_rejected(self):
        def mutate(repo):
            (repo / "notes.txt").write_bytes(b"\xff\xfe broken \x80\n")
        self.assert_fails(mutate, "not valid UTF-8")

    def test_symlink_escaping_repo_rejected(self):
        def mutate(repo):
            os.symlink("/etc/hostname", repo / "escape.txt")
        self.assert_fails(mutate, "symlink escapes")

    def test_symlink_dir_escaping_repo_rejected(self):
        def mutate(repo):
            os.symlink("/etc", repo / "escape-dir")
        self.assert_fails(mutate, "symlink escapes")

    def test_ci_checkout_tag_rejected(self):
        def mutate(repo):
            path = repo / ".github/workflows/ci.yml"
            text = path.read_text()
            text = re.sub(r"actions/checkout@[0-9a-f]{40}",
                          "actions/checkout@v4", text)
            path.write_text(text)
        self.assert_fails(mutate, "full commit SHA")

    def test_ci_test_step_removed_rejected(self):
        def mutate(repo):
            path = repo / ".github/workflows/ci.yml"
            path.write_text(path.read_text().replace(
                "      - name: Tes gerbang\n"
                "        run: python3 scripts/tes-cek-struktur.py\n", ""))
        self.assert_fails(mutate, "tes-cek-struktur")

    def test_extra_ci_write_permission_rejected(self):
        def mutate(repo):
            path = repo / ".github/workflows/ci.yml"
            path.write_text(path.read_text().replace(
                "  contents: read\n",
                "  contents: read\n  id-token: write\n"))
        self.assert_fails(mutate, "CI permissions")



    def test_frontmatter_unquoted_colon_rejected(self):
        def mutate(repo):
            path = repo / "SKILL.md"
            text = path.read_text(encoding="utf-8")
            new_text, count = re.subn(
                r"^description: .*$",
                "description: Lead verification skill: unquoted colon breaks YAML parsers for AI agents everywhere.",
                text, count=1, flags=re.M)
            assert count == 1
            path.write_text(new_text, encoding="utf-8")
        self.assert_fails(mutate, "not valid YAML")

    def test_frontmatter_unclosed_quote_rejected(self):
        def mutate(repo):
            path = repo / "SKILL.md"
            text = path.read_text(encoding="utf-8")
            new_text, count = re.subn(
                r"^description: .*$",
                'description: "Lead verification skill with an unclosed quote that is long enough to pass the thin-description length check if parsing were skipped.',
                text, count=1, flags=re.M)
            assert count == 1
            path.write_text(new_text, encoding="utf-8")
        self.assert_fails(mutate, "not valid YAML")

    def test_kunci_kriteria_script_required(self):
        def mutate(repo):
            (repo / "scripts/kunci-kriteria.py").unlink()
        self.assert_fails(mutate, "required file missing: scripts/kunci-kriteria.py")

    def test_ci_hash_test_step_removed_rejected(self):
        def mutate(repo):
            path = repo / ".github/workflows/ci.yml"
            path.write_text(path.read_text().replace(
                "      - name: Tes kunci kriteria\n"
                "        run: python3 scripts/tes-kunci-kriteria.py\n", ""))
        self.assert_fails(mutate, "tes-kunci-kriteria")


if __name__ == "__main__":
    unittest.main()
