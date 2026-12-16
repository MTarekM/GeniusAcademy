/* Genius Academy simulation toolkit: reasoning and IQ-style training.
   Widgets: net (cube nets folding in 3D), blocks (polycubes, mental rotation), logicgrid, span (working memory),
   speed (processing speed), figures (Raven-style matrices, series, odd-one-out).
   Pure logic lives in S.reason (runs in Node for tests and config checks). See docs/sims/sims-reason.md. */
(function (root) {
  "use strict";
  const S = root.GASim;
  if (!S) return;
  const {el, h, fmt} = S;
  const reg = (name, fn) => { if (typeof document !== "undefined" && root.GAIX && root.GAIX.register) root.GAIX.register(name, fn); };
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const num = (v, d) => (typeof v === "number" && Number.isFinite(v) ? v : d);
  function rng(seed) { let a = (seed >>> 0) || 1; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  const now = () => (typeof performance !== "undefined" && performance.now ? performance.now() : Date.now());
  function fail(stage, msg) { const w = h("div", "sim", stage); h("div", "sim-note", w, msg); }
  function button(parent, text, onClick, cls) { const b = h("button", cls || "btn small", parent, text); b.type = "button"; b.addEventListener("click", onClick); return b; }
  function readout(parent, label, value) { const d = h("div", "sim-ro", parent); h("span", "sim-ro-l", d, label + ": "); h("b", "", d, value); return d; }
  let UID = 0;

  /* ---------------- 3D helpers (pure) ---------------- */
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], mul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross3 = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  // View: rotate about z by yaw, then about x by pitch (degrees). Returns [screenX, screenY(up), depth(towards viewer)].
  function viewRot(p, yaw, pitch) {
    const a = yaw * Math.PI / 180, b = pitch * Math.PI / 180, x1 = p[0] * Math.cos(a) - p[1] * Math.sin(a), y1 = p[0] * Math.sin(a) + p[1] * Math.cos(a), z1 = p[2];
    return [x1, y1 * Math.cos(b) - z1 * Math.sin(b), y1 * Math.sin(b) + z1 * Math.cos(b)];
  }
  function dragRotate(svg, view, redraw) {
    let on = false, lx = 0, ly = 0;
    svg.addEventListener("pointerdown", e => { on = true; lx = e.clientX; ly = e.clientY; if (svg.setPointerCapture) svg.setPointerCapture(e.pointerId); });
    svg.addEventListener("pointermove", e => { if (!on) return; view.yaw += (e.clientX - lx) * 0.6; view.pitch = clamp(view.pitch + (e.clientY - ly) * 0.6, -179, 179); lx = e.clientX; ly = e.clientY; redraw(); });
    const up = () => { on = false; }; svg.addEventListener("pointerup", up); svg.addEventListener("pointercancel", up); svg.style.cursor = "grab";
  }

  /* ======================= 1. Cube nets ======================= */
  function netModel(squares) {
    if (!Array.isArray(squares) || squares.length !== 6) throw new Error("a cube net needs exactly 6 squares");
    const key = s => s[0] + "," + s[1], idx = new Map();
    squares.forEach((s, i) => { if (!Array.isArray(s) || s.length !== 2 || !s.every(Number.isInteger)) throw new Error(`square ${i + 1} must be [row, col] with integers`); if (idx.has(key(s))) throw new Error(`square [${s}] is listed twice`); idx.set(key(s), i); });
    const nb = squares.map(([r, c]) => [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]].map(q => idx.get(key(q))).filter(v => v !== undefined));
    const rootI = nb.reduce((best, n, i) => (n.length > nb[best].length ? i : best), 0);
    const parent = new Array(6).fill(-1), order = [rootI], seen = new Set([rootI]);
    for (let k = 0; k < order.length; k++) for (const j of nb[order[k]]) if (!seen.has(j)) { seen.add(j); parent[j] = order[k]; order.push(j); }
    if (order.length !== 6) throw new Error("the squares are not all joined edge to edge");
    const center = i => [squares[i][1] + 0.5, -squares[i][0] - 0.5, 0];
    const hinge = squares.map((s, i) => { if (parent[i] < 0) return null; const pc = center(parent[i]), cc = center(i), d = sub(cc, pc), mid = mul(add(pc, cc), 0.5), a = [-d[1], d[0], 0]; return {H: mid, a, d}; });
    return {squares, parent, order, root: rootI, hinge, center};
  }
  function rotHinge(P, hg, th) { const rel = sub(P, hg.H), ra = dot(rel, hg.a), rd = dot(rel, hg.d), rz = rel[2], c = Math.cos(th), s = Math.sin(th); return add(hg.H, add(mul(hg.a, ra), add(mul(hg.d, rd * c - rz * s), [0, 0, rd * s + rz * c]))); }
  // Fold every hinge to angle deg (0 = flat, 90 = cube). Returns faces with 3D corners and centre.
  function foldNet(model, deg) {
    const th = deg * Math.PI / 180, tr = (i, P) => { let q = P; for (let g = i; model.parent[g] >= 0; g = model.parent[g]) q = rotHinge(q, model.hinge[g], th); return q; };
    return model.squares.map(([r, c], i) => { const pts = [[c, -r, 0], [c + 1, -r, 0], [c + 1, -r - 1, 0], [c, -r - 1, 0]].map(P => tr(i, P)); return {i, pts, center: mul(pts.reduce(add, [0, 0, 0]), 0.25)}; });
  }
  function analyzeNet(squares) {
    const m = netModel(squares), F = foldNet(m, 90), key = p => p.map(v => Math.round(v * 1000) / 1000).join(",");
    const groups = new Map(); F.forEach(f => { const k = key(f.center); groups.set(k, (groups.get(k) || []).concat(f.i)); });
    const overlaps = [...groups.values()].filter(g => g.length > 1);
    if (overlaps.length) return {valid: false, overlaps, opposite: []};
    const C = mul(F.reduce((s, f) => add(s, f.center), [0, 0, 0]), 1 / 6), opposite = [];
    F.forEach(f => F.forEach(g => { if (f.i < g.i && key(add(f.center, g.center)) === key(mul(C, 2))) opposite.push([f.i, g.i]); }));
    return {valid: opposite.length === 3, overlaps: [], opposite};
  }

  function netWidget(stage, b) {
    let model, an; try { model = netModel(b.squares); an = analyzeNet(b.squares); } catch (e) { fail(stage, "This cube net could not be built: " + e.message); return; }
    const labels = (b.labels || []).map(String), lab = i => labels[i] || String.fromCharCode(65 + i), colors = b.colors || [];
    const wrap = h("div", "sim rs-net", stage), svg = el("svg", {viewBox: "-200 -170 400 340", class: "sim-svg", role: "img", "aria-label": "Cube net folding in 3D. Drag to turn it."}, wrap);
    const g = el("g", {}, svg), ctrl = h("div", "sim-ctrl", wrap), read = h("div", "sim-read", wrap), note = h("div", "sim-note", wrap);
    const view = {yaw: num(b.yaw, -25), pitch: num(b.pitch, -58)}; let ang = num(b.angle, 0), playing = false, raf = 0, last = 0, dir = 1;
    const angIn = (() => { const row = h("label", "sim-slider", ctrl); h("span", "sim-sl-name", row, "Fold angle"); const i = h("input", "", row); Object.assign(i, {type: "range", min: 0, max: 90, step: 1, value: ang}); i.setAttribute("aria-label", "Fold angle"); const v = h("span", "sim-sl-val", row); i.addEventListener("input", () => { ang = +i.value; draw(); }); i.vOut = v; return i; })();
    const btns = h("div", "sim-btns", ctrl), playB = button(btns, "▶ Fold", () => (playing ? pause() : play()));
    button(btns, "Flat", () => { pause(); ang = 0; draw(); }, "btn small quiet"); button(btns, "Folded", () => { pause(); ang = 90; draw(); }, "btn small quiet"); button(btns, "Reset view", () => { view.yaw = -25; view.pitch = -58; draw(); }, "btn small quiet");
    function play() { dir = ang >= 90 ? -1 : 1; playing = true; last = 0; playB.textContent = "❚❚ Pause"; raf = requestAnimationFrame(frame); }
    function pause() { playing = false; cancelAnimationFrame(raf); playB.textContent = ang >= 90 ? "▶ Unfold" : "▶ Fold"; }
    function frame(ts) { if (!playing) return; const dt = Math.min(0.05, (ts - (last || ts)) / 1000); last = ts; ang = clamp(ang + dir * 45 * dt, 0, 90); draw(); if (ang <= 0 || ang >= 90) { pause(); return; } raf = requestAnimationFrame(frame); }
    function draw() {
      g.innerHTML = ""; angIn.value = ang; angIn.vOut.textContent = Math.round(ang) + "°";
      const F = foldNet(model, ang), C = mul(F.reduce((s, f) => add(s, f.center), [0, 0, 0]), 1 / 6), sc = 62, cam = 9;
      const proj = p => { const v = viewRot(sub(p, C), view.yaw, view.pitch), k = cam / (cam - v[2]); return [v[0] * sc * k, -v[1] * sc * k, v[2]]; };
      const faces = F.map(f => { const P = f.pts.map(proj), n = cross3(sub(f.pts[1], f.pts[0]), sub(f.pts[3], f.pts[0])), nv = viewRot(n, view.yaw, view.pitch); return {f, P, depth: P.reduce((s, q) => s + q[2], 0) / 4, front: nv[2] > 0}; }).sort((x, y) => x.depth - y.depth);
      faces.forEach(({f, P, front}) => {
        const gg = el("g", {}, g), poly = el("polygon", {points: P.map(q => q[0].toFixed(1) + "," + q[1].toFixed(1)).join(" "), class: "nt-face " + S.cls(f.i) + (front ? "" : " nt-back")}, gg);
        if (colors[f.i]) poly.style.fill = colors[f.i];
        const cx = P.reduce((s, q) => s + q[0], 0) / 4, cy = P.reduce((s, q) => s + q[1], 0) / 4;
        el("text", {x: cx.toFixed(1), y: (cy + 7).toFixed(1), class: "nt-lab" + (front ? "" : " nt-lab-back"), "text-anchor": "middle"}, gg).textContent = lab(f.i);
      });
      read.innerHTML = "";
      if (!an.valid) { readout(read, "Result", "not a cube net"); note.className = "sim-note nt-bad"; note.textContent = `This shape does not fold into a cube: at 90° faces ${an.overlaps.map(o => o.map(lab).join(" and ")).join("; ")} land on the same side of the cube (they overlap) and one side stays open.`; }
      else if (ang >= 90) { readout(read, "Opposite faces", an.opposite.map(p => p.map(lab).join("–")).join(", ")); note.className = "sim-note"; note.textContent = "Folded. Opposite faces never share an edge in the net; in a straight row of three squares, the first and third are opposite."; }
      else { readout(read, "Fold", `${Math.round(ang)}°`); note.className = "sim-note"; note.textContent = "Predict which faces end up opposite each other, then fold to check. Drag the picture to turn it."; }
    }
    dragRotate(svg, view, draw);
    if (b.quiz && an.valid) {
      const q = h("div", "rs-quiz", wrap); h("div", "pd-qtitle", q, b.quiz.question || "Which face is opposite?"); const qb = h("div", "sim-btns", q), out = h("div", "sim-note", q); out.setAttribute("aria-live", "polite");
      model.squares.forEach((_, i) => { const bt = button(qb, lab(i), () => { const ok = lab(i) === String(b.quiz.answer); bt.classList.add(ok ? "pd-yes" : "pd-no"); out.className = "sim-note " + (ok ? "pd-ok" : "pd-bad"); out.textContent = ok ? "Correct. Fold the net to see it." : "Not that one. Imagine folding around the base face, or press ▶ Fold."; if (ok) { ang = 0; play(); } }, "btn small quiet"); });
    }
    draw();
  }
  S.checkers.net = b => { const e = []; try { const a = analyzeNet(b.squares); if (!a.valid && !b.invalidOk) e.push("these squares do not fold into a cube (set invalidOk: true if that is the point of the exercise)");
    if (b.labels && (!Array.isArray(b.labels) || b.labels.length !== 6)) e.push("labels must list 6 face labels"); if (b.colors && (!Array.isArray(b.colors) || b.colors.length !== 6)) e.push("colors must list 6 colours");
    if (b.quiz) { const labs = (b.labels || "ABCDEF".split("")).map(String); if (!labs.includes(String(b.quiz.answer))) e.push("quiz.answer must be one of the labels"); else if (a.valid) { const m = /opposite\s+([A-Za-z0-9]+)/i.exec(b.quiz.question || ""); if (m && labs.includes(m[1])) { const i = labs.indexOf(m[1]), pair = a.opposite.find(p => p.includes(i)), opp = pair[0] === i ? pair[1] : pair[0]; if (labs[opp] !== String(b.quiz.answer)) e.push(`quiz: the face opposite ${m[1]} is ${labs[opp]}, not ${b.quiz.answer}`); } } } } catch (x) { e.push(x.message); } return e; };

  /* ======================= 2. Polycubes ======================= */
  const ckey = c => c.join(",");
  function normShape(cubes) { const mn = [0, 1, 2].map(k => Math.min(...cubes.map(c => c[k]))); return cubes.map(c => c.map((v, k) => v - mn[k])).sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]); }
  const shapeKey = cubes => normShape(cubes).map(ckey).join(";");
  // All 48 signed permutation matrices; det +1 are the 24 rotations of the cube.
  const MATS = (() => { const out = [], perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]], psign = [1, -1, -1, 1, 1, -1];
    perms.forEach((p, pi) => { for (let s = 0; s < 8; s++) { const sg = [s & 1 ? -1 : 1, s & 2 ? -1 : 1, s & 4 ? -1 : 1]; out.push({p, sg, det: psign[pi] * sg[0] * sg[1] * sg[2]}); } }); return out; })();
  const applyMat = (M, c) => [M.sg[0] * c[M.p[0]], M.sg[1] * c[M.p[1]], M.sg[2] * c[M.p[2]]];
  const ROTATIONS = MATS.filter(M => M.det === 1), REFLECTIONS = MATS.filter(M => M.det === -1);
  function validCubes(cubes) {
    if (!Array.isArray(cubes) || !cubes.length) throw new Error("cubes must be a non-empty array of [x,y,z]");
    const seen = new Set(); cubes.forEach((c, i) => { if (!Array.isArray(c) || c.length !== 3 || !c.every(Number.isInteger)) throw new Error(`cube ${i + 1} must be [x, y, z] integers`); if (seen.has(ckey(c))) throw new Error(`cube [${c}] is listed twice`); seen.add(ckey(c)); });
    return seen;
  }
  function connected(cubes) { const set = new Set(cubes.map(ckey)), st = [cubes[0]], seen = new Set([ckey(cubes[0])]); while (st.length) { const c = st.pop(); for (const d of [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]) { const n = add(c, d), k = ckey(n); if (set.has(k) && !seen.has(k)) { seen.add(k); st.push(n); } } } return seen.size === cubes.length; }
  // "same" (a rotation), "mirror" (only a reflection matches), or "different".
  function compareShapes(A, B) {
    const kA = shapeKey(A), achiral = REFLECTIONS.some(M => shapeKey(A.map(c => applyMat(M, c))) === kA);
    if (A.length !== B.length) return {result: "different", achiral, reason: `different numbers of cubes (${A.length} and ${B.length})`};
    if (ROTATIONS.some(M => shapeKey(B.map(c => applyMat(M, c))) === kA)) return {result: "same", achiral};
    if (REFLECTIONS.some(M => shapeKey(B.map(c => applyMat(M, c))) === kA)) return {result: "mirror", achiral};
    return {result: "different", achiral, reason: "no rotation or reflection makes them match"};
  }
  // Orthographic silhouettes. top: (x,y) with column counts; front: seen from −y, (x,z); side: seen from +x, (y,z).
  function orthoViews(cubes) {
    const N = normShape(cubes), top = new Map(), front = new Set(), side = new Set();
    N.forEach(([x, y, z]) => { top.set(x + "," + y, (top.get(x + "," + y) || 0) + 1); front.add(x + "," + z); side.add(y + "," + z); });
    const dims = [0, 1, 2].map(k => Math.max(...N.map(c => c[k])) + 1);
    const list = s => [...s].map(k => k.split(",").map(Number));
    return {dims, top: [...top].map(([k, n]) => k.split(",").map(Number).concat(n)), front: list(front), side: list(side)};
  }
  const rotZ = c => [-c[1], c[0], c[2]], rotX = c => [c[0], -c[2], c[1]], mirrorX = c => [-c[0], c[1], c[2]];

  function drawBlocks(g, cubes, view, opts) {
    g.innerHTML = ""; const set = new Set(cubes.map(ckey)), N = cubes.length, C = mul(cubes.reduce((s, c) => add(s, c), [0, 0, 0]), 1 / N), ext = Math.max(2, ...cubes.map(c => Math.hypot(...sub(c, C)))) + 1.2, sc = opts.size / (2 * ext);
    const L = (() => { const v = [-0.35, 0.55, 0.76], n = Math.hypot(...v); return mul(v, 1 / n); })();
    const DIRS = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
    const order = cubes.map(c => ({c, d: viewRot(sub(add(c, [0.5, 0.5, 0.5]), C), view.yaw, view.pitch)[2]})).sort((a, b) => a.d - b.d);
    order.forEach(({c}) => DIRS.forEach(d => {
      if (set.has(ckey(add(c, d)))) return; const nv = viewRot(d, view.yaw, view.pitch); if (nv[2] <= 1e-6) return;
      const k = d.findIndex(v => v !== 0), s = d[k], o = (k + 1) % 3, p = (k + 2) % 3, base = c.slice(); base[k] += s > 0 ? 1 : 0;
      const corners = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([u, v]) => { const q = base.slice(); q[o] += u; q[p] += v; const r = viewRot(sub(q, C), view.yaw, view.pitch); return [r[0] * sc, -r[1] * sc]; });
      const lum = 0.5 + 0.5 * Math.max(0, dot(nv, L)), pct = Math.round(35 + 65 * lum);
      const pg = el("polygon", {points: corners.map(q => q[0].toFixed(1) + "," + q[1].toFixed(1)).join(" "), class: "bk-face"}, g);
      pg.setAttribute("style", `fill: color-mix(in srgb, var(--${opts.color || "c0"}) ${pct}%, #000)`);
    }));
  }
  function drawOrtho(parent, cubes, title) {
    const V = orthoViews(cubes), s = 14, pad = 8, panels = [["Top", V.top.map(t => [t[0], V.dims[1] - 1 - t[1], t[2]]), V.dims[0], V.dims[1]], ["Front", V.front.map(t => [t[0], V.dims[2] - 1 - t[1]]), V.dims[0], V.dims[2]], ["Right side", V.side.map(t => [t[0], V.dims[2] - 1 - t[1]]), V.dims[1], V.dims[2]]];
    const W = panels.reduce((a, p) => a + p[2] * s + 2 * pad + 10, 0), H = Math.max(...panels.map(p => p[3])) * s + 34;
    const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg bk-ortho", role: "img", "aria-label": (title || "Shape") + ": top, front and side views"}, parent); let x0 = pad;
    panels.forEach(([name, cells, w, hh]) => { el("text", {x: x0, y: 12, class: "sim-legend"}, svg).textContent = name;
      el("rect", {x: x0, y: 18, width: w * s, height: hh * s, class: "bk-ograid"}, svg);
      cells.forEach(([cx, cy, n]) => { el("rect", {x: x0 + cx * s, y: 18 + cy * s, width: s, height: s, class: "bk-ocell"}, svg); if (n !== undefined) el("text", {x: x0 + cx * s + s / 2, y: 18 + cy * s + s - 3.5, class: "bk-onum", "text-anchor": "middle"}, svg).textContent = n; });
      x0 += w * s + 2 * pad + 10; });
  }
  function blocksWidget(stage, b) {
    const errs = S.checkers.blocks(b); if (errs.length) { fail(stage, "This block model could not be drawn: " + errs.join("; ")); return; }
    const wrap = h("div", "sim rs-blocks", stage), row = h("div", "bk-row", wrap), shapes = [b.cubes.map(c => c.slice())]; if (b.compare) shapes.push(b.compare.map(c => c.slice()));
    const read = h("div", "sim-read", wrap), note = h("div", "sim-note", wrap); let countShown = !b.hideCount;
    const panels = shapes.map((cubes, si) => {
      const box = h("div", "bk-panel", row); if (shapes.length > 1) h("div", "pd-qtitle", box, si ? "Shape B" : "Shape A");
      const svg = el("svg", {viewBox: "-150 -130 300 260", class: "sim-svg", role: "img", "aria-label": "3D block model. Drag to turn it."}, box), g = el("g", {}, svg);
      const P = {cubes, view: {yaw: num(b.yaw, -35), pitch: num(b.pitch, -60)}, g, svg, box, orth: null};
      const bt = h("div", "sim-btns", box);
      button(bt, "↻ 90° about vertical", () => { P.cubes = normShape(P.cubes.map(rotZ)); draw(); }, "btn small quiet");
      button(bt, "↻ 90° about left–right", () => { P.cubes = normShape(P.cubes.map(rotX)); draw(); }, "btn small quiet");
      dragRotate(svg, P.view, draw);
      if (b.views !== false) P.orth = h("div", "bk-views", box);
      return P;
    });
    function draw() {
      panels.forEach((P, i) => { drawBlocks(P.g, P.cubes, P.view, {size: 230, color: "c" + (i ? 1 : 0)}); if (P.orth) { P.orth.innerHTML = ""; drawOrtho(P.orth, P.cubes, i ? "Shape B" : "Shape A"); } });
      read.innerHTML = "";
      panels.forEach((P, i) => { const d = readout(read, (panels.length > 1 ? (i ? "B" : "A") + ": " : "") + "Cubes", countShown ? String(P.cubes.length) : "?"); });
    }
    if (b.hideCount) button(h("div", "sim-btns", wrap), "Show cube count", e => { countShown = true; draw(); }, "btn small quiet");
    if (b.compare) {
      const res = compareShapes(b.cubes, b.compare), q = h("div", "rs-quiz", wrap); h("div", "pd-qtitle", q, b.question || "Is shape B the same as shape A turned around, its mirror image, or a different shape?");
      const qb = h("div", "sim-btns", q), out = h("div", "sim-note", q); out.setAttribute("aria-live", "polite");
      [["same", "Same shape (rotated)"], ["mirror", "Mirror image"], ["different", "Different"]].forEach(([k, t]) => { const bt = button(qb, t, () => {
        const ok = k === res.result || (k === "mirror" && res.result === "same" && res.achiral);
        bt.classList.add(ok ? "pd-yes" : "pd-no"); out.className = "sim-note " + (ok ? "pd-ok" : "pd-bad");
        const why = res.result === "same" ? `A rotation turns B into A (all 24 rotations were tested).${res.achiral ? " This shape is also identical to its own mirror image (it has a plane of symmetry), so 'mirror image' is true as well." : ""}` : res.result === "mirror" ? "No rotation turns B into A, but a reflection does: they are mirror images (like left and right hands). The shape is chiral." : `They are different shapes: ${res.reason}.`;
        out.textContent = (ok ? "Correct. " : "Not quite. ") + why; }, "btn small quiet"); });
    }
    note.textContent = "Drag a picture to turn it; the buttons turn the shape by exact quarter turns. Numbers in the top view count the cubes in each column.";
    draw();
  }
  S.checkers.blocks = b => { const e = []; try { validCubes(b.cubes); if (b.cubes.length > 60) e.push("at most 60 cubes"); if (b.compare !== undefined) { validCubes(b.compare); compareShapes(b.cubes, b.compare); } if (b.requireConnected && !connected(b.cubes)) e.push("cubes are not all joined face to face"); } catch (x) { e.push(x.message); } return e; };

  /* ======================= 3. Logic grid puzzles ======================= */
  function gridLayout(k) { const rows = [0]; for (let c = k - 1; c >= 2; c--) rows.push(c); const cols = []; for (let c = 1; c < k; c++) cols.push(c); const blocks = []; rows.forEach((rc, i) => cols.forEach((cc, j) => { if (j <= k - 2 - i) blocks.push({i, j, a: rc, b: cc}); })); return {rows, cols, blocks}; }
  function checkLogicGrid(b) {
    const e = [], cats = b.categories;
    if (!Array.isArray(cats) || cats.length < 2 || cats.length > 5) { e.push("categories must list 2 to 5 categories"); return e; }
    const n = cats[0] && Array.isArray(cats[0].items) ? cats[0].items.length : 0; if (n < 2 || n > 8) e.push("each category needs 2 to 8 items");
    cats.forEach((c, i) => { if (!c || typeof c.name !== "string") e.push(`category ${i + 1} needs a name`); if (!Array.isArray(c.items) || c.items.length !== n) e.push(`category ${i + 1} must have ${n} items like the first`); else if (new Set(c.items).size !== n) e.push(`category ${c.name}: items must be different`); });
    if (e.length) return e;
    if (b.clues !== undefined && (!Array.isArray(b.clues) || b.clues.some(x => typeof x !== "string"))) e.push("clues must be an array of strings");
    const sol = b.solution; if (!Array.isArray(sol) || sol.length !== n) { e.push(`solution must have ${n} rows`); return e; }
    sol.forEach((r, i) => { if (!Array.isArray(r) || r.length !== cats.length) e.push(`solution row ${i + 1} must have ${cats.length} entries`); else r.forEach((x, k) => { if (!cats[k].items.includes(x)) e.push(`solution row ${i + 1}: "${x}" is not an item of ${cats[k].name}`); }); });
    if (!e.length) cats.forEach((c, k) => { const used = new Set(sol.map(r => r[k])); if (used.size !== n) e.push(`solution: each ${c.name} must be used exactly once`); });
    return e;
  }
  // truth[a][b][x][y]: item x of category a goes with item y of category b
  function logicTruth(b) { const cats = b.categories, n = cats[0].items.length, T = {}; for (let a = 0; a < cats.length; a++) for (let c = 0; c < cats.length; c++) { if (a === c) continue; const M = Array.from({length: n}, () => new Array(n).fill(false)); b.solution.forEach(r => { M[cats[a].items.indexOf(r[a])][cats[c].items.indexOf(r[c])] = true; }); T[a + "-" + c] = M; } return T; }
  function gradeGrid(b, marks) { // marks[key][x][y] 0/1(✗)/2(✓)
    const T = logicTruth(b), L = gridLayout(b.categories.length), n = b.categories[0].items.length; let wrong = 0, filled = 0, total = 0, right = 0;
    L.blocks.forEach(B => { const k = B.a + "-" + B.b, M = marks[k]; for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) { total++; const v = M[x][y], t = T[k][x][y]; if (v) filled++; if ((v === 2 && !t) || (v === 1 && t)) wrong++; if (v === 2 && t) right++; } });
    return {wrong, filled, total, solved: wrong === 0 && right === L.blocks.length * n};
  }
  function logicGridWidget(stage, b) {
    const errs = checkLogicGrid(b); if (errs.length) { fail(stage, "This logic grid could not be built: " + errs.join("; ")); return; }
    const cats = b.categories, k = cats.length, n = cats[0].items.length, L = gridLayout(k), T = logicTruth(b);
    const marks = {}, autoBy = {}; L.blocks.forEach(B => { marks[B.a + "-" + B.b] = Array.from({length: n}, () => new Array(n).fill(0)); });
    const wrap = h("div", "sim rs-lg", stage);
    if (b.clues && b.clues.length) { const ol = h("ol", "lg-clues", wrap); b.clues.forEach(c => { const li = h("li", "", ol, c); li.addEventListener("click", () => li.classList.toggle("lg-used")); }); h("div", "sim-time", wrap, "Tap a clue to cross it off once used.");
    }
    const cs = 26, labW = 92, headH = 92, cellsW = L.cols.length * n * cs, cellsH = L.rows.length * n * cs, W = labW + 22 + cellsW + 4, H = headH + 22 + cellsH + 4;
    const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg lg-svg", role: "group", "aria-label": "Logic grid. Tap a cell to cycle blank, cross, tick."}, wrap);
    const ox = labW + 22, oy = headH + 22, cellNodes = {};
    L.cols.forEach((c, j) => { const x = ox + j * n * cs; el("text", {x: x + n * cs / 2, y: 13, class: "lg-cat", "text-anchor": "middle"}, svg).textContent = cats[c].name;
      cats[c].items.forEach((it, y) => { const tx = x + y * cs + cs / 2 + 4, ty = oy - 6; el("text", {x: tx, y: ty, class: "lg-item", transform: `rotate(-60 ${tx} ${ty})`}, svg).textContent = it; }); });
    L.rows.forEach((r, i) => { const y = oy + i * n * cs; const tx = 12, ty = y + n * cs / 2; el("text", {x: tx, y: ty, class: "lg-cat", "text-anchor": "middle", transform: `rotate(-90 ${tx} ${ty})`}, svg).textContent = cats[r].name;
      cats[r].items.forEach((it, x) => { el("text", {x: ox - 6, y: y + x * cs + cs / 2 + 4, class: "lg-item", "text-anchor": "end"}, svg).textContent = it; }); });
    let auto = b.autoCross !== false, revealed = false;
    function set(key, x, y, v) { marks[key][x][y] = v; const nd = cellNodes[key + ":" + x + ":" + y]; nd.t.textContent = v === 2 ? "✓" : v === 1 ? "✗" : ""; nd.t.setAttribute("class", "lg-mark" + (v === 2 ? " lg-tick" : v === 1 ? " lg-cross" : "")); }
    function cycle(key, x, y) {
      if (revealed) return; const v = (marks[key][x][y] + 1) % 3; const ak = key + ":" + x + ":" + y;
      if (v === 0 && autoBy[ak]) { autoBy[ak].forEach(([xx, yy]) => { if (marks[key][xx][yy] === 1) set(key, xx, yy, 0); }); delete autoBy[ak]; }
      set(key, x, y, v);
      if (v === 2 && auto) { const done = []; for (let q = 0; q < n; q++) { if (q !== y && marks[key][x][q] === 0) { set(key, x, q, 1); done.push([x, q]); } if (q !== x && marks[key][q][y] === 0) { set(key, q, y, 1); done.push([q, y]); } } autoBy[ak] = done; }
      out.className = "sim-note"; out.textContent = ""; table();
    }
    L.blocks.forEach(B => { const key = B.a + "-" + B.b, bx = ox + B.j * n * cs, by = oy + B.i * n * cs;
      for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) { const g = el("g", {class: "lg-cellg", role: "button", tabindex: 0, "aria-label": `${cats[B.a].items[x]} and ${cats[B.b].items[y]}`}, svg);
        el("rect", {x: bx + y * cs, y: by + x * cs, width: cs, height: cs, class: "sim-cell lg-cell"}, g); const t = el("text", {x: bx + y * cs + cs / 2, y: by + x * cs + cs / 2 + 6, class: "lg-mark", "text-anchor": "middle"}, g);
        cellNodes[key + ":" + x + ":" + y] = {t}; g.addEventListener("click", () => cycle(key, x, y)); g.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); cycle(key, x, y); } }); }
      el("rect", {x: bx, y: by, width: n * cs, height: n * cs, class: "lg-block"}, svg); });
    const ctrl = h("div", "sim-ctrl", wrap), btns = h("div", "sim-btns", ctrl);
    const tl = h("label", "sim-toggle", btns), ti = h("input", "", tl); ti.type = "checkbox"; ti.checked = auto; h("span", "", tl, " a ✓ fills ✗ in its row and column"); ti.addEventListener("change", () => { auto = ti.checked; });
    button(btns, "Check", () => { const g = gradeGrid(b, marks); out.className = "sim-note " + (g.solved ? "pd-ok" : g.wrong ? "pd-bad" : ""); out.textContent = g.solved ? "Solved! Every tick is right." : g.wrong ? `${g.wrong} mistake${g.wrong > 1 ? "s" : ""} so far (${g.filled} of ${g.total} cells marked). Find ${g.wrong > 1 ? "them" : "it"} without peeking.` : `No mistakes so far: ${g.filled} of ${g.total} cells marked.`; });
    button(btns, "Clear", () => { revealed = false; L.blocks.forEach(B => { const key = B.a + "-" + B.b; for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) set(key, x, y, 0); }); Object.keys(autoBy).forEach(x => delete autoBy[x]); out.textContent = ""; table(); }, "btn small quiet");
    button(btns, "Reveal", () => { revealed = true; L.blocks.forEach(B => { const key = B.a + "-" + B.b; for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) set(key, x, y, T[key][x][y] ? 2 : 1); }); out.className = "sim-note"; out.textContent = "Solution revealed. Press Clear to try again." + (b.explain ? " " + b.explain : ""); table(); }, "btn small quiet");
    const out = h("div", "sim-note", wrap); out.setAttribute("aria-live", "polite"); const tbl = h("div", "lg-answer", wrap);
    function table() { tbl.innerHTML = ""; const t = h("table", "pn-table", tbl), hr = h("tr", "", t); cats.forEach(c => h("th", "", hr, c.name));
      cats[0].items.forEach((it, x) => { const tr = h("tr", "", t); h("td", "", tr, it); for (let c = 1; c < k; c++) { const M = marks["0-" + c]; const y = M ? M[x].indexOf(2) : -1; h("td", "", tr, y >= 0 ? cats[c].items[y] : "?"); } }); }
    table();
  }
  S.checkers.logicgrid = b => checkLogicGrid(b);

  /* ======================= 4. Working-memory span ======================= */
  const LETTERS = "BCDFGHJKLMNPQRSTVXZ";
  const CORSI = [[0.15, 0.2], [0.55, 0.1], [0.85, 0.28], [0.33, 0.45], [0.68, 0.5], [0.1, 0.72], [0.45, 0.78], [0.8, 0.8], [0.25, 0.08]];
  function makeSequence(mode, len, R) {
    const out = [];
    if (mode === "digits") { while (out.length < len) { const d = 1 + Math.floor(R() * 9); if (d !== out[out.length - 1] && out.filter(x => x === d).length < 2) out.push(d); } return out; }
    const pool = mode === "letters" ? LETTERS.split("") : CORSI.map((_, i) => i); const p = pool.slice();
    for (let i = p.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; }
    return p.slice(0, Math.min(len, p.length));
  }
  const expected = (seq, direction) => (direction === "backward" ? seq.slice().reverse() : seq.slice());
  const spanCorrect = (seq, resp, direction) => { const e = expected(seq, direction); return e.length === resp.length && e.every((x, i) => String(x) === String(resp[i])); };
  function spanNext(st, ok, maxLen) { const s = Object.assign({}, st, {history: st.history.concat({len: st.len, ok})});
    if (ok) { s.best = Math.max(s.best, st.len); s.len = Math.min(maxLen, st.len + 1); s.wrong = 0; } else { s.wrong = st.wrong + 1; if (s.wrong >= 2) { s.len = Math.max(2, st.len - 1); s.wrong = 0; } } return s; }
  function spanWidget(stage, b) {
    const errs = S.checkers.span(b); if (errs.length) { fail(stage, "This span task could not start: " + errs.join("; ")); return; }
    const mode = b.mode || "digits", dir = b.direction || "forward", ms = num(b.ms, 1000), maxLen = mode === "corsi" ? 9 : mode === "letters" ? 12 : 14, R = rng(b.seed || (Date.now() & 0xffffffff));
    let st = {len: clamp(num(b.start, 4), 2, maxLen), best: 0, wrong: 0, history: []}, seq = [], resp = [], phase = "idle", raf = 0, t0 = 0;
    const wrap = h("div", "sim rs-span", stage), info = h("div", "sim-read", wrap), disp = h("div", "sp-stage", wrap);
    let big = null, corsi = null, blocks = [];
    if (mode === "corsi") { corsi = el("svg", {viewBox: "0 0 400 260", class: "sim-svg sp-corsi", role: "group", "aria-label": "Corsi blocks"}, disp);
      blocks = CORSI.map(([x, y], i) => { const r = el("rect", {x: 20 + x * 330, y: 15 + y * 200, width: 46, height: 46, rx: 6, class: "sp-block", role: "button", tabindex: 0, "aria-label": "block " + (i + 1)}, corsi); r.addEventListener("click", () => tap(i)); r.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") tap(i); }); return r; }); }
    else big = h("div", "sp-big", disp, "·");
    const ans = h("div", "sp-ans", wrap), pad = h("div", "sp-pad", wrap), ctrl = h("div", "sim-btns", wrap), note = h("div", "sim-note", wrap), chart = h("div", "sp-chart", wrap);
    if (mode !== "corsi") { const keys = mode === "digits" ? "123456789".split("") : LETTERS.split(""); keys.forEach(kk => button(pad, kk, () => tap(kk), "btn small quiet sp-key")); button(pad, "⌫", () => { if (phase === "respond") { resp.pop(); showAns(); } }, "btn small quiet sp-key"); button(pad, "Submit", () => submit(), "btn small sp-key"); }
    const startB = button(ctrl, "Start", () => start());
    h("span", "sim-time", ctrl, `${mode === "corsi" ? "Corsi blocks" : mode} span, ${dir}: ${dir === "backward" ? "repeat the sequence in REVERSE order" : "repeat the sequence in the same order"}.`);
    function showAns() { ans.textContent = phase === "respond" ? (resp.length ? resp.join(" ") : "…") + `  (${resp.length}/${seq.length})` : ""; }
    function stats() { info.innerHTML = ""; readout(info, "Current length", String(st.len)); readout(info, "Best span", st.best ? String(st.best) : "–"); readout(info, "Trials", String(st.history.length)); readout(info, "Correct", String(st.history.filter(x => x.ok).length)); drawChart(); }
    function drawChart() { chart.innerHTML = ""; if (!st.history.length) return; const H = st.history, n = H.length, W = 560, Ht = 140, mx = Math.max(...H.map(x => x.len), st.len) + 1;
      const pb = {svg: el("svg", {viewBox: `0 0 ${W} ${Ht}`, class: "sim-svg", role: "img", "aria-label": "Span length per trial"}, chart)}; const F = S.Frame(pb.svg, [0.5, Math.max(n, 5) + 0.5, 0, mx], W, Ht, [10, 12, 30, 40], false); S.axes(el("g", {}, pb.svg), F, {xlabel: "trial", ylabel: "length"});
      el("path", {d: H.map((x, i) => (i ? "L" : "M") + F.X(i + 1) + " " + F.Y(x.len)).join(""), class: "sim-curve sim-c0"}, pb.svg);
      H.forEach((x, i) => el("circle", {cx: F.X(i + 1), cy: F.Y(x.len), r: 4.5, class: x.ok ? "sp-ok" : "sp-bad"}, pb.svg)); }
    function lightBlock(i, on) { blocks.forEach((r, j) => r.setAttribute("class", "sp-block" + (on && j === i ? " sp-lit" : ""))); }
    function start() { cancelAnimationFrame(raf); seq = makeSequence(mode, st.len, R); resp = []; phase = "show"; t0 = 0; startB.disabled = true; note.className = "sim-note"; note.textContent = "Watch…"; showAns(); raf = requestAnimationFrame(frame); }
    function frame(ts) { if (phase !== "show") return; if (!t0) t0 = ts; const el2 = ts - t0, k = Math.floor(el2 / ms), within = el2 - k * ms < ms * 0.75;
      if (k >= seq.length) { phase = "respond"; if (big) big.textContent = "?"; if (corsi) lightBlock(-1, false); note.textContent = mode === "corsi" ? `Now tap the blocks ${dir === "backward" ? "in reverse order" : "in the same order"}.` : `Type or tap the ${seq.length} ${mode === "digits" ? "digits" : "letters"} ${dir === "backward" ? "in reverse order" : "in order"}, then Submit.`; showAns(); return; }
      if (big) big.textContent = within ? String(seq[k]) : ""; if (corsi) lightBlock(seq[k], within); raf = requestAnimationFrame(frame); }
    function tap(x) { if (phase !== "respond") return; resp.push(x); showAns(); if (corsi) { blocks[x].setAttribute("class", "sp-block sp-tap"); if (resp.length >= seq.length) submit(); } }
    function submit() { if (phase !== "respond") return; const ok = spanCorrect(seq, resp, dir); phase = "idle"; startB.disabled = false; startB.textContent = "Next trial";
      note.className = "sim-note " + (ok ? "pd-ok" : "pd-bad"); const shown = mode === "corsi" ? expected(seq, dir).map(i => i + 1).join(" ") : expected(seq, dir).join(" ");
      note.textContent = ok ? `Correct (${seq.length} items). Next: one longer.` : `Not quite. The answer was ${shown}${mode === "corsi" ? " (blocks numbered by position in the list)" : ""}. ${st.wrong + 1 >= 2 ? "Two misses: the next sequence is one shorter." : "One more try at this length."}`;
      st = spanNext(st, ok, maxLen); if (corsi) lightBlock(-1, false); if (big) big.textContent = "·"; showAns(); stats(); }
    if (typeof document !== "undefined" && mode !== "corsi") wrap.addEventListener("keydown", e => { if (phase !== "respond") return; const kk = String(e.key || "").toUpperCase(); if (e.key === "Enter") submit(); else if (e.key === "Backspace") { resp.pop(); showAns(); } else if ((mode === "digits" ? /^[1-9]$/ : /^[A-Z]$/).test(kk) && (mode === "digits" || LETTERS.includes(kk))) tap(mode === "digits" ? +kk : kk); });
    wrap.tabIndex = 0; stats(); note.textContent = "Press Start. Items appear one at a time, then you repeat them.";
  }
  S.checkers.span = b => { const e = []; if (b.mode && !["digits", "letters", "corsi"].includes(b.mode)) e.push('mode must be "digits", "letters" or "corsi"'); if (b.direction && !["forward", "backward"].includes(b.direction)) e.push('direction must be "forward" or "backward"');
    if (b.start !== undefined && !(Number.isInteger(b.start) && b.start >= 2 && b.start <= 9)) e.push("start must be an integer from 2 to 9"); if (b.ms !== undefined && !(typeof b.ms === "number" && b.ms >= 10 && b.ms <= 5000)) e.push("ms must be 10 to 5000");
    if (!e.length) { const s = makeSequence(b.mode || "digits", b.start || 4, rng(3)); if (!spanCorrect(s, expected(s, b.direction), b.direction)) e.push("internal check failed"); } return e; };

  /* ======================= 5. Processing speed ======================= */
  const SYMS = "◆◇○●□■△▲☆★⊕⊗♠♣♥♦".split("");
  function symbolItem(R) { const n = 4 + Math.floor(R() * 2), a = []; for (let i = 0; i < n; i++) a.push(SYMS[Math.floor(R() * SYMS.length)]); const same = R() < 0.5, bb = a.slice();
    if (!same) { if (R() < 0.5) { const i = Math.floor(R() * n); let s; do { s = SYMS[Math.floor(R() * SYMS.length)]; } while (s === a[i]); bb[i] = s; } else { let i = Math.floor(R() * (n - 1)); if (a[i] === a[i + 1]) { bb[i] = a[i] === SYMS[0] ? SYMS[1] : SYMS[0]; } else { bb[i] = a[i + 1]; bb[i + 1] = a[i]; } } }
    return {left: a.join(" "), right: bb.join(" "), truth: a.join("") === bb.join("")}; }
  function arithItem(R) { const op = R() < 0.6 ? "+" : "−", x = 2 + Math.floor(R() * 19), y = 2 + Math.floor(R() * 19), a = Math.max(x, y), b2 = Math.min(x, y), val = op === "+" ? a + b2 : a - b2, ok = R() < 0.5;
    const off = [1, -1, 2, -2, 10, -10][Math.floor(R() * 6)], shown = ok ? val : (val + off < 0 ? val - off : val + off); return {left: `${a} ${op} ${b2} = ${shown}`, right: "", truth: shown === val}; }
  function speedScore(trials, seconds) { const c = trials.filter(t => t.ok).length, rts = trials.filter(t => t.ok).map(t => t.rt); return {answered: trials.length, correct: c, perMin: c * 60 / seconds, accuracy: trials.length ? c / trials.length : 0, meanRT: rts.length ? rts.reduce((s, x) => s + x, 0) / rts.length : null}; }
  function speedWidget(stage, b) {
    const errs = S.checkers.speed(b); if (errs.length) { fail(stage, "This speed drill could not start: " + errs.join("; ")); return; }
    const mode = b.mode || "symbol", secs = num(b.seconds, 60), R = rng(b.seed || (Date.now() & 0xffffffff)), make = mode === "arith" ? arithItem : symbolItem;
    const wrap = h("div", "sim rs-speed", stage), top = h("div", "sim-read", wrap), card = h("div", "sp-stage sd-card", wrap), L = h("div", "sd-item", card), Rt = mode === "symbol" ? h("div", "sd-item", card) : null;
    const btns = h("div", "sim-btns sd-btns", wrap), yesL = mode === "arith" ? "True (F)" : "Same (F)", noL = mode === "arith" ? "False (J)" : "Different (J)";
    const yes = button(btns, yesL, () => answer(true), "btn small sd-ans"), no = button(btns, noL, () => answer(false), "btn small quiet sd-ans"), startB = button(btns, "Start", () => start());
    const note = h("div", "sim-note", wrap), chart = h("div", "sp-chart", wrap);
    let phase = "idle", item = null, shownAt = 0, trials = [], raf = 0, t0 = 0, left = secs;
    const onKey = e => { if (phase !== "run") return; const k = String(e.key || "").toLowerCase(); if (k === "f") { e.preventDefault && e.preventDefault(); answer(true); } else if (k === "j") { e.preventDefault && e.preventDefault(); answer(false); } };
    function info() { top.innerHTML = ""; readout(top, "Time left", `${Math.ceil(left)} s`); readout(top, "Correct", String(trials.filter(t => t.ok).length)); readout(top, "Errors", String(trials.filter(t => !t.ok).length)); }
    function next() { item = make(R); L.textContent = item.left; if (Rt) Rt.textContent = item.right; shownAt = now(); }
    function start() { trials = []; left = secs; phase = "run"; t0 = 0; startB.disabled = true; yes.disabled = no.disabled = false; note.className = "sim-note"; note.textContent = mode === "arith" ? "Is the sum correct? F = true, J = false." : "Are the two rows identical? F = same, J = different."; chart.innerHTML = ""; next(); info();
      if (typeof document !== "undefined" && document.addEventListener) document.addEventListener("keydown", onKey); raf = requestAnimationFrame(frame); }
    function frame(ts) { if (phase !== "run") return; if (!t0) t0 = ts; left = Math.max(0, secs - (ts - t0) / 1000); info(); if (left <= 0) { finish(); return; } raf = requestAnimationFrame(frame); }
    function answer(v) { if (phase !== "run") return; const ok = v === item.truth; trials.push({rt: now() - shownAt, ok}); card.classList.remove("sd-flash-ok"); card.classList.remove("sd-flash-bad"); card.classList.add(ok ? "sd-flash-ok" : "sd-flash-bad"); next(); info(); }
    function finish() { phase = "done"; cancelAnimationFrame(raf); if (typeof document !== "undefined" && document.removeEventListener) document.removeEventListener("keydown", onKey); startB.disabled = false; startB.textContent = "Again"; yes.disabled = no.disabled = true; L.textContent = "Time!"; if (Rt) Rt.textContent = "";
      const s = speedScore(trials, secs); note.className = "sim-note"; note.textContent = `${s.correct} correct in ${secs} s = ${s.perMin.toFixed(1)} correct per minute. Accuracy ${(100 * s.accuracy).toFixed(0)}% (${s.answered} answered)${s.meanRT !== null ? `, mean time for a correct answer ${(s.meanRT / 1000).toFixed(2)} s` : ""}. Speed only counts if accuracy stays high.`; drawRT(); info(); }
    function drawRT() { chart.innerHTML = ""; if (!trials.length) return; const W = 560, H = 160, ymax = Math.max(1, ...trials.map(t => t.rt / 1000)) * 1.1, svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg", role: "img", "aria-label": "Reaction time per item"}, chart);
      const F = S.Frame(svg, [0.5, Math.max(trials.length, 5) + 0.5, 0, ymax], W, H, [10, 12, 30, 44], false); S.axes(el("g", {}, svg), F, {xlabel: "item", ylabel: "time (s)"});
      el("path", {d: trials.map((t, i) => (i ? "L" : "M") + F.X(i + 1).toFixed(1) + " " + F.Y(t.rt / 1000).toFixed(1)).join(""), class: "sim-curve sim-c0 sd-rtline"}, svg);
      trials.forEach((t, i) => el("circle", {cx: F.X(i + 1), cy: F.Y(t.rt / 1000), r: 3.5, class: t.ok ? "sp-ok" : "sp-bad"}, svg)); }
    yes.disabled = no.disabled = true; L.textContent = mode === "arith" ? "7 + 5 = 12 ?" : "◆ ○ ★ ■"; if (Rt) Rt.textContent = "◆ ○ ★ ■"; info();
    note.textContent = `You have ${secs} seconds. Answer as many as you can, as accurately as you can. Keys: F = ${mode === "arith" ? "true" : "same"}, J = ${mode === "arith" ? "false" : "different"}.`;
  }
  S.checkers.speed = b => { const e = []; if (b.mode && !["symbol", "arith"].includes(b.mode)) e.push('mode must be "symbol" or "arith"'); if (b.seconds !== undefined && !(typeof b.seconds === "number" && b.seconds >= 1 && b.seconds <= 600)) e.push("seconds must be 1 to 600");
    if (!e.length) { const R = rng(5); for (let i = 0; i < 200; i++) { const it = (b.mode === "arith" ? arithItem : symbolItem)(R); if (b.mode !== "arith" && (it.left === it.right) !== it.truth) { e.push("internal symbol item check failed"); break; } } } return e; };

  /* ======================= 6. Figure matrices, series, odd one out ======================= */
  const SHAPES = ["circle", "square", "triangle", "diamond", "pentagon", "hexagon", "star", "cross", "arrow", "line", "dot"], FILLS = ["none", "solid", "half", "stripes", "dots"];
  const regPoly = (n, r, start) => Array.from({length: n}, (_, i) => { const a = (start ?? -90) * Math.PI / 180 + 2 * Math.PI * i / n; return [r * Math.cos(a), r * Math.sin(a)]; });
  // Outline of a shape centred at the origin, pointing up at rot 0. Returns {kind:"circle", r} or {kind:"poly", pts} or {kind:"line", pts}.
  function shapeGeom(s, r) {
    switch (s) {
      case "circle": return {kind: "circle", r};
      case "dot": return {kind: "circle", r: r * 0.32};
      case "square": return {kind: "poly", pts: [[-0.8 * r, -0.8 * r], [0.8 * r, -0.8 * r], [0.8 * r, 0.8 * r], [-0.8 * r, 0.8 * r]]};
      case "triangle": return {kind: "poly", pts: regPoly(3, r)};
      case "diamond": return {kind: "poly", pts: [[0, -r], [0.68 * r, 0], [0, r], [-0.68 * r, 0]]};
      case "pentagon": return {kind: "poly", pts: regPoly(5, r)};
      case "hexagon": return {kind: "poly", pts: regPoly(6, r)};
      case "star": return {kind: "poly", pts: Array.from({length: 10}, (_, i) => { const a = -Math.PI / 2 + Math.PI * i / 5, rr = i % 2 ? r * 0.42 : r; return [rr * Math.cos(a), rr * Math.sin(a)]; })};
      case "cross": { const w = 0.3 * r; return {kind: "poly", pts: [[-w, -r], [w, -r], [w, -w], [r, -w], [r, w], [w, w], [w, r], [-w, r], [-w, w], [-r, w], [-r, -w], [-w, -w]]}; }
      case "arrow": { const sw = 0.24 * r, hw = 0.62 * r, hy = -0.15 * r; return {kind: "poly", pts: [[0, -r], [hw, hy], [sw, hy], [sw, r], [-sw, r], [-sw, hy], [-hw, hy]]}; }
      case "line": return {kind: "line", pts: [[0, -r], [0, r]]};
      default: return null;
    }
  }
  // Positions for `count` copies inside a box of side 1 centred at (0,0): returns [{dx, dy}] and the scale of each copy.
  function arrange(count) {
    const n = clamp(Math.round(count || 1), 1, 9), cols = n <= 1 ? 1 : n <= 4 ? 2 : 3, rows = Math.ceil(n / cols), sc = 1 / Math.max(cols, rows), pos = [];
    if (n === 5) return {sc: 1 / 3, pos: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]].map(([x, y]) => ({dx: x / 3, dy: y / 3}))};
    if (n === 3) return {sc: 0.5, pos: [{dx: 0, dy: -0.25}, {dx: -0.25, dy: 0.25}, {dx: 0.25, dy: 0.25}]};
    for (let i = 0; i < n; i++) { const r = Math.floor(i / cols), inRow = r === rows - 1 ? n - cols * (rows - 1) : cols, c = i - r * cols; pos.push({dx: (c - (inRow - 1) / 2) * sc, dy: (r - (rows - 1) / 2) * sc}); }
    return {sc, pos};
  }
  function checkCell(c, where) {
    const e = []; if (c === null) return e; if (!c || typeof c !== "object" || !Array.isArray(c.shapes)) { e.push(`${where}: a cell must be {"shapes":[...]} or null`); return e; }
    c.shapes.forEach((s, i) => { const w = `${where} shape ${i + 1}`; if (!SHAPES.includes(s.s)) e.push(`${w}: s must be one of ${SHAPES.join(", ")}`); if (s.fill !== undefined && !FILLS.includes(s.fill)) e.push(`${w}: fill must be one of ${FILLS.join(", ")}`);
      if (s.size !== undefined && !(typeof s.size === "number" && s.size >= 0.05 && s.size <= 1)) e.push(`${w}: size must be 0.05 to 1`); for (const k of ["x", "y"]) if (s[k] !== undefined && !(typeof s[k] === "number" && s[k] >= 0 && s[k] <= 1)) e.push(`${w}: ${k} must be 0 to 1`);
      if (s.rot !== undefined && typeof s.rot !== "number") e.push(`${w}: rot must be a number of degrees`); if (s.count !== undefined && !(Number.isInteger(s.count) && s.count >= 1 && s.count <= 9)) e.push(`${w}: count must be 1 to 9`); });
    return e;
  }
  function checkFigures(b) {
    const e = [], lay = b.layout || "matrix"; if (!["matrix", "series", "oddone"].includes(lay)) return ['layout must be "matrix", "series" or "oddone"'];
    if (!Array.isArray(b.cells) || !b.cells.length) return ["cells must be a non-empty array"];
    b.cells.forEach((c, i) => e.push(...checkCell(c, `cell ${i + 1}`)));
    const nulls = b.cells.filter(c => c === null).length;
    if (lay === "matrix" && ![4, 9, 16].includes(b.cells.length)) e.push("a matrix has 4, 9 or 16 cells (2×2, 3×3, 4×4)");
    if (lay === "oddone") { if (nulls) e.push("oddone cells cannot contain null"); if (!(Number.isInteger(b.answer) && b.answer >= 0 && b.answer < b.cells.length)) e.push("answer must be the index of the odd cell (from 0)"); return e; }
    if (nulls !== 1) e.push("exactly one cell must be null (the missing one)");
    if (!Array.isArray(b.options) || b.options.length < 2 || b.options.length > 8) e.push("options must list 2 to 8 cells"); else b.options.forEach((c, i) => { if (c === null) e.push(`option ${i + 1} cannot be null`); else e.push(...checkCell(c, `option ${i + 1}`)); });
    if (!(Number.isInteger(b.answer) && b.answer >= 0 && b.answer < (b.options || []).length)) e.push("answer must be the index of the right option (from 0)");
    if (Array.isArray(b.options) && !e.length) { const keys = b.options.map(o => JSON.stringify(o)); if (new Set(keys).size !== keys.length) e.push("two options are identical"); }
    return e;
  }
  function figuresWidget(stage, b) {
    const errs = checkFigures(b); if (errs.length) { fail(stage, "This figure puzzle could not be drawn: " + errs.join("; ")); return; }
    const uid = "fg" + (++UID), lay = b.layout || "matrix", wrap = h("div", "sim rs-fig", stage), cs = 100;
    const defs = (svg) => { const d = el("defs", {}, svg);
      const st = el("pattern", {id: uid + "-st", patternUnits: "userSpaceOnUse", width: 7, height: 7, patternTransform: "rotate(45)"}, d); el("rect", {x: 0, y: 0, width: 2.4, height: 7, class: "fg-ink"}, st);
      const dt = el("pattern", {id: uid + "-dt", patternUnits: "userSpaceOnUse", width: 7, height: 7}, d); el("circle", {cx: 3.5, cy: 3.5, r: 1.5, class: "fg-ink"}, dt);
      const hf = el("linearGradient", {id: uid + "-hf", x1: 0, y1: 0, x2: 1, y2: 0}, d); el("stop", {offset: "50%", class: "fg-stop"}, hf); el("stop", {offset: "50%", class: "fg-stop0"}, hf); };
    function drawCell(g, cell, x, y, size, frame) {
      if (frame !== false) el("rect", {x: x + 2, y: y + 2, width: size - 4, height: size - 4, rx: 6, class: "fg-frame"}, g);
      if (!cell) return;
      cell.shapes.forEach(s => {
        const cnt = s.count || 1, ar = arrange(cnt), sz = num(s.size, 0.6) * size, cx = x + num(s.x, 0.5) * size, cy = y + num(s.y, 0.5) * size, rot = num(s.rot, 0);
        ar.pos.forEach(p => { const px = cx + p.dx * sz, py = cy + p.dy * sz, r = (cnt > 1 ? ar.sc * 0.82 : 1) * sz / 2, G = shapeGeom(s.s, r); if (!G) return;
          const fill = s.fill || (s.s === "dot" ? "solid" : "none"), fcls = {none: "fg-none", solid: "fg-solid", half: "", stripes: "", dots: ""}[fill];
          const attrs = {class: "fg-shape " + fcls, transform: `rotate(${rot} ${px.toFixed(2)} ${py.toFixed(2)})`};
          let nd;
          if (G.kind === "circle") nd = el("circle", Object.assign({cx: px.toFixed(2), cy: py.toFixed(2), r: G.r.toFixed(2)}, attrs), g);
          else if (G.kind === "line") nd = el("line", Object.assign({x1: px, y1: (py + G.pts[0][1]).toFixed(2), x2: px, y2: (py + G.pts[1][1]).toFixed(2)}, attrs, {class: "fg-shape fg-line"}), g);
          else nd = el("polygon", Object.assign({points: G.pts.map(q => (px + q[0]).toFixed(2) + "," + (py + q[1]).toFixed(2)).join(" ")}, attrs), g);
          if (fill === "half") nd.setAttribute("fill", `url(#${uid}-hf)`); if (fill === "stripes") nd.setAttribute("fill", `url(#${uid}-st)`); if (fill === "dots") nd.setAttribute("fill", `url(#${uid}-dt)`); });
      });
    }
    const cells = b.cells, n = cells.length, side = lay === "matrix" ? Math.round(Math.sqrt(n)) : n, rowsN = lay === "matrix" ? side : 1, gap = 8;
    const W = side * (cs + gap) + gap, H = rowsN * (cs + gap) + gap + (lay === "oddone" ? 22 : 0);
    const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg fg-svg", role: "img", "aria-label": b.caption || "Figure puzzle"}, wrap); defs(svg);
    const g = el("g", {}, svg); let missing = -1;
    const out = h("div", "sim-note", wrap); out.setAttribute("aria-live", "polite");
    let tries = 0, done = false;
    const result = (ok, node) => { tries++; if (node) node.classList.add(ok ? "fg-right" : "fg-wrong"); out.className = "sim-note " + (ok ? "pd-ok" : "pd-bad");
      out.textContent = ok ? "Correct." + (b.explain ? " " + b.explain : "") : tries < 2 ? "Not quite. Look for what changes along each row and down each column, then try again." : "The answer is " + (lay === "oddone" ? `figure ${b.answer + 1}` : `option ${String.fromCharCode(65 + b.answer)}`) + "." + (b.explain ? " " + b.explain : "");
      if (ok || tries >= 2) { done = true; if (missing >= 0) { const r = Math.floor(missing / side), c = missing % side; qg.innerHTML = ""; drawCell(qg, b.options[b.answer], gap + c * (cs + gap), gap + r * (cs + gap), cs, b.options[b.answer].frame); qg.setAttribute("class", "fg-filled"); } } };
    const qg = el("g", {}, svg);
    cells.forEach((cell, i) => { const r = lay === "matrix" ? Math.floor(i / side) : 0, c = lay === "matrix" ? i % side : i, x = gap + c * (cs + gap), y = gap + r * (cs + gap);
      if (cell === null) { missing = i; el("rect", {x: x + 2, y: y + 2, width: cs - 4, height: cs - 4, rx: 6, class: "fg-frame fg-missing"}, qg); el("text", {x: x + cs / 2, y: y + cs / 2 + 14, class: "fg-q", "text-anchor": "middle"}, qg).textContent = "?"; return; }
      const cg = el("g", {}, g); drawCell(cg, cell, x, y, cs, cell.frame);
      if (lay === "oddone") { el("text", {x: x + cs / 2, y: y + cs + 16, class: "sim-legend", "text-anchor": "middle"}, g).textContent = String(i + 1); const hit = el("rect", {x, y, width: cs, height: cs, class: "fg-hit", role: "button", tabindex: 0, "aria-label": "figure " + (i + 1)}, g);
        const pick = () => { if (!done) result(i === b.answer, hit); }; hit.addEventListener("click", pick); hit.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") pick(); }); }
    });
    if (lay === "oddone") { h("div", "pd-qtitle", wrap, b.question || "Which figure is the odd one out?"); wrap.appendChild(out); return; }
    h("div", "pd-qtitle", wrap, b.question || (lay === "series" ? "Which figure comes next (fills the gap)?" : "Which option completes the pattern?"));
    const on = b.options.length, ow = 84, OW = on * (ow + 8) + 8, osvg = el("svg", {viewBox: `0 0 ${OW} ${ow + 30}`, class: "sim-svg fg-opts", role: "group", "aria-label": "Answer options"}, wrap); defs(osvg);
    b.options.forEach((o, i) => { const x = 8 + i * (ow + 8), og = el("g", {}, osvg); drawCell(og, o, x, 4, ow, o.frame); el("text", {x: x + ow / 2, y: ow + 24, class: "sim-legend", "text-anchor": "middle"}, osvg).textContent = String.fromCharCode(65 + i);
      const hit = el("rect", {x, y: 4, width: ow, height: ow, class: "fg-hit", role: "button", tabindex: 0, "aria-label": "option " + String.fromCharCode(65 + i)}, osvg); const pick = () => { if (!done) result(i === b.answer, hit); };
      hit.addEventListener("click", pick); hit.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") pick(); }); });
    wrap.appendChild(out); const rb = h("div", "sim-btns", wrap); button(rb, "Try again", () => { done = false; tries = 0; out.textContent = ""; out.className = "sim-note"; osvg.querySelectorAll(".fg-hit").forEach(x => { x.classList.remove("fg-right"); x.classList.remove("fg-wrong"); }); if (missing >= 0) { qg.innerHTML = ""; const r = Math.floor(missing / side), c = missing % side, x = gap + c * (cs + gap), y = gap + r * (cs + gap); el("rect", {x: x + 2, y: y + 2, width: cs - 4, height: cs - 4, rx: 6, class: "fg-frame fg-missing"}, qg); el("text", {x: x + cs / 2, y: y + cs / 2 + 14, class: "fg-q", "text-anchor": "middle"}, qg).textContent = "?"; qg.setAttribute("class", ""); } }, "btn small quiet");
  }
  S.checkers.figures = b => checkFigures(b);

  reg("net", netWidget); reg("blocks", blocksWidget); reg("logicgrid", logicGridWidget); reg("span", spanWidget); reg("speed", speedWidget); reg("figures", figuresWidget);
  S.reason = {netModel, foldNet, analyzeNet, normShape, shapeKey, compareShapes, orthoViews, connected, ROTATIONS, REFLECTIONS, applyMat, rotZ, rotX, mirrorX, gridLayout, checkLogicGrid, logicTruth, gradeGrid,
    makeSequence, spanCorrect, spanNext, expected, symbolItem, arithItem, speedScore, shapeGeom, arrange, checkFigures, viewRot, rng};
  if (typeof module !== "undefined") module.exports = S.reason;
})(typeof window !== "undefined" ? window : globalThis);
