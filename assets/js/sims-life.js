/* Genius Academy simulation toolkit: life sciences (IBO level).
   Widgets: punnett, translate, drift, enzyme, pedigree, membrane.
   Pure logic lives in S.life (runs in Node for tests and config checks); the widgets only draw. See docs/sims/sims-life.md. */
(function (root) {
  "use strict";
  const S = root.GASim;
  if (!S) return;
  const {el, h, fmt} = S;
  const reg = (name, fn) => { if (typeof document !== "undefined" && root.GAIX && root.GAIX.register) root.GAIX.register(name, fn); };
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; };
  const frac = (n, d) => { const g = gcd(n, d) || 1; return `${n / g}/${d / g}`; };
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const num = (v, d) => (typeof v === "number" && Number.isFinite(v) ? v : d);
  function rng(seed) { let a = (seed >>> 0) || 1; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function fail(stage, msg) { const w = h("div", "sim", stage); h("div", "sim-note", w, msg); }
  function pathXY(F, xs, ys) { let d = "", pen = false; for (let i = 0; i < xs.length; i++) { const x = xs[i], y = ys[i]; if (!Number.isFinite(x) || !Number.isFinite(y)) { pen = false; continue; } const Y = clamp(F.Y(y), -2000, 4000); d += (pen ? "L" : "M") + F.X(x).toFixed(1) + " " + Y.toFixed(1); pen = true; } return d; }
  function plotBox(parent, o) {
    const W = o.W || 560, H = o.H || 260, svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg sim-plot", role: "img", "aria-label": o.title || "Graph"}, parent);
    if (o.title) el("text", {x: W / 2, y: 15, class: "sim-title", "text-anchor": "middle"}, svg).textContent = o.title;
    const F = S.Frame(svg, o.box, W, H, [o.title ? 24 : 10, 14, 40, 56], false); const g = el("g", {}, svg); S.axes(g, F, o); const fg = el("g", {}, svg);
    return {svg, F, g, fg, W, H};
  }
  function legend(svg, F, items) { let lx = F.X(F.box[0]) + 8; const y = F.Y(F.box[3]) + 8; items.forEach(([label, c, dash]) => { el("line", {x1: lx, x2: lx + 16, y1: y, y2: y, class: `sim-curve ${c}${dash ? " sim-dash" : ""}`}, svg); el("text", {x: lx + 20, y: y + 4, class: "sim-legend"}, svg).textContent = label; lx += 30 + label.length * 6.6; }); }
  function slider(parent, label, min, max, step, value, unit, onInput, digits) {
    const row = h("label", "sim-slider", parent); h("span", "sim-sl-name", row, label);
    const inp = h("input", "", row); Object.assign(inp, {type: "range", min, max, step, value}); inp.setAttribute("aria-label", label);
    const val = h("span", "sim-sl-val", row); const show = () => { val.textContent = fmt(+inp.value, digits ?? null) + (unit ? " " + unit : ""); };
    inp.addEventListener("input", () => { show(); onInput(+inp.value); }); show(); return inp;
  }
  function button(parent, text, onClick, cls) { const b = h("button", cls || "btn small", parent, text); b.type = "button"; b.addEventListener("click", onClick); return b; }
  function readout(parent, label, value) { const d = h("div", "sim-ro", parent); h("span", "sim-ro-l", d, label + ": "); h("b", "", d, value); return d; }

  /* ======================= 1. Punnett squares ======================= */
  const DOMS = ["complete", "incomplete", "codominant"];
  const isUp = c => c === c.toUpperCase() && c !== c.toLowerCase();
  const sortPair = (a, b) => [a, b].sort((x, y) => (isUp(x) === isUp(y) ? (x < y ? -1 : x > y ? 1 : 0) : isUp(x) ? -1 : 1));
  function normGenes(genes) {
    if (!Array.isArray(genes) || !genes.length) throw new Error("genes must be a non-empty array");
    if (genes.length > 3) throw new Error("at most three genes");
    const seen = new Set();
    return genes.map((g, i) => {
      const L = String(g.letter || "").trim();
      if (!/^[A-Za-z]$/.test(L)) throw new Error(`gene ${i + 1}: letter must be one letter`);
      if (seen.has(L.toUpperCase())) throw new Error(`gene ${i + 1}: letter ${L} used twice`); seen.add(L.toUpperCase());
      const dom = g.dominance || "complete"; if (!DOMS.includes(dom)) throw new Error(`gene ${L}: dominance must be complete, incomplete or codominant`);
      const tr = g.traits || [L.toUpperCase() + " phenotype", L.toLowerCase() + " phenotype"];
      if (!Array.isArray(tr) || tr.length < 2 || tr.some(t => typeof t !== "string")) throw new Error(`gene ${L}: traits must list at least two phenotype names`);
      return {letter: L.toUpperCase(), dom, traits: tr};
    });
  }
  // Autosomal genotype "AaBb" or haplotype form "AB/ab". Returns {pairs:[[x,y],..], haps:null|[[..],[..]]}.
  function parseAuto(str, genes) {
    const s = String(str || "").replace(/\s+/g, "");
    if (!s) throw new Error("empty genotype");
    const idx = c => genes.findIndex(g => g.letter === c.toUpperCase());
    if (s.includes("/")) {
      const parts = s.split("/"); if (parts.length !== 2) throw new Error(`"${s}": use one slash, e.g. AB/ab`);
      const haps = parts.map(p => { if (p.length !== genes.length) throw new Error(`"${s}": each chromosome needs ${genes.length} alleles`); return genes.map((g, k) => { const c = p[k]; if (idx(c) !== k) throw new Error(`"${s}": allele ${c} is not gene ${g.letter} (write alleles in gene order)`); return c; }); });
      return {pairs: genes.map((_, k) => sortPair(haps[0][k], haps[1][k])), haps};
    }
    const pairs = genes.map(() => []);
    for (const c of s) { const k = idx(c); if (k < 0) throw new Error(`"${s}": "${c}" is not one of the gene letters ${genes.map(g => g.letter).join(", ")}`); pairs[k].push(c); }
    pairs.forEach((p, k) => { if (p.length !== 2) throw new Error(`"${s}": gene ${genes[k].letter} needs exactly 2 alleles, found ${p.length}`); });
    return {pairs: pairs.map(p => sortPair(p[0], p[1])), haps: null};
  }
  // X-linked: "XAXa" (female) or "XaY" (male).
  function parseX(str, gene) {
    const s = String(str || "").replace(/\s+/g, ""); const toks = []; let i = 0;
    while (i < s.length) {
      if (s[i] === "Y") { toks.push("Y"); i++; continue; }
      if (s[i] === "X" && i + 1 < s.length) { const c = s[i + 1]; if (c.toUpperCase() !== gene.letter) throw new Error(`"${s}": allele ${c} is not gene ${gene.letter}`); toks.push("X" + c); i += 2; continue; }
      throw new Error(`"${s}": write X-linked genotypes like XAXa or XaY`);
    }
    const xs = toks.filter(t => t !== "Y"), ys = toks.length - xs.length;
    if (xs.length === 2 && ys === 0) return {sex: "f", alleles: sortPair(xs[0][1], xs[1][1])};
    if (xs.length === 1 && ys === 1) return {sex: "m", alleles: [xs[0][1]]};
    throw new Error(`"${s}": a female has two X (XAXa), a male one X and one Y (XaY)`);
  }
  function genePhen(gene, pair) {
    const [t0, t1] = gene.traits;
    if (pair.length === 1) return isUp(pair[0]) ? t0 : t1;
    const nUp = pair.filter(isUp).length;
    if (nUp === 2) return t0; if (nUp === 0) return t1;
    return gene.dom === "complete" ? t0 : gene.traits[2] || (gene.dom === "incomplete" ? "intermediate" : `${t0} + ${t1}`);
  }
  // Sort order: dominant / homozygous-dominant classes first (gives the textbook 9:3:3:1 and 1:2:1 orders).
  const upRank = pair => (pair.length === 1 ? (isUp(pair[0]) ? 0 : 2) : 2 - pair.filter(isUp).length);
  function phenRank(gene, pair) { if (pair.length === 1) return isUp(pair[0]) ? 0 : 2; const u = pair.filter(isUp).length; return u === 2 ? 0 : u === 0 ? 2 : gene.dom === "complete" ? 0 : 1; }
  function gametesOf(parsed, genes, linkage) {
    const map = new Map(), add = (alls, w) => { const k = alls.join(""); map.set(k, (map.get(k) || 0) + w); };
    if (linkage && genes.length === 2) {
      const r = linkage.rf; let haps = parsed.haps;
      if (!haps) { const [p, q] = parsed.pairs; const het = p[0] !== p[1] && q[0] !== q[1]; haps = het && linkage.phase === "repulsion" ? [[p[0], q[1]], [p[1], q[0]]] : [[p[0], q[0]], [p[1], q[1]]]; }
      add(haps[0], (1 - r) / 2); add(haps[1], (1 - r) / 2); add([haps[0][0], haps[1][1]], r / 2); add([haps[1][0], haps[0][1]], r / 2);
    } else {
      let list = [[]]; parsed.pairs.forEach(p => { list = list.flatMap(g => [g.concat(p[0]), g.concat(p[1])]); }); list.forEach(g => add(g, 1));
    }
    return [...map].filter(([, w]) => w > 1e-12).map(([g, w]) => ({g, w}));
  }
  // Main pure function. cfg = {p1, p2, genes, sexLinked, linkage:{rf, phase}}.
  function cross(cfg) {
    const genes = normGenes(cfg.genes), linked = !!cfg.linkage;
    if (cfg.sexLinked && genes.length !== 1) throw new Error("sexLinked crosses use exactly one gene");
    if (linked) { if (genes.length !== 2 || cfg.sexLinked) throw new Error("linkage needs exactly two autosomal genes"); const rf = cfg.linkage.rf; if (!(typeof rf === "number" && rf >= 0 && rf <= 0.5)) throw new Error("linkage.rf must be a number from 0 to 0.5"); if (cfg.linkage.phase && !["coupling", "repulsion"].includes(cfg.linkage.phase)) throw new Error("linkage.phase must be coupling or repulsion"); }
    let G1, G2, combine, label;
    if (cfg.sexLinked) {
      const g = genes[0], a = parseX(cfg.p1, g), b = parseX(cfg.p2, g);
      if (a.sex === b.sex) throw new Error("an X-linked cross needs one female (XAXa) and one male (XaY)");
      const gam = p => { const m = new Map(); p.alleles.forEach(x => m.set("X" + x, (m.get("X" + x) || 0) + 1)); if (p.sex === "m") m.set("Y", 1); return [...m].map(([k, w]) => ({g: k, w})); };
      G1 = gam(a); G2 = gam(b);
      combine = (x, y) => { const xs = [x, y].filter(t => t !== "Y").map(t => t[1]); if (xs.length === 1) { return {key: "X" + xs[0] + "Y", sex: "m", phen: "male, " + genePhen(g, xs), pr: [1, phenRank(g, xs)], gr: [1, upRank(xs)]}; } const pr = sortPair(xs[0], xs[1]); return {key: "X" + pr[0] + "X" + pr[1], sex: "f", phen: "female, " + genePhen(g, pr), pr: [0, phenRank(g, pr)], gr: [0, upRank(pr)]}; };
    } else {
      const a = parseAuto(cfg.p1, genes), b = parseAuto(cfg.p2, genes);
      G1 = gametesOf(a, genes, linked ? cfg.linkage : null); G2 = gametesOf(b, genes, linked ? cfg.linkage : null);
      combine = (x, y) => { const pairs = genes.map((_, k) => sortPair(x[k], y[k])); return {key: pairs.map(p => p.join("")).join(""), phen: genes.map((gn, k) => genePhen(gn, pairs[k])).join(", "), pr: genes.map((gn, k) => phenRank(gn, pairs[k])), gr: pairs.map(upRank)}; };
    }
    const W1 = G1.reduce((s, g) => s + g.w, 0), W2 = G2.reduce((s, g) => s + g.w, 0), total = W1 * W2;
    const genos = new Map(), phens = new Map();
    const cells = G1.map(a => G2.map(b => { const o = combine(a.g, b.g), w = a.w * b.w; o.w = w; o.p = w / total;
      const gg = genos.get(o.key) || {key: o.key, w: 0, phen: o.phen, rank: o.gr}; gg.w += w; genos.set(o.key, gg);
      const pp = phens.get(o.phen) || {name: o.phen, w: 0, rank: o.pr}; pp.w += w; phens.set(o.phen, pp); return o; }));
    const integral = !linked;
    const finish = list => { list.sort((x, y) => { for (let k = 0; k < x.rank.length; k++) if (x.rank[k] !== y.rank[k]) return x.rank[k] - y.rank[k]; return (x.key || x.name) < (y.key || y.name) ? -1 : 1; }); const g = integral ? list.reduce((s, x) => gcd(s, Math.round(x.w)), 0) || 1 : 1;
      list.forEach(x => { x.p = x.w / total; if (integral) { x.ratio = Math.round(x.w) / g; x.frac = frac(Math.round(x.w), Math.round(total)); } else { x.ratio = null; x.frac = (100 * x.p).toFixed(1) + "%"; } }); return list; };
    const genotypes = finish([...genos.values()]), phenotypes = finish([...phens.values()]);
    phenotypes.forEach((p, i) => { p.index = i; }); const pIndex = new Map(phenotypes.map(p => [p.name, p.index]));
    cells.forEach(r => r.forEach(c => { c.pi = pIndex.get(c.phen); }));
    label = list => (integral ? list.map(x => x.ratio).join(" : ") : list.map(x => x.frac).join(" : "));
    return {genes, gam1: G1.map(g => ({g: g.g, w: g.w, p: g.w / W1})), gam2: G2.map(g => ({g: g.g, w: g.w, p: g.w / W2})), cells, genotypes, phenotypes, genotypeRatio: label(genotypes), phenotypeRatio: label(phenotypes), linked, sexLinked: !!cfg.sexLinked};
  }
  // Render "XAXa" with superscript alleles into an SVG <text> or HTML element.
  function genoParts(key, sexLinked) { if (!sexLinked) return [[key, false]]; const out = []; for (let i = 0; i < key.length; i++) { if (key[i] === "X") { out.push(["X", false]); out.push([key[i + 1], true]); i++; } else out.push([key[i], false]); } return out; }
  function svgGeno(t, key, sexLinked) { genoParts(key, sexLinked).forEach(([s, sup]) => { const sp = el("tspan", sup ? {"baseline-shift": "super", "font-size": "70%"} : {}, t); sp.textContent = s; }); }
  function htmlGeno(parent, key, sexLinked) { genoParts(key, sexLinked).forEach(([s, sup]) => { if (sup) h("sup", "", parent, s); else parent.appendChild(document.createTextNode(s)); }); }

  function punnettWidget(stage, b) {
    let cfg = {p1: b.p1, p2: b.p2, genes: b.genes, sexLinked: !!b.sexLinked, linkage: b.linkage ? Object.assign({phase: "coupling"}, b.linkage) : null};
    let res; try { res = cross(cfg); } catch (e) { fail(stage, "This Punnett square could not be built: " + e.message); return; }
    const wrap = h("div", "sim pn", stage), ctrl = h("div", "sim-ctrl", wrap), note = h("div", "sim-note pn-err", wrap); note.hidden = true;
    const view = h("div", "sim-views", wrap), lists = h("div", "pn-lists", wrap);
    if (b.editable !== false) {
      const mk = (lab, val) => { const row = h("label", "sim-choice", ctrl); h("span", "sim-sl-name", row, lab); const i = h("input", "sim-input", row); i.type = "text"; i.value = val; i.setAttribute("aria-label", lab + " genotype"); i.addEventListener("keydown", e => { if (e.key === "Enter") go(); }); return i; };
      const i1 = mk(cfg.sexLinked ? "Parent 1" : "Parent 1", cfg.p1), i2 = mk("Parent 2", cfg.p2);
      const btns = h("div", "sim-btns", ctrl); button(btns, "Cross", go);
      h("span", "sim-time", btns, cfg.sexLinked ? "Write X-linked genotypes like XAXa and XaY." : cfg.linkage ? "Write AaBb, or AB/ab to give the phase." : "Write genotypes like AaBb.");
      function go() { const c2 = Object.assign({}, cfg, {p1: i1.value.trim(), p2: i2.value.trim()}); try { res = cross(c2); cfg = c2; note.hidden = true; draw(); } catch (e) { note.hidden = false; note.textContent = "Check the genotype: " + e.message; } }
    }
    if (cfg.linkage) {
      slider(ctrl, "Recomb. freq.", 0, 0.5, 0.01, cfg.linkage.rf, "", v => { cfg.linkage.rf = v; res = cross(cfg); draw(); }, 2);
      const row = h("label", "sim-choice", ctrl); h("span", "sim-sl-name", row, "Phase (if AaBb)"); const s = h("select", "", row);
      ["coupling", "repulsion"].forEach(o => { const op = h("option", "", s, o === "coupling" ? "coupling (AB/ab)" : "repulsion (Ab/aB)"); op.value = o; }); s.value = cfg.linkage.phase || "coupling";
      s.addEventListener("change", () => { cfg.linkage.phase = s.value; res = cross(cfg); draw(); });
    }
    function draw() {
      view.innerHTML = ""; lists.innerHTML = "";
      const r = res, R = r.gam1.length, C = r.gam2.length, eq = a => a.every(g => Math.abs(g.p - a[0].p) < 1e-9), showP = r.linked || !eq(r.gam1) || !eq(r.gam2);
      const sum1 = r.gam1.reduce((s, g) => s + g.w, 0), sum2 = r.gam2.reduce((s, g) => s + g.w, 0);
      const hw = 74, hh = 34, cw = Math.min(96, Math.max(54, (560 - hw) / C)), ch = r.linked ? 52 : 44, W = hw + C * cw + 4, H = hh + R * ch + 4;
      const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg pn-svg", role: "img", "aria-label": `Punnett square for ${cfg.p1} × ${cfg.p2}`}, view);
      const ptxt = (g, sum) => (g.p === 1 ? "all" : r.linked ? `${(100 * g.p).toFixed(1)}%` : frac(Math.round(g.w), Math.round(sum)));
      el("text", {x: hw / 2, y: hh / 2 + 4, class: "pn-corner", "text-anchor": "middle"}, svg).textContent = "P1 \\ P2";
      r.gam2.forEach((g, j) => { const t = el("text", {x: hw + j * cw + cw / 2, y: hh / 2 + 2, class: "pn-gam", "text-anchor": "middle"}, svg); svgGeno(t, g.g, r.sexLinked); if (showP) { const tp = el("text", {x: hw + j * cw + cw / 2, y: hh / 2 + 15, class: "pn-freq", "text-anchor": "middle"}, svg); tp.textContent = ptxt(g, sum2); } });
      r.gam1.forEach((g, i) => { const y = hh + i * ch + ch / 2; const t = el("text", {x: hw / 2, y: y + (showP ? -2 : 4), class: "pn-gam", "text-anchor": "middle"}, svg); svgGeno(t, g.g, r.sexLinked); if (showP) el("text", {x: hw / 2, y: y + 12, class: "pn-freq", "text-anchor": "middle"}, svg).textContent = ptxt(g, sum1); });
      r.cells.forEach((row, i) => row.forEach((c, j) => {
        const x = hw + j * cw, y = hh + i * ch;
        el("rect", {x: x + 1, y: y + 1, width: cw - 2, height: ch - 2, rx: 5, class: "pn-cell " + S.cls(c.pi)}, svg);
        const t = el("text", {x: x + cw / 2, y: y + ch / 2 + (r.linked ? -2 : 5), class: "pn-geno", "text-anchor": "middle"}, svg); svgGeno(t, c.key, r.sexLinked);
        if (r.linked) el("text", {x: x + cw / 2, y: y + ch / 2 + 14, class: "pn-freq", "text-anchor": "middle"}, svg).textContent = (100 * c.p).toFixed(2) + "%";
      }));
      const mkList = (title, items, ratio, swatch) => {
        const box = h("div", "pn-list", lists); h("div", "pn-lt", box, title);
        const tb = h("table", "pn-table", box), hr = h("tr", "", tb); ["", r.linked ? "Probability" : "Fraction", r.linked ? "" : "Ratio"].forEach(x => h("th", "", hr, x));
        items.forEach(it => { const tr = h("tr", "", tb), td = h("td", "", tr); if (swatch) h("span", "pn-sw " + S.cls(it.index), td); if (it.key) htmlGeno(td, it.key, r.sexLinked); else td.appendChild(document.createTextNode(it.name)); h("td", "", tr, it.frac); h("td", "", tr, it.ratio === null ? "" : String(it.ratio)); });
        h("div", "pn-ratio", box, (r.linked ? "Expected proportions  " : "Ratio  ") + ratio);
      };
      mkList("Phenotypes", r.phenotypes, r.phenotypeRatio, true);
      mkList("Genotypes", r.genotypes, r.genotypeRatio, false);
      if (r.linked) { const rf = cfg.linkage.rf; h("div", "sim-note", lists, `Linked genes: each parent makes parental gametes at (1 − r)/2 = ${((1 - rf) / 2 * 100).toFixed(1)}% each and recombinant gametes at r/2 = ${(rf / 2 * 100).toFixed(1)}% each. ${rf === 0.5 ? "At r = 0.5 the genes assort independently." : rf === 0 ? "At r = 0 the genes are completely linked." : ""}`); }
    }
    draw();
  }
  S.checkers.punnett = b => { const e = []; try { const r = cross({p1: b.p1, p2: b.p2, genes: b.genes, sexLinked: !!b.sexLinked, linkage: b.linkage || null}); if (!r.cells.length) e.push("no offspring"); } catch (x) { e.push(x.message); } return e; };

  /* ======================= 2. Central dogma: transcription and translation ======================= */
  const BASES = "TCAG", CODE = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
  const AA3 = {A: "Ala", R: "Arg", N: "Asn", D: "Asp", C: "Cys", Q: "Gln", E: "Glu", G: "Gly", H: "His", I: "Ile", L: "Leu", K: "Lys", M: "Met", F: "Phe", P: "Pro", S: "Ser", T: "Thr", W: "Trp", Y: "Tyr", V: "Val", "*": "Stop"};
  const COMP = {A: "T", T: "A", G: "C", C: "G"};
  function cleanDNA(s) { const x = String(s || "").toUpperCase().replace(/[\s\d\-]/g, ""); if (!/^[ACGT]*$/.test(x)) throw new Error("DNA may contain only A, C, G and T"); return x; }
  const complement = s => s.split("").map(c => COMP[c]).join("");
  const codonAA = c => { const t = c.replace(/U/g, "T"); if (t.length !== 3) return ""; return CODE[16 * BASES.indexOf(t[0]) + 4 * BASES.indexOf(t[1]) + BASES.indexOf(t[2])]; };
  // Coding strand (5'→3') from the configured input. A template strand is written 3'→5' (aligned under the coding strand) unless templateWritten = "5to3".
  function codingStrand(dna, strand, written) { const d = cleanDNA(dna); if (strand !== "template") return d; const c = complement(d); return written === "5to3" ? c.split("").reverse().join("") : c; }
  const transcribe = coding => coding.replace(/T/g, "U");
  // Translate an mRNA. fromStart: begin at the first AUG (scanning ribosome); otherwise read frame 1-3 from the 5' end.
  function translate(mrna, opts) {
    const o = opts || {}, fromStart = o.fromStart !== false; let start;
    if (fromStart) start = mrna.indexOf("AUG"); else start = clamp((o.frame || 1) - 1, 0, 2);
    const offset = start >= 0 ? start % 3 : clamp((o.frame || 1) - 1, 0, 2);
    const codons = []; let stop = -1, protein = "";
    for (let i = offset; i + 3 <= mrna.length; i += 3) {
      const cod = mrna.slice(i, i + 3), aa = codonAA(cod); let role;
      if (start < 0 || i < start) role = "utr5"; else if (stop >= 0) role = "utr3"; else if (aa === "*") { role = "stop"; stop = i; } else { role = "cds"; protein += aa; }
      codons.push({pos: i, codon: cod, aa, role});
    }
    return {start, offset, stop, codons, protein, end: start < 0 ? -1 : stop >= 0 ? stop + 3 : mrna.length - ((mrna.length - start) % 3)};
  }
  const prot3 = p => (p ? p.split("").map(a => AA3[a]).join("-") : "(none)");
  function mutate(seq, op, pos, arg) {
    const i = pos - 1;
    if (!(Number.isInteger(pos) && pos >= 1 && pos <= seq.length + (op === "ins" ? 0 : 0))) throw new Error(`position must be 1 to ${seq.length}`);
    if (op === "sub") { const b = cleanDNA(arg); if (b.length !== 1) throw new Error("substitute one base"); if (seq[i] === b) throw new Error(`base ${pos} is already ${b}`); return {seq: seq.slice(0, i) + b + seq.slice(i + 1), pos: i, len: 0, op}; }
    if (op === "ins") { const b = cleanDNA(arg); if (!b.length) throw new Error("type the bases to insert"); return {seq: seq.slice(0, i + 1) + b + seq.slice(i + 1), pos: i + 1, len: b.length, op}; }
    if (op === "del") { const n = Math.max(1, Math.round(+arg || 1)); if (i + n > seq.length) throw new Error("deletion runs past the end"); return {seq: seq.slice(0, i) + seq.slice(i + n), pos: i, len: n, op}; }
    throw new Error("unknown mutation");
  }
  // Classify a mutation by comparing the proteins made before and after it.
  function classify(before, after, change, opts) {
    const A = translate(transcribe(before), opts), B = translate(transcribe(after), opts), p = change.pos;
    if (A.start < 0) return {type: "none", label: "No start codon", text: "The original mRNA has no AUG, so no protein is made either way."};
    const inside = p >= A.start && p < A.end;
    const aaNo = Math.floor((p - A.start) / 3) + 1;
    if (A.protein === B.protein && B.start >= 0) {
      if (change.op === "sub" && inside && !(p >= A.stop && A.stop >= 0)) { const k = aaNo - 1; return {type: "silent", label: "Silent", text: `Codon ${aaNo} changes ${A.codons.find(c => c.pos === A.start + 3 * k)?.codon || ""} → ${B.codons.find(c => c.pos === B.start + 3 * k)?.codon || ""} but both code for ${AA3[A.protein[k]] || "the same amino acid"} (the code is degenerate, usually at the third base).`}; }
      if (change.op === "sub" && inside) return {type: "silent", label: "Silent", text: "The stop codon changes to another stop codon; the protein is unchanged."};
      if (!inside) return {type: "noncoding", label: "Outside the coding sequence", text: "The change is in an untranslated region (before the start codon or after the stop codon), so the protein is unchanged."};
      return {type: "silent", label: "No change to the protein", text: "The protein sequence is unchanged."};
    }
    const shift = opts && opts.fromStart === false ? 0 : (change.op === "ins" ? (p <= A.start ? change.len : 0) : change.op === "del" ? (p < A.start ? -change.len : 0) : 0);
    if (B.start < 0 || B.start !== A.start + shift) {
      if (B.start < 0) return {type: "startloss", label: "Start-codon loss", text: "The mutation destroys the only AUG, so translation cannot start: no protein."};
      if (p >= A.start && p < A.start + 3) return {type: "startloss", label: "Start-codon loss", text: `The original AUG is destroyed; the ribosome starts at the next AUG (mRNA position ${B.start + 1}), giving ${B.protein.length} amino acids instead of ${A.protein.length}.`};
      return {type: "newstart", label: "New upstream start codon", text: `A new AUG appears upstream at mRNA position ${B.start + 1}, so translation starts earlier${(A.start + shift - B.start) % 3 ? " and in a different frame" : ""}: ${B.protein.length} amino acids instead of ${A.protein.length}.`};
    }
    if (change.op === "sub") {
      if (A.stop >= 0 && p >= A.stop && p < A.stop + 3) return {type: "stoploss", label: "Stop-loss (read-through)", text: `The stop codon becomes ${AA3[B.protein[A.protein.length]] || "a sense codon"}; the ribosome reads on into the 3′ UTR, making ${B.protein.length} amino acids instead of ${A.protein.length}${B.stop < 0 ? " (no stop codon is reached at all)" : ""}.`};
      const k = aaNo - 1, a = A.protein[k], bb = B.protein[k];
      if (bb === undefined && B.protein.length < A.protein.length) return {type: "nonsense", label: "Nonsense", text: `Codon ${aaNo} (${AA3[a]}) becomes a stop codon, so the protein is cut short after ${B.protein.length} amino acids instead of ${A.protein.length}. Truncated proteins are usually non-functional (and the mRNA may be destroyed by nonsense-mediated decay).`};
      return {type: "missense", label: "Missense", text: `p.${AA3[a]}${aaNo}${AA3[bb]} (numbered from Met = 1): one amino acid is replaced (${a} → ${bb}). The effect depends on how different the side chains are and where the residue sits (e.g. β-globin Glu6Val, counted without the initial Met, causes sickle-cell disease).`};
    }
    const n = change.len, word = change.op === "ins" ? "insertion" : "deletion";
    if (n % 3 === 0) { const extra = B.protein.length < A.protein.length - (change.op === "del" ? n / 3 : 0) ? " It also creates a stop codon, so the protein ends early." : ""; return {type: "inframe", label: `In-frame ${word}`, text: `${n} bases = ${n / 3} codon${n > 3 ? "s" : ""}, so the reading frame is kept: the protein ${change.op === "ins" ? "gains" : "loses"} ${n / 3} amino acid${n > 3 ? "s" : ""} near residue ${aaNo}.${extra}`}; }
    let same = 0; while (same < A.protein.length && A.protein[same] === B.protein[same]) same++;
    return {type: "frameshift", label: "Frameshift", text: `${n} base${n > 1 ? "s" : ""} ${change.op === "ins" ? "inserted" : "deleted"} (not a multiple of 3), so every codon after residue ${same} is read in a new frame: ${B.protein.length - same} new amino acids, then ${B.stop >= 0 ? "a stop codon" : "no stop codon at all"}. The protein has ${B.protein.length} amino acids instead of ${A.protein.length}.`};
  }

  function translateWidget(stage, b) {
    let orig; try { orig = codingStrand(b.dna, b.strand, b.templateWritten); if (orig.length < 3) throw new Error("the DNA needs at least one codon"); } catch (e) { fail(stage, "This translation widget could not start: " + e.message); return; }
    let seq = orig, frame = clamp(b.frame || 1, 1, 3), fromStart = b.fromStart !== false; const changed = new Set(), history = [];
    const wrap = h("div", "sim tr", stage), strands = h("div", "tr-strands", wrap), ctrl = h("div", "sim-ctrl", wrap), cod = h("div", "tr-codons", wrap), prot = h("div", "tr-prot", wrap), note = h("div", "sim-note", wrap), hist = h("ol", "tr-hist", wrap);
    // frame + start
    const fr = h("div", "sim-btns", ctrl); h("span", "sim-sl-name", fr, "Reading frame");
    const fb = [1, 2, 3].map(k => button(fr, String(k), () => { frame = k; fromStart = false; st.checked = false; draw(); }, "btn small quiet"));
    const lab = h("label", "sim-toggle", fr), st = h("input", "", lab); st.type = "checkbox"; st.checked = fromStart; h("span", "", lab, " start at first AUG"); st.addEventListener("change", () => { fromStart = st.checked; draw(); });
    const mr = h("div", "sim-btns tr-mut", ctrl); h("span", "sim-sl-name", mr, "Mutate at base");
    const pos = h("input", "sim-input tr-pos", mr); Object.assign(pos, {type: "number", min: 1, max: seq.length, value: Math.min(seq.length, 4)}); pos.setAttribute("aria-label", "Base position on the coding strand");
    const bases = h("input", "sim-input tr-bases", mr); Object.assign(bases, {type: "text", value: "A"}); bases.setAttribute("aria-label", "Base(s) to substitute or insert");
    const doMut = op => { try { const before = seq, ch = mutate(seq, op, Math.round(+pos.value), op === "del" ? bases.value.trim().length || 1 : bases.value.trim()); const opts = {frame, fromStart};
      const res = classify(before, ch.seq, ch, opts); seq = ch.seq; history.push({op, pos: +pos.value, res});
      const shifted = new Set(); changed.forEach(i => { shifted.add(i >= ch.pos ? (op === "ins" ? i + ch.len : op === "del" ? (i >= ch.pos + ch.len ? i - ch.len : -1) : i) : i); }); changed.clear(); shifted.forEach(i => i >= 0 && changed.add(i));
      if (op === "sub") changed.add(ch.pos); if (op === "ins") for (let k = 0; k < ch.len; k++) changed.add(ch.pos + k);
      note.className = "sim-note tr-" + res.type; note.textContent = res.label + ". " + res.text; draw(); }
      catch (e) { note.className = "sim-note"; note.textContent = "Cannot mutate: " + e.message; } };
    button(mr, "Substitute", () => doMut("sub")); button(mr, "Insert after", () => doMut("ins")); button(mr, "Delete", () => doMut("del"));
    button(mr, "↺ Original", () => { seq = orig; changed.clear(); history.length = 0; note.className = "sim-note"; note.textContent = "Back to the original sequence."; draw(); }, "btn small quiet");
    h("span", "sim-time", mr, "Delete removes as many bases as you type letters.");
    function line(label, s, ends, mark) { const row = h("div", "tr-row", strands); h("span", "tr-lab", row, label); const sq = h("span", "tr-seq", row); h("span", "tr-end", sq, ends[0]);
      for (let i = 0; i < s.length; i++) { const sp = h("span", mark && mark.has(i) ? "tr-b tr-mut-b" : "tr-b", sq, s[i]); if (i % 10 === 9) sp.classList.add("tr-ten"); } h("span", "tr-end", sq, ends[1]); }
    function draw() {
      strands.innerHTML = ""; cod.innerHTML = ""; prot.innerHTML = ""; pos.max = seq.length;
      const mrna = transcribe(seq), T = translate(mrna, {frame, fromStart}), A = translate(transcribe(orig), {frame, fromStart});
      fb.forEach((x, k) => x.classList.toggle("on", T.offset === k));
      line("Coding (5′→3′)", seq, ["5′-", "-3′"], changed); line("Template (3′→5′)", complement(seq), ["3′-", "-5′"], changed); line("mRNA (5′→3′)", mrna, ["5′-", "-3′"], changed);
      if (T.offset) { const u = h("div", "tr-codon tr-utr5", cod); h("div", "tr-cn", u, mrna.slice(0, T.offset)); h("div", "tr-aa", u, "·"); }
      T.codons.forEach(c => {
        const box = h("div", "tr-codon tr-" + c.role, cod), cn = h("div", "tr-cn", box);
        for (let k = 0; k < 3; k++) { const i = c.pos + k, sp = h("span", changed.has(i) ? "tr-mut-b" : "", cn, c.codon[k]); sp.title = "base " + (i + 1); sp.addEventListener("click", () => { pos.value = i + 1; }); }
        const k = (c.pos - T.start) / 3, diff = c.role === "cds" && T.start === A.start && A.protein[k] !== c.aa;
        h("div", "tr-aa" + (diff ? " tr-diff" : ""), box, c.role === "utr5" || c.role === "utr3" ? "–" : AA3[c.aa]);
        h("div", "tr-a1", box, c.role === "cds" ? c.aa : c.role === "stop" ? "*" : "");
      });
      const tail = mrna.length - (T.offset + 3 * T.codons.length); if (tail > 0) { const u = h("div", "tr-codon tr-utr3", cod); h("div", "tr-cn", u, mrna.slice(mrna.length - tail)); h("div", "tr-aa", u, "·"); }
      const r1 = h("div", "tr-pline", prot); h("span", "tr-lab", r1, "Protein (3-letter)"); const p3 = h("span", "tr-p3", r1);
      if (T.start < 0) p3.textContent = fromStart ? "No AUG start codon: no protein." : "(none)";
      else T.protein.split("").forEach((a, k) => { if (k) p3.appendChild(document.createTextNode("-")); h("span", A.protein[k] !== a || T.start !== A.start ? "tr-diff" : "", p3, AA3[a]); });
      if (T.stop >= 0) p3.appendChild(document.createTextNode(T.protein ? "-Stop" : "Stop"));
      const r2 = h("div", "tr-pline", prot); h("span", "tr-lab", r2, "1-letter (N→C)"); h("span", "tr-p1", r2, T.start < 0 ? "–" : T.protein + (T.stop >= 0 ? "*" : " (no stop codon)"));
      const r3 = h("div", "sim-read", prot); readout(r3, "Length", `${T.protein.length} aa`); readout(r3, "Original", `${A.protein.length} aa`); readout(r3, "Frame", String(T.offset + 1)); if (T.start >= 0 && fromStart) readout(r3, "Start AUG at mRNA base", String(T.start + 1));
      hist.innerHTML = ""; history.forEach(x => { h("li", "", hist, `${x.op === "sub" ? "Substitution" : x.op === "ins" ? "Insertion" : "Deletion"} at ${x.pos}: ${x.res.label}`); });
    }
    draw();
  }
  S.checkers.translate = b => { const e = []; try { const c = codingStrand(b.dna, b.strand, b.templateWritten); if (c.length < 3) e.push("dna must contain at least one codon"); if (b.strand && !["coding", "template"].includes(b.strand)) e.push('strand must be "coding" or "template"'); if (b.frame !== undefined && ![1, 2, 3].includes(b.frame)) e.push("frame must be 1, 2 or 3"); const T = translate(transcribe(c), {frame: b.frame || 1, fromStart: b.fromStart !== false}); if (b.fromStart !== false && T.start < 0) e.push("fromStart is on but the sequence has no ATG"); } catch (x) { e.push(x.message); } return e; };

  /* ======================= 3. Population genetics: drift, selection, mutation, migration ======================= */
  function binomial(n, p, R) {
    if (p <= 0) return 0; if (p >= 1) return n;
    if (n <= 60) { let k = 0; for (let i = 0; i < n; i++) if (R() < p) k++; return k; }
    const m = n * p, v = m * (1 - p);
    if (v > 12) { let u = 0, w = 0; while (!u) u = R(); w = R(); const z = Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * w); return clamp(Math.round(m + Math.sqrt(v) * z), 0, n); }
    // small expected count: Poisson-like inversion on the rarer allele
    const flip = p > 0.5, q = flip ? 1 - p : p; let k = 0, pr = Math.pow(1 - q, n), cum = pr; const u = R();
    while (u > cum && k < n) { pr *= (n - k) / (k + 1) * q / (1 - q); k++; cum += pr; }
    return flip ? n - k : k;
  }
  // One generation of the deterministic part: selection, then mutation, then migration.
  function nextP(p, P) {
    const wAA = P.w ? P.w[0] : 1, wAa = P.w ? P.w[1] : 1 - P.h * P.s, waa = P.w ? P.w[2] : 1 - P.s, q = 1 - p;
    const wbar = p * p * wAA + 2 * p * q * wAa + q * q * waa; let x = wbar > 0 ? (p * p * wAA + p * q * wAa) / wbar : p;
    x = x * (1 - (P.u || 0)) + (1 - x) * (P.v || 0);
    x = (1 - (P.m || 0)) * x + (P.m || 0) * (P.pm ?? 0.5);
    return clamp(x, 0, 1);
  }
  function simulateDrift(cfg) {
    const P = {N: Math.max(1, Math.round(num(cfg.N, 50))), p0: clamp(num(cfg.p0, 0.5), 0, 1), s: num(cfg.s, 0), h: num(cfg.h, 0.5), w: cfg.w || null, u: num(cfg.u, 0), v: num(cfg.v, 0), m: num(cfg.m, 0), pm: num(cfg.pm, 0.5)};
    const gens = Math.max(1, Math.round(num(cfg.gens, 100))), reps = clamp(Math.round(num(cfg.reps, 8)), 1, 50), R = rng(cfg.seed || 12345), n2 = 2 * P.N;
    const lines = []; for (let r = 0; r < reps; r++) { const a = [P.p0]; let p = P.p0; for (let t = 0; t < gens; t++) { p = binomial(n2, nextP(p, P), R) / n2; a.push(p); } lines.push(a); }
    const det = [P.p0]; for (let t = 0; t < gens; t++) det.push(nextP(det[t], P));
    const last = lines.map(a => a[gens]);
    return {P, gens, reps, lines, det, fixed: last.filter(x => x === 1).length / reps, lost: last.filter(x => x === 0).length / reps, meanP: last.reduce((s, x) => s + x, 0) / reps,
      meanH: last.reduce((s, x) => s + 2 * x * (1 - x), 0) / reps, expH: 2 * P.p0 * (1 - P.p0) * Math.pow(1 - 1 / n2, gens)};
  }
  const hardyWeinberg = p => ({AA: p * p, Aa: 2 * p * (1 - p), aa: (1 - p) * (1 - p)});

  function driftWidget(stage, b) {
    const cfg = {N: num(b.N, 50), p0: num(b.p0, 0.5), s: num(b.s, 0), h: num(b.h, 0.5), w: b.w || null, gens: num(b.gens, 100), reps: num(b.reps, 8), u: num(b.u, 0), v: num(b.v, 0), m: num(b.m, 0), pm: num(b.pm, 0.5), seed: b.seed || 1 + Math.floor(Math.random() * 1e9)};
    if (S.checkers.drift(b).length) { fail(stage, "This drift simulation could not start: " + S.checkers.drift(b).join("; ")); return; }
    const wrap = h("div", "sim", stage), views = h("div", "sim-views", wrap), ctrl = h("div", "sim-ctrl", wrap), read = h("div", "sim-read", wrap), note = h("div", "sim-note", wrap);
    let res, shown = 0, playing = false, raf = 0, last = 0, P;
    const sl = (lab, k, mn, mx, st, unit, dg) => slider(ctrl, lab, mn, mx, st, cfg[k], unit, v => { cfg[k] = v; run(); }, dg);
    sl("N (diploid)", "N", 2, 1000, 1, "", 0); sl("p₀ (freq. of A)", "p0", 0, 1, 0.01, "", 2);
    if (!cfg.w) { sl("s (against aa)", "s", -0.5, 0.5, 0.01, "", 2); sl("h (dominance)", "h", 0, 1, 0.05, "", 2); }
    sl("Generations", "gens", 10, 500, 10, "", 0); sl("Replicates", "reps", 1, 20, 1, "", 0);
    if (b.u !== undefined || b.v !== undefined) { sl("u (A→a)", "u", 0, 0.01, 0.0001, "", 4); sl("v (a→A)", "v", 0, 0.01, 0.0001, "", 4); }
    if (b.m !== undefined) { sl("m (migration)", "m", 0, 0.2, 0.005, "", 3); sl("p of migrants", "pm", 0, 1, 0.01, "", 2); }
    const btns = h("div", "sim-btns", ctrl);
    const playB = button(btns, "▶ Animate", () => (playing ? pause() : play())); button(btns, "New random run", () => { cfg.seed = 1 + Math.floor(Math.random() * 1e9); run(); }, "btn small quiet");
    const tOut = h("span", "sim-time", btns);
    function run() { pause(); res = simulateDrift(cfg); shown = res.gens; draw(); }
    function play() { if (shown >= res.gens) shown = 0; playing = true; last = 0; playB.textContent = "❚❚ Pause"; raf = requestAnimationFrame(frame); }
    function pause() { playing = false; cancelAnimationFrame(raf); playB.textContent = "▶ Animate"; }
    function frame(ts) { if (!playing) return; const dt = Math.min(0.05, (ts - (last || ts)) / 1000); last = ts; shown = Math.min(res.gens, shown + Math.max(1, Math.round(dt * res.gens / 4))); draw(); if (shown >= res.gens) { pause(); return; } raf = requestAnimationFrame(frame); }
    function draw() {
      views.innerHTML = ""; read.innerHTML = "";
      const pb = plotBox(views, {box: [0, res.gens, 0, 1], xlabel: "generation", ylabel: "allele frequency p (A)", title: `${res.reps} populations of N = ${res.P.N} (${2 * res.P.N} gene copies)`, H: 300});
      const xs = []; for (let t = 0; t <= shown; t++) xs.push(t);
      res.lines.forEach((a, i) => el("path", {d: pathXY(pb.F, xs, a.slice(0, shown + 1)), class: "sim-curve dr-line " + S.cls(i)}, pb.fg));
      el("path", {d: pathXY(pb.F, xs, res.det.slice(0, shown + 1)), class: "sim-curve sim-dash dr-det"}, pb.fg);
      legend(pb.svg, pb.F, [["each line = one population", "sim-c0"], ["infinite population (no drift)", "dr-det", true]]);
      const cur = res.lines.map(a => a[shown]), fx = cur.filter(x => x === 1).length, ls = cur.filter(x => x === 0).length, mean = cur.reduce((s, x) => s + x, 0) / cur.length, p1 = res.lines[0][shown], hw = hardyWeinberg(p1);
      readout(read, "Fixed (p = 1)", `${fx}/${cur.length}`); readout(read, "Lost (p = 0)", `${ls}/${cur.length}`); readout(read, "Mean p", mean.toFixed(3));
      readout(read, "Mean heterozygosity 2pq", (cur.reduce((s, x) => s + 2 * x * (1 - x), 0) / cur.length).toFixed(3)); readout(read, "Expected by drift alone", (2 * res.P.p0 * (1 - res.P.p0) * Math.pow(1 - 1 / (2 * res.P.N), shown)).toFixed(3));
      readout(read, "Line 1 HW: AA / Aa / aa", `${hw.AA.toFixed(3)} / ${hw.Aa.toFixed(3)} / ${hw.aa.toFixed(3)}`);
      tOut.textContent = `generation ${shown}`;
      const sNe = 4 * res.P.N * Math.abs(res.P.s);
      note.textContent = res.P.w ? "Fitnesses wAA, wAa, waa are set in the lesson." : res.P.s === 0 ? `Pure drift: each population wanders at random; an allele's chance of fixation equals its starting frequency (${res.P.p0.toFixed(2)}), and heterozygosity falls by a factor (1 − 1/2N) each generation.` : `4N|s| = ${sNe.toFixed(1)}: ${sNe > 10 ? "selection dominates drift, so most populations move the same way as the dashed curve." : sNe < 1 ? "drift dominates; selection is nearly invisible at this population size." : "drift and selection are of similar strength."}`;
    }
    run();
  }
  S.checkers.drift = b => { const e = []; const chk = (k, lo, hi) => { if (b[k] !== undefined && !(typeof b[k] === "number" && b[k] >= lo && b[k] <= hi)) e.push(`${k} must be a number from ${lo} to ${hi}`); };
    chk("N", 1, 100000); chk("p0", 0, 1); chk("s", -1, 1); chk("h", 0, 1); chk("gens", 1, 5000); chk("reps", 1, 20); chk("u", 0, 1); chk("v", 0, 1); chk("m", 0, 1); chk("pm", 0, 1);
    if (b.w !== undefined && !(Array.isArray(b.w) && b.w.length === 3 && b.w.every(x => typeof x === "number" && x >= 0))) e.push("w must be [wAA, wAa, waa], three non-negative numbers");
    if (!e.length) { try { const r = simulateDrift(Object.assign({}, b, {seed: 7})); if (!r.lines.every(a => a.every(Number.isFinite))) e.push("simulation produced invalid numbers"); } catch (x) { e.push(x.message); } } return e; };

  /* ======================= 4. Enzyme kinetics ======================= */
  const INHIB = ["none", "competitive", "noncompetitive", "uncompetitive", "mixed"];
  // alpha multiplies Km (binding to E), alpha' multiplies [S] term (binding to ES). Mixed: Ki' = alpha·Ki.
  // The inhibitor type is "inhibitor" in a lesson block, whose own "type" is "widget"; a bare config may still use "type".
  function inhibOf(b) { return b.inhibitor || (b.type && b.type !== "widget" ? b.type : "competitive"); }
  function enzymeFactors(c) {
    const I = c.type === "none" ? 0 : Math.max(0, num(c.I, 0)), Ki = Math.max(1e-9, num(c.Ki, 1)), al = Math.max(1e-9, num(c.alpha, 4));
    let a = 1, a2 = 1;
    if (c.type === "competitive") a = 1 + I / Ki; else if (c.type === "uncompetitive") a2 = 1 + I / Ki; else if (c.type === "noncompetitive") a = a2 = 1 + I / Ki; else if (c.type === "mixed") { a = 1 + I / Ki; a2 = 1 + I / (al * Ki); }
    return {a, a2, VmaxApp: c.Vmax / a2, KmApp: c.Km * a / a2};
  }
  const rate = (c, Sv) => { const f = enzymeFactors(c); return c.Vmax * Sv / (c.Km * f.a + Sv * f.a2); };

  function enzymeWidget(stage, b) {
    const errs = S.checkers.enzyme(b); if (errs.length) { fail(stage, "This enzyme widget could not start: " + errs.join("; ")); return; }
    const c = {Vmax: num(b.Vmax, 10), Km: num(b.Km, 2), I: num(b.I, 0), Ki: num(b.Ki, 1), alpha: num(b.alpha, 4), type: inhibOf(b), S: num(b.S, num(b.Km, 2))};
    const Smax = num(b.Smax, 10 * c.Km), wrap = h("div", "sim", stage), views = h("div", "sim-views en-views", wrap), ctrl = h("div", "sim-ctrl", wrap), read = h("div", "sim-read", wrap), note = h("div", "sim-note", wrap);
    const vMaxSl = num(b.VmaxMax, Math.max(20, 2 * c.Vmax)), kmMaxSl = num(b.KmMax, Math.max(10, 3 * c.Km));
    slider(ctrl, "Vmax", 0.5, vMaxSl, vMaxSl / 100, c.Vmax, "µM/s", v => { c.Vmax = v; draw(); }, 2);
    slider(ctrl, "Km", 0.1, kmMaxSl, kmMaxSl / 100, c.Km, "µM", v => { c.Km = v; draw(); }, 2);
    const row = h("label", "sim-choice", ctrl); h("span", "sim-sl-name", row, "Inhibitor"); const sel = h("select", "", row);
    [["none", "none"], ["competitive", "competitive"], ["noncompetitive", "non-competitive (pure)"], ["uncompetitive", "uncompetitive"], ["mixed", "mixed"]].forEach(([v, t]) => { const o = h("option", "", sel, t); o.value = v; }); sel.value = c.type;
    sel.addEventListener("change", () => { c.type = sel.value; draw(); });
    slider(ctrl, "[I]", 0, num(b.Imax, 10), num(b.Imax, 10) / 100, c.I, "µM", v => { c.I = v; draw(); }, 2);
    slider(ctrl, "Ki", 0.1, 10, 0.1, c.Ki, "µM", v => { c.Ki = v; draw(); }, 2);
    const alSl = slider(ctrl, "α (mixed: Ki′ = αKi)", 0.1, 10, 0.1, c.alpha, "", v => { c.alpha = v; draw(); }, 2);
    slider(ctrl, "[S] marker", 0, Smax, Smax / 200, c.S, "µM", v => { c.S = v; draw(); }, 2);
    function draw() {
      views.innerHTML = ""; read.innerHTML = ""; alSl.parentNode.style.display = c.type === "mixed" ? "" : "none";
      const f = enzymeFactors(c), base = Object.assign({}, c, {type: "none"}), yTop = Math.max(c.Vmax, 1) * 1.15;
      const p1 = plotBox(views, {box: [0, Smax, 0, yTop], xlabel: "[S] (µM)", ylabel: "v (µM/s)", title: "Michaelis–Menten", W: 420, H: 300});
      const xs = [], y0 = [], y1 = []; for (let k = 0; k <= 200; k++) { const x = Smax * k / 200; xs.push(x); y0.push(rate(base, x)); y1.push(rate(c, x)); }
      el("path", {d: pathXY(p1.F, xs, y0), class: "sim-curve sim-dash sim-c0"}, p1.fg); el("path", {d: pathXY(p1.F, xs, y1), class: "sim-curve sim-c1"}, p1.fg);
      const hl = (y, cl) => el("line", {x1: p1.F.X(0), x2: p1.F.X(Smax), y1: p1.F.Y(y), y2: p1.F.Y(y), class: "en-guide " + cl}, p1.fg);
      hl(f.VmaxApp, "sim-c1"); hl(f.VmaxApp / 2, "sim-c1"); if (f.KmApp <= Smax) el("line", {x1: p1.F.X(f.KmApp), x2: p1.F.X(f.KmApp), y1: p1.F.Y(0), y2: p1.F.Y(f.VmaxApp / 2), class: "en-guide sim-c1"}, p1.fg);
      el("text", {x: p1.F.X(Smax) - 4, y: p1.F.Y(f.VmaxApp) - 4, class: "sim-legend", "text-anchor": "end"}, p1.fg).textContent = "Vmax,app"; if (f.KmApp <= Smax) el("text", {x: p1.F.X(f.KmApp) + 3, y: p1.F.Y(0) - 4, class: "sim-legend"}, p1.fg).textContent = "Km,app";
      const vs = rate(c, c.S); el("circle", {cx: p1.F.X(c.S), cy: p1.F.Y(vs), r: 5, class: "sim-c1"}, p1.fg);
      legend(p1.svg, p1.F, [["no inhibitor", "sim-c0", true], ["with inhibitor", "sim-c1"]]);
      // Lineweaver–Burk
      const xmax = 2 / Math.max(0.05 * Smax, Math.min(c.Km, f.KmApp) * 0.5), xmin = -1.4 / Math.min(c.Km, f.KmApp), ymaxLB = Math.max(1 / c.Vmax, 1 / f.VmaxApp) + Math.max(c.Km / c.Vmax, f.KmApp / f.VmaxApp) * xmax;
      const p2 = plotBox(views, {box: [xmin, xmax, -0.1 * ymaxLB, ymaxLB * 1.05], xlabel: "1/[S] (µM⁻¹)", ylabel: "1/v (s/µM)", title: "Lineweaver–Burk (double reciprocal)", W: 420, H: 300});
      const lb = (Vm, Km) => el("path", {d: pathXY(p2.F, [xmin, xmax], [1 / Vm + Km / Vm * xmin, 1 / Vm + Km / Vm * xmax])}, p2.fg);
      lb(c.Vmax, c.Km).setAttribute("class", "sim-curve sim-dash sim-c0"); lb(f.VmaxApp, f.KmApp).setAttribute("class", "sim-curve sim-c1");
      [[0, 1 / f.VmaxApp], [-1 / f.KmApp, 0]].forEach(([x, y]) => el("circle", {cx: p2.F.X(x), cy: p2.F.Y(y), r: 4, class: "sim-c1"}, p2.fg));
      readout(read, "Vmax,app = Vmax/α′", `${fmt(f.VmaxApp)} µM/s`); readout(read, "Km,app = αKm/α′", `${fmt(f.KmApp)} µM`); readout(read, "α", fmt(f.a)); readout(read, "α′", fmt(f.a2));
      readout(read, `v at [S] = ${fmt(c.S)} µM`, `${fmt(vs)} µM/s (${fmt(100 * vs / c.Vmax)}% of Vmax)`); readout(read, "y-intercept 1/Vmax,app", fmt(1 / f.VmaxApp)); readout(read, "x-intercept −1/Km,app", fmt(-1 / f.KmApp));
      const msg = {none: "No inhibitor: the curves coincide. Km is the [S] giving half of Vmax.", competitive: "Competitive: the inhibitor competes with S for the active site. Enough substrate out-competes it, so Vmax is unchanged but Km rises; the Lineweaver–Burk lines meet on the y-axis.",
        noncompetitive: "Pure non-competitive: the inhibitor binds E and ES equally (Ki = Ki′), so Vmax falls and Km is unchanged; the lines meet on the x-axis.", uncompetitive: "Uncompetitive: the inhibitor binds only ES, lowering Vmax and Km by the same factor; the Lineweaver–Burk lines are parallel.",
        mixed: `Mixed: binds E (Ki) and ES (Ki′ = αKi). ${c.alpha > 1 ? "α > 1: prefers free E, Km rises" : c.alpha < 1 ? "α < 1: prefers ES, Km falls" : "α = 1: same as pure non-competitive"}; Vmax always falls. The lines cross ${c.alpha > 1 ? "above" : c.alpha < 1 ? "below" : "on"} the x-axis, left of the y-axis.`};
      note.textContent = c.type !== "none" && c.I === 0 ? "Raise [I] to see the inhibitor's effect." : msg[c.type];
    }
    draw();
  }
  S.checkers.enzyme = b => { const e = []; const it = b.inhibitor !== undefined ? b.inhibitor : (b.type === "widget" ? undefined : b.type); if (it !== undefined && !INHIB.includes(it)) e.push(`inhibitor must be one of ${INHIB.join(", ")}`);
    for (const k of ["Vmax", "Km", "Ki", "alpha"]) if (b[k] !== undefined && !(typeof b[k] === "number" && b[k] > 0)) e.push(`${k} must be a positive number`);
    for (const k of ["I", "S", "Smax"]) if (b[k] !== undefined && !(typeof b[k] === "number" && b[k] >= 0)) e.push(`${k} must be a number ≥ 0`);
    if (!e.length) { const c = {Vmax: num(b.Vmax, 10), Km: num(b.Km, 2), I: num(b.I, 0), Ki: num(b.Ki, 1), alpha: num(b.alpha, 4), type: b.type || "competitive"}; if (!Number.isFinite(rate(c, c.Km))) e.push("rate is not finite"); } return e; };

  /* ======================= 5. Pedigrees ======================= */
  const ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"];
  const MODES = [
    {key: "AD", name: "Autosomal dominant"}, {key: "AR", name: "Autosomal recessive"}, {key: "XD", name: "X-linked dominant"},
    {key: "XR", name: "X-linked recessive"}, {key: "Y", name: "Y-linked"}, {key: "MT", name: "Mitochondrial"}];
  const AUTO = ["AA", "Aa", "aa"];
  const MODEL = {
    AD: {g: () => AUTO, aff: g => g.includes("A")}, AR: {g: () => AUTO, aff: g => g === "aa"},
    XD: {g: s => (s === "m" ? ["A", "a"] : AUTO), aff: g => g.includes("A")}, XR: {g: s => (s === "m" ? ["A", "a"] : AUTO), aff: g => !g.includes("A")},
    Y: {g: s => (s === "m" ? ["+", "-"] : ["0"]), aff: g => g === "+"}, MT: {g: () => ["+", "-"], aff: g => g === "+"}};
  const het = g => g.length === 2 && g[0] !== g[1];
  function childGenos(mode, gf, gm, sex) {
    if (mode === "AD" || mode === "AR") { const o = new Set(); for (const x of gf) for (const y of gm) o.add(sortPair(x, y).join("")); return o; }
    if (mode === "XD" || mode === "XR") { const o = new Set(); for (const y of gm) o.add(sex === "m" ? y : sortPair(gf, y).join("")); return o; }
    if (mode === "Y") return new Set([sex === "m" ? gf : "0"]);
    return new Set([gm]);
  }
  function showGeno(mode, g, sex) {
    if (mode === "AD" || mode === "AR") return g;
    if (mode === "XD" || mode === "XR") { const sup = c => (c === "A" ? "ᴬ" : "ᵃ"); return sex === "m" ? "X" + sup(g) + "Y" : "X" + sup(g[0]) + "X" + sup(g[1]); }
    if (mode === "Y") return sex === "m" ? (g === "+" ? "XY*" : "XY") : "XX";
    return g === "+" ? "mutant mtDNA" : "normal mtDNA";
  }
  // Structure: people by id, families [{father, mother, kids}], numbering labels.
  function pedigreeModel(b) {
    if (!Array.isArray(b.people) || !b.people.length) throw new Error("people must be a non-empty array");
    const P = new Map();
    b.people.forEach((p, i) => { if (!p || typeof p.id !== "string" || !p.id) throw new Error(`person ${i + 1} needs an id`); if (P.has(p.id)) throw new Error(`duplicate id ${p.id}`);
      if (!["m", "f", "u"].includes(p.sex)) throw new Error(`${p.id}: sex must be "m", "f" or "u"`); if (!(Number.isInteger(p.gen) && p.gen >= 1 && p.gen <= 10)) throw new Error(`${p.id}: gen must be an integer 1-10`);
      if (p.affected !== undefined && p.affected !== null && typeof p.affected !== "boolean") throw new Error(`${p.id}: affected must be true, false or null (unknown)`);
      if (p.carrier && p.affected === true) throw new Error(`${p.id}: cannot be both affected and an unaffected carrier`);
      P.set(p.id, Object.assign({}, p, {parents: null, spouses: []})); });
    const fams = [];
    (b.couples || []).forEach((c, i) => {
      if (!Array.isArray(c) || c.length < 2) throw new Error(`couple ${i + 1} must be ["id1","id2",[children]]`);
      const [a, bb, kids = [], opt = {}] = c; const A = P.get(a), B = P.get(bb); if (!A || !B) throw new Error(`couple ${i + 1}: unknown id ${!A ? a : bb}`);
      let father = A, mother = B; if (A.sex === "f" || B.sex === "m") { father = B; mother = A; }
      if (!Array.isArray(kids)) throw new Error(`couple ${i + 1}: children must be an array of ids`);
      const ks = kids.map(k => { const K = P.get(k); if (!K) throw new Error(`couple ${i + 1}: unknown child ${k}`); if (K.parents) throw new Error(`${k} has two sets of parents`); if (K.gen <= Math.max(A.gen, B.gen)) throw new Error(`${k} must be in a later generation than its parents`); K.parents = {father, mother}; return K; });
      A.spouses.push(B); B.spouses.push(A);
      fams.push({father, mother, kids: ks, sexKnown: father.sex === "m" && mother.sex === "f", consang: !!(opt && opt.consanguineous)});
    });
    return {P, fams};
  }
  // Exhaustive search for a genotype assignment (single gene, two alleles, full penetrance).
  function solveMode(ped, mode) {
    const M = MODEL[mode], people = [...ped.P.values()].sort((x, y) => x.gen - y.gen);
    if (["XD", "XR", "Y", "MT"].includes(mode) && ped.fams.some(f => !f.sexKnown && f.kids.length)) return {ok: null, reason: "Parents' sexes must be known for this mode."};
    const dom = new Map();
    for (const p of people) {
      const sexes = p.sex === "u" ? ["m", "f"] : [p.sex]; const opts = [];
      sexes.forEach(sx => M.g(sx).forEach(g => { const a = M.aff(g); if (typeof p.affected === "boolean" && a !== p.affected) return; if (p.carrier && (a || !het(g))) return; opts.push({g, sx}); }));
      if (!opts.length) return {ok: false, who: p};
      dom.set(p.id, opts);
    }
    const asg = new Map(); let budget = 400000;
    function go(i) {
      if (i === people.length) return true; if (--budget < 0) throw new Error("budget");
      const p = people[i];
      for (const o of dom.get(p.id)) {
        if (p.parents) { const f = asg.get(p.parents.father.id), m = asg.get(p.parents.mother.id); if (!childGenos(mode, f.g, m.g, o.sx).has(o.g)) continue; }
        asg.set(p.id, o); if (go(i + 1)) return true;
      }
      asg.delete(p.id); return false;
    }
    try { const ok = go(0); return ok ? {ok: true, assign: new Map(asg)} : {ok: false}; } catch (e) { return {ok: null, reason: "This pedigree is too large to check exhaustively."}; }
  }
  // Short human reason why a mode is impossible (first matching classic pattern).
  function whyNot(ped, mode, lab) {
    const A = p => p.affected === true, U = p => p.affected === false;
    for (const p of ped.P.values()) if (p.carrier) {
      if (["AD", "XD"].includes(mode)) return `${lab(p)} is marked as an unaffected carrier, but with a fully penetrant dominant trait every carrier of the allele is affected.`;
      if (mode === "XR" && p.sex === "m") return `${lab(p)} is a male marked as a carrier, but males have one X: a male with the allele is affected.`;
      if (mode === "Y" || mode === "MT") return `${lab(p)} is marked as a heterozygous carrier, which this mode does not allow.`;
    }
    if (mode === "Y") for (const p of ped.P.values()) if (p.sex === "f" && A(p)) return `${lab(p)} is an affected female, but females have no Y chromosome.`;
    for (const f of ped.fams) for (const k of f.kids) {
      const F = f.father, Mo = f.mother, pair = `${lab(F)} and ${lab(Mo)}`;
      if ((mode === "AD" || mode === "XD") && U(F) && U(Mo) && A(k)) return `${pair} are both unaffected but their child ${lab(k)} is affected. A fully penetrant dominant trait cannot skip a generation, so the trait cannot be dominant.`;
      if (mode === "AR" && A(F) && A(Mo) && U(k)) return `${pair} are both affected (aa), so all their children must be aa and affected, but ${lab(k)} is unaffected.`;
      if (mode === "XR" && A(Mo) && k.sex === "m" && U(k)) return `${lab(Mo)} is an affected mother (XᵃXᵃ); every son gets one of her X chromosomes, so her son ${lab(k)} would be affected.`;
      if (mode === "XR" && U(F) && k.sex === "f" && A(k)) return `${lab(k)} is an affected daughter (XᵃXᵃ); one Xᵃ must come from her father ${lab(F)}, who would then be affected, but he is not.`;
      if (mode === "XD" && A(F) && k.sex === "f" && U(k)) return `${lab(F)} is an affected father; he passes his X (Xᴬ) to every daughter, yet his daughter ${lab(k)} is unaffected.`;
      if (mode === "XD" && U(Mo) && k.sex === "m" && A(k)) return `${lab(k)} is an affected son, but a son's X comes from his mother ${lab(Mo)}, who is unaffected and so has no Xᴬ to give.`;
      if (mode === "Y" && k.sex === "m" && A(F) !== A(k) && typeof F.affected === "boolean" && typeof k.affected === "boolean") return `A son always gets his father's Y: ${lab(F)} is ${A(F) ? "affected" : "unaffected"} but his son ${lab(k)} is ${A(k) ? "affected" : "unaffected"}.`;
      if (mode === "MT" && A(Mo) && U(k)) return `${lab(Mo)} is an affected mother; all her children inherit her mitochondria, yet ${lab(k)} is unaffected.`;
      if (mode === "MT" && U(Mo) && A(k)) return `${lab(k)} is affected but the mother ${lab(Mo)} is not; mitochondria come only from the mother, so ${lab(k)} cannot have inherited the trait.`;
    }
    return "No combination of genotypes fits every individual in this pedigree under this mode (check each family for a contradiction).";
  }
  function layoutPedigree(ped) {
    const gens = [...new Set([...ped.P.values()].map(p => p.gen))].sort((a, b) => a - b), X = new Map();
    const byGen = g => [...ped.P.values()].filter(p => p.gen === g);
    gens.forEach((g, gi) => {
      const list = byGen(g), done = new Set(), seq = [];
      const fams = ped.fams.filter(f => f.kids.some(k => k.gen === g)).map(f => ({f, mid: (X.has(f.father.id) && X.has(f.mother.id)) ? (X.get(f.father.id) + X.get(f.mother.id)) / 2 : 0})).sort((a, b) => a.mid - b.mid);
      const blocks = [];
      const place = (p, blk) => { if (done.has(p.id) || p.gen !== g) return; done.add(p.id); blk.push(p); p.spouses.forEach(s => { if (s.gen === g && !s.parents && !done.has(s.id)) { done.add(s.id); blk.push(s); } }); };
      if (gi === 0) { const blk = []; list.forEach(p => place(p, blk)); blocks.push({blk, mid: null}); }
      else { fams.forEach(({f, mid}) => { const blk = []; f.kids.filter(k => k.gen === g).forEach(k => place(k, blk)); if (blk.length) blocks.push({blk, mid}); }); const rest = []; list.forEach(p => place(p, rest)); if (rest.length) blocks.push({blk: rest, mid: null}); }
      let cursor = -Infinity;
      blocks.forEach(({blk, mid}) => { let x0 = mid === null ? cursor + 1 : mid - (blk.length - 1) / 2; if (x0 < cursor + 1) x0 = cursor + 1; if (!Number.isFinite(x0)) x0 = 0; blk.forEach((p, k) => { X.set(p.id, typeof p.x === "number" ? p.x : x0 + k); seq.push(p); }); cursor = x0 + blk.length - 1; });
    });
    const xs = [...X.values()], mn = Math.min(...xs); X.forEach((v, k) => X.set(k, v - mn));
    const labels = new Map(); gens.forEach(g => byGen(g).sort((a, b) => X.get(a.id) - X.get(b.id)).forEach((p, i) => labels.set(p.id, `${ROMAN[g] || g}-${i + 1}`)));
    return {X, gens, labels, width: Math.max(...X.values()) + 1};
  }
  function pedigreeAnalysis(b) {
    const ped = pedigreeModel(b), L = layoutPedigree(ped), lab = p => L.labels.get(p.id);
    const res = {};
    MODES.forEach(m => { const r = solveMode(ped, m.key); res[m.key] = {possible: r.ok, reason: r.ok === false ? whyNot(ped, m.key, lab) : r.reason || "",
      example: r.ok ? [...ped.P.values()].sort((x, y) => (L.labels.get(x.id) < L.labels.get(y.id) ? -1 : 1)).map(p => `${lab(p)} ${showGeno(m.key, r.assign.get(p.id).g, r.assign.get(p.id).sx)}`) : null}; });
    return {ped, layout: L, modes: res, consistent: MODES.filter(m => res[m.key].possible).map(m => m.key)};
  }
  function pedigreeWidget(stage, b) {
    let an; try { an = pedigreeAnalysis(b); } catch (e) { fail(stage, "This pedigree could not be drawn: " + e.message); return; }
    const {ped, layout: L} = an, wrap = h("div", "sim pd", stage), sp = 64, R = 14, gy = 90, left = 46;
    const W = Math.max(320, left + L.width * sp + 20), H = L.gens.length * gy + 20, gIdx = new Map(L.gens.map((g, i) => [g, i]));
    const svg = el("svg", {viewBox: `0 0 ${W} ${H}`, class: "sim-svg pd-svg", role: "img", "aria-label": b.caption || "Pedigree chart"}, wrap);
    const px = p => left + 30 + L.X.get(p.id) * sp, py = p => 34 + gIdx.get(p.gen) * gy;
    L.gens.forEach((g, i) => { el("text", {x: 14, y: 38 + i * gy, class: "pd-gen"}, svg).textContent = ROMAN[g] || String(g); });
    const lines = el("g", {}, svg), syms = el("g", {}, svg);
    ped.fams.forEach(f => {
      const a = f.father, m = f.mother, x1 = Math.min(px(a), px(m)) + R, x2 = Math.max(px(a), px(m)) - R, y = py(a), ym = (py(a) + py(m)) / 2;
      el("path", {d: `M${x1} ${py(px(a) < px(m) ? a : m)}L${x2} ${py(px(a) < px(m) ? m : a)}`, class: "pd-line"}, lines);
      if (f.consang) el("path", {d: `M${x1} ${y + 4}L${x2} ${y + 4}`, class: "pd-line"}, lines);
      if (!f.kids.length) return;
      const mx = (px(a) + px(m)) / 2, kidY = py(f.kids[0]), sib = kidY - R - 18, kx = f.kids.map(px);
      el("path", {d: `M${mx} ${ym}L${mx} ${sib}M${Math.min(mx, ...kx)} ${sib}L${Math.max(mx, ...kx)} ${sib}` + f.kids.map(k => `M${px(k)} ${sib}L${px(k)} ${py(k) - R}`).join(""), class: "pd-line"}, lines);
    });
    ped.P.forEach(p => {
      const x = px(p), y = py(p), g = el("g", {class: "pd-person" + (p.affected === true ? " pd-aff" : "")}, syms);
      const shape = () => (p.sex === "m" ? el("rect", {x: x - R, y: y - R, width: 2 * R, height: 2 * R}, g) : p.sex === "f" ? el("circle", {cx: x, cy: y, r: R}, g) : el("path", {d: `M${x} ${y - R - 2}L${x + R + 2} ${y}L${x} ${y + R + 2}L${x - R - 2} ${y}Z`}, g));
      shape().setAttribute("class", "pd-sym" + (p.affected === true ? " pd-fill" : ""));
      if (p.carrier) { if (b.carrierStyle === "dot") el("circle", {cx: x, cy: y, r: 4, class: "pd-fill pd-dot"}, g); else el("path", {d: p.sex === "f" ? `M${x} ${y - R}A${R} ${R} 0 0 0 ${x} ${y + R}Z` : `M${x - R} ${y - R}H${x}V${y + R}H${x - R}Z`, class: "pd-fill pd-half"}, g); }
      if (p.affected !== true && p.affected !== false) el("text", {x, y: y + 5, class: "pd-q", "text-anchor": "middle"}, g).textContent = "?";
      el("text", {x, y: y + R + 15, class: "pd-num", "text-anchor": "middle"}, g).textContent = L.labels.get(p.id).split("-")[1];
      if (p.label) el("text", {x, y: y + R + 28, class: "pd-note", "text-anchor": "middle"}, g).textContent = p.label;
    });
    const key = h("div", "pd-key", wrap); key.textContent = "□ male  ○ female  ■● affected  ◧ carrier (heterozygous, unaffected)  ? unknown";
    if (b.quiz === false) return;
    h("div", "pd-qtitle", wrap, b.question || "Which modes of inheritance are possible for this pedigree? (single gene, full penetrance)");
    const btns = h("div", "sim-btns pd-modes", wrap), out = h("div", "sim-note", wrap); out.setAttribute("aria-live", "polite");
    const tried = new Set();
    MODES.forEach(m => { const bt = button(btns, m.name, () => {
      const r = an.modes[m.key]; tried.add(m.key);
      if (r.possible === null) { out.className = "sim-note"; out.textContent = `${m.name}: cannot decide. ${r.reason}`; return; }
      bt.classList.add(r.possible ? "pd-yes" : "pd-no");
      out.className = "sim-note " + (r.possible ? "pd-ok" : "pd-bad"); out.innerHTML = "";
      h("b", "", out, `${m.name}: ${r.possible ? "possible." : "impossible."} `);
      out.appendChild(document.createTextNode(r.possible ? `One set of genotypes that fits: ${r.example.slice(0, 14).join(", ")}${r.example.length > 14 ? ", …" : ""}. Possible does not mean certain: check the other modes too.` : r.reason));
      if (b.answer && b.answer === m.key) h("div", "pd-intended", out, "This is the mode the lesson intends as most likely" + (b.explain ? ": " + b.explain : "."));
    }, "btn small quiet"); bt.dataset.mode = m.key; });
    button(btns, "Show all", () => { out.className = "sim-note"; out.innerHTML = ""; MODES.forEach(m => { const r = an.modes[m.key]; h("div", r.possible ? "pd-okline" : "pd-badline", out, `${r.possible ? "✓" : r.possible === false ? "✗" : "?"} ${m.name}${r.possible === false ? ": " + r.reason : ""}`); }); if (b.explain) h("div", "pd-intended", out, b.explain); }, "btn small");
  }
  S.checkers.pedigree = b => { const e = []; try { const a = pedigreeAnalysis(b); if (!a.consistent.length) e.push("no mode of inheritance fits this pedigree; check the data"); if (b.answer !== undefined) { if (!MODES.some(m => m.key === b.answer)) e.push(`answer must be one of ${MODES.map(m => m.key).join(", ")}`); else if (!a.modes[b.answer].possible) e.push(`answer ${b.answer} is impossible for this pedigree: ${a.modes[b.answer].reason}`); } } catch (x) { e.push(x.message); } return e; };

  /* ======================= 6. Hodgkin–Huxley action potential ======================= */
  const HH = {C: 1, gNa: 120, gK: 36, gL: 0.3, ENa: 50, EK: -77, EL: -54.387};
  const vtrap = (x, y) => (Math.abs(x / y) < 1e-6 ? y * (1 + x / y / 2) : x / (1 - Math.exp(-x / y)));
  const am = V => 0.1 * vtrap(V + 40, 10), bm = V => 4 * Math.exp(-(V + 65) / 18), ah = V => 0.07 * Math.exp(-(V + 65) / 20), bh = V => 1 / (1 + Math.exp(-(V + 35) / 10)), an_ = V => 0.01 * vtrap(V + 55, 10), bn = V => 0.125 * Math.exp(-(V + 65) / 80);
  const hhRates = V => ({am: am(V), bm: bm(V), ah: ah(V), bh: bh(V), an: an_(V), bn: bn(V)});
  function simulateHH(cfg) {
    const dt = num(cfg.dt, 0.01), tmax = num(cfg.tmax, 30), t0 = num(cfg.t0, 2), I = num(cfg.I, 10), dur = num(cfg.dur, 1), gNa = cfg.ttx ? 0 : HH.gNa, gK = cfg.tea ? 0 : HH.gK;
    const I2 = num(cfg.I2, 0), t2 = t0 + num(cfg.delay, 10), dur2 = num(cfg.dur2, dur);
    const stim = t => (t >= t0 && t < t0 + dur ? I : 0) + (I2 && t >= t2 && t < t2 + dur2 ? I2 : 0);
    let V = -65; const r0 = hhRates(V); let m = r0.am / (r0.am + r0.bm), hh = r0.ah / (r0.ah + r0.bh), n = r0.an / (r0.an + r0.bn);
    const f = (y, t) => { const [v, mm, h2, nn] = y, r = hhRates(v); const iNa = gNa * mm * mm * mm * h2 * (v - HH.ENa), iK = gK * nn * nn * nn * nn * (v - HH.EK), iL = HH.gL * (v - HH.EL);
      return [(stim(t) - iNa - iK - iL) / HH.C, r.am * (1 - mm) - r.bm * mm, r.ah * (1 - h2) - r.bh * h2, r.an * (1 - nn) - r.bn * nn]; };
    const steps = Math.round(tmax / dt), every = Math.max(1, Math.round(steps / 3000)), out = {t: [], V: [], m: [], h: [], n: [], gNa: [], gK: [], I: []};
    let y = [V, m, hh, n], t = 0, spikes = 0, above = false, peak = -Infinity;
    const rec = () => { out.t.push(t); out.V.push(y[0]); out.m.push(y[1]); out.h.push(y[2]); out.n.push(y[3]); out.gNa.push(gNa * y[1] ** 3 * y[2]); out.gK.push(gK * y[3] ** 4); out.I.push(stim(t)); };
    rec();
    for (let k = 1; k <= steps; k++) {
      const add = (a, b2, s) => a.map((v, i) => v + s * b2[i]); const k1 = f(y, t), k2 = f(add(y, k1, dt / 2), t + dt / 2), k3 = f(add(y, k2, dt / 2), t + dt / 2), k4 = f(add(y, k3, dt), t + dt);
      y = y.map((v, i) => v + dt / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])); t = k * dt;
      if (y[0] > 0 && !above) { spikes++; above = true; } else if (y[0] < -20) above = false;
      if (y[0] > peak) peak = y[0];
      if (k % every === 0) rec();
    }
    return Object.assign(out, {spikes, peak, rest: -65, t0, dur});
  }
  // Smallest current (µA/cm²) of this duration that fires a spike (bisection).
  function hhThreshold(cfg) {
    const base = Object.assign({}, cfg, {I2: 0, tmax: num(cfg.t0, 2) + num(cfg.dur, 1) + 15, dt: 0.02});
    const fires = I => simulateHH(Object.assign({}, base, {I})).spikes > 0;
    let lo = 0, hi = 200; if (!fires(hi)) return null;
    for (let k = 0; k < 16; k++) { const mid = (lo + hi) / 2; if (fires(mid)) hi = mid; else lo = mid; }
    return hi;
  }
  function membraneWidget(stage, b) {
    const errs = S.checkers.membrane(b); if (errs.length) { fail(stage, "This membrane simulation could not start: " + errs.join("; ")); return; }
    const c = {I: num(b.I, 10), dur: num(b.dur, 1), tmax: num(b.tmax, 30), t0: num(b.t0, 2), ttx: !!b.ttx, tea: !!b.tea, I2: num(b.I2, 0), delay: num(b.delay, 10)};
    const wrap = h("div", "sim", stage), views = h("div", "sim-views", wrap), ctrl = h("div", "sim-ctrl", wrap), read = h("div", "sim-read", wrap), note = h("div", "sim-note", wrap);
    let res, thr, shown = 1, playing = false, raf = 0, last = 0;
    slider(ctrl, "Stimulus I", 0, num(b.Imax, 50), 0.5, c.I, "µA/cm²", v => { c.I = v; run(false); }, 1);
    slider(ctrl, "Duration", 0.1, 10, 0.1, c.dur, "ms", v => { c.dur = v; run(true); }, 1);
    slider(ctrl, "Time shown", 10, 100, 5, c.tmax, "ms", v => { c.tmax = v; run(false); }, 0);
    if (b.I2 !== undefined) { slider(ctrl, "2nd pulse I", 0, num(b.Imax, 50), 0.5, c.I2, "µA/cm²", v => { c.I2 = v; run(false); }, 1); slider(ctrl, "2nd pulse delay", 1, 30, 0.5, c.delay, "ms", v => { c.delay = v; run(false); }, 1); }
    const tg = (lab, k) => { const row = h("label", "sim-toggle", ctrl), i = h("input", "", row); i.type = "checkbox"; i.checked = c[k]; h("span", "", row, " " + lab); i.addEventListener("change", () => { c[k] = i.checked; run(true); }); };
    tg("TTX (blocks Na⁺ channels)", "ttx"); tg("TEA (blocks K⁺ channels)", "tea");
    const btns = h("div", "sim-btns", ctrl), playB = button(btns, "▶ Animate", () => (playing ? pause() : play())), tOut = h("span", "sim-time", btns);
    function run(newThr) { pause(); res = simulateHH(c); if (newThr || thr === undefined) thr = hhThreshold(c); shown = res.t.length; draw(); }
    function play() { shown = 1; playing = true; last = 0; playB.textContent = "❚❚ Pause"; raf = requestAnimationFrame(frame); }
    function pause() { playing = false; cancelAnimationFrame(raf); playB.textContent = "▶ Animate"; }
    function frame(ts) { if (!playing) return; const dt = Math.min(0.05, (ts - (last || ts)) / 1000); last = ts; shown = Math.min(res.t.length, shown + Math.max(1, Math.round(dt * res.t.length / 5))); draw(); if (shown >= res.t.length) { pause(); return; } raf = requestAnimationFrame(frame); }
    function draw() {
      views.innerHTML = ""; read.innerHTML = ""; const T = res.t.slice(0, shown), tm = c.tmax;
      const p1 = plotBox(views, {box: [0, tm, -100, 60], xlabel: "time (ms)", ylabel: "V (mV)", title: "Membrane potential", H: 250});
      const stimSegs = []; for (let i = 0; i < res.t.length; i++) if (res.I[i] && (!i || !res.I[i - 1])) stimSegs.push(i);
      stimSegs.forEach(i => { let j = i; while (j < res.I.length && res.I[j]) j++; el("rect", {x: p1.F.X(res.t[i]), y: p1.F.Y(60), width: Math.max(1.5, p1.F.X(res.t[Math.min(j, res.t.length - 1)]) - p1.F.X(res.t[i])), height: p1.F.Y(-100) - p1.F.Y(60), class: "mb-stim"}, p1.g); });
      [[HH.ENa, "E_Na"], [HH.EK, "E_K"]].forEach(([v, l]) => { el("line", {x1: p1.F.X(0), x2: p1.F.X(tm), y1: p1.F.Y(v), y2: p1.F.Y(v), class: "en-guide sim-c4"}, p1.g); el("text", {x: p1.F.X(tm) - 4, y: p1.F.Y(v) - 3, class: "sim-legend", "text-anchor": "end"}, p1.g).textContent = l; });
      el("path", {d: pathXY(p1.F, T, res.V.slice(0, shown)), class: "sim-curve sim-c0"}, p1.fg);
      const p2 = plotBox(views, {box: [0, tm, 0, 1], xlabel: "time (ms)", ylabel: "gate open fraction", title: "Gating variables", H: 210});
      [["m (Na activation)", res.m, "sim-c1"], ["h (Na inactivation)", res.h, "sim-c2"], ["n (K activation)", res.n, "sim-c3"]].forEach(([, a, cl]) => el("path", {d: pathXY(p2.F, T, a.slice(0, shown)), class: "sim-curve " + cl}, p2.fg));
      legend(p2.svg, p2.F, [["m", "sim-c1"], ["h", "sim-c2"], ["n", "sim-c3"]]);
      const gmax = Math.max(10, ...res.gNa, ...res.gK) * 1.1;
      const p3 = plotBox(views, {box: [0, tm, 0, gmax], xlabel: "time (ms)", ylabel: "g (mS/cm²)", title: "Conductances", H: 210});
      el("path", {d: pathXY(p3.F, T, res.gNa.slice(0, shown)), class: "sim-curve sim-c1"}, p3.fg); el("path", {d: pathXY(p3.F, T, res.gK.slice(0, shown)), class: "sim-curve sim-c3"}, p3.fg);
      legend(p3.svg, p3.F, [["g_Na = ḡNa·m³h", "sim-c1"], ["g_K = ḡK·n⁴", "sim-c3"]]);
      const restI = Math.max(0, res.t.findIndex(t => t >= c.t0) - 1);
      readout(read, "Resting V", `${res.V[restI].toFixed(1)} mV`); readout(read, "Peak V", `${res.peak.toFixed(1)} mV`); readout(read, "Spikes", String(res.spikes));
      readout(read, `Threshold for a ${c.dur} ms pulse`, thr === null ? "no spike up to 200 µA/cm²" : `${thr.toFixed(2)} µA/cm²`); readout(read, "Charge delivered", `${(c.I * c.dur / 1000).toFixed(3)} µC/cm²`);
      tOut.textContent = `t = ${T[T.length - 1].toFixed(1)} ms`;
      note.textContent = c.ttx ? "TTX blocks voltage-gated Na⁺ channels: there is no regenerative upstroke, only a passive response to the stimulus." : c.tea && res.spikes ? "TEA blocks K⁺ channels: the upstroke still happens, but repolarisation is slow (only Na⁺ inactivation and leak bring V back), giving a long plateau." :
        res.spikes ? `Above threshold: Na⁺ activation (m) is fast and regenerative, then Na⁺ inactivation (h) and the slower K⁺ activation (n) repolarise the membrane and cause the after-hyperpolarisation towards E_K. The spike is all-or-none.${c.I2 ? " A second pulse soon after the first meets h still low and n still high (refractory period)." : ""}` :
        thr !== null ? `Below threshold (${thr.toFixed(2)} µA/cm² for this duration): the depolarisation decays back to rest. Shorter pulses need larger currents (strength–duration curve).` : "No spike.";
    }
    run(true);
  }
  S.checkers.membrane = b => { const e = []; const chk = (k, lo, hi) => { if (b[k] !== undefined && !(typeof b[k] === "number" && b[k] >= lo && b[k] <= hi)) e.push(`${k} must be a number from ${lo} to ${hi}`); };
    chk("I", 0, 200); chk("dur", 0.01, 100); chk("tmax", 1, 200); chk("t0", 0, 100); chk("I2", 0, 200); chk("delay", 0, 100); chk("Imax", 1, 500);
    if (!e.length) { const r = simulateHH({I: num(b.I, 10), dur: num(b.dur, 1), tmax: Math.min(num(b.tmax, 30), 60), ttx: b.ttx, tea: b.tea, I2: num(b.I2, 0), delay: num(b.delay, 10)}); if (!r.V.every(Number.isFinite)) e.push("simulation became unstable"); } return e; };

  reg("punnett", punnettWidget); reg("translate", translateWidget); reg("drift", driftWidget); reg("enzyme", enzymeWidget); reg("pedigree", pedigreeWidget); reg("membrane", membraneWidget);
  S.life = {cross, parseAuto, parseX, gametesOf, genePhen, cleanDNA, complement, codingStrand, transcribe, translate, codonAA, mutate, classify, AA3, binomial, nextP, simulateDrift, hardyWeinberg, enzymeFactors, rate,
    pedigreeModel, solveMode, pedigreeAnalysis, layoutPedigree, MODES, simulateHH, hhThreshold, hhRates, HH, rng};
  if (typeof module !== "undefined") module.exports = S.life;
})(typeof window !== "undefined" ? window : globalThis);
