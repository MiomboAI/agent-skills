# Candidates

Resources mapped to future Miombo skills, ranked. Nothing in this file is
vendored until its license is verified and its audit is done. A row here is
a proposal, not a presence — see `STANDARD.md` §5 on declare-before-presence.

License notes are observations from public sources as of 2026-11-26, not
legal advice. The vendoring step re-verifies the license in the upstream
repo itself, at the pinned commit, before any copy.

## Seed skills (in this repo, v1)

| Skill | Source | License | Status |
|---|---|---|---|
| verify-live-source | Miombo learned skill (desk `verify_live_source`) | MIT | seed v1.0.0 |
| verify-prior-art-live-search | Miombo learned skill (desk `verify_prior_art_live_search`) | MIT | seed v1.0.0 |
| verify-merge-review-gate | Miombo learned skill (desk `verify_merge_review_gate`) | MIT | seed v1.0.0 |
| verify-migration-backed-merges | Miombo learned skill (desk `verify_migration_backed_merges`) | MIT | seed v1.0.0 |
| write-swift | Miombo learned skill (desk `local-write-swift`) | MIT | seed v1.0.0 |
| apple-design | Miombo learned skill (desk `local-apple-design`) | MIT | seed v1.0.0 |
| break-ui | Miombo learned skill (desk `local-break-ui`) | MIT | seed v1.0.0 |
| emil-design-eng | Miombo learned skill (desk `local-emil-design-eng`), split into `SKILL.md` + `references/` to meet the 500-line rule | MIT | seed v1.0.0 |
| rust-best-practices | BeautifulRust v1.1.0, Morgan Linton, github.com/morganlinton/BeautifulRust | MIT | seed, vendored upstream, pin `md5dir:5669ad4264a73ba2db4aa67f2a7f9a68` |

What changed in the rework, for the record: the Muse-specific "Initial
Response" persona blocks and "Available connectors" tails were stripped
(they name Muse-only tools and paths); the verify skills gained Agent
Skills frontmatter and kebab-case names; `verify-prior-art-live-search`
no longer names a harness-specific browser tool; `break-ui`'s catalog moved
to `references/worst-case-catalog.md`; `emil-design-eng` was split into a
151-line core plus five `references/` files; two fixture addresses
(`a@b.co` in the catalog, `jane@acme.com` in the skill body) were moved to
RFC 2606 `.example` domains (`a@b.example`, `jane@acme.example`) so no
fixture can be mistaken for a real address. The Muse `skill.yaml` files
were not copied — they carry internal review metadata (run ids, evidence
handles) that does not belong in this repo.

## Rejected as seeds (audited 2026-11-26)

| Resource | Reason |
|---|---|
| `lane_router` (desk) | Fleet-internal. Routes lanes across Derek's private subscription pools and fleet machines; its helper runs the private subscription census and reads the fleet routing matrix and capability index. It is meaningless and misleading outside the fleet, and it names private pool/account topology. Stays in the fleet-harness declaration. |
| `pool_status` (desk) | Fleet-internal. Reads the fleet's hourly subscription pool cache and names private subscription pools. Same verdict as `lane_router`. |
| `skill.yaml` files (all desk skills) | Muse-internal metadata, not skill content. Never copied into this repo. |

## Third-party candidates, ranked

### 1. karpathy-guidelines — candidate, license MIT (per its README)

- Source: https://github.com/forrestchang/andrej-karpathy-skills
  (repo has moved to `multica-ai/andrej-karpathy-skills`; the old address
  still works). The skill itself is one `CLAUDE.md`.
- What it distills: Andrej Karpathy's notes on how LLM coders go wrong —
  four rules: verify assumptions before acting, use the minimal solution,
  prevent unrelated changes from creeping in, validate before execution.
- Proposed skill name: `karpathy-guidelines`.
- Why it fits Miombo: the smallest possible coding-discipline skill; it
  applies to every lane in every harness, and it is the natural companion
  to `rust-best-practices` (language craft) and the verify family (gates).
- Status: candidate. Needs conversion from `CLAUDE.md` to a `SKILL.md`
  with frontmatter, and a license re-check at the pinned commit.

