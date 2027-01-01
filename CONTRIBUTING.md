# Contributing

Thanks for considering a contribution. This repository is a skill
document plus gate and hash scripts; contributions are mostly
wording, rules, and gate checks.

## Ground rules

- **Evidence, not claims.** A proposal that a rule works better
  should show an example: a task, the failure it prevents, or a
  before/after. Opinion alone is labelled as opinion.
- **Do not weaken a rule silently.** Any change that loosens a
  done-criterion, a threshold, or a gate check must say so plainly
  in the pull request and in `CHANGELOG.md`.
- **No secrets, ever.** Never commit credentials, tokens, personal
  data, or private project details. The gate script scans for
  secret-shaped strings, but that is a net, not a guarantee.
- **Attribution stays.** Material rewritten from other projects
  keeps its licence notice in `LICENSE`. Topic 16 of the coding
  appendix is CC BY-NC-SA 4.0; contributions to it are shared under
  the same terms.

## Making a change

1. Open an issue first for anything larger than a typo, so the
   change can be agreed before wording is polished.
2. Keep `SKILL.md` the authoritative text. If you change a rule,
   update the summary in `README.md` and `AGENTS.md` in the same
   pull request.
3. Bump the version in `SKILL.md` frontmatter, `README.md`, and
   `AGENTS.md`, and add a `CHANGELOG.md` entry. Follow SemVer:
   breaking rule changes are major, new rules or topics are minor,
   wording and gate fixes are patch.
4. Run the gate before pushing:

   ```bash
   python3 -m pip install PyYAML
   python3 scripts/cek-struktur.py
   python3 scripts/tes-cek-struktur.py
   python3 scripts/tes-kunci-kriteria.py
   ```

5. In the pull request, state what you verified and what you did
   not. "Gate passes locally" and "not tested in a live agent" are
   both useful, honest statements.

## Language

`SKILL.md` and the coding appendix are Indonesian and authoritative.
`README.md` is English first with an Indonesian summary. Issues and
pull requests are welcome in either language.
