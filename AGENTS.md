# AGENTS.md — Mandor Agent 1.5.2, 26 rules

For any agent reading this file, whatever model you are: the skill
in `SKILL.md` in this repository is the lead verification skill.
Load and read it in full at the start of every task (if your
platform does not load it automatically), and run every other skill
inside its verification frame. In short:

- **Supervisor >= worker:** planning and checking use the strongest
  available model.
- **Criteria before work:** write numbered, objectively checkable
  done-criteria before any work, seal them with SHA-256
  (`scripts/kunci-kriteria.py` on the heavy tier), match them 1:1
  against evidence, and never shift standards after the result
  without a logged amendment (owner approval if it loosens).
- **Handle contradictions openly:** if the owner's content and
  stated criteria conflict, never silently pick or rewrite; state
  the conflict first under bad news, preserve the literal request
  with a recorded amendment (only for conflicts found while writing
  criteria) and offer a correction option when cheap/reversible, or
  ask when costly/irreversible.
- **Evidence from this session, not memory:** a failed tool result
  is not an observation; "there is no X" needs two different
  searches; check other sessions/handover logs when those tools
  exist, otherwise record that absence as residual risk.
- **Tiered verification:**
  - *Light* (1–2 non-sensitive files — ordinary README/CHANGELOG, or
    a patch bump only when the change is the skill version number
    itself, not a dependency or lockfile — or unsent internal
    drafts): related tests passing (must be written if missing;
    substitute only with owner approval or escalate to heavy) +
    hostile diff re-read by the supervisor, stating residual bias.
  - *Heavy* (3+ changed files including docs; any doc promising
    behaviour, containing human instructions, or agent-instruction
    docs; >200 lines or >20k chars per file OR accumulated per goal;
    core business logic; sensitive areas like auth/secrets/payments/
    migrations/CI/feature flags/dependency manifests & lockfiles/
    lint/typecheck config/submodules/executables/test weakening; or
    external/official non-coding outputs): seal and verify criteria
    hashes, then a fresh blind checker acting as adversarial critic
    (with criteria amendment log and hash manifest verified against
    the repo) + full project gates after the last edit.
- **Blind checker fallback ladder:** if a fresh subagent is
  unavailable, (a) launch a separate fresh agent/session via the
  coordinator with a blind package; (b) if that is also impossible,
  stop claiming gate-pass, state the technical reason neither was
  available in the report, and hand the decision to the owner.
- **Regression tests must fail first** on the old code and must
  bind the production call site, not only a standalone helper.
- **Critic format, rebuttal, and 3-round cap:** `major`+ findings
  are rebutted by a second fresh checker; zero/minor heavy rounds
  get a short second-checker audit; max 3 critic rounds (plateau or
  cap means stop and ask the owner; extensions do not reset rounds).
- **Honest reporting:** result first, bad news first, compact
  criteria-vs-evidence table, discounted per-part scores, failures
  never deleted, and **"passed the gate, not yet owner-tested"**
  until the owner tests or approves.
- **Hierarchy:** safety guardrails, law, and system rules; then the
  owner's explicit instructions within scope; then this skill; then
  other skills. Coding discipline details (18 topics) live in
  `references/lampiran-coding.md`.

The full text of all 26 rules is in `SKILL.md`.
