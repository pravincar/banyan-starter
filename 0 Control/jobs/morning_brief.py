#!/usr/bin/env python3
"""Morning brief (rules only, no AI). Run from the vault root.
1. Staleness: backfilled meeting actions (review: true) older than STALE_REVIEW_DAYS -> status: stale.
   Open tasks with no due/scheduled date and created more than STALE_UNDATED_DAYS ago -> status: stale.
   Stale tasks are hidden from Home; set status back to open to revive one.
2. Score: due proximity x project weight x importance + age bonus (+10 if urgent). Written to `score`.
   Urgent = `priority: urgent` or an `urgent` tag: importance counts as at least 3 and the task gets +10, so an
   explicit client deadline (e.g. an email marked urgent) outranks routine follow-ups. Overdue by more than
   14 days drops proximity from 3 to 2: long-overdue items are usually soft follow-ups, not live deadlines.
3. Maintenance: tasks whose project hub has `kind: maintenance` get `maintenance: true` (Home shows them in their own
   section) and are left out of the daily note entirely, so vault upkeep never crowds client work.
4. Writes the `## Today` section of 1 Log/Daily/YYYY-MM-DD.md (this job owns that section only).
Usage: python3 "0 Control/jobs/morning_brief.py" [YYYY-MM-DD]"""
import os, re, sys, datetime
from zoneinfo import ZoneInfo
STALE_REVIEW_DAYS, STALE_UNDATED_DAYS = 30, 60
# Your timezone lives in 0 Control/Config.md (`timezone:`), so the scripts need no edits after a fork.
try: TZ = re.search(r"^timezone:[ \t]*(\S+)", open("0 Control/Config.md", encoding="utf-8").read(), re.M).group(1)
except Exception: TZ = "UTC"
TODAY = datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.datetime.now(ZoneInfo(TZ)).date()

def fm_get(head, k):
    m = re.search(rf"^{k}:[ \t]*(.*)$", head, re.M); return m.group(1).strip().strip('"') if m else ""
def fm_set(head, k, v):
    return re.sub(rf"^{k}:[ \t]*.*$", f"{k}: {v}", head, flags=re.M) if re.search(rf"^{k}:", head, re.M) else head + f"\n{k}: {v}"
def d(x):
    try: return datetime.date.fromisoformat(x[:10])
    except Exception: return None

weights, maint_hubs = {}, set()
# hubs may be nested (4 Projects/Client/Workstream/Workstream.md): a hub is a note named after its folder, at any depth
for root, _, fnames in os.walk("4 Projects"):
    p = os.path.basename(root); hub = os.path.join(root, f"{p}.md")
    if f"{p}.md" in fnames:
        h = open(hub, encoding="utf-8").read()
        try: weights[p] = float(fm_get(h, "priority_weight") or 1)
        except ValueError: weights[p] = 1.0
        if fm_get(h, "kind") == "maintenance": maint_hubs.add(p)

tasks, staled = [], 0
for f in sorted(os.listdir("3 Tasks")):
    if not f.endswith(".md"): continue
    path = f"3 Tasks/{f}"; s = open(path, encoding="utf-8").read()
    end = s.find("\n---", 4); head, body = s[4:end], s[end:]
    st, rv = fm_get(head, "status"), fm_get(head, "review") == "true"
    due, sch, created = d(fm_get(head, "due")), d(fm_get(head, "scheduled")), d(fm_get(head, "dateCreated"))
    age = (TODAY - created).days if created else 0
    new_head = head
    if st in ("open", "waiting", "in-progress"):
        if (rv and age > STALE_REVIEW_DAYS) or (not rv and not due and not sch and age > STALE_UNDATED_DAYS):
            new_head = fm_set(new_head, "status", "stale"); st = "stale"; staled += 1
    projs = re.findall(r"\[\[([^\]|]+)", re.search(r"^projects:.*(?:\n\s+-.*)*", head, re.M).group(0)) if re.search(r"^projects:", head, re.M) else []
    w = max([weights.get(p, 1.0) for p in projs] or [1.0])
    try: imp = float(fm_get(head, "importance") or 2)
    except ValueError: imp = 2.0
    urgent = fm_get(head, "priority").lower() == "urgent" or bool(re.search(r"^tags:.*\burgent\b", head, re.M))
    if urgent: imp = max(imp, 3.0)
    ref = due or sch
    if ref is None: prox = 0.5
    else:
        days = (ref - TODAY).days
        prox = 2 if days < -14 else 3 if days <= 0 else 2 if days <= 3 else 1 if days <= 7 else 0.5
        if not due: prox *= 0.8
    score = round(prox * w * imp + min(age / 7, 2) + (10 if urgent else 0), 1) if st in ("open", "waiting", "in-progress") else ""
    new_head = fm_set(new_head, "score", score)
    maint = any(p in maint_hubs for p in projs)
    if maint: new_head = fm_set(new_head, "maintenance", "true")
    elif re.search(r"^maintenance:", new_head, re.M): new_head = re.sub(r"\n?^maintenance:.*$", "", new_head, flags=re.M)
    if new_head != head: open(path, "w", encoding="utf-8").write("---\n" + new_head.lstrip("\n") + body if not new_head.startswith("\n") else "---" + new_head + body)
    h1 = re.search(r"^# (.+)$", body, re.M); cb = re.search(r"^- \[.\] (.+)$", body, re.M)
    title = h1.group(1).strip() if h1 and h1.group(1).strip().lower() != "task" else (cb.group(1) if cb else f[:-3])
    title = re.sub(r"\s*(#task|[📅⏳🛫✅]\s*\d{4}-\d\d-\d\d)", "", title).strip()
    ev = re.findall(r"^- (.*\*\*Possibly done:\*\*.*)$", body, re.M)
    tasks.append(dict(name=f[:-3], title=title, st=st, rv=rv, due=due, sch=sch, score=score or 0, w=w, projs=projs, waiting=fm_get(head, "waiting_on"),
                      cc=fm_get(head, "close_candidate"), ev=ev[-1] if ev else "", maint=maint))

