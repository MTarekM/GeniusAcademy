(() => {
"use strict";
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const inl = t => String(t).split(/(\$[^$]+\$)/).map((x, i) => i % 2 ? esc(x) : esc(x).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?![*\w])/g, "$1<em>$2</em>")).join("");
const rich = s => String(s ?? "").split(/\n\n+/).map(b => {
  if (/^\$\$[\s\S]*\$\$$/.test(b.trim())) return `<div class="math-display">${esc(b.trim())}</div>`;
  if (/^```[\s\S]*```$/.test(b.trim())) return `<pre class="lx-code"><code>${esc(b.trim().replace(/^```[^\n]*\n?/, "").replace(/\n?```$/, ""))}</code></pre>`;
  const ls = b.split("\n"), out = []; let i = 0;
  while (i < ls.length) {
    const kind = /^- /.test(ls[i]) ? "ul" : /^\d+\. /.test(ls[i]) ? "ol" : /^\|.*\|\s*$/.test(ls[i]) ? "table" : "p", grp = [];
    while (i < ls.length && (kind === "ul" ? /^- /.test(ls[i]) : kind === "ol" ? /^\d+\. /.test(ls[i]) : kind === "table" ? /^\|.*\|\s*$/.test(ls[i]) : !/^(- |\d+\. |\|.*\|\s*$)/.test(ls[i]))) grp.push(ls[i++]);
    if (kind === "ul") out.push(`<ul>${grp.map(x => `<li>${inl(x.slice(2))}</li>`).join("")}</ul>`);
    else if (kind === "ol") out.push(`<ol start="${parseInt(grp[0], 10)}">${grp.map(x => `<li>${inl(x.replace(/^\d+\.\s/, ""))}</li>`).join("")}</ol>`);
    else if (kind === "table") { const rows = grp.filter(x => !/^\|[\s:|-]+\|\s*$/.test(x)).map(x => x.trim().slice(1, -1).split("|").map(c => c.trim())); out.push(`<div class="table-wrap"><table><thead><tr>${rows[0].map(c => `<th>${inl(c)}</th>`).join("")}</tr></thead><tbody>${rows.slice(1).map(r => `<tr>${r.map(c => `<td>${inl(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`); }
    else out.push(`<p>${grp.map(inl).join("<br>")}</p>`);
  }
  return out.join("");
}).join("");
const TEX = {delimiters: [{left: "$$", right: "$$", display: true}, {left: "\\[", right: "\\]", display: true}, {left: "$", right: "$", display: false}, {left: "\\(", right: "\\)", display: false}], ignoredClasses: ["no-tex"], throwOnError: false};
const typeset = el => { if (el && window.renderMathInElement) try { renderMathInElement(el, TEX); } catch (e) { console.warn(e); } };
window.GATeX = typeset;
/* typeset maths in anything drawn later (placement, problems, tutor, archive) */
let texQ = null; const texPending = new Set();
new MutationObserver(ms => { for (const m of ms) for (const n of m.addedNodes) if (n.nodeType === 1 && !n.closest(".katex") && n.textContent.includes("$")) texPending.add(n);
  if (texPending.size && !texQ) texQ = (window.requestAnimationFrame || setTimeout)(() => { texQ = null; const ns = [...texPending]; texPending.clear(); ns.forEach(n => n.isConnected && typeset(n)); }); }).observe(document.body, {childList: true, subtree: true});
const lvl = v => v ? `<span class="tag${v === "Olympiad" ? " lime" : ""}">${esc(v)}</span>` : "";
const main = $("#main");
const STORE = "genius-academy-progress-v1";
const PLACE = "genius-academy-placement-v1";
const STAGES = ["Foundation", "Core", "Advanced", "Olympiad", "Competition", "University"];
const STAGE_LEVEL = {Foundation: "L1", Core: "L2", Advanced: "L3", Olympiad: "L4", Competition: "L5", University: "L6"};
const D = {};
const cache = {};

const read = k => { try { return JSON.parse(localStorage.getItem(k) || "{}"); } catch { return {}; } };
const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
const progress = () => read(STORE);
const ACT = "genius-academy-activity-v1";
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
const logAct = fn => { const a = read(ACT); a.days = a.days || {}; a.quiz = a.quiz || {}; a.ix = a.ix || {}; a.seen = a.seen || {}; a.days[today()] = (a.days[today()] || 0) + 1; fn(a); write(ACT, a); };
const curUnit = () => { const m = /^#\/unit\/([^/]+)/.exec(location.hash); return m && m[1]; };
document.addEventListener("ga:answer", e => { const u = curUnit(); if (u) logAct(a => { const r = a.ix[u] || {r: 0, t: 0}; r.t++; if (e.detail.ok) r.r++; a.ix[u] = r; }); });
const toast = msg => { const t = document.createElement("div"); t.className = "toast"; t.role = "status"; t.textContent = msg; document.body.append(t); setTimeout(() => t.remove(), 2600); };

async function json(path) {
  if (!cache[path]) cache[path] = fetch(path).then(r => { if (!r.ok) throw Error("Could not load " + path); return r.json(); });
  return cache[path];
}
async function loadCore() {
  const [cur, les, q, adv, aca] = await Promise.all([
    json("content/curriculum.v1.json"), json("content/lessons.v1.json"), json("content/diagnostic-questions.v1.json"),
    json("content/advanced-modules.v1.json"), json("content/academy.v1.json")]);
  D.subjects = cur.subjects; D.lessons = les.lessons; D.questions = q; D.modules = adv.modules; D.academy = aca;
  D.bank = await json("content/bank/manifest.v1.json").catch(() => null);
  D.units = new Map(); for (const s of D.subjects) for (const u of s.units) D.units.set(u[0], {id: u[0], title: u[1], stage: u[2], prereq: u[3], objectives: u[4], description: u[5], subject: s.id});
}
const subject = id => D.subjects.find(s => s.id === id);
const meta = id => D.academy.tracks[id] || {icon: "•", blurb: "", benchmarks: [], hours: []};
const unitsOf = id => [...D.units.values()].filter(u => u.subject === id);
const lessonOf = id => D.lessons.find(l => l.unit === id);
const fullLessons = {};
async function loadLesson(id) { const e = lessonOf(id); if (!e) return null; if (!e.file) return e; return fullLessons[id] || (fullLessons[id] = await json(e.file)); }
window.GALesson = loadLesson;
const moduleOf = id => D.modules.find(m => m.unit === id);
const questionsOf = id => D.questions.filter(q => q.unit === id);
const isDone = id => !!progress()[id]?.mastered;
function trackStats(id) {
  const us = unitsOf(id), done = us.filter(u => isDone(u.id)).length;
  let level = "L0";
  for (const st of STAGES) { const inStage = us.filter(u => u.stage === st); if (!inStage.length) continue; if (inStage.every(u => isDone(u.id))) level = STAGE_LEVEL[st]; else break; }
  const placed = read(PLACE)[id];
  return {total: us.length, done, pct: us.length ? Math.round(100 * done / us.length) : 0, level, placed};
}

function trackCounts(id) {
  const ids = new Set(unitsOf(id).map(u => u.id));
  const written = D.lessons.filter(l => ids.has(l.unit)).length, planned = Math.max(meta(id).plannedLessons || 0, written);
  const own = D.modules.filter(m => ids.has(m.unit)).reduce((n, m) => n + m.problems.length, 0) + D.questions.filter(q => ids.has(q.unit)).length;
  const bank = D.bank ? D.bank.shards.filter(x => x.track === id).reduce((n, x) => n + x.count, 0) : 0;
  return {written, planned, pct: planned ? Math.round(100 * written / planned) : 0, problems: own + bank};
}
const MAP_URL = "https://github.com/MTarekM/GeniusAcademy/blob/main/docs/curriculum-map.md";

/* ---------- shared pieces ---------- */
const pageHead = (kicker, title, text, crumbs = "") => `<section class="page-head"><div class="container">${crumbs ? `<div class="crumbs">${crumbs}</div>` : ""}<div class="kicker">${kicker}</div><h1 style="font-size:clamp(2rem,4.5vw,3.2rem)">${title}</h1>${text ? `<p>${text}</p>` : ""}</div></section>`;
function trackCard(s) {
  const m = meta(s.id), st = trackStats(s.id), c = trackCounts(s.id);
  return `<a class="card track-card" href="#/track/${s.id}"><div class="icon" aria-hidden="true">${esc(m.icon)}</div><h3>${esc(s.name)}</h3><p class="muted">${esc(m.blurb)}</p><div class="tags">${(s.tracks || []).map(t => `<span class="tag">${esc(t)}</span>`).join("")}</div><div class="bar" aria-label="${st.pct}% complete"><i style="width:${st.pct}%"></i></div><small class="muted">${st.done}/${st.total} units mastered · ${st.level}</small><small class="muted counts">${c.written} of ${c.planned} lessons written · ${c.problems.toLocaleString()} problems</small></a>`;
}
function ladder(active) {
  return `<div class="ladder">${D.academy.levels.map((l, i) => `<div class="rung ${active && active === l.id ? "on" : ""}" style="min-height:${90 + i * 22}px"><b>${l.id}</b><strong>${esc(l.name)}</strong><small>${esc(l.about)}</small></div>`).join("")}</div>`;
}

/* ---------- views ---------- */
function home() {
  const units = D.units.size, lessons = D.lessons.length, probs = D.modules.reduce((n, m) => n + m.problems.length, 0) + D.questions.length;
  const bank = probs + (D.bank ? D.bank.total_records : 0);
  const planned = D.subjects.reduce((n, x) => n + trackCounts(x.id).planned, 0);
  return `<section class="hero"><div class="container"><div class="kicker">From zero to olympiad</div>
<h1>Start with <em>nothing.</em><br>Build toward anything.</h1>
<p class="lead">A mastery-first academy that takes a student with no background to olympiad level in mathematics, the sciences, informatics, chess and reasoning. Every step is earned, measured and visible.</p>
<div class="actions"><a class="btn" href="#/placement">Find my starting level →</a><a class="btn ghost" href="#/tracks">Explore the tracks</a></div>
<div class="stats"><div><b>${D.subjects.length}</b><span>tracks</span></div><div><b>${units}</b><span>units in the map</span></div><div><b>${lessons} / ${planned}</b><span><a href="${MAP_URL}" target="_blank" rel="noopener">lessons written of planned</a></span></div><div><b>${bank.toLocaleString()}</b><span><a href="#/problems">problems and past papers in the bank</a></span></div><div><b>${(probs + (D.bank ? D.bank.counts.with_solution + (D.bank.counts.with_walkthrough || 0) : 0)).toLocaleString()}</b><span>with full worked solutions</span></div></div></div></section>
<section class="block"><div class="container"><div class="head"><div><div class="kicker">Seven tracks</div><h2>Choose your <em>frontier.</em></h2></div><p class="muted">Each track runs from L0 to L6 on the same ladder, so progress means the same thing in every subject.</p></div>
<div class="grid g3">${D.subjects.map(trackCard).join("")}</div></div></section>
<section class="block alt"><div class="container"><div class="head"><div><div class="kicker">The level ladder</div><h2>Seven levels. <em>No skipped steps.</em></h2></div><p class="muted">Students move up by passing gates, not by time served. L4 to L6 line up with national finals, team selection and international medal level.</p></div>${ladder("L0")}</div></section>
<section class="block"><div class="container"><div class="kicker">How it works</div><h2>Place. Learn. <em>Prove it.</em> Advance.</h2>
<ol class="steps"><li><b>Placement</b><br><span class="muted">Short diagnostics find the right starting level in each track.</span></li><li><b>Lessons</b><br><span class="muted">Clear explanations, worked examples and graded exercises.</span></li><li><b>Checkpoints</b><br><span class="muted">A unit is mastered only when its checkpoint is passed.</span></li><li><b>Olympiad modules</b><br><span class="muted">Original competition problems with hints and full solutions.</span></li><li><b>Guided tutor</b><br><span class="muted">Step-by-step coaching on every archive problem.</span></li><li><b>Benchmarks</b><br><span class="muted">Timed mocks compared with real past papers.</span></li></ol></div></section>
<section class="block alt"><div class="container"><div class="head"><div><div class="kicker">Evidence, not promises</div><h2>We measure the <em>fast track.</em></h2></div><p class="muted">No curriculum can guarantee a medal. Genius Academy publishes its planned hours per level and tests them in a pilot study with real students.</p></div><a class="btn" href="#/evidence">See the plan and the pilot →</a></div></section>`;
}

function tracks() {
  return pageHead("All tracks", "Seven tracks, one ladder", "Pick a track to see its full unit map from L0 to L6.") + `<section class="block"><div class="container"><div class="grid g3">${D.subjects.map(trackCard).join("")}</div></div></section>`;
}

let RES = null;
async function track(id) {
  const s = subject(id); if (!s) return notFound();
  if (!RES) RES = await json("content/resources.v1.json").catch(() => ({resources: []}));
  const reading = RES.resources.filter(x => x.subject === id);
  const train = reading.length ? `<div class="card"><div class="kicker">Train with the best sources</div><p class="muted" style="font-size:.9rem">What top competitors use. Our lessons follow their syllabus and link to them.</p><ul class="reading">${reading.map(x => `<li><a href="${esc(x.url)}" target="_blank" rel="noopener">${esc(x.title)} ↗</a><br><small class="muted">${esc(x.level)} · ${esc(x.type)}</small></li>`).join("")}</ul></div>` : "";
  const m = meta(id), st = trackStats(id), us = unitsOf(id), tc = trackCounts(id);
  const stages = STAGES.filter(x => us.some(u => u.stage === x));
  const bench = m.benchmarks.length ? `<div class="table-wrap" style="margin-top:20px"><table><thead><tr><th>Level</th><th>Benchmark</th><th>Planned hours</th></tr></thead><tbody>${["L0→L2","L2→L3","L3→L4","L4→L5","L5→L6"].map((l, i) => `<tr><td>${l}</td><td>${i === 0 ? "School foundations" : esc(m.benchmarks[i - 1] || "")}</td><td>${m.hours[i] ?? "—"}</td></tr>`).join("")}</tbody></table></div>` : "";
  return pageHead(esc(s.competition || "Track"), `${esc(m.icon)} ${esc(s.name)}`, esc(m.blurb), `<a href="#/tracks">Tracks</a> / ${esc(s.name)}`) +
  `<section class="block" style="padding-top:36px"><div class="container"><div class="layout"><div>
  ${stages.map(stage => `<div class="stage-title"><h2 style="margin:0">${stage}</h2><span class="tag lime">${STAGE_LEVEL[stage]}</span></div><div class="grid g2">${us.filter(u => u.stage === stage).map(unitCard).join("")}</div>`).join("")}
  </div><aside class="side"><div class="card"><div class="kicker">Your progress</div><h3>${st.done} of ${st.total} units</h3><div class="bar"><i style="width:${st.pct}%"></i></div><p class="muted" style="margin-top:10px">Current level: <b>${st.level}</b>${st.placed ? `<br>Placement: start at <b>${esc(st.placed.start)}</b>` : ""}</p><a class="btn small" href="#/placement/${id}">${st.placed ? "Retake placement" : "Take placement"}</a></div><div class="card"><div class="kicker">Track coverage</div><h3>${tc.written} of ${tc.planned} lessons written</h3><div class="bar"><i style="width:${tc.pct}%"></i></div><p class="muted" style="margin-top:10px"><b>${tc.problems.toLocaleString()}</b> problems for this track<br><a href="${MAP_URL}" target="_blank" rel="noopener">See every planned lesson ↗</a></p></div>
  <div class="card"><div class="kicker">Benchmarks and hours</div>${bench}<p class="muted" style="font-size:.85rem;margin-top:10px">Planning estimates, to be replaced by pilot data.</p></div>${train}</aside></div></div></section>`;
}
function unitCard(u) {
  const done = isDone(u.id), has = !!lessonOf(u.id), mod = !!moduleOf(u.id);
  return `<a class="card unit ${done ? "done" : ""}" href="#/unit/${u.id}"><span class="id">${u.id}</span><h3 style="margin:0">${esc(u.title)}</h3><span class="muted" style="font-size:.93rem">${esc(u.description)}</span><div class="tags">${has ? '<span class="tag">Lesson</span>' : ""}${mod ? '<span class="tag lime">Olympiad module</span>' : ""}${questionsOf(u.id).length ? '<span class="tag">Checkpoint</span>' : ""}</div><span class="status">${done ? "✓ Mastered" : u.prereq.length ? "Needs " + u.prereq.join(", ") : "Start here"}</span></a>`;
}

const secNum = h => { const m = /^(\d+)\.\s+(.*)$/.exec(h); return m ? [m[1], m[2]] : ["", h]; };
async function unit(id) {
  const u = D.units.get(id); if (!u) return notFound();
  const s = subject(u.subject), l = await loadLesson(id), m = moduleOf(id), qs = questionsOf(id);
  const next = [...D.units.values()].filter(x => x.prereq.includes(id));
  const order = unitsOf(u.subject), at = order.findIndex(x => x.id === id), prev = order[at - 1], after = order[at + 1];
  const toc = [];
  const add = (anchor, label, num = "") => { toc.push({anchor, label, num}); return anchor; };
  let body = "";
  if (l) {
    if (l.goals) body += `<section class="lx-goals" id="${add("goals", "Goals")}"><div class="kicker">By the end of this lesson you can</div><ul>${l.goals.map(g => `<li>${esc(g)}</li>`).join("")}</ul></section>`;
    body += l.sections.map((x, i) => { const [n, h] = secNum(x.heading); const a = add("s" + (i + 1), h, n || String(i + 1));
      return `<section class="lx-sec" id="${a}"><header><span class="lx-num">${esc(n || i + 1)}</span><h2>${esc(h)}</h2></header>${rich(x.body)}${window.GAIX ? GAIX.render(x.blocks) : ""}</section>`; }).join("");
    if (l.traps?.length) body += `<section class="lx-block" id="${add("traps", "Common traps")}"><h2>Common traps</h2><div class="lx-traps">${l.traps.map(t => `<div class="lx-trap"><span aria-hidden="true">!</span><p>${esc(t)}</p></div>`).join("")}</div></section>`;
    body += `<section class="lx-block" id="${add("examples", "Worked examples")}"><h2>Worked examples</h2>${l.examples.map((x, i) => `<div class="lx-card"><div class="lx-card-head"><b>Example ${i + 1}</b>${lvl(x.level)}</div><div class="lx-prompt">${rich(x.prompt)}</div>${x.steps && window.GAIX ? GAIX.render([{type: "reveal", title: "Work through it", steps: x.steps}]) : ""}<details class="lx-toggle"><summary>Full solution</summary>${rich(x.solution)}</details></div>`).join("")}</section>`;
    body += `<section class="lx-block" id="${add("practice", "Practice")}"><h2>Practice</h2><p class="muted">Try each one before opening the hint, and open the hint before the solution.</p><div class="lx-grid">${l.exercises.map((x, i) => `<div class="lx-card"><div class="lx-card-head"><b>${i + 1}</b>${lvl(x.level)}</div><div class="lx-prompt">${rich(x.q)}</div><div class="lx-toggles">${x.hint ? `<details class="lx-toggle"><summary>Hint</summary>${rich(x.hint)}</details>` : ""}<details class="lx-toggle"><summary>Solution</summary>${rich(x.a)}</details></div></div>`).join("")}</div></section>`;
  } else body += `<div class="notice">The full lesson for this unit is being written. Its objectives are listed below, and the olympiad module (if any) is ready to use.</div>`;
  if (m) body += `<section class="lx-block" id="${add("module", "Olympiad module")}"><h2>Olympiad module: ${esc(m.title)}</h2><p class="muted">${esc(m.standard)} · about ${m.minutes} minutes</p>${m.sections.map(x => `<h3>${esc(x.heading)}</h3>${rich(x.body)}`).join("")}
  ${m.examples.map(x => `<div class="lx-card"><div class="lx-card-head"><b>Example</b></div><div class="lx-prompt">${rich(x.prompt)}</div><details class="lx-toggle"><summary>Solution</summary>${rich(x.solution)}</details></div>`).join("")}
  <h3>Problems</h3>${m.problems.map(p => `<div class="lx-card"><div class="lx-card-head"><b>${esc(p.id)}</b><span class="tag">${esc(p.level)}</span><span class="tag">${esc(p.format)}</span></div><div class="lx-prompt">${rich(p.prompt)}</div><div class="lx-toggles"><details class="lx-toggle"><summary>Hint</summary>${rich(p.hint)}</details><details class="lx-toggle"><summary>Full solution</summary>${rich(p.solution)}</details></div></div>`).join("")}</section>`;
  if (qs.length) body += `<section class="lx-block" id="${add("checkpoint", "Checkpoint")}"><h2>Checkpoint</h2><p class="muted">Score 80% or more to master this unit.</p><form class="quiz lx-quiz" id="quiz">${qs.map((q, qi) => `<fieldset><legend><span class="lx-qn">${qi + 1}</span>${esc(q.prompt)}</legend>${q.choices.map((c, ci) => `<label class="opt"><input type="radio" name="q${qi}" value="${ci}" required> <span>${esc(c)}</span></label>`).join("")}<p class="muted explain" hidden>${esc(q.explanation)}</p></fieldset>`).join("")}<button class="btn" type="submit">Check answers</button><div id="quizResult"></div></form></section>`;
  body += `<nav class="lx-pager">${prev ? `<a href="#/unit/${prev.id}"><small>Previous</small>${esc(prev.title)}</a>` : "<span></span>"}${after ? `<a class="next" href="#/unit/${after.id}"><small>Next</small>${esc(after.title)}</a>` : ""}</nav>`;
  const chips = l ? [`${l.estimatedMinutes} min`, `${l.sections.length} sections`, `${l.examples.length} examples`, `${l.exercises.length} exercises`, qs.length ? `${qs.length}-question checkpoint` : ""].filter(Boolean) : [];
  logAct(a => { a.seen[id] = new Date().toISOString(); });
  setTimeout(() => { bindQuiz(id, qs); try { if (window.GAIX) GAIX.bind(main); } catch (e) { console.warn(e); } bindLesson(); const lb = $("#lecBtn"); if (lb) lb.onclick = () => window.GALecture.open(l, u, rich, typeset); });
  return `<section class="lx-hero"><div class="container"><div class="crumbs"><a href="#/tracks">Tracks</a> / <a href="#/track/${s.id}">${esc(s.name)}</a> / ${esc(u.id)}</div>
  <div class="lx-hero-tags"><span class="tag lime">${esc(u.stage)} · ${STAGE_LEVEL[u.stage]}</span><span class="tag">${esc(s.name)}</span>${isDone(id) ? `<span class="tag good">✓ Mastered</span>` : ""}</div>
  <h1>${esc(u.title)}</h1><p class="lx-lead">${esc(u.description)}</p>${chips.length ? `<div class="lx-chips">${chips.map(c => `<span>${esc(c)}</span>`).join("")}</div>` : ""}
  ${l && window.GALecture ? `<div class="lx-actions"><button class="btn" id="lecBtn">▶ Watch the lecture</button><a class="btn ghost" href="#s1" onclick="event.preventDefault();document.getElementById('s1').scrollIntoView({behavior:'smooth'})">Read the lesson</a><span class="muted">${GALecture.build(l, u).length} slides with narration</span></div>` : ""}
  <div class="lx-progress" aria-hidden="true"><i id="lxBar"></i></div></div></section>
  <div class="container lx"><aside class="lx-side"><nav class="lx-toc" aria-label="In this lesson"><div class="kicker">In this lesson</div><ol>${toc.map(t => `<li><a href="#${t.anchor}" data-a="${t.anchor}">${t.num ? `<span>${esc(t.num)}</span>` : "<span>•</span>"}${esc(t.label)}</a></li>`).join("")}</ol></nav>
  <div class="lx-meta"><div class="kicker">Objectives</div><ul>${u.objectives.map(o => `<li>${esc(o)}</li>`).join("")}</ul>
  ${u.prereq.length ? `<div class="kicker">Before this</div>${u.prereq.map(p => `<a href="#/unit/${p}">${isDone(p) ? "✓" : "○"} ${esc(D.units.get(p)?.title)}</a>`).join("")}` : ""}
  ${next.length ? `<div class="kicker">Unlocks</div>${next.map(p => `<a href="#/unit/${p.id}">${esc(p.title)}</a>`).join("")}` : ""}
  ${!qs.length && !isDone(id) ? `<button class="btn small quiet" id="markDone">Mark as reviewed</button>` : ""}</div></aside>
  <article class="lx-main prose tex">${body}</article></div>`;
}
function bindLesson() {
  const links = [...main.querySelectorAll(".lx-toc a")], bar = $("#lxBar");
  links.forEach(a => a.onclick = e => { e.preventDefault(); document.getElementById(a.dataset.a)?.scrollIntoView({behavior: "smooth", block: "start"}); });
  const onScroll = () => { const art = main.querySelector(".lx-main"); if (!art) return window.removeEventListener("scroll", onScroll);
    const r = art.getBoundingClientRect(), pct = Math.min(100, Math.max(0, 100 * (innerHeight - r.top) / (r.height || 1)));
    if (bar) bar.style.width = pct + "%";
    let cur = links[0]; for (const a of links) { const el = document.getElementById(a.dataset.a); if (el && el.getBoundingClientRect().top < 140) cur = a; }
    links.forEach(a => a.classList.toggle("on", a === cur)); };
  window.addEventListener("scroll", onScroll, {passive: true}); onScroll();
}
function bindQuiz(id, qs) {
  const md = $("#markDone"); if (md) md.onclick = () => { const p = progress(); p[id] = {mastered: true, reviewed: true, completedAt: new Date().toISOString()}; write(STORE, p); toast("Marked as reviewed"); route(); };
  const f = $("#quiz"); if (!f) return;
  f.onsubmit = e => {
    e.preventDefault(); let right = 0;
    qs.forEach((q, qi) => { const pick = +new FormData(f).get("q" + qi); f.querySelectorAll(`input[name=q${qi}]`).forEach(inp => { const lab = inp.closest(".opt"); lab.classList.toggle("right", +inp.value === q.answer); lab.classList.toggle("wrong", +inp.value === pick && pick !== q.answer); }); if (pick === q.answer) right++; f.querySelectorAll(".explain")[qi].hidden = false; });
    const pct = Math.round(100 * right / qs.length), pass = pct >= 80;
    logAct(a => { (a.quiz[id] = a.quiz[id] || []).push({s: pct, at: new Date().toISOString()}); });
    if (pass) { const p = progress(); p[id] = {mastered: true, score: pct, completedAt: new Date().toISOString()}; write(STORE, p); }
    $("#quizResult").innerHTML = `<div class="result ${pass ? "good" : "bad"}">${pct}% · ${pass ? "Checkpoint passed. Unit mastered." : "Not yet. Review the lesson and try again (80% needed)."}</div>`;
  };
}

/* placement: one diagnostic per unit, stage by stage */
let PL = null;
function placement(id) {
  if (!id) return pageHead("Placement", "Find your starting level", "Short diagnostics, stage by stage, in any track. It takes about 5 to 10 minutes per track.") + `<section class="block"><div class="container"><div class="grid g3">${D.subjects.map(s => { const st = trackStats(s.id); return `<a class="card" href="#/placement/${s.id}"><div class="track-card"><div class="icon">${esc(meta(s.id).icon)}</div></div><h3>${esc(s.name)}</h3><p class="muted">${st.placed ? "Last result: start at " + esc(st.placed.start) : "Not placed yet"}</p></a>`; }).join("")}</div><p class="notice" style="margin-top:24px">Placement uses one checkpoint question per unit, so it is a quick guide, not a validated exam. You will still review earlier units briefly.</p></div></section>`;
  const s = subject(id); if (!s) return notFound();
  const stages = STAGES.filter(st => unitsOf(id).some(u => u.stage === st && questionsOf(u.id).length));
  PL = {id, stages, i: 0, passed: []};
  setTimeout(placementStage);
  return pageHead(`Placement · ${esc(s.name)}`, `${esc(meta(id).icon)} ${esc(s.name)} placement`, "Answer each stage. We stop at the first stage below 80%.", `<a href="#/placement">Placement</a> / ${esc(s.name)}`) + `<section class="block" style="padding-top:36px"><div class="container" style="max-width:780px"><div id="pl"></div></div></section>`;
}
function placementStage() {
  const box = $("#pl"); if (!box || !PL) return;
  if (PL.i >= PL.stages.length) return placementDone();
  const st = PL.stages[PL.i], qs = unitsOf(PL.id).filter(u => u.stage === st).flatMap(u => questionsOf(u.id));
  box.innerHTML = `<div class="kicker">Stage ${PL.i + 1} of ${PL.stages.length} · ${st} (${STAGE_LEVEL[st]})</div><div class="bar"><i style="width:${Math.round(100 * PL.i / PL.stages.length)}%"></i></div><form class="quiz" id="plq" style="margin-top:18px">${qs.map((q, qi) => `<fieldset style="border:0;padding:0;margin:0 0 18px"><legend><b>${qi + 1}.</b> ${esc(q.prompt)}</legend>${q.choices.map((c, ci) => `<label class="opt"><input type="radio" name="q${qi}" value="${ci}" required> <span>${esc(c)}</span></label>`).join("")}</fieldset>`).join("")}<button class="btn" type="submit">Next stage →</button> <button class="btn quiet" type="button" id="plStop">I haven't studied this yet</button></form>`;
  const f = $("#plq");
  f.onsubmit = e => { e.preventDefault(); const fd = new FormData(f); const right = qs.filter((q, qi) => +fd.get("q" + qi) === q.answer).length; if (right / qs.length >= .8) { PL.passed.push(st); PL.i++; placementStage(); window.scrollTo(0, 0); } else placementDone(); };
  $("#plStop").onclick = placementDone;
}
function placementDone() {
  const box = $("#pl"); const done = PL.passed.length, start = PL.stages[done] || null;
  const level = done ? STAGE_LEVEL[PL.passed[done - 1]] : "L0";
  const res = read(PLACE); res[PL.id] = {level, start: start ? `${start} (${STAGE_LEVEL[start]})` : "Final stage review", date: new Date().toISOString()}; write(PLACE, res);
  const first = unitsOf(PL.id).find(u => u.stage === start) || unitsOf(PL.id)[0];
  box.innerHTML = `<div class="card"><div class="kicker">Your result</div><h2>Level <em>${level}</em></h2><p>${start ? `Start with the <b>${start}</b> units of ${esc(subject(PL.id).name)}. Earlier units are still worth a quick review.` : "You passed every stage with questions. Move on to the olympiad modules and timed papers."}</p><a class="btn" href="#/unit/${first.id}">Go to ${esc(first.id)} · ${esc(first.title)} →</a> <a class="btn quiet" href="#/track/${PL.id}">See the track</a></div>`;
}

function streaks(days) {
  const has = d => days[d] > 0, key = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  const d = new Date(); if (!has(key(d))) d.setDate(d.getDate() - 1); let cur = 0; while (has(key(d))) { cur++; d.setDate(d.getDate() - 1); }
  const ks = Object.keys(days).filter(k => days[k] > 0).sort(); let best = 0, run = 0, prev = null;
  for (const k of ks) { const t = new Date(k + "T12:00:00"); run = prev && (t - prev) / 864e5 < 1.5 ? run + 1 : 1; best = Math.max(best, run); prev = t; }
  return {cur, best, key};
}
function dashboard(p) {
  const a = read(ACT), days = a.days || {}, quiz = a.quiz || {}, ix = a.ix || {}, seen = a.seen || {};
  const mastered = Object.keys(p).filter(k => p[k]?.mastered).length;
  const best = Object.fromEntries(Object.entries(quiz).map(([u, xs]) => [u, Math.max(...xs.map(x => x.s))]));
  const bs = Object.values(best), avg = bs.length ? Math.round(bs.reduce((x, y) => x + y, 0) / bs.length) : null;
  let r = 0, t = 0; for (const v of Object.values(ix)) { r += v.r; t += v.t; }
  const st = streaks(days);
  const weak = [...new Set([...Object.keys(best), ...Object.keys(ix)])].map(u => { const q = best[u], v = ix[u], acc = v && v.t >= 3 ? Math.round(100 * v.r / v.t) : null;
    const score = Math.min(q ?? 101, acc ?? 101); return {u, q, acc, score}; }).filter(w => w.score < 80 && D.units.get(w.u)).sort((x, y) => x.score - y.score).slice(0, 8);
  const cells = []; const d0 = new Date(); d0.setDate(d0.getDate() - 83);
  for (let k = 0; k < 84; k++) { const d = new Date(d0); d.setDate(d0.getDate() + k); const n = days[st.key(d)] || 0; cells.push(`<i class="h${n ? Math.min(4, 1 + Math.floor(n / 5)) : 0}" title="${st.key(d)}: ${n} activities"></i>`); }
  const recent = Object.entries(seen).sort((x, y) => y[1].localeCompare(x[1])).slice(0, 6).map(([u]) => D.units.get(u)).filter(Boolean);
  const tile = (v, l, sub = "") => `<div class="db-tile"><b>${v}</b><span>${l}</span>${sub ? `<small>${sub}</small>` : ""}</div>`;
  return `<div class="db"><div class="db-tiles">${tile(mastered, "units mastered")}${tile(Object.keys(seen).length, "lessons studied")}${tile(avg === null ? "–" : avg + "%", "checkpoint average", bs.length ? `best scores in ${bs.length} units` : "take a checkpoint")}${tile(t ? Math.round(100 * r / t) + "%" : "–", "practice accuracy", t ? `${r} of ${t} first tries right` : "answer the in-lesson questions")}${tile(st.cur + (st.cur === 1 ? " day" : " days"), "current streak", `best ${st.best}`)}</div>
  <div class="db-row"><div class="card"><div class="kicker">Last 12 weeks</div><div class="db-heat" aria-label="Activity over the last 12 weeks">${cells.join("")}</div><p class="muted" style="margin:8px 0 0">Each square is a day. Darker means more questions, lessons and checkpoints.</p></div>
  <div class="card"><div class="kicker">Weak topics</div>${weak.length ? `<ul class="db-weak">${weak.map(w => { const u = D.units.get(w.u); return `<li><a href="#/unit/${u.id}"><span>${esc(u.id)} · ${esc(u.title)}</span><em>${w.q !== undefined ? `checkpoint ${w.q}%` : ""}${w.q !== undefined && w.acc !== null ? " · " : ""}${w.acc !== null ? `practice ${w.acc}%` : ""}</em></a></li>`; }).join("")}</ul><p class="muted" style="margin:8px 0 0">Below 80%. Rewatch the lecture, redo the worked examples, then retake the checkpoint.</p>` : `<p class="muted">Nothing weak yet. Topics show here when a checkpoint or the in-lesson questions come in under 80%.</p>`}</div></div>
  ${recent.length ? `<div class="card" style="margin-top:18px"><div class="kicker">Continue where you left off</div><div class="db-recent">${recent.map(u => `<a href="#/unit/${u.id}"><span class="id">${esc(u.id)}</span>${esc(u.title)}${p[u.id]?.mastered ? " ✓" : ""}</a>`).join("")}</div></div>` : ""}</div>`;
}
function progressView() {
  const p = progress(), any = Object.keys(p).length;
  return pageHead("My progress", "Where you stand", "Progress is saved in this browser. Sync it to your Google Drive, or export it to keep a copy or move it to another device.") +
  `<section class="block" style="padding-top:36px"><div class="container">${dashboard(p)}<h2 style="margin-top:44px">By track</h2><div class="grid g3">${D.subjects.map(s => { const st = trackStats(s.id); return `<a class="card" href="#/track/${s.id}"><h3>${esc(meta(s.id).icon)} ${esc(s.name)}</h3><p class="muted" style="margin:0">Level <b>${st.level}</b> · ${st.done}/${st.total} units${st.placed ? ` · placed at ${esc(st.placed.level)}` : ""}</p><div class="bar"><i style="width:${st.pct}%"></i></div></a>`; }).join("")}</div>
  <div id="gsync" style="margin-top:30px"></div>
  <h2 style="margin-top:44px">Ladder</h2>${ladder(null)}
  <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:30px"><button class="btn quiet" id="exp">Export progress</button><label class="btn quiet">Import progress<input type="file" id="imp" accept="application/json" hidden></label>${any ? '<button class="btn quiet" id="rst">Reset progress</button>' : ""}</div></div></section>`;
}
function bindProgress() {
  if (window.GASync) window.GASync.mount($("#gsync"));
  const e = $("#exp"); if (!e) return;
  e.onclick = () => { const blob = new Blob([JSON.stringify({progress: progress(), placement: read(PLACE), exportedAt: new Date().toISOString()}, null, 2)], {type: "application/json"}); const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "genius-academy-progress.json"; a.click(); URL.revokeObjectURL(a.href); };
  $("#imp").onchange = async ev => { try { const d = JSON.parse(await ev.target.files[0].text()); if (typeof d.progress !== "object") throw 0; write(STORE, d.progress); write(PLACE, d.placement || {}); toast("Progress imported"); route(); } catch { toast("That file is not a Genius Academy export"); } };
  const r = $("#rst"); if (r) r.onclick = () => { if (confirm("Delete all progress saved in this browser?")) { localStorage.removeItem(STORE); localStorage.removeItem(PLACE); route(); } };
}

async function problems() {
  const bank = await json("content/problem-bank.v1.json");
  const subs = [...new Map(bank.problems.map(p => [p.subject, p.subject_name])).entries()];
  const levels = [...new Set(bank.problems.map(p => p.difficulty_label))];
  setTimeout(() => { const draw = () => { const q = $("#pq").value.toLowerCase(), s = $("#ps").value, l = $("#pl2").value; const list = bank.problems.filter(p => (s === "all" || p.subject === s) && (l === "all" || p.difficulty_label === l) && (!q || [p.id, p.statement, p.unit_title, ...(p.skills || [])].join(" ").toLowerCase().includes(q))); $("#pc").textContent = list.length + " problems"; $("#plist").innerHTML = list.slice(0, 60).map(p => `<div class="ex"><div class="tags" style="margin:0 0 8px"><span class="tag">${esc(p.subject_name)}</span><span class="tag">${esc(p.difficulty_label)}</span><span class="tag">${esc(p.format)}</span><span class="tag">${esc(p.id)}</span></div><p class="q">${esc(p.statement)}</p>${Array.isArray(p.choices) ? `<ol type="A">${p.choices.map(c => `<li>${esc(c)}</li>`).join("")}</ol>` : ""}<details><summary>Solution</summary><p>${esc(p.solution)}</p></details><button class="btn small quiet" data-tutor="${esc(p.id)}">Open guided tutor</button> <a class="btn small quiet" href="#/unit/${esc(p.unit)}">Go to unit</a></div>`).join("") + (list.length > 60 ? `<p class="muted">Showing the first 60. Narrow the search to see more.</p>` : "") || `<div class="empty">No problems match.</div>`; }; ["#pq", "#ps", "#pl2"].forEach(x => $(x).oninput = draw); draw(); if (window.GAArchive) window.GAArchive.mount($("#archive-root")); });
  return pageHead("Problem archive", `${bank.problems.length} problems with a guided tutor`, "Search by subject, difficulty or skill. Every problem opens in step-by-step tutor mode.") +
  `<section class="block" style="padding-top:36px"><div class="container"><div class="filters"><input id="pq" type="search" placeholder="Search statements, units or skills" aria-label="Search problems"><select id="ps" aria-label="Subject"><option value="all">All subjects</option>${subs.map(([k, v]) => `<option value="${esc(k)}">${esc(v)}</option>`).join("")}</select><select id="pl2" aria-label="Difficulty"><option value="all">All difficulties</option>${levels.map(l => `<option>${esc(l)}</option>`).join("")}</select></div><p class="muted" id="pc"></p><div id="plist"></div><p class="notice">Olympiad module problems are on each unit's page. Archive records still await independent review.</p></div></section>` + `<section class="block alt" id="competition-archive"><div class="container" id="archive-root"></div></section>`;
}

function evidence() {
  const a = D.academy;
  const rows = D.subjects.map(s => { const h = meta(s.id).hours; return `<tr><td>${esc(s.name)}</td>${h.map(x => `<td>${x}</td>`).join("")}<td><b>${h.reduce((n, x) => n + x, 0)}</b></td></tr>`; }).join("");
  return pageHead("Evidence, not promises", "How we show the fast track works", esc(a.notice)) +
  `<section class="block"><div class="container"><div class="kicker">1 · Planned hours per level</div><h2>The fast-track schedule</h2><p class="muted">Focused study hours for a motivated student starting from L0. At 20 hours a week, 2,500 hours is about two and a half years.</p><div class="table-wrap"><table><thead><tr><th>Track</th><th>L0→L2</th><th>L2→L3</th><th>L3→L4</th><th>L4→L5</th><th>L5→L6</th><th>Total</th></tr></thead><tbody>${rows}</tbody></table></div></div></section>
  <section class="block alt"><div class="container"><div class="kicker">2 · Mastery gates</div><h2>Students move up by passing gates</h2><div class="grid g3">${a.gates.map(g => `<div class="card"><h3>${esc(g[0])}</h3><p class="muted" style="margin:0">${esc(g[1])}</p></div>`).join("")}</div></div></section>
  <section class="block"><div class="container"><div class="kicker">3 · Benchmarks</div><h2>Timed mocks, compared with real past papers</h2><p class="muted">Past papers are linked from their source archives, never copied. Scores are compared with that year's medal cut-offs.</p><div class="table-wrap"><table><thead><tr><th>Level</th><th>Academy mock</th><th>Benchmark paper</th></tr></thead><tbody>${a.benchmarks.map(b => `<tr><td>${esc(b[0])}</td><td>${esc(b[1])}</td><td><a href="${esc(b[3])}" target="_blank" rel="noopener">${esc(b[2])} ↗</a></td></tr>`).join("")}</tbody></table></div></div></section>
  <section class="block alt"><div class="container"><div class="kicker">4 · Pilot study</div><h2>Testing the plan with real students</h2><div class="grid g2">
  <div class="card"><h3>Design</h3><p class="muted">Prospective cohort of 10 to 30 students per track, aged 12 to 18, with parental consent and ethics or school review before it starts. Optional comparison group on usual preparation.</p></div>
  <div class="card"><h3>Measures</h3><p class="muted">Primary: logged hours to pass each level gate. Secondary: benchmark scores against medal cut-offs, real competition results, retention 8 weeks later, and dropout.</p></div>
  <div class="card"><h3>Checkpoints</h3><p class="muted">Placement at baseline, every unit and level gate, and a benchmark past paper every 12 weeks.</p></div>
  <div class="card"><h3>Reporting</h3><p class="muted">Median hours per level with interquartile ranges, including every student who started. Pseudonymised data only.</p></div></div>
  <p style="margin-top:24px"><a class="btn quiet" href="https://github.com/MTarekM/GeniusAcademy/blob/main/docs/fast-track-and-evidence.md" target="_blank" rel="noopener">Read the full protocol ↗</a></p></div></section>`;
}

async function resources() {
  const r = await json("content/resources.v1.json");
  const subs = [...new Set(r.resources.map(x => x.subject))];
  setTimeout(() => { const draw = () => { const q = $("#rq").value.toLowerCase(), s = $("#rs").value; const list = r.resources.filter(x => (s === "all" || x.subject === s) && (!q || [x.title, x.description, x.level, x.region].join(" ").toLowerCase().includes(q))); $("#rlist").innerHTML = list.map(x => `<a class="card" href="${esc(x.url)}" target="_blank" rel="noopener"><div class="tags" style="margin:0 0 8px"><span class="tag">${esc(x.subject)}</span><span class="tag">${esc(x.region)}</span><span class="tag">${esc(x.type)}</span></div><h3>${esc(x.title)} ↗</h3><p class="muted" style="margin:0">${esc(x.description)}</p><small class="muted">${esc(x.access)}</small></a>`).join("") || `<div class="empty">No resources match.</div>`; }; $("#rq").oninput = draw; $("#rs").oninput = draw; draw(); });
  return pageHead("Resource library", "The best training resources, linked at the source", esc(r.notice)) + `<section class="block" style="padding-top:36px"><div class="container"><div class="filters"><input id="rq" type="search" placeholder="Search resources" aria-label="Search resources"><select id="rs" aria-label="Subject"><option value="all">All subjects</option>${subs.map(s => `<option>${esc(s)}</option>`).join("")}</select></div><div class="grid g2" id="rlist"></div></div></section>`;
}

const notFound = () => pageHead("Not found", "That page doesn't exist", "") + `<section class="block"><div class="container"><a class="btn" href="#/">Back to the start</a></div></section>`;

/* ---------- router ---------- */
async function route() {
  const [, view = "", arg] = (location.hash || "#/").slice(1).split("/");
  document.querySelectorAll(".nav a").forEach(a => a.removeAttribute("aria-current"));
  document.querySelectorAll(".nav a").forEach(a => { if (a.getAttribute("href") === "#/" + view) a.setAttribute("aria-current", "page"); });
  $("#nav").classList.remove("open"); $("#menuBtn").setAttribute("aria-expanded", "false");
  try {
    const views = {"": home, tracks, track, unit, placement, progress: progressView, problems, evidence, resources, mocks: a => window.GAMocks ? GAMocks.view(a) : notFound()};
    const html = await (views[view] || notFound)(arg);
    main.innerHTML = html;
    typeset(main);
    if (view === "progress") bindProgress();
    if (view === "mocks" && window.GAMocks) GAMocks.bind(main);
    const t = main.querySelector("h1"); document.title = (view ? (t?.textContent || "") + " | " : "") + "Genius Academy";
    window.scrollTo(0, 0);
  } catch (err) { main.innerHTML = `<div class="container loading">Something went wrong: ${esc(err.message)}. Please refresh.</div>`; }
}
$("#year").textContent = new Date().getFullYear();
$("#menuBtn").onclick = () => { const o = $("#nav").classList.toggle("open"); $("#menuBtn").setAttribute("aria-expanded", String(o)); };
window.addEventListener("hashchange", route);
loadCore().then(route).catch(err => { main.innerHTML = `<div class="container loading">Could not load the academy: ${esc(err.message)}. If you opened the file directly, serve it with <code>python -m http.server</code>.</div>`; });
})();
