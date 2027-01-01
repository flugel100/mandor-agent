# mandor-agent

[![CI](https://github.com/flugel100/mandor-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/flugel100/mandor-agent/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.5.2-blue)
![License: MIT + CC BY-NC-SA 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--NC--SA%204.0-green)

**An always-on lead verification skill for AI agents.** *Mandor* is Indonesian
for a foreman or supervisor. This skill puts a supervisor layer
above every other skill an agent runs: the supervisor plans, sets
done-criteria before work starts, handles conflicting instructions
openly, and refuses to call anything "done" until objective
evidence says so.

> **Make lying hard, and truth easy to prove.**
> (*Buat kebohongan sulit, dan kebenaran mudah dibuktikan.*)

Current version: **1.5.2** — 26 rules, plus an 18-topic coding
appendix in [`references/lampiran-coding.md`](references/lampiran-coding.md).

## Why this exists

A supervisor who checks their own team's work is prone to bias. An
agent grading its own output will inflate scores, claim completion
too early, and bury bad news. Good intentions do not fix that;
a system does:

- **Criteria before work.** Numbered, objectively checkable
  done-criteria are written before any work, hashed with SHA-256,
  and matched one by one against evidence. The standard never
  moves after the result.
- **Open contradiction handling.** Conflicting instructions are
  flagged immediately, never silently resolved.
- **Hash verification.** Heavy work seals criteria with
  `scripts/kunci-kriteria.py` before work and verifies the hash
  at the end; amendments are logged with a reason.
- **The supervisor is at least as capable as the worker.** Planning
  and checking use the strongest available model; workers may be
  cheaper and faster.
- **Automated tests are the most honest checker.** Pass or fail is a
  fact, whoever did the work; regression tests must fail first and
  bind the production path.
- **Blind checking with a fallback ladder.** Heavy work is reviewed
  by a fresh blind checker acting as an adversarial critic, with a
  clear fallback when subagents are unavailable.
- **Evidence, not claims.** Reports lead with result and bad news,
  paired with a compact criteria-vs-evidence table.
- **The owner is the final checker.** Work the owner has not tested
  is reported as "passed the gate, not yet owner-tested", never as
  simply done.

## The 26 rules at a glance

| Group | Rules |
|---|---|
| Before work | 1 Criteria before work (numbered, checkable, hashed) · 2 Handle request contradictions openly · 3 Plan from acceptance & recon code · 4 Ambiguity & risk-based escalation · 5 Supervisor at least as capable · 6 Check context & other sessions |
| While working | 7 Evidence from this session, not memory · 8 Failed tool result is not an observation · 9 Negative claims need two searches · 10 Stop flailing & fix the error class · 11 Leave no mess |
| Verification | 12 Automated tests & project's real gates · 13 An edit voids earlier verification · 14 Exercise behaviour & mandatory visual checks · 15 Blind checker & adversarial critic (with fallback) · 16 Hostile done-gate · 17 Tiered verification threshold · 18 Regression tests must fail first (binding production path) · 19 Finding format, rebuttal, and 3-round critic cap |
| Reporting & owner control | 20 Lock the owner's exact words (large tasks) · 21 Evidence, not claims · 22 Result first, bad news first · 23 Honest per-part scores (discounted first) · 24 Calibrated recommendations · 25 Records never deleted & unprompted progress · 26 Owner is the final checker |

The full text of every rule is in [`SKILL.md`](SKILL.md) (Indonesian,
the authoritative wording), including a compact report template.
Heavy coding verification is mandatory for 3+ files or sensitive
files (auth, secrets, CI, lockfiles, lint/typecheck config, agent
instruction documents, test weakening, and more). A patch bump is
light only when the change is the skill version number itself.

## How to use

This skill is model- and harness-agnostic. It works with any agent
that reads Markdown instruction files — Claude Code, Codex, Gemini
CLI, OpenCode, or a custom agent.

- **Skill-format agents:** install `SKILL.md` together with the
  `references/` and `scripts/` folders into the agent's skill
  directory, for example `~/.claude/skills/mandor-agent/`.
- **`AGENTS.md` agents:** copy `AGENTS.md`, `SKILL.md`,
  `references/`, and `scripts/` into your project root.
  `AGENTS.md` summarises and points to `SKILL.md`.
- **Any other agent:** load `SKILL.md` at the start of every task
  (and `references/lampiran-coding.md` for coding tasks).

Hierarchy: safety guardrails, law, and system rules first; then the
owner's explicit instructions within their stated scope; then this
skill; then other skills.

## Repository layout

```text
.
├── SKILL.md                        # the 26 rules + report template (Indonesian)
├── AGENTS.md                       # short entry point for AGENTS.md agents
├── references/
│   └── lampiran-coding.md          # 18-topic coding discipline appendix
├── scripts/
│   ├── cek-struktur.py             # structure, version, and secret gate
│   ├── tes-cek-struktur.py         # regression tests for the gate
│   ├── kunci-kriteria.py           # SHA-256 seal/verify for done-criteria
│   └── tes-kunci-kriteria.py       # regression tests for the sealer
├── .github/
│   ├── workflows/ci.yml            # CI: runs the gate on push and PR
│   ├── ISSUE_TEMPLATE/             # bug report and feature request
│   └── PULL_REQUEST_TEMPLATE.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE
```

## Build and test

Validate locally the same way CI does:

```bash
python3 -m pip install PyYAML
python3 scripts/cek-struktur.py
python3 scripts/tes-cek-struktur.py
python3 scripts/tes-kunci-kriteria.py
```

The gate checks YAML frontmatter (PyYAML), version synchronisation
across documents, the 26 rules and 18 appendix topics in order,
required files, CI permissions, licence notices, and scans every
file for secret-shaped strings and personal identifiers that must
never be published. The sealer records criteria hashes before work
and fails if criteria change without a logged amendment.

## Honest limits

- A blind checker from the same model family is not full
  independence, and reports must not claim more.
- CI runs a gate script from this same repository, so a green CI is
  not integrity proof against someone who can change both. Branch
  protection with a required CI status check is the owner's GitHub
  setting; until it is verified, do not cite CI as integrity proof.
- Benchmark claims quoted in `SKILL.md` from a source repository are
  that repository's claims, recorded with their caveats, not
  independently verified facts.
- A matching criteria hash proves the written criteria were not
  silently rewritten; it does not prove the criteria were good.
- Known unfinished stages: a planted-defect bench for big changes,
  and an audit checkpoint for the owner's active repositories.

## Ringkasan bahasa Indonesia

Skill verifikasi utama untuk agen AI (muat di awal tugas bila
platform tidak memuatnya otomatis). Isinya 26 aturan verifikasi
objektif: mandor lebih pintar dari pekerja, kriteria bernomor
sebelum kerja plus hash SHA-256, penanganan kontradiksi permintaan
secara terbuka, pemeriksaan bertingkat dengan pemeriksa buta +
jalur cadangan, bukti bukan klaim, laporan ringkas jujur, dan
pemilik sebagai pemeriksa terakhir. Teks lengkap ada di `SKILL.md`;
lampiran 18 topik disiplin coding ada di
`references/lampiran-coding.md`.

## License

MIT for the maintainer's own material, with one exception: topic 16
of the coding appendix is rewritten from
See-Sol-Lab/private-house-code-v2.5 under CC BY-NC-SA 4.0
(non-commercial, attribution, share-alike for that part). Topics
1–14 are rewritten from adamentwistle/fable-skills (MIT) and topics
15, 17, and 18 from jonax1337/clean-code-skill (MIT, Jonas Laux).
Full notices are in [`LICENSE`](LICENSE). This repository is not
pure MIT; do not describe it as such.
