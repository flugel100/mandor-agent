#!/usr/bin/env python3
"""Structure gate for mandor-agent.

Fails hard when consistency breaks: frontmatter (PyYAML), version
sync, 26 rules and 18 appendix topics in order, required files, CI
permissions, licence notices, and a secret / personal-identifier
scan of every file in the repository.

Run locally exactly as CI does:  python3 scripts/cek-struktur.py
"""
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    yaml = None

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []


def check(condition, message):
    if not condition:
        FAILURES.append(message)


def read(rel):
    path = ROOT / rel
    check(path.is_file(), f"required file missing: {rel}")
    if not path.is_file():
        return ""
    try:
        return path.read_bytes().decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        check(False, f"required file is not valid UTF-8: {rel}")
        return ""


REQUIRED = [
    "SKILL.md", "README.md", "AGENTS.md", "CHANGELOG.md", "LICENSE",
    "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md",
    "references/lampiran-coding.md", "scripts/cek-struktur.py",
    "scripts/tes-cek-struktur.py", "scripts/kunci-kriteria.py",
    "scripts/tes-kunci-kriteria.py",
    ".github/workflows/ci.yml", ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
    ".gitignore",
]

skill = read("SKILL.md")
readme = read("README.md")
agents = read("AGENTS.md")
changelog = read("CHANGELOG.md")
appendix = read("references/lampiran-coding.md")
licence = read("LICENSE")
ci = read(".github/workflows/ci.yml")
for rel in REQUIRED:
    read(rel)

# --- Frontmatter: exactly name, version, description, in order. ---
check(yaml is not None,
      "PyYAML is required to validate SKILL.md frontmatter")
m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
check(m is not None, "SKILL.md frontmatter is not intact")
fm_lines = [line for line in m.group(1).splitlines() if line.strip()] if m else []
pairs = []
for line in fm_lines:
    km = re.match(r"^([\w-]+):[ \t]*(.*)$", line)
    check(km is not None, f"frontmatter line is not key: value: {line!r}")
    if km:
        pairs.append((km.group(1), km.group(2)))
check([k for k, _ in pairs] == ["name", "version", "description"],
      "frontmatter must be exactly name/version/description in order")
loaded = None
if m and yaml is not None:
    try:
        loaded = yaml.safe_load(m.group(1))
    except yaml.YAMLError as exc:
        check(False, f"SKILL.md frontmatter is not valid YAML: {exc}")
check(isinstance(loaded, dict), "SKILL.md frontmatter must be a YAML mapping")
values = {}
if isinstance(loaded, dict):
    check(list(loaded) == ["name", "version", "description"],
          "frontmatter must be exactly name/version/description in order")
    for key in ("name", "version", "description"):
        check(isinstance(loaded.get(key), str),
              f"frontmatter {key} must be a YAML string")
        values[key] = loaded.get(key) or ""
check(values.get("name") == "mandor-agent", "frontmatter name must be mandor-agent")
check(len(values.get("description", "")) >= 80,
      "frontmatter description is too thin")
version = values.get("version", "").strip()
check(re.fullmatch(r"\d+\.\d+\.\d+", version) is not None,
      f"frontmatter version is not SemVer: {version!r}")

# --- Version synchronisation across active documents. ---
for name, text in [("README.md", readme), ("AGENTS.md", agents),
                   ("references/lampiran-coding.md", appendix)]:
    check(version in text, f"version {version} missing from {name}")
    for found in re.findall(r"(?<!\d)(\d+\.\d+\.\d+)(?!\d)", text):
        check(found == version,
              f"stale version {found} in {name}, expected {version}")
check(re.search(r"^## " + re.escape(version) + r" ", changelog, re.M) is not None,
      f"CHANGELOG.md has no entry for {version}")

# --- 26 rules and 18 appendix topics, numbered in order, non-trivial. ---
def check_numbered(text, expected, label):
    parts = re.split(r"^(\d+)\. \*\*([^*]+)\*\*", text, flags=re.M)
    # An item body is its first line plus indented or blank lines; headings
    # and closing paragraphs must not pad an emptied item.
    def body(raw):
        kept = re.match(r"[^\n]*(?:\n(?:[ \t][^\n]*)?(?=\n|$))*", raw).group(0)
        return " ".join(kept.split())

    items = [(int(parts[i]), parts[i + 1], body(parts[i + 2]))
             for i in range(1, len(parts), 3)]
    check(len(items) == expected,
          f"{label}: found {len(items)} numbered items, expected {expected}")
    for pos, (number, title, body) in enumerate(items, 1):
        check(number == pos, f"{label} {pos}: numbered {number}, order broken")
        check(len(body) >= 60, f"{label} {pos} ({title.strip()}) is too thin")

check_numbered(skill, 26, "rule")
check_numbered(appendix, 18, "appendix topic")
for name, text in [("SKILL.md", skill), ("README.md", readme), ("AGENTS.md", agents)]:
    for n in re.findall(r"(\d+) (?:aturan|rules)", text):
        check(int(n) == 26, f"rule total {n} in {name}, expected 26")

