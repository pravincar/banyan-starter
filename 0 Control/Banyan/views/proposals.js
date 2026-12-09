// Job-refine proposals waiting for you, plus the latest "Needs you" list, for Home.
// Approve ticks `- [ ] apply` -> `- [x] apply` (job-refine applies it on its next run);
// Dismiss sets `- [-] apply` (job-refine ignores it). Superseded/obsolete proposals (job-refine step 5) are hidden. Both edit only that one line of the report.
// Usage: await dv.view("0 Control/Banyan/views/proposals")
const DIR = "0 Control/reports";
const files = app.vault.getMarkdownFiles().filter(f => f.parent?.path === DIR && /^job-refine-\d{4}-\d\d-\d\d$/.test(f.basename))
  .sort((a, b) => b.basename.localeCompare(a.basename));
const today = dv.date("today");
const pending = [];
let needs = [], needsFrom = null;
for (const f of files) {
  const lines = (await app.vault.cachedRead(f)).split("\n");
  if (!needsFrom) {
    const i = lines.findIndex(l => /^## Needs you\s*$/.test(l));
    if (i >= 0) {
      const rest = lines.slice(i + 1), end = rest.findIndex(l => /^## /.test(l));
      needs = rest.slice(0, end < 0 ? rest.length : end).filter(l => /^- /.test(l)).map(l => l.replace(/^- /, ""));
      needsFrom = f;
    }
  }
  for (let i = 0; i < lines.length; i++) {
    const h = lines[i].match(/^### \d+\.\s*(.+)$/);
    if (!h || lines[i + 1]?.trim() !== "- [ ] apply") continue;
    const block = lines.slice(i + 2, i + 12);
    if (block.some(l => /^- (applied|skipped|superseded|obsolete):/.test(l))) continue;
    const why = (block.find(l => /^- Why:/.test(l)) ?? "").replace(/^- Why:\s*/, "");
    pending.push({ f, line: i + 1, title: h[1], why, age: Math.round(today.diff(dv.date(f.basename.slice(11)), "days").days) });
  }
}

const box = dv.el("div", "", { cls: "refine-proposals" });
const style = (e, s) => (e.setAttribute("style", s), e);
style(box, `border:1px solid rgba(${pending.length ? "140,90,120" : "110,110,110"},.4);background:rgba(${pending.length ? "140,90,120" : "110,110,110"},.06);border-radius:10px;padding:8px 14px;margin:6px 0 12px`);
const md = (el, text) => dv.el("div", text, { container: el });
const head = box.createEl("div");
head.innerHTML = pending.length
  ? `🛠️ <b>${pending.length} job fix${pending.length > 1 ? "es" : ""} waiting for you</b> · job-refine applies what you approve on its next nightly run`
  : `🛠️ <b>No job fixes waiting.</b>`;

const setBox = async (p, mark) => {
  await app.vault.process(p.f, s => {
    const L = s.split("\n");
    if (L[p.line]?.trim() === "- [ ] apply") L[p.line] = L[p.line].replace("- [ ] apply", mark);
    return L.join("\n");
  });
  const r = row.get(p);
  if (r) { r.empty(); r.createEl("div", { text: (mark.includes("[x]") ? "✅ Approved: " : "✖️ Dismissed: ") + p.title }).setAttribute("style", "opacity:.7"); }
};
const row = new Map();
for (const p of pending) {
  const r = style(box.createEl("div"), "margin-top:8px;padding-top:6px;border-top:1px solid var(--background-modifier-border)");
  row.set(p, r);
  const t = r.createEl("div");
  const ageTxt = p.age >= 3 ? ` · <span style="color:var(--text-error)">waiting ${p.age} days</span>` : p.age > 0 ? ` · ${p.age} day${p.age > 1 ? "s" : ""} old` : " · new today";
  t.innerHTML = `<b>${p.title.replace(/[<>&]/g, "")}</b>${ageTxt} · `;
  const a = t.createEl("a", { text: p.f.basename, cls: "internal-link" });
  a.setAttribute("data-href", p.f.path); a.setAttribute("href", p.f.path);
  if (p.why) md(style(r.createEl("div"), "font-size:.88em;opacity:.85"), p.why.length > 320 ? p.why.slice(0, 320) + "…" : p.why);
  const btns = style(r.createEl("div"), "margin-top:4px;display:flex;gap:6px");
  const ok = btns.createEl("button", { text: "Approve", cls: "mod-cta" });
  const no = btns.createEl("button", { text: "Dismiss" });
  ok.onclick = () => setBox(p, "- [x] apply");
  no.onclick = () => setBox(p, "- [-] apply");
}
if (needs.length) {
  const n = style(box.createEl("div"), "margin-top:10px;padding-top:6px;border-top:1px solid var(--background-modifier-border)");
  n.createEl("div").innerHTML = `<b>Needs you</b> (from ${needsFrom.basename})`;
  md(style(n.createEl("div"), "font-size:.88em"), needs.map(x => "- " + x).join("\n"));
}
