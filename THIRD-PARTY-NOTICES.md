# Third-party notices

Miombo-owned skills in this repo are MIT (see `LICENSE`). The only
third-party skill vendored in v1 is:

## rust-best-practices — BeautifulRust v1.1.0

- Author: Morgan Linton (@morganlinton)
- Upstream: https://github.com/morganlinton/BeautifulRust
- License: MIT
- Version vendored: 1.1.0
- Contents: `skills/rust-best-practices/` is a byte-identical copy of the
  upstream skill (SKILL.md, `references/`, `evals/` — 44 files). Nothing was
  added, removed, or edited inside that directory, so its md5dir pin matches
  the Fleet Harness declaration:
  `md5dir:5669ad4264a73ba2db4aa67f2a7f9a68`.
- The upstream skill distills five sources: the Google Rust Style Guide, the
  Rust API Guidelines, Effective Rust, Rust Design Patterns, and Microsoft's
  Pragmatic Rust Guidelines. Those sources' own licenses govern their
  digests in `references/`; the skill itself is MIT.
- No other third-party material is vendored in v1. Candidate resources are
  listed in `CANDIDATES.md` and are not vendored until their license is
  verified and their audit is done.
