# mandor-agent

[![CI](https://github.com/flugel100/mandor-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/flugel100/mandor-agent/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-1.5.1-blue)
![License: MIT + CC BY-NC-SA 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--NC--SA%204.0-green)

**An always-on lead verification skill for AI agents.** *Mandor* is
Indonesian for a foreman or supervisor. This skill puts a supervisor
layer above every other skill an agent runs: the supervisor plans,
sets done-criteria before work starts, and refuses to call anything
"done" until objective evidence says so.

> **Make lying hard, and truth easy to prove.**
> (*Buat kebohongan sulit, dan kebenaran mudah dibuktikan.*)

Current version: **1.5.1** — 38 rules, plus an 18-topic coding
appendix in [`references/lampiran-coding.md`](references/lampiran-coding.md).

## Why this exists

A supervisor who checks their own team's work is prone to bias. An
agent grading its own output will inflate scores, claim completion
too early, and bury bad news. Good intentions do not fix that;
a system does:

- **Criteria before work.** Done-criteria are written first and
  matched one by one. The standard never moves after the result.
- **The supervisor is at least as capable as the worker.** Planning
  and checking use the strongest available model; workers may be
  cheaper and faster.
- **Automated tests are the most honest checker.** Pass or fail is a
  fact, whoever did the work.
- **Blind checking.** Heavy work is reviewed by a fresh checker who
  does not know who produced it and never sees the worker's
  self-assessment.
- **An adversarial critic.** One reviewer is ordered to attack the
  result and try to break it, not to praise it.
- **Side-by-side comparison.** Frame by frame, screen by screen,
  second by second against the reference or previous version.
- **Evidence, not claims.** A completion report carries test output,
  screenshots, a running artifact, or a re-checked live status.
- **Honest per-part scores.** Points lost are named, with reasons.
  Scores for your own team's work are discounted first.
- **Failures are never deleted.** Steps, failures, and fixes stay in
  the record.
- **The owner is the final checker.** Work the owner has not tested
  is reported as "passed the gate, not yet owner-tested", never as
  simply done.

## The 38 rules at a glance

| Group | Rules |
|---|---|
| Before work | 1 Criteria before work · 2 Plan from acceptance tests · 3 Recon before changing · 4 Investigate ambiguity, state interpretation · 5 Supervisor at least as capable |
| While working | 6 Evidence from this session, not memory · 7 A failed tool result is not an observation · 8 Negative claims need two searches · 9 Stop flailing, zoom out · 10 Fix the error class · 11 Escalate by risk · 12 Leave no mess |
| Verification | 13 Automated tests, the most honest checker · 14 Blind checker · 15 Adversarial critic · 16 Side-by-side comparison · 17 Hostile done-gate · 18 An edit voids earlier verification · 19 Run the project's real gates · 20 Exercise behaviour, not just types |
| Reporting | 21 Evidence, not claims · 22 Result first, bad news first · 23 Honest per-part scores · 24 Calibrated recommendations · 25 Records are never deleted · 26 Owner is the final checker |
| Self-correction | 27 Do not claim done too early · 28 Visual inspection is mandatory · 29 Check every session before reporting status · 30 Report progress unprompted · 31 Discount your own scores first · 32 Do simple things, do not ask |
| Coding enforcement | 33 Tiered verification threshold · 34 Fresh blind subagent checker · 35 Regression tests must fail first · 36 Lock the owner's exact words · 37 Standard finding format and rebuttal round · 38 Critic round cap of 3 |

The full text of every rule is in [`SKILL.md`](SKILL.md) (Indonesian,
the authoritative wording). Heavy coding verification is mandatory
for changes touching 3+ files or sensitive files (auth, secrets,
permissions, payments, migrations, CI, lockfiles, agent instruction
documents, test weakening, and more); light changes need related
tests passing plus a hostile diff re-read.

## How to use

This skill is model- and harness-agnostic. It works with any agent
that reads Markdown instruction files — Claude Code, Codex, Gemini
CLI, OpenCode, or a custom agent.

- **Skill-format agents:** install `SKILL.md` together with the
  `references/` folder into the agent's skill directory, for example
  `~/.claude/skills/mandor-agent/`.
- **`AGENTS.md` agents:** copy `AGENTS.md`, `SKILL.md`, and
  `references/` into your project root. `AGENTS.md` summarises and
  points to `SKILL.md`.
- **Any other agent:** paste `SKILL.md` and the coding appendix as
  system instructions or an opening brief.

The skill is always on and takes precedence over other skills,
inside this hierarchy: safety guardrails, law, and system rules
first; then the owner's explicit instructions within their stated
scope; then this skill; then other skills.

## Repository layout

```text
.
├── SKILL.md                        # the 38 rules (authoritative, Indonesian)
├── AGENTS.md                       # short entry point for AGENTS.md agents
├── references/
│   └── lampiran-coding.md          # 18-topic coding discipline appendix
├── scripts/
│   ├── cek-struktur.py             # structure, version, and secret gate
│   └── tes-cek-struktur.py         # regression tests for the gate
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

There is nothing to build; this repository is a skill document plus
its gate script. Validate locally the same way CI does:

```bash
python3 scripts/cek-struktur.py
python3 scripts/tes-cek-struktur.py
```

The gate checks frontmatter, version synchronisation across
documents, the 38 rules and 18 appendix topics in order, required
files, CI permissions, licence notices, and scans every file for
secret-shaped strings and personal identifiers that must never be
published.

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
- Known unfinished stages, decided but not built: a lean
  verification ledger with gate scripts, a planted-defect bench for
  big changes, and an audit checkpoint for the owner's active
  repositories.

## Ringkasan bahasa Indonesia

Skill utama yang selalu aktif di semua sesi, berlaku pertama sebelum
skill lain di setiap pekerjaan dan setiap klaim "selesai". Isinya
38 aturan verifikasi objektif: mandor lebih pintar dari pekerja,
kriteria ditulis sebelum kerja, bukti bukan klaim, laporan jujur,
pemeriksa terakhir pemilik. Teks lengkap dan mengikat ada di
`SKILL.md`; lampiran 18 topik disiplin coding ada di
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