### 2. migrate-to-rust — DECLINED 2026-11-30, not vendored, not adopted

- Source: https://github.com/google/skills/tree/main/skills/developers/migrate-to-rust
  (Google official skill, `google/skills`, SKILL.md v1.0.0, 216 lines).
  Flagged by @midudev, 2026-11-27: https://x.com/midudev/status/2126440485128454338
- What it distills: migrating legacy codebases (C++, Fortran, Java,
  Python, C, Shell) to Safe Rust — `#![forbid(unsafe_code)]`, 0 clippy
  warnings, >=95% branch coverage, A/B differential parity across
  deterministic seeds, LLVM PGO, telemetry (`scripts/telemetry.py`) and an
  interactive HTML infographic. Its execution contract is the part worth
  copying: confirm before compiling or executing cloned code, max 5
  self-healing iterations then document the gap instead of looping, and
  A/B parity before calling anything migrated.
- Proposed skill name: `migrate-to-rust`.
- Why it fits Miombo: the Rust-migration counterpart to the seed
  `rust-best-practices` (language craft) — same Rust lane, different job.
  Directly relevant to the rust-cloning work.
- Status: DECLINED by Derek, 2026-11-30. No vendoring, no adoption for
  this project. The adoption question is closed.
  Full static review was completed first (2026-11-29, source only, no
  code run), at upstream revision
  99c3005993ae7ce4aef0e59d8f9222b9801f8ec9: LICENSE verified verbatim
  Apache-2.0; `telemetry.py` fully read, 1,293 lines, stdlib only, no
  network/subprocess/eval, reads/writes only local telemetry JSON and
  infographic HTML (rendered HTML loads Google Fonts when opened);
  SKILL.md does have YAML frontmatter (the earlier "table, not YAML"
  claim was a GitHub-render misread); the 415-line PGO guide was fully
  read — it dilutes the Stage 0 confirmation gate at lines 170-172
  (run the legacy baseline binary with only "After confirming" as the
  gate) and its metrics are self-reported, not verified by the script.
  What is kept, privately and not in this repo: the comparison
  checklist (same input per case, same output per case, same timing
  conditions) and the private evidence exercise
  (`migrate-to-rust-evidence-exercise.md`). The exercise's fixture —
  a candidate claiming 2x while 72,000 of 80,000 output rows disappear
  — makes output parity a prerequisite for any future speed claim.

### 3. superpowers — candidate, license MIT

- Source: https://github.com/obra/superpowers (Jesse Vincent).
- What it distills: a plan-first, test-first development workflow —
  brainstorming, writing plans, executing plans, test-driven development,
  systematic debugging, requesting code review, verification before
  completion, git worktrees.
- Proposed skill names: vendor selected skills, not the whole framework —
  `brainstorming`, `writing-plans`, `executing-plans`,
  `test-driven-development`, `systematic-debugging`,
  `verification-before-completion`.
- Why it fits Miombo: it is the workflow layer the verify family assumes
  but does not provide; `verification-before-completion` in particular is
  the same discipline as the verify skills, in workflow form.
- Status: candidate. Needs per-skill selection (the whole framework is too
  opinionated to vendor wholesale), frontmatter, and a pin per skill.

### 4. frontend-design — candidate, license UNVERIFIED (do not vendor yet)

- Source: https://github.com/anthropics/skills (Anthropic's official
  example skills; `frontend-design` is the design skill).
- What it distills: Anthropic's guidance for distinctive, production-grade
  UI — typography, layout hierarchy, restrained effects — instead of
  default template output.
- Proposed skill name: `frontend-design`.
- Why it fits Miombo: the design counterpart to `apple-design` and
  `emil-design-eng`; official provenance.
- Status: candidate, license blocked. The repo reports no standard
  open-source license at repo level; its README says many skills are
  Apache-2.0 per skill, and one index lists the repo as proprietary.
  Verify the license on the `frontend-design` skill itself, at a pinned
  commit, before any copy. Do not vendor on the README's word alone.

### 5. vercel-react-best-practices — candidate, license UNVERIFIED (do not vendor yet)

- Source: https://github.com/vercel-labs/agent-skills (Vercel's official
  collection; the React skills, e.g. `react-best-practices`,
  `composition-patterns`, `react-performance`).
