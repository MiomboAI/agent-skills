# Miombo Agent Skills

A standard for agent skills, plus seed skills that pass it.

Miombo Inc. builds tools for AI agents. A skill is the smallest useful unit
of that: a directory an agent can read and follow. This repo is where Miombo
defines what a good skill is, and keeps the ones it stands behind.

- **The standard:** [STANDARD.md](STANDARD.md) — Miombo Agent Skills
  Standard v1. Agent Skills open standard plus the Fleet Harness Spec
  compliance gate.
- **The skills:** [skills/](skills/) — 9 seed skills, every one passing
  `scripts/validate.py`.
- **The manifest:** [MANIFEST.yaml](MANIFEST.yaml) — every seed skill with
  version, source, license, harness coverage, and md5dir pin.
- **Candidates:** [CANDIDATES.md](CANDIDATES.md) — resources mapped to
  future skills, ranked, with license and status. Nothing here is vendored
  until its license is verified and its audit is done.
- **Third-party notices:** [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)

## Status

Private. Visibility is a Derek-only decision; this repo is private by
default and stays that way until he says otherwise.

Nothing in this repo is installed anywhere by cloning it. Fleet installation
is a separate, declared step under the Fleet Harness Spec (see STANDARD.md
§6) and is not done here.

## Use

Copy a skill directory into an Agent Skills host location, for example:

```sh
cp -R skills/verify-live-source ~/.claude/skills/
cp -R skills/verify-live-source ~/.agents/skills/
```

Or read the `SKILL.md` directly — that is the whole skill. `scripts/`,
`references/`, and `assets/` subdirectories are loaded only when the skill
says to read them (progressive disclosure).

## Validate

```sh
python3 scripts/validate.py
```

Exit 0 means every skill in the repo passes the standard. The validator
checks frontmatter, name == directory, description length, line count,
absolute paths, secrets, license presence, script vetting, and that every
`MANIFEST.yaml` pin matches the skill directory it names.

## Contributing

A new skill needs, before it lands:

1. A source and a license that permits redistribution (or a pointer, not a
   copy, when it does not).
2. Frontmatter per STANDARD.md §3, body per §4.
3. A `MANIFEST.yaml` entry with a freshly computed md5dir pin.
4. `python3 scripts/validate.py` passing.
5. An eval, or a stated reason there is none, when the skill claims a
   quality gain (STANDARD.md §7).

## License

Miombo-owned skills in this repo are MIT — see [LICENSE](LICENSE).
Third-party skills keep their own license; see
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
