# Miombo Agent Skills Standard v1

Date: 2026-11-26. Status: in force for this repo. Owner: Miombo Inc.

## 0. What this is

This standard defines what a skill in the Miombo agent-skills repo must be.
It has two parents, and both bind:

1. The **Agent Skills open standard** (agentskills.io/specification) — the
   file format every Agent Skills host (Claude Code, Codex, Cursor, and
   others) reads.
2. The **Fleet Harness Spec §5 / §15.3 / §15.4** — the compliance gate that
   governs every skill on every machine in Derek's fleet. A skill that is
   present without a declaration is drift, and this repo is where Miombo
   skills get declared before they exist anywhere else.

A skill in this repo is not installed anywhere by being here. Cloning this
repo installs nothing. Fleet installation is a separate, declared step (§6)
and is never implied by a merge here.

Visibility: this repo is private by default. Making it public is a
Derek-only decision, as is any fleet rollout.

## 1. Anatomy

A skill is a directory under `skills/`:

```
skills/<name>/
  SKILL.md            # required: the whole skill in one file, frontmatter first
  scripts/            # optional: helper scripts the SKILL.md invokes
  references/         # optional: detail loaded on demand, not up front
  assets/             # optional: templates, fixtures, images the skill uses
```

- `<name>` is kebab-case, 1–64 characters, and must equal the `name` in the
  frontmatter (§3).
- `SKILL.md` is the skill. Everything else is loaded only when the skill
  text says to read it (progressive disclosure, §4).
- No other files at the top level of a skill directory: no `skill.yaml`,
  no lock files, no editor state, no harness-internal metadata. Those belong
  to the harness that learned the skill, not to the skill.

## 2. Scope

A skill in this repo is one of two kinds, and `MANIFEST.yaml` says which:

- **Miombo-owned** (`origin: miombo`): written or reworked by Miombo from
  its own learned skills and practice. License MIT.
- **Vendored upstream** (`origin: vendored-upstream`): a byte-identical copy
  of a third-party skill, kept under its own license, with attribution in
  `THIRD-PARTY-NOTICES.md` and a pin in `MANIFEST.yaml` (§8).

A skill that is neither — a paraphrase of a third-party skill with no clear
license, a fleet-internal procedure, or a skill that only works on one
private machine — does not belong here. Fleet-internal skills stay in the
fleet-harness declaration; link to them from `CANDIDATES.md` instead.

## 3. Frontmatter

Every `SKILL.md` starts with YAML frontmatter:

```yaml
---
name: verify-live-source
description: |
  Verify a fact against its canonical live source at the moment of the claim,
  instead of a cached copy, a stale inventory or a near name match. Use
  whenever you are about to state a fact that could be checked live.
license: MIT
compatibility: Agent Skills open standard (agentskills.io); Claude Code, Codex, and other Agent Skills hosts.
metadata:
  origin: Miombo learned skill (desk)
  version: 1.0.0
---
```

Rules:

- `name`: kebab-case, 1–64 characters, identical to the directory name.
- `description`: what the skill does **and when to use it**. 1–1024
  characters. This is what the host reads to decide whether to load the
  skill, so a description that only says what the skill is, without a
  trigger, fails.
- `license`: the license of the skill's contents. Miombo-owned skills say
  MIT. Vendored skills carry their upstream license here or, when the file
  must stay byte-identical to upstream (§8), in `MANIFEST.yaml` and
  `THIRD-PARTY-NOTICES.md` instead.
- `compatibility` (optional but recommended): the hosts the skill is written
  for.
- `metadata` (optional): `origin` and `version` at minimum. Vendored skills
  also record `upstream` and `upstream_version` in `MANIFEST.yaml`.

## 4. Body

- **Under 500 lines.** `SKILL.md` is the part the host loads into context;
  long files tax every session that triggers the skill. Detail goes in
  `references/` and is read only when the task needs it.
- **Under 5000 tokens recommended.** Same reason, measured, not guessed.
- **Progressive disclosure.** The core method lives in `SKILL.md`. Long
  tables, catalogs, per-source digests, and worked examples live in
  `references/` and are named in `SKILL.md` with one line each saying when
  to read them.
- **Portable.** No absolute paths to any machine (`/home/...`, `/root/...`,
  `/opt/...`). No harness-specific tool names, command names, or config
  paths. No persona "initial response" blocks — a skill is instructions,
  not a character. No credentials, tokens, account names, machine addresses,
  or internal paths of any kind.
- **Self-contained.** A skill may point at a sibling skill by name, but it
  must still be usable when that sibling is absent. A dangling pointer is a
  defect to record in `CANDIDATES.md`, not to silently keep.
- **Plain language, imperative mood.** Steps an agent can follow, in order,
  with the failure mode named beside each step where one exists.

## 5. The Fleet Harness gate (declare before presence)

This section is the Fleet Harness Spec §5 / §15.3 / §15.4 gate, restated
for this repo. It binds every skill here, on every machine, with no local,
quick, single-machine, or single-harness exception.

1. **Declare before presence.** Before a skill is copied or registered
   anywhere, record: (a) scope — universal or capability-bound, (b) harness
   coverage, (c) canonical source of record, (d) target machines, and
   (e) the providing capability when capability-bound. In this repo the
   declaration is the `MANIFEST.yaml` entry plus the standard itself; the
   fleet declaration (capability descriptor / `capability_data.py`) is a
   separate step that happens only on Derek's word.
2. **Canonical storage.** A Miombo skill's source of record is this repo.
   A vendored skill's source of record is its upstream release, pinned by
   version and hash (§8). `~/workspace/custom-skills/` is Muse storage only;
   by itself it is not a declaration, a provision, or an install.
