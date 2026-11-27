---
name: verify-migration-backed-merges
description: |
  Verify that a code merge which depends on database migrations is only reported ready after the migrations are counted, ordered and applied or explicitly staged. Use whenever a change adds or depends on migration files, or a promotion to a higher environment is proposed.
license: MIT
compatibility: Agent Skills open standard (agentskills.io); Claude Code, Codex, and other Agent Skills hosts.
metadata:
  origin: Miombo learned skill (desk)
  version: 1.0.0
---

# Verify migration backed merges

## Separate code state from database state

- List the migration files the change adds or depends on before reporting the merge as ready, and count them separately from the code files.

- Read the target database applied migration count with a live check and compare it with the count the code expects.

- Treat code merged with migrations still unapplied as staged, not ready, and say which environment was checked.

## Check ordering and dependencies

- Read migration comments and code queries for order coupling, such as a view or remote procedure call that only exists after a later migration runs.

- Record the required apply order when migrations must run in stages, and name any other pending migrations you are deliberately leaving untouched.

- Check whether authored database tests have actually been executed, and report unexecuted tests as unverified rather than passed.

## Report the verified state

- State the before and after applied counts for the environment you changed, for example a plain push that moved the count with no extra flags needed.

- Name each environment you did not apply to and the gate it still needs, so a dev application is never read as a production application.

- Hold a promotion to a higher environment until the staged order and its test run are verified in the lower environment.

## Alternatives for better results

- Prefer an applied count read back from the database itself over a migration file listing, because files on a branch prove authorship and not application.

- Preserve an unmerged or draft branch that holds the only copy of migration files until those files land, so the database history stays reproducible.
