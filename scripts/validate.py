#!/usr/bin/env python3
"""Validate every skill in this repo against the Miombo Agent Skills
Standard v1 (STANDARD.md). Stdlib only.

Checks per skill in skills/<name>/:
  - SKILL.md exists with YAML frontmatter; name is kebab-case (1-64 chars)
    and identical to the directory name
  - description present, 1-1024 chars, saying what the skill does AND when
    to use it (a description without a use trigger fails)
  - SKILL.md under 500 lines, unless the skill is a declared vendored
    upstream copy (MANIFEST vendored: true) whose pin matches — the
    STANDARD.md section 8 exemption, reported as PASS (vendored exemption)
  - no absolute fleet/machine paths, no harness-specific tool names, no
    emails, no tailnet IPs, no credential-shaped strings
  - license present: frontmatter license, a LICENSE file in the skill dir,
    or a MANIFEST license entry (vendored skills)
  - any .sh/.py file in the skill dir requires MANIFEST scripts_vetted: true
  - no Muse-internal files (skill.yaml, .write-lock) in the skill dir
Plus manifest checks: every skill dir listed, every listed skill exists,
every pin matches the computed md5dir, vendored entries carry upstream,
upstream version and license.

Usage: python3 scripts/validate.py   (run from the repo root)
Exit 0 iff every skill passes.
"""
import hashlib
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
MANIFEST = REPO / "MANIFEST.yaml"

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FORBIDDEN = [
    (r"/home/[A-Za-z_]", "absolute home path"),
    (r"/root/", "absolute /root path"),
    (r"/opt/(muse|hatch)", "absolute /opt harness path"),
    (r"muse\.", "Muse-specific tool reference"),
    (r"browser\.browse", "harness-specific browser tool name"),
    (r"\b100\.(?:9\d|1[01]\d)\.\d+\.\d+\b", "tailnet IP"),
    (r"(?i)(api[_-]?key|password|passwd|secret)\s*[:=]",
     "credential assignment"),
    (r"\bgh[op]_[A-Za-z0-9]{20,}", "GitHub token shape"),
    (r"\bsk-[A-Za-z0-9]{20,}", "API key shape"),
    (r"(?i)\bfleet\b", "fleet-internal reference"),
    (r"(?i)bossman", "fleet-internal reference"),
]
FORBIDDEN_RES = [(re.compile(p), label) for p, label in FORBIDDEN]

# Email addresses are forbidden, except RFC 2606 reserved example domains,
# which fixtures legitimately use (example.com/org/net/edu and subdomains,
# .test, .example, .invalid, .localhost).
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def has_real_email(content):
    for m in EMAIL_RE.finditer(content):
        dom = m.group(1).lower()
        labels = dom.split(".")
        # RFC 2606 reserved: example.com/org/net/edu, any subdomain of
        # example.*, and the .test / .example / .invalid / .localhost TLDs.
        if "example" in labels or labels[-1] in (
                "test", "example", "invalid", "localhost"):
            continue
        return True
    return False


def md5dir(path):
    """Pinned method (STANDARD.md section 5.3): per-file md5sum lines,
    LC_ALL=C sort -k2 over the filename field, aggregate md5sum.
    Replicates: find . -type f -exec md5sum {} + | LC_ALL=C sort -k2 | md5sum
    """
    files = [p for p in path.rglob("*") if p.is_file()]
    rels = sorted(("./" + str(p.relative_to(path)) for p in files),
                  key=lambda s: s.encode())
    agg = hashlib.md5()
    for rel in rels:
        digest = hashlib.md5((path / rel[2:]).read_bytes()).hexdigest()
        agg.update(f"{digest}  {rel}\n".encode())
    return "md5dir:" + agg.hexdigest()


