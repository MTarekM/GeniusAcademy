// Mock olympiads: Genius Academy versions of each competition, in the real format and timing.
// Reads content/mocks/index.v1.json and one paper file per mock. Runs fully in the browser;
// attempts and marks are saved in localStorage only (no server, no answer hiding).
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const md = h => h.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
  const rich = s => String(s ?? "").split(/\n\n+/).map(b => {
    const t = b.trim();
    if (/^```/.test(t) && /```$/.test(t)) return '<pre class="mk-code no-tex"><code>' + esc(t.replace(/^```[^\n]*\n?/, "").replace(/\n?```$/, "")) + "</code></pre>";
    if (/^\$\$[\s\S]*\$\$$/.test(t)) return '<div class="math-display">' + esc(t) + "</div>";
    const ls = b.split("\n");
    return ls.every(x => x.startsWith("- ")) ? "<ul>" + ls.map(x => "<li>" + md(esc(x.slice(2))) + "</li>").join("") + "</ul>" : "<p>" + ls.map(x => md(esc(x))).join("<br>") + "</p>";
  }).join("");
  const ACTIVE = "genius-academy-mock-active-v1";
  const RESULTS = "genius-academy-mock-results-v1";
  const read = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage full or blocked */ } };
  const LETTERS = ["A", "B", "C", "D", "E"];
  const SUBJECTS = { mathematics: "Mathematics", physics: "Physics", chemistry: "Chemistry", biology: "Biology", informatics: "Informatics", chess: "Chess", reasoning: "Reasoning" };

  let index = null;
  const papers = new Map();
  let timerId = null;

  const loadIndex = async () => {
    if (!index) { const r = await fetch("content/mocks/index.v1.json", { cache: "no-cache" }); if (!r.ok) throw Error("Mock list unavailable"); index = await r.json(); }
    return index;
  };
  const findPaper = id => { for (const c of index.competitions) for (const p of c.papers || []) if (p.id === id) return { comp: c, entry: p }; return null; };
  const loadPaper = async id => {
    if (!papers.has(id)) {
      const hit = findPaper(id); if (!hit) throw Error("No such mock");
      papers.set(id, fetch(hit.entry.file, { cache: "no-cache" }).then(r => { if (!r.ok) throw Error("Mock paper unavailable"); return r.json(); }));
    }
    return papers.get(id);
  };

  const fmtTime = s => { s = Math.max(0, Math.round(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ":" + String(m).padStart(2, "0") : m) + ":" + String(x).padStart(2, "0"); };
  const fmtMins = m => m >= 60 ? (Math.floor(m / 60) + " h" + (m % 60 ? " " + m % 60 + " min" : "")) : m + " min";
  const sessionsOf = paper => paper.sessions && paper.sessions.length ? paper.sessions : [{ title: "Paper", minutes: paper.minutes, problems: paper.problems.map(p => p.n) }];
  const problem = (paper, n) => paper.problems.find(p => p.n === n);
  const lab = p => esc(p.label || String(p.n));
  const results = () => read(RESULTS, []);

  /* ---------- scoring ---------- */
  // Output-only informatics problems: one typed output per test, each test worth its own points.
  const normOut = v => String(v ?? "").trim().replace(/\s+/g, " ");
  const filled = a => Array.isArray(a) ? a.some(x => normOut(x) !== "") : a != null && String(a).trim() !== "";
  const testHits = (p, a) => p.tests.map((t, i) => Array.isArray(a) && normOut(a[i]) !== "" && normOut(a[i]) === normOut(t.answer));
  const testTotal = p => p.tests.reduce((t, x) => t + x.points, 0);
  // True/false items: several statements about one stem, answered T or F each.
  const tfHits = (p, a) => p.items.map((_, i) => Array.isArray(a) && (a[i] === "T" || a[i] === "F") && a[i] === p.answer[i]);
  const r2 = x => Math.round(x * 100) / 100;
  const normInt = v => { const t = String(v ?? "").trim(); return /^\d{1,3}$/.test(t) ? String(+t) : null; };
  // Chess answers: a first move typed as SAN ("Qh7", "qh7", "Nxf7+") or UCI ("h5h7"), read on the site's rules engine.
  const readMove = (p, a) => {
    const R = window.GAChessRules; if (!R || a == null) return null;
    const t = String(a).trim(); if (!t) return null;
    for (const x of [t, t[0].toUpperCase() + t.slice(1)]) { const m = new R.Game(p.fen).find(x); if (m) return m; }
    return null;
  };
  const acceptUci = p => (p.accept || [p.answer]).map(x => { const m = window.GAChessRules && new window.GAChessRules.Game(p.fen).find(x); return m ? m.uci : null; }).filter(Boolean);
  const verdict = (p, a) => {
    if (p.type === "proof") return "self";
    if (p.type === "tf") { if (!filled(a)) return "blank"; const k = tfHits(p, a).filter(Boolean).length; return k === p.items.length ? "correct" : k ? "partial" : "wrong"; }
    if (p.type === "output") { if (!filled(a)) return "blank"; const h = testHits(p, a); return h.every(Boolean) ? "correct" : h.some(Boolean) ? "partial" : "wrong"; }
    if (a == null || String(a).trim() === "") return "blank";
    if (p.type === "mc") return a === p.answer ? "correct" : "wrong";
    if (p.type === "integer") { const x = normInt(a); return x !== null && x === String(+p.answer) ? "correct" : "wrong"; }
    if (p.type === "move") { const m = readMove(p, a); return m && acceptUci(p).includes(m.uci) ? "correct" : "wrong"; }
    if (p.type === "numeric") { const x = parseFloat(String(a).replace(",", ".")); return Number.isFinite(x) && Math.abs(x - p.answer) <= (p.tolerance ?? 1e-9) * Math.max(1, Math.abs(p.answer)) ? "correct" : "wrong"; }
    const ok = [p.answer, ...(p.accept || [])].map(x => String(x).trim().toLowerCase().replace(/\s+/g, ""));
    return ok.includes(String(a).trim().toLowerCase().replace(/\s+/g, "")) ? "correct" : "wrong";
  };
  const pointsFor = (paper, p, v, mark, a) => {
    const s = paper.scoring;
    if (s.mode === "rubric") return mark ?? 0;
    if (p.type === "tf") { const k = tfHits(p, a).filter(Boolean).length, sc = s.tf_scale; return r2((sc ? sc[k] ?? 0 : k / p.items.length) * s.correct * (p.points ?? 1)); }
    if (p.type === "output") return testHits(p, a).reduce((t, h, i) => t + (h ? p.tests[i].points : 0), 0);
    const w = p.points ?? 1;
    return v === "correct" ? s.correct * w : v === "blank" ? (s.blank || 0) * w : (s.wrong || 0) * w;
  };
  const maxFor = (paper, nums) => paper.scoring.mode === "rubric" ? nums.length * paper.scoring.max_per_problem : nums.reduce((t, n) => { const p = problem(paper, n); return t + (p.type === "output" ? testTotal(p) : paper.scoring.correct * (p.points ?? 1)); }, 0);
  const scoreAttempt = (paper, att) => {
    const nums = sessionsOf(paper)[att.session].problems;
    let score = 0; const per = {};
    for (const n of nums) { const p = problem(paper, n), v = verdict(p, att.answers[n]); const pts = pointsFor(paper, p, v, att.marks && att.marks[n], att.answers[n]); per[n] = { v, pts }; score += pts; }
    score = r2(score);
    return { score, max: maxFor(paper, nums), per, nums };
  };
  // For papers sat over several days, the contest total is the latest marked attempt of each day added up.
  const combined = (paper, rec) => {
    const ss = sessionsOf(paper); if (ss.length < 2) return null;
    const latest = ss.map((_, i) => i === rec.session ? rec : results().filter(r => r.paper === paper.id && r.session === i && !r.needsMarking).sort((a, b) => b.at.localeCompare(a.at))[0]);
    if (latest.some(x => !x)) return { missing: ss.filter((_, i) => !latest[i]).map(x => x.title) };
    return { score: latest.reduce((t, r) => t + r.score, 0), max: latest.reduce((t, r) => t + r.max, 0) };
  };
  const band = (comp, score) => { let best = null; for (const b of comp.benchmarks || []) if (score >= b.min && (!best || b.min >= best.min)) best = b; return best; };

  /* ---------- solution block ---------- */
  const solution = (p, open) => {
    const s = p.solution || {};
    return '<details class="mk-sol"' + (open ? " open" : "") + "><summary>Full solution</summary>" +
      (s.idea ? '<div class="mk-idea"><b>Key idea.</b> ' + rich(s.idea) + "</div>" : "") +
      (s.steps ? '<ol class="mk-steps">' + s.steps.map(x => "<li>" + rich(x) + "</li>").join("") + "</ol>" : "") +
      (s.code ? s.code.map(c => '<div class="mk-codebox"><div class="kicker">' + esc(c.lang) + '</div><pre class="mk-code no-tex"><code>' + esc(c.src) + "</code></pre></div>").join("") : "") +
      (s.answer ? '<p class="mk-ans"><b>Answer:</b> ' + esc(s.answer) + "</p>" : "") +
      (s.check ? '<div class="mk-check"><b>Check.</b> ' + rich(s.check) + "</div>" : "") +
      (s.trap ? '<div class="mk-trap"><b>Common trap.</b> ' + rich(s.trap) + "</div>" : "") + "</details>";
  };
  const statement = p => (p.fen ? '<div class="mk-board" data-n="' + p.n + '"></div>' : "") + '<div class="mk-stmt">' + rich(p.statement) + "</div>" +
    (p.type === "mc" ? '<ol class="mk-choices" type="A">' + p.choices.map((c, i) => '<li><b>(' + LETTERS[i] + ")</b> " + esc(c) + "</li>").join("") + "</ol>" : "");

  /* ---------- list view ---------- */
  async function listView() {
    await loadIndex();
    const res = results();
    const best = id => { const r = res.filter(x => x.paper === id); return r.length ? r.reduce((a, b) => (b.score / b.max > a.score / a.max ? b : a)) : null; };
    const bySubject = {};
    for (const c of index.competitions) (bySubject[c.subject] = bySubject[c.subject] || []).push(c);
    const card = c => {
      const ready = (c.papers || []).filter(p => p.status !== "planned");
      return '<div class="card mk-comp"><div class="kicker">' + esc(c.level || "") + "</div><h3>" + esc(c.name) + '</h3><p class="muted">' + esc(c.summary) + '</p><div class="tags">' +
        [c.format.problems ? c.format.problems + " problems" : "", fmtMins(c.format.minutes) + (c.format.sittings > 1 ? " × " + c.format.sittings : ""), c.format.answer_type].filter(Boolean).map(t => '<span class="tag">' + esc(t) + "</span>").join("") + "</div>" +
        (ready.length ? '<ul class="mk-papers">' + ready.map(p => { const b = best(p.id); return '<li><a class="btn small" href="#/mocks/' + esc(p.id) + '">' + esc(p.title) + "</a>" + (b ? ' <span class="muted">best ' + b.score + "/" + b.max + "</span>" : "") + "</li>"; }).join("") + "</ul>" : '<p class="mk-soon">Mock papers for this competition are being written.</p>') + "</div>";
    };
    return '<section class="page-head mk-head"><div class="container"><div class="kicker">Mock olympiads</div><h1>Sit a Genius Academy olympiad</h1><p class="lead">Each mock copies a real competition: the same number of problems, answer format, time limit and scoring. Every problem is our own, with a full worked solution. Your score is compared with the real contest\'s recent cut-offs.</p></div></section>' +
      '<section class="block"><div class="container">' + Object.keys(SUBJECTS).filter(s => bySubject[s]).map(s => "<h2>" + SUBJECTS[s] + '</h2><div class="grid g2 mk-grid">' + bySubject[s].map(card).join("") + "</div>").join("") +
      '<p class="notice" style="margin-top:28px">Mocks run in your browser. Your answers and scores are saved only on this device, and the timer is on your honour: nothing stops you pausing or looking things up. Cut-offs are from real past contests and change every year, so treat the comparison as a guide.</p></div></section>';
  }

  /* ---------- paper intro / exam / review ---------- */
  async function paperView(id) {
    await loadIndex();
    const hit = findPaper(id);
    if (!hit) return '<section class="block"><div class="container"><h1>Mock not found</h1><a class="btn" href="#/mocks">All mocks</a></div></section>';
    return '<div id="mk-root" data-paper="' + esc(id) + '"><div class="container loading">Loading the paper…</div></div>';
  }

  async function mount(root) {
    const id = root.dataset.paper, { comp } = findPaper(id);
    let paper;
    try { paper = await loadPaper(id); } catch (e) { root.innerHTML = '<div class="container loading">' + esc(e.message) + "</div>"; return; }
    document.title = paper.title + " | Genius Academy";
    const act = read(ACTIVE, null);
    if (act && act.paper === id) return examView(root, comp, paper, act);
    introView(root, comp, paper);
  }

  function introView(root, comp, paper) {
    stopTimer();
    const ss = sessionsOf(paper), res = results().filter(r => r.paper === paper.id).sort((a, b) => b.at.localeCompare(a.at));
    const otherActive = read(ACTIVE, null);
    root.innerHTML = '<section class="page-head mk-head"><div class="container"><div class="kicker"><a href="#/mocks">Mock olympiads</a> · ' + esc(comp.name) + "</div><h1>" + esc(paper.title) + '</h1><p class="lead">' + esc(paper.description || comp.summary) + "</p></div></section>" +
      '<section class="block"><div class="container mk-intro"><div class="grid g2">' +
      '<div class="card"><div class="kicker">The real format</div><ul class="mk-facts">' + comp.format.facts.map(f => "<li>" + esc(f) + "</li>").join("") + "</ul></div>" +
      '<div class="card"><div class="kicker">How this mock is marked</div><ul class="mk-facts">' + [].concat(paper.instructions || []).map(f => "<li>" + esc(f) + "</li>").join("") + "</ul>" +
      ((comp.benchmarks || []).length ? '<div class="kicker" style="margin-top:14px">Real cut-offs to aim for</div><ul class="mk-facts">' + comp.benchmarks.map(b => "<li><b>" + esc(b.label) + ":</b> " + esc(b.note) + "</li>").join("") + "</ul>" + (comp.benchmark_source ? '<p class="muted small">' + esc(comp.benchmark_source) + "</p>" : "") : "") + "</div></div>" +
      '<div class="mk-start">' + ss.map((s, i) => '<div class="card"><h3>' + esc(ss.length > 1 ? s.title : "Start the paper") + '</h3><p class="muted">' + s.problems.length + " problems · " + fmtMins(s.minutes) + '</p><div class="mk-start-btns"><button class="btn" data-start="' + i + '" data-timed="1">Start timed (' + fmtMins(s.minutes) + ')</button><button class="btn quiet" data-start="' + i + '" data-timed="0">Practise untimed</button></div></div>').join("") + "</div>" +
      (otherActive ? '<p class="notice">You have an unfinished mock (' + esc(otherActive.paper) + "). Starting this one will end it without a score. <a href=\"#/mocks/" + esc(otherActive.paper) + '">Go back to it</a>.</p>' : "") +
      (res.length ? '<h2 style="margin-top:32px">Your attempts</h2><div class="table-wrap"><table><thead><tr><th>Date</th><th>Sitting</th><th>Score</th><th>Level reached</th><th></th></tr></thead><tbody>' + res.map((r, i) => { const b = ss.length > 1 ? null : band(comp, r.score); return "<tr><td>" + esc(new Date(r.at).toLocaleString()) + "</td><td>" + esc(ss[r.session] ? (ss.length > 1 ? ss[r.session].title : "Full paper") : "") + (r.timed ? "" : " (untimed)") + "</td><td><b>" + r.score + "</b> / " + r.max + (r.needsMarking ? ' <span class="tag">needs marking</span>' : "") + "</td><td>" + esc(b ? b.label : "—") + '</td><td><button class="btn small quiet" data-review="' + i + '">' + (r.needsMarking ? "Mark it" : "Review") + "</button></td></tr>"; }).join("") + "</tbody></table></div>" : "") +
      "</div></section>";
    root.querySelectorAll("[data-start]").forEach(b => b.onclick = () => {
      const s = +b.dataset.start, timed = b.dataset.timed === "1";
      if (otherActive && otherActive.paper !== paper.id && !confirm("End your unfinished mock without a score?")) return;
      const now = Date.now();
      const att = { paper: paper.id, session: s, timed, startedAt: now, deadline: timed ? now + ss[s].minutes * 60000 : null, answers: {} };
      write(ACTIVE, att); examView(root, comp, paper, att); window.scrollTo(0, 0);
    });
    root.querySelectorAll("[data-review]").forEach(b => b.onclick = () => { reviewView(root, comp, paper, res[+b.dataset.review]); window.scrollTo(0, 0); });
  }

  function stopTimer() { if (timerId) { clearInterval(timerId); timerId = null; } }

  // Draw each position. In the exam a tap on a piece then a square fills in the move; in the review an arrow shows the key move.
  function boards(root, paper, onPick, review) {
    const C = window.GAChess, R = window.GAChessRules;
    root.querySelectorAll(".mk-board").forEach(h => {
      const p = problem(paper, +h.dataset.n), orientation = p.fen.split(" ")[1] === "b" ? "black" : "white";
      if (!C || !R) { h.innerHTML = '<p class="muted small">Position (FEN): ' + esc(p.fen) + "</p>"; return; }
      const key = review ? acceptUci(p).slice(0, 1) : [];
      try { C.render(h, p.fen, { orientation, arrows: key }); } catch (e) { h.innerHTML = '<p class="muted small">Position (FEN): ' + esc(p.fen) + "</p>"; return; }
      if (!onPick) return;
      let sel = null;
      const clear = () => h.querySelectorAll(".gac-sq.sel,.gac-sq.tgt").forEach(d => d.classList.remove("sel", "tgt"));
      h.addEventListener("click", e => {
        const d = e.target.closest(".gac-sq"); if (!d) return;
        const sq = d.dataset.sq, g = new R.Game(p.fen);
        if (sel && sel !== sq) { const m = g.find({ from: sel, to: sq, promotion: "q" }); if (m) { clear(); sel = null; onPick(p.n, m.san); return; } }
        clear(); const ms = sel === sq ? [] : g.moves({ square: sq }); sel = ms.length ? sq : null;
        if (sel) { d.classList.add("sel"); ms.forEach(m => { const t = h.querySelector('.gac-sq[data-sq="' + m.to + '"]'); if (t) t.classList.add("tgt"); }); }
      });
    });
  }

  function examView(root, comp, paper, att) {
    const ss = sessionsOf(paper), sess = ss[att.session], nums = sess.problems;
    const answerUI = p => {
      const a = att.answers[p.n];
      if (p.type === "mc") return '<div class="mk-mc" role="radiogroup" aria-label="Answer to problem ' + p.n + '">' + LETTERS.slice(0, p.choices.length).map(L => '<button type="button" class="mk-opt' + (a === L ? " on" : "") + '" data-n="' + p.n + '" data-l="' + L + '" aria-pressed="' + (a === L) + '">' + L + "</button>").join("") + '<span class="muted small">Tap again to leave it blank.</span></div>';
      if (p.type === "tf") return '<div class="mk-tfs">' + p.items.map((it, i) => '<div class="mk-tf"><span class="mk-tfl">' + LETTERS[i] + '</span><div class="mk-tfs-t">' + rich(it) + '</div><div class="mk-tfb" role="radiogroup" aria-label="Statement ' + LETTERS[i] + '">' + ["T", "F"].map(v => '<button type="button" class="mk-opt mk-tfo' + (Array.isArray(a) && a[i] === v ? " on" : "") + '" data-n="' + p.n + '" data-i="' + i + '" data-v="' + v + '" aria-pressed="' + (Array.isArray(a) && a[i] === v) + '">' + (v === "T" ? "True" : "False") + "</button>").join("") + "</div></div>").join("") + '<p class="muted small">Mark each statement True or False. Tap again to leave it blank.</p></div>';
      if (p.type === "proof") return '<label class="mk-lab">' + esc(paper.scoring.notes_label || "Your working and proof notes (only you see these; mark them after the time is up)") + '<textarea class="mk-notes" rows="6" data-n="' + p.n + '">' + esc(a || "") + "</textarea></label>";
      if (p.type === "move") return '<label class="mk-lab">Your first move, for example Qh7 or Nxf7 (or tap a piece, then its square) <input class="mk-int mk-move" data-n="' + p.n + '" autocomplete="off" autocapitalize="off" spellcheck="false" value="' + esc(a || "") + '"></label><p class="muted small mk-mvnote" id="mk-mv' + p.n + '"></p>';
      if (p.type === "output") return '<div class="mk-tests"><p class="muted small">Run your program on each test and type what it prints. Each correct output earns that test\'s points.</p>' + p.tests.map((t, i) => '<div class="mk-test"><div class="mk-test-h"><b>Test ' + (i + 1) + '</b><span class="muted small">' + t.points + " points" + (t.note ? " · " + esc(t.note) : "") + '</span><button type="button" class="btn small quiet mk-copy" data-n="' + p.n + '" data-t="' + i + '">Copy input</button></div><pre class="mk-in no-tex">' + esc(t.input) + '</pre><label class="mk-lab mk-outlab">Your output <input class="mk-out" data-n="' + p.n + '" data-t="' + i + '" autocomplete="off" autocapitalize="off" spellcheck="false" value="' + esc((Array.isArray(a) && a[i]) || "") + '"></label></div>').join("") + "</div>";
      if (p.type === "integer") return '<label class="mk-lab">Answer (a whole number from 0 to 999) <input class="mk-int" inputmode="numeric" maxlength="3" data-n="' + p.n + '" value="' + esc(a || "") + '"></label>';
      return '<label class="mk-lab">Answer <input class="mk-int" data-n="' + p.n + '" value="' + esc(a || "") + '"></label>';
    };
    root.innerHTML = '<div class="mk-bar"><div class="container mk-bar-in"><b>' + esc(paper.title) + (ss.length > 1 ? " · " + esc(sess.title) : "") + '</b><span class="mk-clock" id="mk-clock" aria-live="off">' + (att.timed ? "" : "Untimed") + '</span><span class="mk-count" id="mk-count"></span><button class="btn small" id="mk-finish">Finish and mark</button></div>' +
      '<div class="container mk-nav" aria-label="Problems">' + nums.map(n => '<a href="#mk-p' + n + '" data-jump="' + n + '" class="mk-dot" id="mk-dot' + n + '">' + lab(problem(paper, n)) + "</a>").join("") + "</div></div>" +
      '<section class="block"><div class="container mk-paper">' + (paper.instructions && att.session === 0 ? "" : "") +
      nums.map(n => { const p = problem(paper, n); return '<article class="mk-prob" id="mk-p' + n + '"><header><span class="mk-n">' + lab(p) + "</span>" + (p.points && p.points !== 1 ? '<span class="tag">' + p.points + " points</span>" : "") + "</header>" + statement(p) + answerUI(p) + "</article>"; }).join("") +
      '<div class="mk-end"><button class="btn" id="mk-finish2">Finish and mark</button> <button class="btn quiet" id="mk-quit">Abandon without a score</button></div></div></section>';
    const save = () => write(ACTIVE, att);
    const dots = () => { let k = 0; for (const n of nums) { const done = filled(att.answers[n]); if (done) k++; const d = $("#mk-dot" + n, root); if (d) d.classList.toggle("on", done); } $("#mk-count", root).textContent = k + "/" + nums.length + " answered"; };
    root.querySelectorAll(".mk-tfo").forEach(b => b.onclick = () => {
      const n = +b.dataset.n, i = +b.dataset.i, v = b.dataset.v, arr = Array.isArray(att.answers[n]) ? att.answers[n] : [];
      arr[i] = arr[i] === v ? null : v; att.answers[n] = arr; save();
      root.querySelectorAll('.mk-tfo[data-n="' + n + '"][data-i="' + i + '"]').forEach(x => { const on = x.dataset.v === arr[i]; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); }); dots();
    });
    root.querySelectorAll(".mk-opt:not(.mk-tfo)").forEach(b => b.onclick = () => {
      const n = +b.dataset.n, L = b.dataset.l; att.answers[n] = att.answers[n] === L ? null : L; save();
      root.querySelectorAll('.mk-opt[data-n="' + n + '"]').forEach(x => { const on = x.dataset.l === att.answers[n]; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); }); dots();
    });
    root.querySelectorAll(".mk-int,.mk-notes").forEach(i => i.oninput = () => { att.answers[+i.dataset.n] = i.value; save(); dots(); });
    root.querySelectorAll(".mk-out").forEach(i => i.oninput = () => { const n = +i.dataset.n, arr = Array.isArray(att.answers[n]) ? att.answers[n] : []; arr[+i.dataset.t] = i.value; att.answers[n] = arr; save(); dots(); });
    root.querySelectorAll(".mk-copy").forEach(b => b.onclick = () => {
      const t = problem(paper, +b.dataset.n).tests[+b.dataset.t].input, done = m => { b.textContent = m; setTimeout(() => { b.textContent = "Copy input"; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(t).then(() => done("Copied"), () => done("Select the text to copy")); else done("Select the text to copy");
    });
    const moveNote = n => { const p = problem(paper, n), el = $("#mk-mv" + n, root), a = att.answers[n]; if (!el) return;
      const m = readMove(p, a); el.textContent = a && String(a).trim() ? (m ? "Reads as " + m.san + "." : "Not a legal move in this position yet.") : ""; };
    root.querySelectorAll(".mk-move").forEach(i => { i.addEventListener("input", () => moveNote(+i.dataset.n)); moveNote(+i.dataset.n); });
    boards(root, paper, (n, san) => { const i = root.querySelector('.mk-move[data-n="' + n + '"]'); if (!i) return; i.value = san; att.answers[n] = san; save(); dots(); moveNote(n); });
    root.querySelectorAll("[data-jump]").forEach(a => a.onclick = e => { e.preventDefault(); const t = $("#mk-p" + a.dataset.jump, root); if (t) t.scrollIntoView({ behavior: "smooth", block: "start" }); });
    const finish = auto => { if (!auto && !confirm("Finish now and see your score?")) return; stopTimer(); submit(root, comp, paper, att); };
    $("#mk-finish", root).onclick = () => finish(false); $("#mk-finish2", root).onclick = () => finish(false);
    $("#mk-quit", root).onclick = () => { if (!confirm("Leave this mock? Nothing will be saved.")) return; stopTimer(); localStorage.removeItem(ACTIVE); introView(root, comp, paper); };
    dots();
    stopTimer();
    if (att.timed) {
      const tick = () => {
        if (!root.isConnected) return stopTimer();
        const left = (att.deadline - Date.now()) / 1000, c = $("#mk-clock", root);
        if (c) { c.textContent = fmtTime(left) + " left"; c.classList.toggle("low", left < 300); }
        if (left <= 0) { stopTimer(); alert("Time is up. Your paper will be marked now."); submit(root, comp, paper, att); }
      };
      tick(); timerId = setInterval(tick, 1000);
    }
  }

  function submit(root, comp, paper, att) {
    localStorage.removeItem(ACTIVE);
    const isRubric = paper.scoring.mode === "rubric";
    const used = Math.round((Math.min(Date.now(), att.deadline || Date.now()) - att.startedAt) / 60000);
    const rec = { paper: paper.id, session: att.session, timed: att.timed, at: new Date().toISOString(), minutesUsed: used, answers: att.answers, marks: isRubric ? {} : null, needsMarking: isRubric };
    const sc = scoreAttempt(paper, rec); rec.score = sc.score; rec.max = sc.max;
    const all = results(); all.push(rec); write(RESULTS, all);
    reviewView(root, comp, paper, rec); window.scrollTo(0, 0);
  }

  function reviewView(root, comp, paper, rec) {
    stopTimer();
    const ss = sessionsOf(paper), sc = scoreAttempt(paper, rec), isRubric = paper.scoring.mode === "rubric";
    const bandText = () => {
      const cb = combined(paper, rec);
      if (cb && cb.missing) return "Finish and mark " + cb.missing.join(" and ") + " too: the real cut-offs are for the whole contest.";
      const tot = cb ? cb.score : rec.score, bb = band(comp, tot);
      return (cb ? "All days together: <b>" + tot + " / " + cb.max + "</b>. " : "") + (bb ? "<b>" + esc(bb.label) + ".</b> " + esc(bb.note) : (comp.benchmarks || []).length ? "Below the first benchmark. Review the solutions and try the next mock." : (comp.level === "Academy format" ? "This is our own contest, so there are no outside cut-offs. " : "We don't list published cut-offs for this contest yet. ") + "You scored " + Math.round(100 * tot / (cb ? cb.max : sc.max)) + "%: review every problem you missed and try the next mock.");
    };
    const counts = { correct: 0, partial: 0, wrong: 0, blank: 0 }; Object.values(sc.per).forEach(x => { if (counts[x.v] != null) counts[x.v]++; });
    const yourAns = (p, a) => p.type === "move" ? (a && String(a).trim() ? (readMove(p, a) ? readMove(p, a).san : String(a) + " (not a legal move)") : "blank") : p.type === "mc" ? (a ? "(" + a + ") " + p.choices[LETTERS.indexOf(a)] : "blank") : (a != null && String(a).trim() !== "" ? String(a) : "blank");
    const correctAns = p => p.type === "mc" ? "(" + p.answer + ") " + p.choices[LETTERS.indexOf(p.answer)] : String(p.answer);
    const testTable = (p, a) => { const h = testHits(p, a); return '<div class="table-wrap"><table class="mk-ttab"><thead><tr><th>Test</th><th>Your output</th><th>Correct output</th><th>Points</th></tr></thead><tbody>' +
      p.tests.map((t, i) => '<tr class="' + (h[i] ? "ok" : "no") + '"><td>' + (i + 1) + "</td><td>" + esc((Array.isArray(a) && normOut(a[i])) || "blank") + "</td><td>" + esc(t.answer) + "</td><td>" + (h[i] ? t.points : 0) + " / " + t.points + "</td></tr>").join("") + "</tbody></table></div>"; };
    const tfName = x => x === "T" ? "True" : x === "F" ? "False" : "blank";
    const tfTable = (p, a, pts) => { const h = tfHits(p, a); return '<div class="table-wrap"><table class="mk-ttab"><thead><tr><th></th><th>Statement</th><th>Yours</th><th>Correct</th></tr></thead><tbody>' +
      p.items.map((it, i) => '<tr class="' + (h[i] ? "ok" : "no") + '"><td>' + LETTERS[i] + "</td><td>" + rich(it) + "</td><td>" + tfName(Array.isArray(a) ? a[i] : null) + "</td><td>" + tfName(p.answer[i]) + "</td></tr>").join("") + '</tbody></table></div><p class="muted small">' + h.filter(Boolean).length + " of " + p.items.length + " right: " + pts + " / " + paper.scoring.correct * (p.points ?? 1) + (paper.scoring.correct * (p.points ?? 1) === 1 ? " point" : " points") + ".</p>"; };
    const rubricUI = p => {
      const got = (rec.marks || {})[p.n];
      return '<div class="mk-rubric"><div class="kicker">Mark yourself against the official-style scheme</div><p class="muted small">' + esc(paper.scoring.rubric_hint || "Tick each step your written proof really contains. Be strict: a claim without proof earns nothing.") + " Points are capped at " + paper.scoring.max_per_problem + ".</p>" +
        p.rubric.map((r, i) => '<label class="mk-rb"><input type="checkbox" data-n="' + p.n + '" data-i="' + i + '" data-pts="' + r.points + '"' + (rec.ticks && rec.ticks[p.n] && rec.ticks[p.n].includes(i) ? " checked" : "") + "> <b>+" + r.points + "</b> " + esc(r.criterion) + "</label>").join("") +
        '<p class="mk-pts">Score for this problem: <b id="mk-pts' + p.n + '">' + (got ?? 0) + "</b> / " + paper.scoring.max_per_problem + "</p>" + (p.rubric_note ? '<p class="muted small">' + esc(p.rubric_note) + "</p>" : "") + "</div>";
    };
    root.innerHTML = '<section class="page-head mk-head"><div class="container"><div class="kicker"><a href="#/mocks">Mock olympiads</a> · ' + esc(comp.name) + "</div><h1>" + esc(paper.title) + (ss.length > 1 ? " · " + esc(ss[rec.session].title) : "") + '</h1></div></section><section class="block"><div class="container">' +
      '<div class="grid g3 mk-score"><div class="card"><div class="kicker">Your score</div><div class="mk-big" id="mk-total">' + sc.score + "<small> / " + sc.max + "</small></div>" + (rec.timed ? '<p class="muted">' + rec.minutesUsed + " of " + ss[rec.session].minutes + " minutes used</p>" : '<p class="muted">Untimed practice</p>') + "</div>" +
      '<div class="card"><div class="kicker">' + (isRubric ? "Marking" : "Answers") + "</div>" + (isRubric ? '<p>Proof papers are marked by hand. Read each full solution below, then tick the steps your proof contains. Your total updates as you mark.</p>' : "<p><b>" + counts.correct + "</b> correct · " + (counts.partial ? "<b>" + counts.partial + "</b> partly right · " : "") + "<b>" + counts.wrong + "</b> wrong · <b>" + counts.blank + "</b> blank</p>" + (paper.scoring.blank ? '<p class="muted small">Scoring: ' + paper.scoring.correct + " for correct, " + paper.scoring.blank + " for blank, " + (paper.scoring.wrong || 0) + " for wrong.</p>" : "")) + "</div>" +
      '<div class="card"><div class="kicker">' + ((comp.benchmarks || []).length ? "Against the real contest" : "How you did") + '</div><p id="mk-band">' + bandText() + "</p>" + (paper.scaled_note ? '<p class="muted small">' + esc(paper.scaled_note) + "</p>" : "") + "</div></div>" +
      '<h2 style="margin-top:32px">Problem by problem</h2>' +
      sc.nums.map(n => {
        const p = problem(paper, n), v = sc.per[n].v, a = rec.answers[n];
        const tag = v === "correct" ? '<span class="tag good">correct</span>' : v === "wrong" ? '<span class="tag bad">wrong</span>' : v === "partial" ? '<span class="tag">partly right</span>' : v === "blank" ? '<span class="tag">blank</span>' : "";
        return '<article class="mk-prob mk-' + v + '"><header><span class="mk-n">' + lab(p) + "</span>" + tag + (p.topic ? '<span class="tag">' + esc(p.topic) + "</span>" : "") + "</header>" + statement(p) +
          (p.type === "proof" ? (a ? '<div class="mk-yours"><div class="kicker">Your notes</div><pre class="mk-pre">' + esc(a) + "</pre></div>" : "") + solution(p, false) + rubricUI(p)
            : p.type === "output" ? testTable(p, a) + solution(p, v !== "correct")
            : p.type === "tf" ? tfTable(p, a, sc.per[n].pts) + solution(p, v !== "correct")
            : '<p class="mk-cmp"><span><b>Your answer:</b> ' + esc(yourAns(p, a)) + "</span><span><b>Correct answer:</b> " + esc(correctAns(p)) + "</span></p>" + solution(p, v !== "correct")) + "</article>";
      }).join("") +
      '<div class="mk-end"><a class="btn" href="#/mocks/' + esc(paper.id) + '" id="mk-back">Back to this mock</a> <a class="btn quiet" href="#/mocks">All mocks</a></div></div></section>';
    boards(root, paper, null, true);
    $("#mk-back", root).onclick = e => { e.preventDefault(); introView(root, comp, paper); window.scrollTo(0, 0); };
    if (isRubric) {
      root.querySelectorAll(".mk-rb input").forEach(cb => cb.onchange = () => {
        const n = +cb.dataset.n, max = paper.scoring.max_per_problem;
        const ticked = [...root.querySelectorAll('.mk-rb input[data-n="' + n + '"]')].filter(x => x.checked);
        rec.ticks = rec.ticks || {}; rec.ticks[n] = ticked.map(x => +x.dataset.i);
        rec.marks[n] = Math.min(max, ticked.reduce((t, x) => t + +x.dataset.pts, 0));
        $("#mk-pts" + n, root).textContent = rec.marks[n];
        const s2 = scoreAttempt(paper, rec); rec.score = s2.score; rec.needsMarking = false;
        $("#mk-total", root).innerHTML = s2.score + "<small> / " + s2.max + "</small>";
        const all = results(); const i = all.findIndex(r => r.at === rec.at && r.paper === rec.paper); if (i >= 0) { all[i] = rec; write(RESULTS, all); }
        $("#mk-band", root).innerHTML = bandText();
      });
    }
  }

  window.GAMocks = {
    view: arg => arg ? paperView(decodeURIComponent(arg)) : listView(),
    bind: main => { stopTimer(); const r = $("#mk-root", main); if (r) mount(r); }
  };
})();
