// One Banyan root line for a note, fixed by the note's date so each day keeps its own.
// Usage: await dv.view("0 Control/Banyan/views/whisper")
const s = (await dv.io.load("0 Control/Banyan/Roots.md")) ?? "";
const roots = (s.split(/^## Roots\s*$/m)[1] ?? "").split("\n").filter(l => /^\s*- /.test(l)).map(l => l.replace(/^\s*- /, "").trim());
if (roots.length) {
  const d = dv.current()?.date ?? dv.date("today");
  const n = Math.floor(d.toMillis() / 86400000);
  dv.el("div", "🌿 " + roots[((n % roots.length) + roots.length) * 11 % roots.length], { cls: "banyan-whisper" });
}
