---
name: verify-prior-art-live-search
description: |
  Verify that a formalization or novelty target is not already done, in any proof assistant, paper or repository, with a live web search before any work starts on it. Use before launching work, filing a ticket as ready, or claiming a target is novel. Verdict is one word: taken, partial, or clean.
license: MIT
compatibility: Agent Skills open standard (agentskills.io); Claude Code, Codex, and other Agent Skills hosts.
metadata:
  origin: Miombo learned skill (desk)
  version: 1.0.0
---

# Verify prior art with a live search before starting work

## Run the live search before any work starts

- Run the prior art check before launching a lane, filing a work ticket as ready, or claiming a target is novel, and treat an unchecked target as not yet cleared.

- Search on the live Google web UI in the browser and never treat an index search, an API search or a repository API search alone as evidence that nothing exists.

- Search each target under several query forms, covering its plain name, its specification or standard number, its author or source text, and the names of the main proof assistants such as Lean, Rocq, Isabelle, Agda and ACL2.

- Add repository directed queries that name code hosts and file types, because a complete formalization often lives in a small repository that general queries rank poorly.

## Judge what the search actually found

- Open the strongest hits and read them, and classify a target as taken only when the source itself shows a proved development, a complete specification with proofs, or a paper that already states and proves the result.

- Classify a target as still open only for the exact gap the sources leave, such as a definitions only file with no detection theorem, a soundness claim proved only for a non standard variant, or a development whose key theorems are admitted or trusted rather than kernel checked.

- Record a miss honestly when a hit weakens an earlier conclusion, and append an erratum to the earlier prior art note instead of silently rewriting it.

- Stop work that has already started the moment a taken verdict lands, close or repoint its ticket with the source cited, and do not let sunk effort turn a taken target back into an open one.

## Record the verdict where the work will see it

- Write the verdict into the target ticket and its prior art note, naming each source checked, the query forms used, and whether each source was read in full or only at summary level.

- Carry the live search step in the text of any cron body, delegation brief or lane brief that starts formalization or novelty work, because scheduled and delegated workers do not inherit this skill or the standing rules automatically.

- State the verdict in one of three words, taken, partial or clean, and follow it with the one gap or the one existing development that decides it.

## Websites

- [Google Search](https://www.google.com/) for the live web pass itself. Carry the target name, its standard number and each proof assistant name into the live search and verify every strong hit on its own page.

- [GitHub](https://github.com/) for reading a candidate repository in full. Verify its theorem statements, its sorry or admitted count and its last activity there rather than from a search snippet.

- [arXiv](https://arxiv.org/) for the paper record behind a target. Verify whether a paper states the result, proves it, or only tabulates or conjectures it.

## Alternatives for better results

- Repeat the live pass with a second engine such as Brave on the web UI when the first pass is thin and the target is expensive to work on, because different indexes miss different small repositories.

- Ask a reviewer from a different pool to repeat the search independently when a clean verdict would commit days of lane time, and compare the two verdicts before starting.

- Prefer narrowing a partial target to its genuinely unproved gap over abandoning it, and restate the ticket around that gap alone.
