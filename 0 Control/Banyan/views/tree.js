// Banyan tree. Grows with days since planting, rings in Rings.md and done tasks.
// Usage: await dv.view("0 Control/Banyan/views/tree")  or  ...("tree", { small: true })
const P = "0 Control/Banyan/";
const load = async f => (await dv.io.load(P + f)) ?? "";
const bullets = s => s.split("\n").filter(l => /^\s*- /.test(l)).map(l => l.replace(/^\s*- /, "").trim());
const roots = bullets((await load("Roots.md")).split(/^## Roots\s*$/m)[1] ?? "");
const rings = bullets((await load("Rings.md")).split(/^## Rings\s*$/m)[1] ?? "");
const today = dv.date("today");
// Planting date: `planted:` in 0 Control/Config.md (falls back to the first ring's date).
const cfg = dv.page("0 Control/Config") ?? {};
const planted = cfg.planted ? dv.date(String(cfg.planted)) : (rings.length ? dv.date(rings[0].slice(0, 10)) : today);
const days = Math.max(0, Math.floor(today.diff(planted, "days").days));
const done = dv.pages('"3 Tasks"').where(p => p.status === "done").length;
const small = !!(input && input.small);

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// Stable pseudo-random per (index, stream): adding leaves never reshuffles old ones.
const r = (i, k) => { let t = Math.imul(i + 1, 374761393) ^ Math.imul(k + 7, 668265263); t = Math.imul(t ^ (t >>> 13), 1274126177); t ^= t >>> 16; return (t >>> 0) / 4294967296; };
const f = n => n.toFixed(1);
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

const leavesAt = d => clamp(44 + Math.floor(d / 3) + Math.floor(done / 15), 44, 160);
const leaves = leavesAt(days), freshFrom = leavesAt(Math.max(0, days - 7));
const aerial = clamp(2 + rings.length, 2, 40);
const pillars = Math.min(aerial, Math.floor(rings.length / 4));
const G = 200, cx = 400, cy = 104;
const rx = clamp(150 + days * 0.8 + rings.length * 2, 150, 330), ry = clamp(40 + days * 0.06, 40, 56);

let rootSvg = "";
for (let j = 0; j < aerial; j++) {
  const u = r(j, 5) * 2 - 1, x = cx + Math.sign(u || 1) * (26 + Math.abs(u) * 0.86 * (rx - 26));
  const k = (x - cx) / rx, top = cy + 6 + ry * Math.sqrt(Math.max(0, 1 - k * k)) * 0.4;
  const pillar = j < pillars, end = pillar ? G : top + 16 + r(j, 6) * (G - top - 34), sway = (r(j, 7) - 0.5) * 8;
  rootSvg += `<path class="aerial${pillar ? " pillar" : ""}" fill="none" stroke="rgb(170,150,130)" stroke-width="${pillar ? 3.2 : 1.1}" d="M${f(x)} ${f(top)} Q${f(x + sway)} ${f((top + end) / 2)} ${f(x)} ${f(end)}"/>`;
}
let branchSvg = "";
for (let b = 0; b < 6; b++) {
  const dir = b % 2 ? 1 : -1, len = (0.3 + r(b, 8) * 0.5) * rx;
  branchSvg += `<path class="branch" fill="none" stroke="rgb(170,150,130)" stroke-width="3" d="M${cx} ${cy + 34} Q${f(cx + dir * len * 0.3)} ${f(cy + 10)} ${f(cx + dir * len)} ${f(cy - 6 + r(b, 9) * 18)}"/>`;
}
let leafSvg = "";
for (let i = 0; i < leaves; i++) {
  const a = r(i, 1) * Math.PI * 2, d = Math.sqrt(r(i, 2)), s = 7 + r(i, 3) * 11, sn = Math.sin(a);
  const y = cy - 4 + sn * d * ry * (sn > 0 ? 0.5 : 1);  // dome on top, flatter underside
  leafSvg += `<ellipse class="leaf${i >= freshFrom ? " new" : ""}" fill="${i >= freshFrom ? "rgb(118,170,104)" : "rgb(46,125,96)"}" cx="${f(cx + Math.cos(a) * d * rx)}" cy="${f(y)}" rx="${f(s)}" ry="${f(s * 0.7)}" opacity="${(0.14 + r(i, 4) * 0.2).toFixed(2)}"/>`;
}
let figSvg = "";
if (today.month >= 2 && today.month <= 5) {  // banyan figs ripen in late winter and spring
  for (let i = 0; i < Math.min(rings.length * 2, 24); i++) {
    const a = r(i, 8) * Math.PI * 2, d = Math.sqrt(r(i, 9)) * 0.85;
    figSvg += `<circle class="fig" fill="rgb(196,72,60)" cx="${f(cx + Math.cos(a) * d * rx)}" cy="${f(cy - 4 + Math.sin(a) * d * ry * 0.6)}" r="2.6" opacity="0.8"/>`;
  }
}
const trunk = `<path class="bark" fill="rgb(176,160,145)" d="M${cx - 24} ${G} C${cx - 13} ${G - 24} ${cx - 12} ${cy + 52} ${cx - 8} ${cy + 30} L${cx + 8} ${cy + 30} C${cx + 12} ${cy + 52} ${cx + 13} ${G - 24} ${cx + 24} ${G} Z"/>`;
const vy = cy - ry - 26, vh = G - vy + 10;
const svg = `<svg viewBox="${f(cx - rx - 50)} ${f(vy)} ${f(2 * rx + 100)} ${f(vh)}" role="img" aria-label="Banyan tree">
<ellipse class="shade" fill="rgba(46,125,96,.08)" cx="${cx}" cy="${G + 2}" rx="${f(rx * 0.9)}" ry="5"/>
<line class="ground" stroke="rgba(128,128,128,.3)" x1="${f(cx - rx - 40)}" y1="${G}" x2="${f(cx + rx + 40)}" y2="${G}"/>
${rootSvg}${trunk}${branchSvg}<g class="canopy">${leafSvg}${figSvg}</g></svg>`;

const m = today.month;
const season = m >= 6 && m <= 9 ? "monsoon" : m >= 10 && m <= 11 ? "autumn" : (m === 12 || m <= 2) ? "winter" : "spring";
const line = roots.length ? roots[(days * 7 + 3) % roots.length] : "";
const newest = rings.length ? rings[rings.length - 1] : "";
const plural = (n, w) => `${n} ${w}${n === 1 ? "" : "s"}`;
const caption = small ? "" : `<div class="caption" title="Newest ring: ${esc(newest)}">Day ${days + 1} · ${plural(aerial, "aerial root")} · ${plural(pillars, "pillar")} · ${plural(rings.length, "ring")}</div>`;

const el = dv.el("div", "", { cls: "banyan-tree" + (small ? " small" : "") });
el.setAttribute("data-season", season);
el.innerHTML = svg + caption + (line && !small ? `<div class="line">${esc(line)}</div>` : "");