def parse_frontmatter(text):
    """Return (dict, error). Handles block scalars `|` and `>-` for
    description, and ignores nested mapping lines (metadata:)."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, "missing YAML frontmatter"
    fm = {}
    lines = m.group(1).split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.startswith((" ", "\t")):
            i += 1
            continue
        if ":" not in line:
            return None, f"unparsable frontmatter line: {line!r}"
        key, val = line.split(":", 1)
        key, val = key.strip(), val.strip()
        if val in ("|", ">-"):
            block = []
            i += 1
            while i < len(lines) and (
                    lines[i].startswith("  ") or not lines[i].strip()):
                block.append(lines[i][2:] if lines[i].startswith("  ")
                             else lines[i])
                i += 1
            while block and not block[-1].strip():
                block.pop()
            fm[key] = ("\n".join(block) if val == "|"
                       else " ".join(b.strip() for b in block if b.strip()))
            continue
        fm[key] = val
        i += 1
    return fm, None


def parse_manifest(text):
    """Parse the fixed MANIFEST.yaml shape: top-level keys, then a
    `skills:` list of `- name: ...` items with `  key: value` lines."""
    entries = {}
    cur = None
    for raw in text.split("\n"):
        if raw.startswith("  - name:"):
            cur = {"name": raw.split(":", 1)[1].strip()}
            entries[cur["name"]] = cur
        elif cur is not None and raw.startswith("    ") and ":" in raw:
            key, val = raw.strip().split(":", 1)
            cur[key.strip()] = val.strip()
        elif raw and not raw.startswith((" ", "#")):
            cur = None
    return entries


def check_skill(name, manifest):
    problems = []
    notes = []
    d = SKILLS / name
    skill_md = d / "SKILL.md"
    if not skill_md.is_file():
        return [f"{name}: FAIL — no SKILL.md"], notes
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    fm, err = parse_frontmatter(text)
    if err:
        return [f"{name}: FAIL — {err}"], notes
    if not KEBAB.fullmatch(name) or not 1 <= len(name) <= 64:
        problems.append(f"name {name!r} is not kebab-case 1-64 chars")
    if fm.get("name") != name:
        problems.append(f"frontmatter name {fm.get('name')!r} != directory {name!r}")
    desc = fm.get("description", "")
    if not 1 <= len(desc) <= 1024:
        problems.append(f"description is {len(desc)} chars (must be 1-1024)")
    if desc and not re.search(
            r"(?i)\buse\s+(when|whenever|before|for|this)\b|\bwhenever\b", desc):
        problems.append("description states no use trigger (no 'use when/whenever/before')")
    entry = manifest.get(name)
    if entry is None:
        problems.append("not listed in MANIFEST.yaml")
        entry = {}
    vendored = entry.get("vendored", "false").lower() == "true"
    if len(lines) >= 500 and not vendored:
        problems.append(f"SKILL.md is {len(lines)} lines (limit <500)")
    elif len(lines) >= 500 and vendored:
        notes.append(f"SKILL.md is {len(lines)} lines — vendored exemption")
    pin = md5dir(d)
    if entry.get("pin") != pin:
        problems.append(
            f"MANIFEST pin {entry.get('pin')!r} != computed {pin}")
    if entry.get("version") in (None, ""):
        problems.append("MANIFEST entry has no version")
    if vendored:
        for k in ("upstream", "upstream_version", "license"):
            if not entry.get(k):
                problems.append(f"vendored skill missing MANIFEST {k}")
    lic = fm.get("license") or entry.get("license") or ""
    if not lic and not (d / "LICENSE").is_file():
        problems.append("no license: frontmatter, LICENSE file, or MANIFEST")
    has_scripts = [p for p in d.rglob("*")
                   if p.is_file() and p.suffix in (".sh", ".py")]
    if has_scripts and entry.get("scripts_vetted", "false").lower() != "true":
        problems.append(
            f"contains scripts {[str(p.relative_to(d)) for p in has_scripts]} "
            "but MANIFEST scripts_vetted is not true")
    for p in d.rglob("*"):
        if p.is_file() and p.name in ("skill.yaml", ".write-lock"):
            problems.append(f"harness-internal file present: {p.relative_to(d)}")
    for p in d.rglob("*"):
        if not p.is_file():
            continue
        content = p.read_bytes().decode("utf-8", errors="ignore")
        if has_real_email(content):
            problems.append(
                f"forbidden content in {p.relative_to(d)}: email address")
            continue
        for rx, label in FORBIDDEN_RES:
            if rx.search(content):
                problems.append(
                    f"forbidden content in {p.relative_to(d)}: {label}")
                break
    if problems:
        return [f"{name}: FAIL — " + "; ".join(problems)], notes
    status = (f"{name}: PASS (vendored exemption, pin {pin})"
              if vendored else f"{name}: PASS (pin {pin})")
    return [status], notes


def main():
    if not MANIFEST.is_file():
        print("FAIL — MANIFEST.yaml missing")
        return 1
    manifest = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
    dirs = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    failures = 0
    for name in dirs:
        results, notes = check_skill(name, manifest)
        for r in results:
            print(r)
            if ": FAIL" in r:
                failures += 1
        for n in notes:
            print(f"  note: {n}")
    for name in sorted(manifest):
        if name not in dirs:
            print(f"{name}: FAIL — listed in MANIFEST.yaml but no skills/{name}/")
            failures += 1
    print(f"{len(dirs)} skills checked, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