# --- Core invariants must not be weakened away. ---
flat_skill = " ".join(skill.lower().split())
for phrase in ["buat kebohongan sulit", "kebenaran mudah dibuktikan",
               "kriteria sebelum kerja", "pemeriksa buta",
               "kritikus pencari kesalahan", "bukti, bukan klaim",
               "skor jujur per bagian", "cap putaran kritikus 3",
               "tes regresi wajib gagal dulu", "sha-256",
               "kunci-kriteria.py", "kontradiksi", "lintas sesi",
               "menjalankan ceknya sendiri", "berkas tugas",
               "lock hilang", "hanya bila skrip sungguh tak ada"]:
    check(phrase in flat_skill, f"core invariant missing from SKILL.md: {phrase}")
flat_appendix = " ".join(appendix.lower().split())
check("kalimat, contoh, dan angka" in flat_appendix,
      "appendix invariant missing: kalimat, contoh, dan angka")

# --- Licence honesty: MIT plus the CC BY-NC-SA exception. ---
check("MIT License" in licence and "Copyright" in licence,
      "LICENSE missing MIT text or copyright")
check("CC BY-NC-SA 4.0" in licence and "See-Sol-Lab" in licence,
      "LICENSE missing CC BY-NC-SA 4.0 exception notice")
check("not pure MIT" in licence, "LICENSE must state the repository is not pure MIT")
check("not\npure MIT" in readme or "not pure MIT" in readme,
      "README.md must state the repository is not pure MIT")

# --- CI: least privilege, pinned checkout, runs this gate. ---
check(re.search(r"permissions:\s*\n\s+contents:\s*read\s*$", ci, re.M) is not None,
      "CI permissions must be contents: read")
check(re.search(r":\s*write\b|write-all", ci) is None,
      "CI permissions are too broad")
check(re.search(r"uses:\s*actions/checkout@[0-9a-f]{40}\s*(#.*)?$", ci, re.M) is not None,
      "CI checkout action is not pinned to a full commit SHA")
check(re.search(r"^\s*run:\s*python3 scripts/cek-struktur\.py\s*$", ci, re.M) is not None,
      "CI must run python3 scripts/cek-struktur.py")
check(re.search(r"^\s*run:\s*python3 scripts/tes-cek-struktur\.py\s*$", ci, re.M) is not None,
      "CI must run python3 scripts/tes-cek-struktur.py")
check(re.search(r"^\s*run:\s*python3 scripts/tes-kunci-kriteria\.py\s*$", ci, re.M) is not None,
      "CI must run python3 scripts/tes-kunci-kriteria.py")
check("PyYAML" in ci, "CI must install PyYAML for frontmatter validation")
check("actions/workflows/ci.yml/badge.svg" in readme, "CI badge missing from README.md")

# --- Secret and personal-identifier scan of every file. ---
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AIza[A-Za-z0-9_-]{20,}"),
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"AKIA[A-Z0-9]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY(?: BLOCK)?-----"),
    re.compile(r"(?i)(?:api[_-]?key|access[_-]?token|auth[_-]?token|"
               r"client[_-]?secret|password|passwd|token|secret)"
               r"[\"']?\s*[:=]\s*[\"']?[^\s\"']{8,}"),
    re.compile(r"(?i)authorization\s*:\s*(?:bearer|basic)\s+[A-Za-z0-9._~+/=-]{12,}"),
    re.compile(r"https?://[^\s/@:]+:[^\s/@]{4,}@"),
]
# Personal identifiers that must never be published. The maintainer's
# name as copyright holder in LICENSE/README is intentional and allowed.
PERSONAL_PATTERNS = [
    re.compile(r"[\w.+-]+@gmail\.com", re.I),
    re.compile(r"Jellyfish"),
    re.compile(r"Eka Hospital", re.I),
    re.compile(r"/home/hatch"),
    re.compile(r"workspace/custom-skills"),
]
SELF = pathlib.Path(__file__).resolve()
for path in sorted(ROOT.rglob("*")):
    if ".git" in path.relative_to(ROOT).parts:
        continue
    rel = path.relative_to(ROOT)
    if path.is_symlink():
        # A symlink must resolve inside the repository; internal targets
        # are scanned at their real path, links are never followed.
        try:
            path.resolve(strict=True).relative_to(ROOT.resolve())
        except (OSError, RuntimeError, ValueError):
            check(False, f"symlink escapes repository or is broken: {rel}")
        continue
    if not path.is_file():
        continue
    # Dotfiles such as ".env" have an empty suffix, so match the name too.
    check(path.suffix not in {".jks", ".keystore", ".pem", ".key", ".env"}
          and not re.fullmatch(r"\.env(\..*)?|\.envrc", path.name),
          f"forbidden file type in repository: {rel}")
    try:
        text = path.read_bytes().decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        check(False, f"file is not valid UTF-8: {rel}")
        continue
    for pattern in SECRET_PATTERNS:
        check(pattern.search(text) is None,
              f"secret-shaped string in {rel}: {pattern.pattern[:40]}")
    # This script holds the personal patterns themselves, so skip only those.
    for pattern in PERSONAL_PATTERNS if path.resolve() != SELF else []:
        check(pattern.search(text) is None,
              f"personal identifier in {rel}: {pattern.pattern}")

if FAILURES:
    print("FAIL:")
    for failure in FAILURES:
        print("-", failure)
    sys.exit(1)
print(f"Structure valid: version {version}, 26 rules, 18 appendix topics, "
      f"{len(REQUIRED)} required files, secret scan clean.")
