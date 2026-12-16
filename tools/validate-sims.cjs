// Checks every interactive widget used in a lesson: the config passes the widget's checker,
// and the widget builds and runs in a fake DOM without errors. Run: node tools/validate-sims.cjs
const fs = require("fs"), path = require("path");
const {install} = require("./sims/fake-dom.cjs"); const doc = install(); const W = {};
globalThis.GAIX = {register: (n, f) => { W[n] = f; }};
for (const f of ["core", "cs", "chem", "life", "reason"]) require(`../assets/js/sims-${f}.js`);
const S = globalThis.GASim, root = path.join(__dirname, "..");
const index = JSON.parse(fs.readFileSync(path.join(root, "content/lessons.v1.json"), "utf8"));
const builtin = new Set(["power-of-point", "chess"]);
let errors = 0, count = 0;
for (const e of index.lessons) {
  if (!e.file) continue; const L = JSON.parse(fs.readFileSync(path.join(root, e.file), "utf8"));
  (L.sections || []).forEach((sec, si) => (sec.blocks || []).forEach((b, bi) => {
    if (b.type !== "widget") return; const where = `${L.unit} section ${si + 1} block ${bi + 1} (${b.name})`;
    if (builtin.has(b.name) || b.name?.startsWith("chess")) return;
    if (!W[b.name]) { errors++; console.error(`${where}: unknown widget`); return; }
    const errs = S.checkers[b.name] ? S.checkers[b.name](b) : [];
    if (errs.length) { errors++; console.error(`${where}: ${errs.join("; ")}`); return; }
    try { const st = doc.createElement("div"); W[b.name](st, b); globalThis.__flushRAF(30); for (const btn of st.querySelectorAll("button").slice(0, 4)) { btn.click(); globalThis.__flushRAF(20); } count++; }
    catch (x) { errors++; console.error(`${where}: throws ${x.message}`); }
  }));
}
console.log(`Simulations: ${count} widgets checked, ${errors} problems.`);
process.exit(errors ? 1 : 0);
