// Daily-chain status for Home: last run, its steps, whether a run is in progress, and whether a run was missed.
// Reads 0 Control/reports/job-runs.md (append-only, so file order is run order). Times in that file are in your
// timezone, and the chain's slots come from 0 Control/Config.md (`timezone`, `chain_times`).
// Usage: await dv.view("0 Control/Banyan/views/chain-status")
const { DateTime } = dv.luxon;
const cfg = dv.page("0 Control/Config") ?? {};
const Z = String(cfg.timezone ?? "UTC");
const SLOTS = (cfg.chain_times ?? ["07:30", "19:30"]).map(String).map(s => s.split(":").map(Number)).sort((a, b) => (b[0] * 60 + b[1]) - (a[0] * 60 + a[1]));
const text = (await dv.io.load("0 Control/reports/job-runs.md")) ?? "";
const rows = text.split("\n").filter(l => /^\|\s*\d{4}-\d\d-\d\d \d\d:\d\d\s*\|/.test(l)).map(l => {
  const c = l.split("|").slice(1, -1).map(x => x.trim());
  return { t: DateTime.fromFormat(c[0], "yyyy-MM-dd HH:mm", { zone: Z }), job: c[1], st: c[2], sum: c[3] ?? "", note: c[4] ?? "" };
});
// Keep in step with the steps in 0 Control/jobs/daily-chain.md.
const STEPS = ["git-sync", "meeting-import", "meeting-triage", "morning-brief", "ai-work-log", "task-reconcile"];
const now = DateTime.now().setZone(Z);
const ago = t => { const m = Math.round(now.diff(t, "minutes").minutes); return m < 60 ? `${m} min ago` : m < 2880 ? `${Math.round(m / 60)} h ago` : `${Math.round(m / 1440)} days ago`; };

// Most recent scheduled slot, every day, at the Config times.
let slot = null;
for (let d = 0; d < 8 && !slot; d++) {
  const day = now.minus({ days: d }).startOf("day");
  for (const [h, m] of SLOTS) { const s = day.set({ hour: h, minute: m }); if (s <= now) { slot = s; break; } }
}

const ci = rows.map(r => r.job).lastIndexOf("daily-chain");
const last = ci >= 0 ? rows[ci] : null;
let start = ci - 1; while (start >= 0 && STEPS.includes(rows[start].job) && last.t.diff(rows[start].t, "hours").hours < 3) start--;
const steps = ci >= 0 ? rows.slice(start + 1, ci) : [];
const after = rows.slice(ci + 1).filter(r => STEPS.includes(r.job) && now.diff(r.t, "hours").hours < 2);

const box = dv.el("div", "", { cls: "chain-status" });
const tone = { ok: "46,125,96", partial: "190,140,40", FAILED: "178,88,60", running: "52,104,160", missed: "178,88,60" };
const paint = k => box.setAttribute("style", `border:1px solid rgba(${tone[k]},.45);background:rgba(${tone[k]},.07);border-radius:10px;padding:8px 14px;margin:6px 0 12px`);
const add = (tag, html, style = "") => { const e = box.createEl(tag); e.innerHTML = html; if (style) e.setAttribute("style", style); return e; };
const esc = s => s.replace(/[&<>]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
const icon = st => st === "ok" ? "✅" : st === "FAILED" ? "❌" : "⚠️";

if (after.length) {
  paint("running");
  const done = after.map(r => r.job);
  const next = STEPS.find(s => !done.includes(s));
  add("div", `🔄 <b>Daily chain running</b> · started ~${after[0].t.toFormat("HH:mm")} · ${done.length}/${STEPS.length} steps done${next ? ` · now on <b>${next}</b>` : ""}`);
  add("div", after.map(r => `${icon(r.st)} ${r.job}`).join(" · "), "font-size:.9em;opacity:.85");
} else if (!last) {
  paint("missed"); add("div", "❌ <b>No daily-chain run found</b> in job-runs.md.");
} else {
  const missed = slot && last.t < slot.minus({ minutes: 5 });
  const st = last.st === "ok" ? "ok" : last.st === "FAILED" ? "FAILED" : "partial";
  paint(missed ? "missed" : st);
  const label = { ok: "ran cleanly", partial: "ran with failures", FAILED: "FAILED" }[st];
  add("div", `${icon(st)} <b>Daily chain ${label}</b> · ${last.t.toFormat("ccc d LLL, HH:mm")} (${ago(last.t)}) · ${esc(last.sum)}`);
  if (missed) add("div", `⏰ <b>No run since the ${slot.toFormat("ccc HH:mm")} slot.</b> The Mac may have been asleep; it fires when the Claude app next opens, or use <i>Run now</i> on the <code>daily-chain</code> task in Claude → Scheduled.`, "margin-top:4px");
  if (steps.length) add("div", steps.map(r => `${icon(r.st)} ${r.job}`).join(" · "), "font-size:.9em;opacity:.85;margin-top:2px");
  for (const r of steps.filter(r => r.st !== "ok")) add("div", `<b>${r.job}:</b> ${esc(r.note || r.sum)}`, "font-size:.88em;margin-top:4px");
  if (st !== "ok" && !steps.some(r => r.st !== "ok") && last.note) add("div", esc(last.note), "font-size:.88em;margin-top:4px");
}
add("div", `<a class="internal-link" data-href="0 Control/reports/job-runs" href="0 Control/reports/job-runs">All job runs</a>`, "font-size:.85em;margin-top:4px;opacity:.8");
