#!/usr/bin/env python3
"""Vault health check. Run from the vault root: python3 "0 Control/checkers/vault_check.py"
Checks: notes without `type`, broken wikilinks, files at the root, task projects that are not hub links, open tasks missing the fields the score reads (type, importance, projects, dateCreated), sensitive paths tracked by git (if GIT_DIR set), unfilled {{...}}/<% placeholders in frontmatter outside 0 Control/Templates,
templates or notes with tables/dataview that lack `cssclasses: wide` (narrow pages make tables unreadable),
and tables glued to the paragraph above (Obsidian shows them as raw pipes unless a blank line or heading comes first).
Skips 7 Personal (owner only) and copilot logs. `--fix-hubs` rewrites `0 Control/Project list.md` (every hub, so Obsidian's `projects` dropdown offers it). `--fix-wide` adds `cssclasses: [wide]` under `type:` in those notes (frontmatter only; nothing else changes). `--fix-tables` inserts the missing blank line before those tables."""
import os, re, subprocess, sys
ROOT_OK = {"AGENTS.md", "CLAUDE.md", "README.md", "ROADMAP.md", "CONTRIBUTING.md", "LICENSE", ".gitignore", ".gitattributes", ".git", ".github", ".obsidian", ".claude"}
SENSITIVE = re.compile(r"^7 Personal/(Health|Finance|Private)/")  # keep in step with .gitignore
files, unreadable = [], []
for r, ds, fs in os.walk("."):
    ds[:] = [d for d in ds if not d.startswith(".")]
    if ("--fix-wide" in sys.argv or "--fix-tables" in sys.argv) and r == ".": ds[:] = [d for d in ds if d != "7 Personal"]  # job runs must not read 7 Personal
    for f in fs:
        if not f.startswith("."): files.append(os.path.join(r, f)[2:])
names = {os.path.splitext(os.path.basename(p))[0] for p in files} | {os.path.basename(p) for p in files}
paths = set(files) | {os.path.splitext(p)[0] for p in files}
no_type, broken, narrow, leaked, glued = [], {}, [], [], {}
FIX_WIDE = "--fix-wide" in sys.argv
FIX_TABLES = "--fix-tables" in sys.argv
TSEP = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
def unglue(s):
    """Blank line before any table whose header row follows a paragraph or list line."""
    L, out, fence, n = s.split("\n"), [], False, 0
    for i, l in enumerate(L):
        if re.match(r"\s*(```|~~~)", l): fence = not fence
        if not fence and l.lstrip().startswith("|") and i + 1 < len(L) and TSEP.match(L[i + 1]) \
                and out and out[-1].strip() and not out[-1].lstrip().startswith(("|", "#")) and out[-1].strip() != "---":
            out.append(""); n += 1
        out.append(l)
    return "\n".join(out), n
TABLEY = re.compile(r"^```(dataview|dataviewjs|base)\b|^\|.*\|.*\|", re.M)
for p in files:
    if not p.endswith(".md") or p.startswith(("9 Archive", "6 Skills/Claude", ".github")) or ("/" not in p and p in ROOT_OK): continue  # repo docs at the root carry no frontmatter
    try: s = open(p, encoding="utf-8").read()
    except OSError: unreadable.append(p); continue
    if not re.match(r"---\n(?:.*\n)*?type:", s): no_type.append(p)
    fm = re.match(r"---\n(.*?\n)---\n", s, re.S)
    # unfilled QuickAdd/Templater placeholder: note made without running its template, and it pollutes Obsidian's property suggestions
    if fm and not p.startswith("0 Control/Templates/") and re.search(r"\{\{|<%", fm.group(1)): leaked.append(p)
    if fm and (p.startswith("0 Control/Templates/") or (TABLEY.search(s) and not p.startswith(("0 Control/jobs", "0 Control/reports", "7 Personal", "copilot")))) \
            and not re.search(r"^cssclasses:(.*\bwide\b|\s*\n(\s+- .*\n)*?\s+- wide\b)", fm.group(1), re.M):
        narrow.append(p)
        if FIX_WIDE and not re.search(r"^cssclasses:", fm.group(1), re.M):
            t = re.search(r"^type:.*\n", fm.group(1), re.M)
            at = fm.start(1) + (t.end() if t else len(fm.group(1)))
            open(p, "w", encoding="utf-8").write(s[:at] + "cssclasses:\n  - wide\n" + s[at:])
    if not p.startswith(("7 Personal", "copilot")):
        fixed, n = unglue(s)
        if n:
            glued[p] = n
            if FIX_TABLES: open(p, "w", encoding="utf-8").write(fixed); s = fixed
    # links inside code blocks and `code` are examples, not links
    bare = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", s, flags=re.S))
    for t in re.findall(r"\[\[([^\]\|#]+)", bare):
        t = t.strip()
        if t and t not in names and t not in paths and not any(x.endswith("/" + t) for x in paths):
            broken.setdefault(p, []).append(t)
