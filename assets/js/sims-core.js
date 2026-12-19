/* Genius Academy simulation toolkit: core.
   - GASim.compile(src): safe expression compiler (no eval) for lesson-authored formulas.
   - GASim.Model(spec): pure simulation model (params, defs, ODE or map state, history). Runs in Node too.
   - The "sim" widget: sliders, play/pause, an animated scene, live plots and readouts, all driven by JSON in the lesson.
   Other widget files register themselves with GAIX.register(name, fn). See docs/simulation-toolkit.md. */
(function (root) {
  "use strict";
  /* ---------------- expression compiler ---------------- */
  const FN = {
    sin: Math.sin, cos: Math.cos, tan: Math.tan, asin: Math.asin, acos: Math.acos, atan: Math.atan, atan2: Math.atan2,
    sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh, exp: Math.exp, ln: Math.log, log: Math.log, log10: Math.log10, log2: Math.log2,
    sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, min: Math.min, max: Math.max, pow: Math.pow, floor: Math.floor, ceil: Math.ceil,
    round: Math.round, sign: Math.sign, hypot: Math.hypot, mod: (a, b) => ((a % b) + b) % b, clamp: (x, a, b) => Math.min(b, Math.max(a, x)),
    step: x => (x >= 0 ? 1 : 0), deg: x => x * 180 / Math.PI, rad: x => x * Math.PI / 180, fact: n => { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; },
    choose: (n, k) => { if (k < 0 || k > n) return 0; let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return Math.round(r); },
    rand: () => Math.random(), randn: () => { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); },
    binom: (n, p) => { n = Math.round(n); p = Math.min(1, Math.max(0, p)); if (n <= 0) return 0; if (n > 400) { const m = n * p, s = Math.sqrt(n * p * (1 - p)); return Math.min(n, Math.max(0, Math.round(m + s * FN.randn()))); } let k = 0; for (let i = 0; i < n; i++) if (Math.random() < p) k++; return k; },
    poisson: l => { if (l > 50) return Math.max(0, Math.round(l + Math.sqrt(l) * FN.randn())); let L = Math.exp(-l), k = 0, p = 1; do { k++; p *= Math.random(); } while (p > L); return k - 1; }
  };
  const CONST = {pi: Math.PI, e: Math.E, inf: Infinity};
  function tokenize(s) {
    const out = []; let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (/\s/.test(c)) { i++; continue; }
      const num = /^(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/.exec(s.slice(i));
      if (num) { out.push({t: "n", v: parseFloat(num[0])}); i += num[0].length; continue; }
      const id = /^[A-Za-z_][A-Za-z0-9_]*/.exec(s.slice(i));
      if (id) { out.push({t: "id", v: id[0]}); i += id[0].length; continue; }
      const op = /^(<=|>=|==|!=|&&|\|\||[-+*/^%(),<>!?:])/.exec(s.slice(i));
      if (op) { out.push({t: "op", v: op[0]}); i += op[0].length; continue; }
      throw new Error(`Unexpected character "${c}" in "${s}"`);
    }
    return out;
  }
  // Pratt parser producing closures. ids collects the variable names used.
  function compile(src) {
    if (typeof src === "number") { const v = src; const f = () => v; f.ids = []; return f; }
    const toks = tokenize(String(src)); let p = 0; const ids = new Set();
    const peek = () => toks[p], next = () => toks[p++];
    const expect = v => { const t = next(); if (!t || t.v !== v) throw new Error(`Expected "${v}" in "${src}"`); };
    const BP = {"?": 1, "||": 2, "&&": 3, "==": 4, "!=": 4, "<": 5, ">": 5, "<=": 5, ">=": 5, "+": 6, "-": 6, "*": 7, "/": 7, "%": 7, "^": 9};
    function nud(t) {
      if (!t) throw new Error(`Unexpected end of "${src}"`);
      if (t.t === "n") { const v = t.v; return () => v; }
      if (t.t === "id") {
        const name = t.v;
        if (peek() && peek().v === "(") {
          next(); const args = [];
          if (peek() && peek().v !== ")") { do { args.push(expr(0)); } while (peek() && peek().v === "," && next()); }
          expect(")");
          if (name === "if") { if (args.length !== 3) throw new Error(`if() needs 3 arguments in "${src}"`); const [c, a, b] = args; return e => (c(e) ? a(e) : b(e)); }
          const f = FN[name]; if (!f) throw new Error(`Unknown function ${name}() in "${src}"`);
          return e => f(...args.map(a => a(e)));
        }
        if (name in CONST && name !== "e") { const v = CONST[name]; return () => v; }
        ids.add(name);
        if (name === "e") return env => (env.e !== undefined ? env.e : Math.E);
        return env => env[name];
      }
      if (t.v === "(") { const a = expr(0); expect(")"); return a; }
      if (t.v === "-") { const a = expr(8); return e => -a(e); }
      if (t.v === "+") return expr(8);
      if (t.v === "!") { const a = expr(8); return e => (a(e) ? 0 : 1); }
      throw new Error(`Unexpected "${t.v}" in "${src}"`);
    }
    function expr(rbp) {
      let left = nud(next());
      while (peek() && peek().t === "op" && (BP[peek().v] || 0) > rbp) {
        const op = next().v, l = left;
        if (op === "?") { const a = expr(0); expect(":"); const b = expr(0); left = e => (l(e) ? a(e) : b(e)); continue; }
        const r = expr(op === "^" ? BP[op] - 1 : BP[op]);
        left = ({"+": e => l(e) + r(e), "-": e => l(e) - r(e), "*": e => l(e) * r(e), "/": e => l(e) / r(e), "%": e => l(e) % r(e), "^": e => Math.pow(l(e), r(e)),
          "<": e => +(l(e) < r(e)), ">": e => +(l(e) > r(e)), "<=": e => +(l(e) <= r(e)), ">=": e => +(l(e) >= r(e)), "==": e => +(Math.abs(l(e) - r(e)) < 1e-12),
          "!=": e => +(Math.abs(l(e) - r(e)) >= 1e-12), "&&": e => +(l(e) && r(e)), "||": e => +(l(e) || r(e))})[op];
      }
      return left;
    }
    const f = expr(0); if (p < toks.length) throw new Error(`Unexpected "${toks[p].v}" in "${src}"`);
    f.ids = [...ids]; f.src = String(src); return f;
  }
  // Text with {expr} or {expr:digits} placeholders.
  function template(s) {
    const parts = []; let last = 0; const re = /\{([^{}:]+)(?::(\d))?\}/g; let m;
    while ((m = re.exec(s))) { parts.push(s.slice(last, m.index)); parts.push({f: compile(m[1]), d: m[2] === undefined ? null : +m[2]}); last = re.lastIndex; }
    parts.push(s.slice(last));
    const fn = env => parts.map(x => (typeof x === "string" ? x : fmt(x.f(env), x.d))).join("");
    fn.ids = parts.filter(x => typeof x !== "string").flatMap(x => x.f.ids); return fn;
  }
  function fmt(v, d) {
    if (typeof v !== "number" || !Number.isFinite(v)) return v === Infinity ? "∞" : v === -Infinity ? "−∞" : "–";
    if (d !== null && d !== undefined) return v.toFixed(d).replace("-", "−");
    const a = Math.abs(v);
    if (a !== 0 && (a >= 1e5 || a < 1e-3)) { const [m, x] = v.toExponential(2).split("e"); return `${m.replace("-", "−")} × 10^${+x}`; }
    return (+v.toPrecision(4)).toString().replace("-", "−");
  }

  /* ---------------- pure model ---------------- */
  // spec: params[{id,value}], defs[[id,expr]], state{mode:"ode"|"map", vars[{id,init}], rate{} | next{}, dt, stop}, time{max,loop}
  function Model(spec) {
    const m = this; m.spec = spec;
    m.params = {}; (spec.params || []).forEach(p => { m.params[p.id] = p.value ?? p.min ?? 0; });
    (spec.toggles || []).forEach(p => { m.params[p.id] = p.value ? 1 : 0; });
    (spec.choices || []).forEach(p => { m.params[p.id] = p.value ?? 0; });
    m.defs = (spec.defs || []).map(([id, src]) => [id, compile(src)]);
    const st = spec.state || null; m.st = st;
    if (st) {
      m.vars = st.vars.map(v => ({id: v.id, init: compile(v.init ?? 0)}));
      const table = st.mode === "map" ? st.next : st.rate;
      m.upd = m.vars.map(v => compile(table[v.id] ?? (st.mode === "map" ? v.id : 0)));
      m.stop = st.stop ? compile(st.stop) : null;
      m.dt = st.dt || (st.mode === "map" ? 1 : 0.01);
    }
    m.reset();
  }
  Model.prototype.env = function (extra) {
    const e = Object.assign({}, this.params, {t: this.t}, this.y || {}, extra || {});
    for (const [id, f] of this.defs) e[id] = f(e);
    return e;
  };
  Model.prototype.reset = function () {
    this.t = 0; this.done = false; this.steps = 0;
    if (this.st) { const e = this.env(); this.y = {}; for (const v of this.vars) this.y[v.id] = v.init(e); }
    this.history = []; this.record();
  };
  Model.prototype.record = function () { this.history.push(this.env()); if (this.history.length > 6000) this.history = this.history.filter((_, i) => i % 2 === 0); };
  Model.prototype.deriv = function (y, t) { const e = this.env(Object.assign({t}, y)); const d = {}; this.vars.forEach((v, i) => { d[v.id] = this.upd[i](e); }); return d; };
  Model.prototype.step = function () {
    if (!this.st || this.done) { this.t += this.dt || 0.01; return; }
    const y = this.y, h = this.dt;
    if (this.st.mode === "map") {
      const e = this.env(); const n = {}; this.vars.forEach((v, i) => { n[v.id] = this.upd[i](e); }); this.y = n; this.t += h;
    } else {
      const add = (a, b, s) => { const r = {}; for (const k in a) r[k] = a[k] + s * b[k]; return r; };
      const k1 = this.deriv(y, this.t), k2 = this.deriv(add(y, k1, h / 2), this.t + h / 2), k3 = this.deriv(add(y, k2, h / 2), this.t + h / 2), k4 = this.deriv(add(y, k3, h), this.t + h);
      const n = {}; for (const k in y) n[k] = y[k] + h / 6 * (k1[k] + 2 * k2[k] + 2 * k3[k] + k4[k]);
      this.y = n; this.t += h;
    }
    this.steps++;
    if (this.stop && this.stop(this.env())) this.done = true;
    if (this.spec.time && this.spec.time.max && this.t >= this.spec.time.max - 1e-9) this.done = true;
    const every = this.st.record || 1; if (this.steps % every === 0 || this.done) this.record();
  };
  Model.prototype.run = function (simSeconds) { const n = Math.min(5000, Math.ceil(simSeconds / this.dt - 1e-9)); for (let i = 0; i < n && !this.done; i++) this.step(); };

  // Static check of a sim spec (used by tools/validate-sims.mjs): every identifier must be known.
  function check(spec) {
    const errs = [], known = new Set(["t", "x", "s", "i"]);
    (spec.params || []).forEach(p => { known.add(p.id); if (!(p.min < p.max)) errs.push(`param ${p.id}: min must be below max`); if (p.value < p.min || p.value > p.max) errs.push(`param ${p.id}: value outside range`); });
    (spec.toggles || []).forEach(p => known.add(p.id)); (spec.choices || []).forEach(p => known.add(p.id));
    if (spec.state) spec.state.vars.forEach(v => known.add(v.id));
    (spec.defs || []).forEach(d => known.add(d[0]));
    const use = (src, where, extra = []) => { try { const f = typeof src === "string" && src.includes("{") ? template(src) : compile(src); f.ids.forEach(id => { if (!known.has(id) && !extra.includes(id)) errs.push(`${where}: unknown name "${id}" in "${src}"`); }); } catch (e) { errs.push(`${where}: ${e.message}`); } };
    (spec.defs || []).forEach(([id, s]) => use(s, `def ${id}`));
    if (spec.state) { const st = spec.state; if (!["ode", "map"].includes(st.mode)) errs.push("state.mode must be ode or map"); st.vars.forEach(v => { use(v.init ?? 0, `init ${v.id}`); const tb = st.mode === "map" ? st.next : st.rate; if (!tb || tb[v.id] === undefined) errs.push(`state: no ${st.mode === "map" ? "next" : "rate"} for ${v.id}`); else use(tb[v.id], `${st.mode} ${v.id}`); }); if (st.stop) use(st.stop, "stop"); }
    const sc = spec.scene; if (sc) { (sc.items || []).forEach((it, k) => { for (const key of ["x", "y", "x1", "y1", "x2", "y2", "r", "w", "h", "dx", "dy", "show", "angle"]) if (it[key] !== undefined) use(it[key], `scene item ${k} ${key}`, it.shape === "path" ? ["s"] : []); if (it.text && String(it.text).includes("{")) use(it.text, `scene item ${k} text`); /* plain labels are fixed text */ }); }
    (spec.plots || []).forEach((pl, k) => (pl.curves || []).forEach((c, j) => { for (const key of ["x", "y", "show"]) if (c[key] !== undefined) use(c[key], `plot ${k} curve ${j} ${key}`); }));
    (spec.readouts || []).forEach((r, k) => use(r.expr, `readout ${k}`));
    if (!errs.length) {
      try { const m = new Model(spec); const T = Math.min(spec.time?.max || 5, 60); if (spec.state) m.run(T); const e = m.env(); (spec.readouts || []).forEach((r, k) => { const v = compile(r.expr)(e); if (typeof v !== "number") errs.push(`readout ${k} is not a number`); });
        if (spec.state) for (const k in m.y) if (!Number.isFinite(m.y[k])) errs.push(`state ${k} became ${m.y[k]} by t=${m.t.toFixed(2)}`);
      } catch (e) { errs.push("run: " + e.message); }
    }
    return errs;
  }

  /* ---------------- SVG helpers (browser only) ---------------- */
  const NS = "http://www.w3.org/2000/svg";
  const el = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; };
  const h = (tag, cls, parent, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt !== undefined) e.textContent = txt; if (parent) parent.appendChild(e); return e; };
  function niceTicks(a, b, n = 5) {
    const span = b - a; if (!(span > 0)) return [a];
    const raw = span / n, mag = Math.pow(10, Math.floor(Math.log10(raw))), f = raw / mag, st = (f < 1.5 ? 1 : f < 3 ? 2 : f < 7 ? 5 : 10) * mag;
    const out = []; for (let v = Math.ceil(a / st) * st; v <= b + st * 1e-9; v += st) out.push(Math.abs(v) < st * 1e-9 ? 0 : v); return out;
  }
  const tick = v => (Math.abs(v) >= 1e4 || (Math.abs(v) < 1e-2 && v !== 0) ? v.toExponential(0) : (+v.toPrecision(3)).toString()).replace("-", "−");
  // A frame maps world coordinates to SVG pixels. y points up.
  function Frame(svg, box, W, H, pad, equal) {
    const [x0, x1, y0, y1] = box; let sx = (W - pad[1] - pad[3]) / (x1 - x0), sy = (H - pad[0] - pad[2]) / (y1 - y0);
    let ox = pad[3], oy = pad[0];
    if (equal) { const s = Math.min(sx, sy); ox += ((W - pad[1] - pad[3]) - s * (x1 - x0)) / 2; oy += ((H - pad[0] - pad[2]) - s * (y1 - y0)) / 2; sx = sy = s; }
    return {X: x => ox + (x - x0) * sx, Y: y => oy + (y1 - y) * sy, sx, sy, box, inv: (px, py) => [x0 + (px - ox) / sx, y1 - (py - oy) / sy]};
  }
  function axes(g, F, opts) {
    const [x0, x1, y0, y1] = F.box;
    if (opts.grid !== false) {
      niceTicks(x0, x1).forEach(v => { el("line", {x1: F.X(v), x2: F.X(v), y1: F.Y(y0), y2: F.Y(y1), class: "sim-grid"}, g); if (opts.ticks !== false) el("text", {x: F.X(v), y: F.Y(y0) + 14, class: "sim-tick", "text-anchor": "middle"}, g).textContent = tick(v); });
      niceTicks(y0, y1).forEach(v => { el("line", {x1: F.X(x0), x2: F.X(x1), y1: F.Y(v), y2: F.Y(v), class: "sim-grid"}, g); if (opts.ticks !== false) el("text", {x: F.X(x0) - 5, y: F.Y(v) + 4, class: "sim-tick", "text-anchor": "end"}, g).textContent = tick(v); });
    }
    if (x0 <= 0 && x1 >= 0) el("line", {x1: F.X(0), x2: F.X(0), y1: F.Y(y0), y2: F.Y(y1), class: "sim-axis"}, g);
    if (y0 <= 0 && y1 >= 0) el("line", {x1: F.X(x0), x2: F.X(x1), y1: F.Y(0), y2: F.Y(0), class: "sim-axis"}, g);
    el("rect", {x: F.X(x0), y: F.Y(y1), width: F.X(x1) - F.X(x0), height: F.Y(y0) - F.Y(y1), class: "sim-frame"}, g);
    if (opts.xlabel) el("text", {x: (F.X(x0) + F.X(x1)) / 2, y: F.Y(y0) + 30, class: "sim-axlabel", "text-anchor": "middle"}, g).textContent = opts.xlabel;
    if (opts.ylabel) el("text", {x: 12, y: (F.Y(y0) + F.Y(y1)) / 2, class: "sim-axlabel", "text-anchor": "middle", transform: `rotate(-90 12 ${(F.Y(y0) + F.Y(y1)) / 2})`}, g).textContent = opts.ylabel;
  }
  const COLORS = 6;
  const cls = (c, i) => "sim-c" + ((c ?? i) % COLORS + COLORS) % COLORS;
  const poly = pts => pts.map((p, i) => (i && pts[i - 1] ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join("");
  function pathFromSamples(F, xs, ys) { const pts = []; for (let i = 0; i < xs.length; i++) { const x = xs[i], y = ys[i]; pts.push(Number.isFinite(x) && Number.isFinite(y) && Math.abs(y) < 1e9 ? [F.X(x), F.Y(Math.max(F.box[2] - (F.box[3] - F.box[2]) * 2, Math.min(F.box[3] + (F.box[3] - F.box[2]) * 2, y)))] : null); } return pts.map((p, i) => (p ? (i && pts[i - 1] ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1) : "")).join(""); }

  /* ---------------- the "sim" widget ---------------- */
  function simWidget(stage, b) {
    let m; try { m = new Model(b); } catch (e) { stage.textContent = "This simulation could not start: " + e.message; return; }
    const wrap = h("div", "sim", stage);
    const top = h("div", "sim-views", wrap);
    const ctrl = h("div", "sim-ctrl", wrap);
    const read = h("div", "sim-read", wrap);
    const C = x => (x === undefined ? null : typeof x === "string" ? compile(x) : compile(x));
    const dyn = (v, d) => (v === undefined ? () => d : typeof v === "number" ? () => v : compile(v));
    // scene
    let scene = null;
    if (b.scene) {
      const sc = b.scene, W = 560, H = sc.height || 320, svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg", role: "img", "aria-label": b.caption || "Simulation"}, top);
      const F = Frame(svg, [sc.xmin ?? -10, sc.xmax ?? 10, sc.ymin ?? -10, sc.ymax ?? 10], W, H, sc.axes === false ? [8, 8, 8, 8] : [10, 10, 36, 44], sc.equal !== false);
      const bg = el("g", {}, svg); if (sc.axes !== false) axes(bg, F, sc); const fg = el("g", {}, svg);
      const items = (sc.items || []).map((it, i) => {
        const o = {it, show: it.show ? C(it.show) : null, c: cls(it.color, i)}; ["x", "y", "x1", "y1", "x2", "y2", "r", "w", "h", "dx", "dy", "angle"].forEach(k => { if (it[k] !== undefined) o[k] = dyn(it[k]); });
        if (it.text) o.text = template(it.text);
        if (it.shape === "trail") o.pts = [];
        o.node = el(it.shape === "circle" ? "circle" : it.shape === "text" ? "text" : it.shape === "rect" ? "polygon" : "path", {class: `sim-${it.shape} ${o.c}${it.fill === false ? " sim-hollow" : ""}`}, fg);
        if (it.shape === "text") { o.node.setAttribute("text-anchor", it.anchor || "middle"); }
        return o;
      });
      scene = {F, items, svg, drawItem(e) {
        for (const o of items) {
          const it = o.it, nd = o.node; if (o.show && !o.show(e)) { nd.style.display = "none"; continue; } nd.style.display = "";
          if (it.shape === "circle") { nd.setAttribute("cx", F.X(o.x(e))); nd.setAttribute("cy", F.Y(o.y(e))); nd.setAttribute("r", it.px ? o.r(e) : Math.max(1.5, o.r(e) * F.sx)); }
          else if (it.shape === "text") { nd.setAttribute("x", F.X(o.x(e))); nd.setAttribute("y", F.Y(o.y(e))); nd.textContent = o.text(e); }
          else if (it.shape === "line") nd.setAttribute("d", `M${F.X(o.x1(e))} ${F.Y(o.y1(e))}L${F.X(o.x2(e))} ${F.Y(o.y2(e))}`);
          else if (it.shape === "rect") { const x = o.x(e), y = o.y(e), w = o.w(e), hh = o.h(e), a = o.angle ? o.angle(e) * Math.PI / 180 : 0, cx = x + w / 2, cy = y + hh / 2;
            const pts = [[x, y], [x + w, y], [x + w, y + hh], [x, y + hh]].map(([px, py]) => [cx + (px - cx) * Math.cos(a) - (py - cy) * Math.sin(a), cy + (px - cx) * Math.sin(a) + (py - cy) * Math.cos(a)]);
            nd.setAttribute("points", pts.map(p => F.X(p[0]) + "," + F.Y(p[1])).join(" ")); }
          else if (it.shape === "arrow") { const x = o.x(e), y = o.y(e), dx = o.dx(e) * (it.scale || 1), dy = o.dy(e) * (it.scale || 1), X1 = F.X(x), Y1 = F.Y(y), X2 = F.X(x + dx), Y2 = F.Y(y + dy), L = Math.hypot(X2 - X1, Y2 - Y1);
            if (L < 2) { nd.setAttribute("d", ""); continue; } const ux = (X2 - X1) / L, uy = (Y2 - Y1) / L, hl = Math.min(10, L / 2);
            nd.setAttribute("d", `M${X1} ${Y1}L${X2} ${Y2}M${X2} ${Y2}L${X2 - hl * ux + hl * 0.5 * uy} ${Y2 - hl * uy - hl * 0.5 * ux}M${X2} ${Y2}L${X2 - hl * ux - hl * 0.5 * uy} ${Y2 - hl * uy + hl * 0.5 * ux}`); }
          else if (it.shape === "spring") { const x1 = F.X(o.x1(e)), y1 = F.Y(o.y1(e)), x2 = F.X(o.x2(e)), y2 = F.Y(o.y2(e)), n = it.coils || 10, wd = it.width || 8, L = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / L, uy = (y2 - y1) / L; let d = `M${x1} ${y1}`;
            for (let k = 1; k < 2 * n; k++) { const f = 0.1 + 0.8 * k / (2 * n), s = k % 2 ? wd : -wd; d += `L${x1 + ux * L * f - uy * s} ${y1 + uy * L * f + ux * s}`; } nd.setAttribute("d", d + `L${x2} ${y2}`); }
          else if (it.shape === "trail") { o.pts.push([o.x(e), o.y(e)]); if (o.pts.length > (it.max || 800)) o.pts.shift(); nd.setAttribute("d", poly(o.pts.map(p => [F.X(p[0]), F.Y(p[1])]))); }
          else if (it.shape === "path") { const n = it.samples || 200, s0 = it.smin ?? 0, s1 = it.smax ?? 1, fx = C(it.x), fy = C(it.y), xs = [], ys = []; for (let k = 0; k <= n; k++) { const s = s0 + (s1 - s0) * k / n, ee = Object.assign({}, e, {s}); xs.push(fx(ee)); ys.push(fy(ee)); } nd.setAttribute("d", pathFromSamples(F, xs, ys)); }
        }
      }, clearTrails() { items.forEach(o => { if (o.pts) o.pts.length = 0; }); }};
    }
    // plots
    const plots = (b.plots || []).map((pl, pi) => {
      const W = 560, H = pl.height || 240, svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg sim-plot", role: "img", "aria-label": pl.title || "Graph"}, top);
      if (pl.title) el("text", {x: W / 2, y: 14, class: "sim-title", "text-anchor": "middle"}, svg).textContent = pl.title;
      const box = [pl.xmin ?? 0, pl.xmax ?? 10, pl.ymin ?? -1, pl.ymax ?? 1], F = Frame(svg, box, W, H, [pl.title ? 22 : 10, 12, 38, 52], !!pl.equal);
      const g = el("g", {}, svg); axes(g, F, pl); const fg = el("g", {}, svg);
      const curves = (pl.curves || []).map((c, i) => ({c, kind: c.kind || "function", cl: cls(c.color, i), fx: c.x !== undefined ? C(c.x) : null, fy: c.y !== undefined ? C(c.y) : null, show: c.show ? C(c.show) : null, node: el(c.kind === "marker" ? "circle" : "path", {class: `sim-curve ${cls(c.color, i)}${c.dash ? " sim-dash" : ""}${c.kind === "bars" ? " sim-bars" : ""}`}, fg)}));
      const legend = (pl.curves || []).filter(c => c.label); if (legend.length) { let lx = F.X(box[0]) + 8; legend.forEach((c) => { const i = pl.curves.indexOf(c); el("rect", {x: lx, y: F.Y(box[3]) + 6, width: 12, height: 4, class: "sim-key " + cls(c.color, i)}, svg); const t = el("text", {x: lx + 16, y: F.Y(box[3]) + 12, class: "sim-legend"}, svg); t.textContent = c.label; lx += 26 + c.label.length * 6.5; }); }
      return {pl, F, curves, draw(e, hist) {
        for (const q of curves) {
          const c = q.c, nd = q.node; if (q.show && !q.show(e)) { nd.style.display = "none"; continue; } nd.style.display = "";
          if (q.kind === "function") { const n = pl.samples || 300, xs = [], ys = []; for (let k = 0; k <= n; k++) { const x = box[0] + (box[1] - box[0]) * k / n; xs.push(x); ys.push(q.fy(Object.assign({}, e, {x}))); } nd.setAttribute("d", pathFromSamples(F, xs, ys)); }
          else if (q.kind === "param") { const n = c.samples || 300, s0 = c.smin ?? 0, s1 = c.smax ?? 1, xs = [], ys = []; for (let k = 0; k <= n; k++) { const ee = Object.assign({}, e, {s: s0 + (s1 - s0) * k / n}); xs.push(q.fx(ee)); ys.push(q.fy(ee)); } nd.setAttribute("d", pathFromSamples(F, xs, ys)); }
          else if (q.kind === "trace") { nd.setAttribute("d", pathFromSamples(F, hist.map(r => q.fx(r)), hist.map(r => q.fy(r)))); }
          else if (q.kind === "marker") { nd.setAttribute("cx", F.X(q.fx(e))); nd.setAttribute("cy", F.Y(q.fy(e))); nd.setAttribute("r", 5); }
          else if (q.kind === "points") { nd.setAttribute("d", (c.data || []).map(([x, y]) => `M${F.X(x) - 3} ${F.Y(y)}a3 3 0 1 0 6 0a3 3 0 1 0 -6 0`).join("")); }
          else if (q.kind === "bars") { const data = c.data || [], bw = (F.X(box[1]) - F.X(box[0])) / Math.max(1, data.length) * 0.7; nd.setAttribute("d", data.map(([x, y]) => `M${F.X(x) - bw / 2} ${F.Y(0)}H${F.X(x) + bw / 2}V${F.Y(y)}H${F.X(x) - bw / 2}Z`).join("")); }
        }
      }};
    });
    // controls
    const inputs = [];
    (b.params || []).forEach(p => {
      const row = h("label", "sim-slider", ctrl); h("span", "sim-sl-name", row, p.label || p.id);
      const inp = h("input", "", row); Object.assign(inp, {type: "range", min: p.min, max: p.max, step: p.step || (p.max - p.min) / 100, value: m.params[p.id]}); inp.setAttribute("aria-label", p.label || p.id);
      const val = h("span", "sim-sl-val", row);
      const show = () => { val.textContent = fmt(+inp.value, p.digits ?? null) + (p.unit ? " " + p.unit : ""); };
      inp.addEventListener("input", () => { m.params[p.id] = +inp.value; show(); changed(p.live); }); show(); inputs.push(inp);
    });
    (b.toggles || []).forEach(p => { const row = h("label", "sim-toggle", ctrl); const inp = h("input", "", row); inp.type = "checkbox"; inp.checked = !!p.value; h("span", "", row, " " + (p.label || p.id)); inp.addEventListener("change", () => { m.params[p.id] = inp.checked ? 1 : 0; changed(p.live); }); });
    (b.choices || []).forEach(p => { const row = h("label", "sim-choice", ctrl); h("span", "sim-sl-name", row, p.label || p.id); const s = h("select", "", row); p.options.forEach((o, i) => { const opt = h("option", "", s, o); opt.value = i; }); s.value = m.params[p.id]; s.addEventListener("change", () => { m.params[p.id] = +s.value; changed(p.live); }); });
    const animated = !!(b.state || b.time);
    let playing = false, raf = 0, last = 0;
    const btns = h("div", "sim-btns", ctrl);
    const playB = animated ? h("button", "btn small", btns, "▶ Play") : null, resetB = animated ? h("button", "btn small quiet", btns, "↺ Reset") : null;
    const tOut = animated ? h("span", "sim-time", btns) : null;
    if (playB) { playB.type = "button"; resetB.type = "button"; playB.onclick = () => (playing ? pause() : play()); resetB.onclick = () => { pause(); m.reset(); scene && scene.clearTrails(); draw(); }; }
    const R = (b.readouts || []).map(r => ({r, f: compile(r.expr), node: h("div", "sim-ro", read)}));
    function draw() {
      const e = m.env(); if (scene) scene.drawItem(e); plots.forEach(p => p.draw(e, m.history));
      R.forEach(q => { q.node.innerHTML = ""; h("span", "sim-ro-l", q.node, (q.r.label || q.r.expr) + ": "); h("b", "", q.node, fmt(q.f(e), q.r.digits ?? null) + (q.r.unit ? " " + q.r.unit : "")); });
      if (tOut) tOut.textContent = b.state && b.state.mode === "map" ? `${b.time?.label || "step"} ${Math.round(m.t / (m.dt || 1))}` : `t = ${m.t.toFixed(2)} ${b.time?.unit || "s"}`;
    }
    function changed(live) { if (animated && !live) { m.reset(); scene && scene.clearTrails(); } draw(); }
    function frame(ts) {
      if (!playing) return; const dtReal = Math.min(0.05, (ts - (last || ts)) / 1000); last = ts;
      const speed = b.time?.speed ?? 1;
      if (b.state && b.state.mode === "map") { m._acc = (m._acc || 0) + dtReal * (b.time?.rate || 8); while (m._acc >= 1 && !m.done) { m.step(); m._acc -= 1; } }
      else if (b.state) m.run(dtReal * speed);
      else { m.t += dtReal * speed; if (b.time && b.time.max && m.t >= b.time.max) { if (b.time.loop) m.t = 0; else m.done = true; } m.history.push(m.env()); if (m.history.length > 3000) m.history.shift(); }
      if (m.done && b.time && b.time.loop) { m.reset(); scene && scene.clearTrails(); }
      draw(); if (m.done) { pause(); return; } raf = requestAnimationFrame(frame);
    }
    function play() { if (m.done) { m.reset(); scene && scene.clearTrails(); } playing = true; last = 0; playB.textContent = "❚❚ Pause"; raf = requestAnimationFrame(frame); }
    function pause() { playing = false; cancelAnimationFrame(raf); if (playB) playB.textContent = "▶ Play"; }
    draw();
    if (animated && b.time && b.time.autoplay && "IntersectionObserver" in window) { const io = new IntersectionObserver(es => { es.forEach(x => { if (x.isIntersecting && !playing && !m.done) play(); else if (!x.isIntersecting && playing) pause(); }); }); io.observe(wrap); }
  }

  const API = {checkers: {sim: check}, compile, template, fmt, Model, check, FN, niceTicks, el, h, Frame, axes, cls, NS};
  root.GASim = API;
  if (typeof document !== "undefined") {
    const reg = () => { if (root.GAIX && root.GAIX.register) root.GAIX.register("sim", simWidget); };
    reg();
  }
  if (typeof module !== "undefined") module.exports = API;
})(typeof window !== "undefined" ? window : globalThis);
