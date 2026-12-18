// Checks the mock olympiads: every listed paper exists, problems are numbered,
// answer keys have the right shape, solutions and marking schemes are complete.
import fs from "node:fs";
import { createRequire } from "node:module";
const Chess = createRequire(import.meta.url)("../assets/js/chess-rules.js");
// Mate search on the site's own rules engine, used to prove every chess answer.
const isMate = g => g.inCheck() && g._legal().length === 0;
const canMate = (g, n) => { for (const m of g._legal()) { const u = g._make(m); const ok = isMate(g) || (n > 1 && allLose(g, n - 1)); g._unmake(u); if (ok) return true; } return false; };
const allLose = (g, n) => { const rs = g._legal(); if (!rs.length) return false; for (const r of rs) { const u = g._make(r); const ok = canMate(g, n); g._unmake(u); if (!ok) return false; } return true; };
const mateKeys = (fen, n) => { const g = new Chess.Game(fen), L = g._legal(), out = [];
  for (const m of L) { const u = g._make(m); const ok = isMate(g) || (n > 1 && allLose(g, n - 1)); g._unmake(u); if (ok) out.push(g._decorate(m, L).uci); }
  return out; };
const read = f => JSON.parse(fs.readFileSync(new URL("../" + f, import.meta.url), "utf8"));
const errors = [];
const index = read("content/mocks/index.v1.json");
const seen = new Set();
let papers = 0, problems = 0;
for (const c of index.competitions) {
  if (!c.id || !c.name || !c.subject || !c.format || !Array.isArray(c.format.facts)) errors.push(`competition ${c.id}: missing fields`);
  if (seen.has(c.id)) errors.push(`duplicate competition ${c.id}`); seen.add(c.id);
  for (const b of c.benchmarks || []) if (typeof b.min !== "number" || !b.label || !b.note) errors.push(`${c.id}: bad benchmark`);
  for (const e of c.papers || []) {
    if (seen.has(e.id)) errors.push(`duplicate paper ${e.id}`); seen.add(e.id);
    let p; try { p = read(e.file); } catch (err) { errors.push(`${e.id}: cannot read ${e.file}: ${err.message}`); continue; }
    papers++;
    const where = e.id;
    if (p.id !== e.id) errors.push(`${where}: id ${p.id} does not match index`);
    if (p.competition !== c.id) errors.push(`${where}: competition ${p.competition} does not match ${c.id}`);
    if (p.instructions && !Array.isArray(p.instructions)) errors.push(`${where}: instructions must be a list`);
    if (!p.scoring || !["per_item", "rubric"].includes(p.scoring.mode)) errors.push(`${where}: bad scoring`);
    const nums = p.problems.map(x => x.n);
    nums.forEach((n, i) => { if (n !== i + 1) errors.push(`${where}: problem numbers must run 1..N`); });
    if (p.sitting != null && !(Number.isInteger(p.sitting) && p.sitting >= 1 && p.sitting <= (c.format.sittings || 1))) errors.push(`${where}: bad sitting`);
    const expected = p.sitting != null && c.format.problems ? c.format.problems / c.format.sittings : c.format.problems;
    if (expected && p.problems.length !== expected) errors.push(`${where}: ${p.problems.length} problems, real format has ${expected}`);
    const ss = p.sessions && p.sessions.length ? p.sessions : [{ minutes: p.minutes, problems: nums }];
    const covered = ss.flatMap(s => s.problems).sort((a, b) => a - b);
    if (covered.join() !== nums.join()) errors.push(`${where}: sessions must cover every problem once`);
    for (const s of ss) if (!(s.minutes > 0)) errors.push(`${where}: session without minutes`);
    for (const q of p.problems) {
      problems++;
      if (q.label != null && (typeof q.label !== "string" || !/^[A-Za-z0-9.\- ]{1,8}$/.test(q.label))) errors.push(`${where} #${q.n}: label must be a short plain string`);
      const id = `${where} #${q.n}`;
      if (!q.statement || !q.topic) errors.push(`${id}: missing statement or topic`);
      const sol = q.solution || {};
      if (!sol.idea || !Array.isArray(sol.steps) || sol.steps.length < 1) errors.push(`${id}: solution needs a key idea and steps`);
      if (q.type === "mc") {
        if (!Array.isArray(q.choices) || ![4, 5].includes(q.choices.length)) errors.push(`${id}: needs 4 or 5 choices`);
        if (typeof q.answer !== "string" || q.answer.length !== 1 || !"ABCDE".slice(0, (q.choices || []).length).includes(q.answer)) errors.push(`${id}: answer must be one of the choice letters`);
        if (new Set(q.choices).size !== q.choices.length) errors.push(`${id}: duplicate choices`);
      } else if (q.type === "tf") {
        if (!Array.isArray(q.items) || q.items.length < 2 || q.items.length > 5 || q.items.some(x => typeof x !== "string" || !x.trim())) errors.push(`${id}: a true/false item needs 2 to 5 statements`);
        else if (typeof q.answer !== "string" || !new RegExp(`^[TF]{${q.items.length}}$`).test(q.answer)) errors.push(`${id}: answer must be one T or F per statement`);
        const sc = p.scoring.tf_scale;
        if (sc && (!Array.isArray(sc) || sc.length !== (q.items || []).length + 1 || sc[sc.length - 1] !== 1)) errors.push(`${id}: tf_scale needs one entry per number right, ending at 1`);
      } else if (q.type === "integer") {
        if (!Number.isInteger(q.answer) || q.answer < 0 || q.answer > 999) errors.push(`${id}: integer answer must be 0..999`);
      } else if (q.type === "proof") {
        const max = p.scoring.max_per_problem;
        const tot = (q.rubric || []).reduce((t, r) => t + r.points, 0);
        if (p.scoring.mode !== "rubric" || tot !== max) errors.push(`${id}: rubric points ${tot} must equal ${max}`);
      } else if (q.type === "move") {
        try {
          const g = new Chess.Game(q.fen), flip = q.fen.split(" "); flip[1] = flip[1] === "w" ? "b" : "w";
          if (new Chess.Game(flip.join(" ")).inCheck()) errors.push(`${id}: side not to move is in check`);
          const n = q.mate_in, keys = mateKeys(q.fen, n).sort();
          const acc = (q.accept || [q.answer]).map(a => { const m = new Chess.Game(q.fen).find(a); return m ? m.uci : "?" + a; }).sort();
          if (!g.find(q.answer)) errors.push(`${id}: answer ${q.answer} is not a legal move`);
          if (acc.join() !== keys.join()) errors.push(`${id}: accepted moves ${acc} but moves that mate in ${n} are ${keys}`);
          for (let k = 1; k < n; k++) if (canMate(new Chess.Game(q.fen), k)) errors.push(`${id}: also mates in ${k}`);
          if (q.points !== n) errors.push(`${id}: points should equal mate_in`);
        } catch (e) { errors.push(`${id}: chess check failed: ${e.message}`); }
      } else if (q.type === "output") {
        if (!Array.isArray(q.tests) || !q.tests.length) errors.push(`${id}: an output problem needs tests`);
        else {
          let tot = 0;
          q.tests.forEach((t, i) => {
            if (typeof t.input !== "string" || !t.input.trim()) errors.push(`${id} test ${i + 1}: missing input`);
            else if (t.input.length > 4000) errors.push(`${id} test ${i + 1}: input too long to show on the page`);
            if (typeof t.answer !== "string" || !/^\S(.{0,60}\S)?$/.test(t.answer)) errors.push(`${id} test ${i + 1}: answer must be one short line`);
            if (!Number.isInteger(t.points) || t.points < 1) errors.push(`${id} test ${i + 1}: points must be a positive whole number`);
            else tot += t.points;
          });
          if (q.points !== tot) errors.push(`${id}: points ${q.points} must equal the tests' total ${tot}`);
        }
        for (const c of sol.code || []) if (!c.lang || !c.src) errors.push(`${id}: a code block needs lang and src`);
      } else if (!["numeric", "short"].includes(q.type)) errors.push(`${id}: unknown type ${q.type}`);
      if (q.type !== "proof" && p.scoring.mode !== "per_item") errors.push(`${id}: answer item in a rubric paper`);
    }
  }
}
if (errors.length) { console.error(errors.join("\n")); process.exit(1); }
console.log(`Mock olympiads OK: ${index.competitions.length} competitions, ${papers} papers, ${problems} problems.`);