3. **md5dir pin.** Every skill in `MANIFEST.yaml` carries a pin computed by
   the pinned method — per-file md5sum lines, `LC_ALL=C sort -k2` over the
   filename field, aggregate md5sum:

   ```sh
   cd skills/<name> && find . -type f -exec md5sum {} + | LC_ALL=C sort -k2 | md5sum
   ```

   The pin is `md5dir:<hex>`. A copy that hashes differently from the pin
   is drift. Changing a skill's contents means changing its pin.
4. **Generated records are generated.** Index and manifest files are
   produced by tools, never hand-edited as the record. In this repo that
   means `MANIFEST.yaml` pins are computed by script (or by the command
   above) and checked by `scripts/validate.py`; in the fleet it means the
   fleet-harness tools rebuild the master index and the §8 snapshots, and
   the snapshot hash is verified against the master on every affected node.
5. **Registration exactly per coverage.** A skill is registered only into
   the native skill locations of the harnesses its declaration covers
   (Codex `~/.agents/skills/`, Claude Code `~/.claude/skills/`, OpenClaw
   `~/.openclaw/skills/`, other harnesses' native homes). No registration a
   declaration does not support.
6. **Cold-session probe.** Presence plus a matching hash never proves
   discovery or firing. Before a skill is reported installed, available, or
   rolled out anywhere, run a cold-session discovery/firing probe for each
   covered harness class on each target scope, plus a declared-vs-actual
   conformance comparison. If a probe cannot run, say exactly that and do
   not claim compliance.
7. **Reporting ban.** The words "installed", "available", or "rolled out"
   may not be used for a skill until every item above is verified. Until
   then the only permitted report is "non-compliant local copy / drift"
   plus the missing steps named.
8. **On-touch audit.** Any skill touched for any reason is audited against
   this gate on that touch. Undeclared presence found anywhere is drift to
   remediate or remove, not a precedent.

## 6. What this repo does not do

- It does not install skills on any machine.
- It does not edit `capability_data.py`, the master capability index, or
  any §8 snapshot. Those are fleet steps, done with the fleet-harness
  tools, only on Derek's word.
- It does not flip visibility. Private is the default; public is a
  Derek-only decision.
- It does not vendor a skill whose license is unverified. Until the license
  is verified, the resource is a row in `CANDIDATES.md`, not a directory
  under `skills/`.

## 7. Vetting checklist

Before a skill lands, the author checks, and the reviewer re-checks:

- [ ] No secrets: no credentials, tokens, keys, passwords, account numbers,
      addresses, or machine IPs anywhere in the skill, including examples.
- [ ] No absolute paths and no harness-specific tool or config names.
- [ ] No hooks and no scripts that run unvetted code. Every script under
      `scripts/` (or anywhere in the skill directory) is read in full, and
      `MANIFEST.yaml` records `scripts_vetted: true` with what each script
      does. A script that only copies fixture files is fine; a script that
      fetches, installs, or executes anything else needs its own justification.
- [ ] License verified: Miombo-owned is MIT; vendored keeps its upstream
      license with attribution (§8); a license that cannot be verified means
      no vendoring.
- [ ] Eval where a quality gain is claimed. A skill that says "29/30" or
      "fewer errors" or "better design" carries the eval that measured it
      (fixtures, graders, and the prompt) or states plainly that no eval
      exists yet. An unevaluated quality claim is a defect, not a feature.
- [ ] `python3 scripts/validate.py` passes.

## 8. Vendored upstream skills

A vendored skill is an exception to two rules, and only those two, and the
exception is declared rather than silent:

- **Line count.** An upstream `SKILL.md` may exceed the 500-line limit of
  §4, because it must stay byte-identical to upstream. The exemption is
  recorded in `MANIFEST.yaml` (`vendored: true`) and the validator reports
  it as `PASS (vendored exemption)`, not as a silent pass.
- **Frontmatter license.** An upstream file that must stay byte-identical
  cannot gain a `license:` field. Its license is recorded in
  `MANIFEST.yaml` and `THIRD-PARTY-NOTICES.md` instead, and the validator
  accepts that as license presence.

Everything else still binds: the vendored directory is byte-identical to a
pinned upstream release, the pin in `MANIFEST.yaml` must match the computed
md5dir of the directory as vendored, the upstream version and source URL are
recorded, and any script inside it is vetted under §7. If upstream moves,
the skill is re-vendored and re-pinned as one change; a vendored skill is
never edited in place.

## 9. Versioning

- Each skill has a version in its `metadata` (Miombo-owned) or in
  `MANIFEST.yaml` (vendored, following the upstream version).
- Miombo-owned skills use semver: a method change is minor, a correction
  that changes what the agent does is patch, a scope or trigger change is
  major. Any content change re-pins the skill in `MANIFEST.yaml`.
- This standard is versioned separately (`STANDARD.md` header). A standard
  change that tightens a rule re-validates every skill; the validator is
  the enforcement.

## 10. Contributing

1. Propose the skill in `CANDIDATES.md` first when it is third-party or
   adapted: source URL, license, what it distills, proposed name, why it
   fits Miombo, status.
2. Write it to §§3–4, vet it to §7, pin it to §5.3.
3. Add the `MANIFEST.yaml` entry and the `THIRD-PARTY-NOTICES.md` entry
   when vendored.
4. Run `python3 scripts/validate.py` until it passes. A PR that fails the
   validator does not land.
5. Fleet rollout, index work, and visibility are separate decisions (§6) —
   do not bundle them into a skill PR.
