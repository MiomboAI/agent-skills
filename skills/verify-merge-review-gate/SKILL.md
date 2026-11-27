---
name: verify-merge-review-gate
description: |
  Verify that a merge only proceeds after its required independent review passes in the required reviewer pool, with the review report posted before the merge. Use before any merge. A FAIL is a veto no other verdict can override; a reviewer PASS without rendered visual proof does not satisfy the gate on UI-facing changes.
license: MIT
compatibility: Agent Skills open standard (agentskills.io); Claude Code, Codex, and other Agent Skills hosts.
metadata:
  origin: Miombo learned skill (desk)
  version: 1.0.0
---

# Verify Merge Review Gate

## Name the required review before any merge

- List the required reviewer pool and the exact findings it must clear before you touch the merge command.

- Read the most recent verdict from that required pool, not a summary of it, and record the verdict and the date it was given.

- Treat a reviewer pool that was never assigned to the gate as unassigned, even when that pool already gave a PASS on other aspects of the change.

## Treat a FAIL as a veto no other verdict can override

- Hold the merge while the required review shows FAIL, and name the failing finding in the gate state.

- Refuse to substitute a PASS from a different pool for a FAIL or a missing verdict from the required pool.

- Re-review only after the failing finding is fixed, and record the new verdict as a separate entry rather than editing the old FAIL away.

## Require the report before the merge

- Check that the required review report is posted and readable before the merge, and record where it was posted.

- Treat a report that appears only after the merge as damage control, not as gate evidence, and say so in the merge record.

- Park the merge and name the availability or reset time when the required reviewer pool is unavailable, instead of substituting a different pool.

## Require visible visual proof on UI-facing changes

- For any change with a user-visible effect, confirm the PR body shows the proof as inline images that actually render. Open the PR and check the images are visible in the body — not merely described in words, not linked from a local path, not sitting on a machine somewhere.
- A text description of a screenshot is not proof. A screenshot that lives only on a local machine does not count.
- Docs-only and backend-only changes are exempt; the PR must say so.
- A reviewer PASS on a UI-facing PR without rendered visual proof does not satisfy the gate. Treat it as a missing verdict: park the merge and name the missing proof.
- The attach method, when a lane claims it cannot attach images: commit the images into the PR branch under `.github/evidence/` and embed them in the PR body with relative links. `gh` has no image-attach command; the commit-and-link method is the standard. Never accept "gh can't attach files" as a reason for missing proof.

## Report the gate state plainly

- State the required pool, its latest verdict, the failing finding when the verdict is FAIL, and whether the report was posted before the merge.

- Never report a merge as gate approved while a required verdict is FAIL, missing, or from the wrong pool.

## Alternatives for better results

- Keep the failed review open in the tracker until its re-review passes, so a later reader sees the full verdict history instead of only the final merge.

- Split a large change so the required re-review covers only the fixed scope, and record the scope of each verdict separately.