maint_open = sum(t["maint"] and t["st"] in ("open", "in-progress", "waiting") for t in tasks)
tasks = [t for t in tasks if not t["maint"]]  # vault upkeep stays off the daily note; Home has its own section
active = [t for t in tasks if t["st"] in ("open", "in-progress") and not t["rv"]]
today = sorted([t for t in active if (t["due"] and t["due"] <= TODAY) or (t["sch"] and t["sch"] <= TODAY)], key=lambda t: -t["score"])
soon = sorted([t for t in active if t not in today and ((t["due"] and t["due"] <= TODAY + datetime.timedelta(7)) or (t["sch"] and t["sch"] <= TODAY + datetime.timedelta(3)))], key=lambda t: (t["due"] or t["sch"]))
waiting = [t for t in tasks if t["st"] == "waiting" and not t["rv"]]
review = [t for t in tasks if t["rv"] and t["st"] in ("open", "waiting", "in-progress")]
stale = sum(t["st"] == "stale" for t in tasks)
close = sorted([t for t in tasks if t["cc"] and t["st"] in ("open", "in-progress", "waiting")], key=lambda t: t["cc"], reverse=True)
meetings = sorted(f[:-3] for f in os.listdir("5 Knowledge/Meetings") if f.startswith(TODAY.isoformat()))

def line(t):
    when = f"overdue since {t['due'] or t['sch']}" if (t["due"] or t["sch"]) < TODAY else "today"
    proj = f" · {', '.join('[['+p+']]' for p in t['projs'])}" if t["projs"] else ""
    return f"- [ ] [[{t['name']}|{t['title']}]] · {when}{proj} · score {t['score']}"
out = [f"## Today", f"<!-- morning_brief.py {datetime.datetime.now(ZoneInfo(TZ)):%Y-%m-%d %H:%M} {TZ} · rules only -->", ""]
if close:
    out += [f"**Candidates to close ({len(close)})**: evidence says these are finished. Set `status: done` on Home to close, or delete `close_candidate` to dismiss.", ""]
    out += [f"- [[{t['name']}|{t['title']}]] · " + (re.sub(r"^\d{4}-\d\d-\d\d\s+", "", t["ev"])[:240] if t["ev"] else t["cc"]) for t in close] + [""]
out += [f"**{len(today)} to do today**, ranked by score (due proximity × project weight × importance + age; urgent +10).", ""]
out += [line(t) for t in today] or ["- Nothing due or scheduled today."]
out += ["", "**Meetings today**"] + ([f"- [[{m}]]" for m in meetings] or ["- None filed yet (meeting import runs in the daily chain)."])
if soon: out += ["", "**Coming up**"] + [f"- [[{t['name']}|{t['title']}]] · {t['due'] or t['sch']}" for t in soon]
if waiting: out += ["", "**Waiting on others**"] + [f"- [[{t['name']}|{t['title']}]] · {t['waiting']}" for t in waiting]
out += ["", f"**Inbox:** {len(review)} meeting actions from the last {STALE_REVIEW_DAYS} days to review (Home → To review). {stale} older items marked stale and hidden.", ""]
brief = "\n".join(out)

dn = f"1 Log/Daily/{TODAY.isoformat()}.md"
if not os.path.exists(dn):
    tpl = open("0 Control/Templates/Daily Note.md", encoding="utf-8").read()
    tpl = tpl.replace("{{date:YYYY-MM-DD}}", TODAY.isoformat()).replace("{{date:dddd, D MMMM}}", f"{TODAY:%A}, {TODAY.day} {TODAY:%B}")
    open(dn, "w", encoding="utf-8").write(tpl)
s = open(dn, encoding="utf-8").read()
if re.search(r"^## Today\s*$", s, re.M):
    s = re.sub(r"^## Today\s*$.*?(?=^## |\Z)", brief + "\n", s, count=1, flags=re.M | re.S)
else:
    m = re.match(r"---\n.*?\n---\n", s, re.S); i = m.end() if m else 0
    s = s[:i] + "\n" + brief + "\n" + s[i:]
open(dn, "w", encoding="utf-8").write(s)
print(f"brief written to {dn}: today={len(today)} soon={len(soon)} waiting={len(waiting)} review={len(review)} close={len(close)} stale={stale} maintenance={maint_open} (newly staled {staled})")