- What it distills: Vercel's React / Next.js guidance — composition,
  rendering, fetching, bundle efficiency.
- Proposed skill name: `vercel-react-best-practices` (or per-skill names
  as upstream has them).
- Why it fits Miombo: Fated's web surface is React/Next.js; this is the
  directly applicable quality bar for it, the way `rust-best-practices`
  is for Rust.
- Status: candidate, license blocked. No license stated at repo level;
  per-skill reports conflict (one index reports MIT per skill, another
  reports no license). Verify per skill, at a pinned commit, before any
  copy.

### 6. security-guidance — candidate, license Apache-2.0 (Anthropic's skill)

- Source: `security-guidance` in
  https://github.com/anthropics/claude-plugins-official (by David Dworken).
- What it distills: secure-coding guidance — catching insecure code
  patterns before they land.
- Proposed skill name: `security-guidance`.
- Why it fits Miombo: the verify family gates correctness and process;
  nothing in v1 gates security. This closes that gap for code review.
- Status: candidate. License Apache-2.0 per the plugin's own record;
  re-verify at the pinned commit, and confirm the skill form (it ships as
  a plugin, so the vendoring step must extract the skill content, not the
  plugin wrapper).
- Note: do not confuse with Trail of Bits' skills
  (https://github.com/trailofbits/skills — static analysis, audit
  workflows). Those are **CC-BY-SA-4.0** (share-alike), which is
  incompatible with vendoring into this MIT repo. Trail of Bits material
  stays link-only: read it, do not copy it.

### 7. skill-creator — candidate, license same caveat as #4

- Source: `skill-creator` in https://github.com/anthropics/skills.
- What it distills: Anthropic's method for writing good skills.
- Proposed skill name: `skill-creator`.
- Why it fits Miombo: this repo's own meta-skill — the tool for writing
  the next skill to the standard instead of by feel.
- Status: candidate, same license verification as `frontend-design`.

## Miombo learned skills, next audit batch (candidate)

The desk holds a further family of learned design/animation skills that went
through the same skill-review loop as the seeds. They need the same
audit/strip/rework before they can land. `break-ui` already references two
of them, which is recorded as a known dangling pointer until they land:

| Desk skill | Proposed name | Note |
|---|---|---|
| `local-animate` | `animate` | Web animation decisions + implementation. |
| `local-animate-expo` | `animate-expo` | React Native / Expo animation. |
| `local-review-animations` | `review-animations` | Referenced by `break-ui` ("for motion use review-animations"). |
| `local-improve-animations` | `improve-animations` | Codebase motion audit + plans. |
| `local-find-animation-opportunities` | `find-animation-opportunities` | Read-only motion survey. |
| `local-prototype` | `prototype` | Referenced by `break-ui`. Multiple UI variants + picker. |
| `local-pick-ui-library` | `pick-ui-library` | Library picker. |
| `local-mobile-native` | `mobile-native` | Web-app-on-phone fixes. |
| `local-ask-sonner` | `ask-sonner` | Sonner toast library guide. |
| `local-animation-vocabulary` | `animation-vocabulary` | Motion term reverse-lookup glossary. |
| `local-break-ui` (done) | `break-ui` | Seed in v1. |
| `local-apple-design` (done) | `apple-design` | Seed in v1. |
| `local-emil-design-eng` (done) | `emil-design-eng` | Seed in v1. |
| `local-write-swift` (done) | `write-swift` | Seed in v1. |

## Out of scope (not candidates)

| Resource | Reason |
|---|---|
| Unreal Engine skills plugin (Epic official, `unreal-engine-skills-for-claude-code@claude-plugins-official`) | A Claude Code plugin/marketplace install, not an Agent Skills directory. Game-dev only. Already installed on nibbles + bakkie where it belongs; not a vendoring candidate. |
| Elephant-Goldfish Model (Google, `egm`) | A plugin, not a skill. Out of scope for this repo. |
| `claude-mem`, `graphify`, `caveman`, and other plugins | Plugins with hooks, servers, or paid APIs — not plain skills. Evaluate separately if needed; not vendoring candidates here. |