hubs = {os.path.basename(os.path.dirname(p)) for p in files if p.startswith("4 Projects/") and p.endswith(".md") and os.path.splitext(os.path.basename(p))[0] == os.path.basename(os.path.dirname(p))}
bad_proj, unscored = {}, {}
for p in files:
    if not (p.startswith("3 Tasks/") and p.endswith(".md")): continue
    try: s = open(p, encoding="utf-8").read()
    except OSError: continue
    fm = re.match(r"---\n(.*?)\n---", s, re.S)
    pm = fm and re.search(r"^projects:[ \t]*(.*(?:\n[ \t]+-.*)*)", fm.group(1), re.M)
    # fields morning_brief.py scores on; a hand-written task without them ranks too low
    miss = [k for k in ("type", "importance", "projects", "dateCreated") if not (fm and re.search(rf"^{k}:", fm.group(1), re.M))]
    if fm and re.search(r"^status:[ \t]*(open|in-progress|waiting)\b", fm.group(1), re.M) and miss: unscored[p] = miss
    if not pm: continue
    vals = re.split(r"\n[ \t]+-|,", pm.group(1).strip().strip("[]"))
    for v in filter(None, (v.strip().lstrip("-").strip().strip("\"'") for v in vals)):
        t = re.fullmatch(r"\[\[([^\]\|#]+)(?:[|#][^\]]*)?\]\]", v)
        if not t or t.group(1).strip() not in hubs: bad_proj.setdefault(p, []).append(v)
# Obsidian's property dropdown (Home tables, task properties) only offers values some note already uses.
# Project list.md carries every hub in `projects`, so a hub no task links yet can still be picked.
HUBLIST = "0 Control/Project list.md"
want = "---\ntype: control\nprojects:\n" + "".join(f'  - "[[{h}]]"\n' for h in sorted(hubs, key=str.lower)) + "---\n" \
    "# Project list\n\nGenerated by `vault_check.py --fix-hubs` from the project hubs under `4 Projects`; do not edit by hand. " \
    "It exists so every hub appears in Obsidian's `projects` dropdown, including hubs no task links yet.\n"
try: hub_stale = open(HUBLIST, encoding="utf-8").read() != want
except OSError: hub_stale = True
FIX_HUBS = "--fix-hubs" in sys.argv
if hub_stale and FIX_HUBS: open(HUBLIST, "w", encoding="utf-8").write(want)
root = [x for x in os.listdir(".") if x not in ROOT_OK and not x.startswith(".") and not re.match(r"\d ", x)]
tracked = []
if os.environ.get("GIT_DIR"):
    tracked = [l for l in subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.splitlines() if SENSITIVE.search(l)]
print(f"notes: {sum(p.endswith('.md') for p in files)} | files: {len(files)}")
print(f"missing type: {len(no_type)}", no_type[:10])
print(f"broken links in {len(broken)} notes", {k: v[:3] for k, v in list(broken.items())[:10]})
print(f"task projects not linking a hub in {len(bad_proj)} tasks", {k: v[:3] for k, v in list(bad_proj.items())[:10]})
print(f"open tasks missing score fields (type/importance/projects/dateCreated) in {len(unscored)} tasks", {k: v for k, v in list(unscored.items())[:10]})
print(f"unfilled template placeholders in frontmatter: {len(leaked)}", leaked[:10])
print(f"project list ({HUBLIST}) {'rewritten' if hub_stale and FIX_HUBS else 'out of date: run --fix-hubs' if hub_stale else 'current'}")
print(f"stray root items: {root}")
print(f"sensitive files tracked by git: {len(tracked)}", tracked[:5])
print(f"{'fixed' if FIX_WIDE else 'missing'} wide cssclass: {len(narrow)}", narrow[:10])
print(f"{'fixed' if FIX_TABLES else 'tables with no blank line before them (run --fix-tables)'}: {len(glued)}", list(glued)[:10])
print(f"unreadable (cloud-only?): {unreadable}")
sys.exit(1 if tracked or root else 0)
