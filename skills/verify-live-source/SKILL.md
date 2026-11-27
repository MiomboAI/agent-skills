---
name: verify-live-source
description: |
  Verify a fact against its canonical live source at the moment of the claim, instead of a cached copy, a stale inventory or a near name match. Use whenever you are about to state a fact that could be checked live: name the canonical source first, read it at claim time, and cite the source and check time beside the claim.
license: MIT
compatibility: Agent Skills open standard (agentskills.io); Claude Code, Codex, and other Agent Skills hosts.
metadata:
  origin: Miombo learned skill (desk)
  version: 1.0.0
---

# Verify the live source before claiming a fact

## Name the canonical source first

- Identify the canonical live location for the fact before you read anything, naming the exact path, the exact name and the system that owns it.

- Treat a cached copy, a connector mirror, a memory note, an earlier inventory and a report written before the claim as leads only, never as evidence for the claim.

- Resolve renames, relocations and symlinks before you judge presence or absence, and record the canonical name beside any older name you checked.

- Ask which copy is canonical when two copies disagree, and do not pick the more convenient one as the answer.

## Check the live source itself

- Read the live source at the moment you make the claim, and record what you read with its size, timestamp or hash when the source provides one.

- Compare the live reading against any cached copy you already hold, and name the difference when they disagree instead of silently keeping the cached version.

- Treat a near name match as a miss until the live source confirms the exact name, because a near name can belong to a different tree that was moved or renamed.

- Treat a stale inventory as expired the moment a live check contradicts it, and correct the record in the same run with the live result cited.

## Report the claim with its provenance

- State the live source and the time you checked it beside every claim that depends on it, so a later reader can repeat the check.

- Report a fact as unverified when the live source could not be reached, and name the live check that failed instead of falling back to a cached copy.

- Correct a claim in the same run when a live check overturns it, naming the stale source that misled you and the live evidence that replaced it.

- Carry the live check into any brief, handoff or follow up that repeats the claim, because a reader of the follow up cannot see the check you ran.

## Alternatives for better results

- Prefer a fresh live read over reusing a report from an earlier run when the fact can change between runs.

- Prefer the canonical path over a search hit with a similar name when both appear, and open the canonical path first.

- Prefer holding a claim for one live check over publishing a correction later, because a correction reaches fewer readers than the first claim.
