/* Genius Academy simulation toolkit: informatics (IOI / USACO) widgets.
   - "algo":  step-through visualiser for classic algorithms (sorting, searching, stacks, graphs, DSU, MST, shortest paths).
   - "dp":    dynamic-programming table filler with the recurrence written out for every cell, then a trace-back.
   - "trace": code tracer for a short pseudocode program with an author-supplied execution trace.
   Pure logic lives in GASim.cs and runs in Node; every algorithm precomputes an array of frames.
   See docs/sims/sims-cs.md. */
(function (root) {
  "use strict";
  const S = root.GASim;
  const W = 600, X0 = 84, GH = 290, ROWH = 52, MAXF = 4000, INF = Infinity;

  /* ---------------- small helpers ---------------- */
  const fv = v => (v === INF ? "∞" : v === -INF ? "−∞" : typeof v === "number" ? String(Math.round(v * 1e6) / 1e6).replace("-", "−") : v == null ? "" : String(v));
  const q = s => `'${s}'`;
  function rec(keys) {
    const frames = [], cnt = {}; keys.forEach(k => { cnt[k] = 0; });
    return {frames, cnt, add(k, d = 1) { cnt[k] = (cnt[k] || 0) + d; }, set(k, v) { cnt[k] = v; },
      push(f) { f.cnt = Object.assign({}, cnt); frames.push(f); if (frames.length > MAXF) throw new Error(`more than ${MAXF} steps; use a smaller input`); }};
  }
  const rng = (a, b, role, r = {}) => { for (let i = a; i <= b; i++) r[i] = role; return r; };
  const dimOut = (n, lo, hi, r = {}) => { for (let i = 0; i < n; i++) if (i < lo || i > hi) r[i] = "dim"; return r; };

  /* ---------------- input validation and parsing ---------------- */
  function nums(x, name = "data", lo = 1, hi = 32) {
    if (!Array.isArray(x)) throw new Error(`"${name}" must be an array of numbers`);
    if (x.length < lo || x.length > hi) throw new Error(`"${name}" needs ${lo} to ${hi} numbers (it has ${x.length})`);
    x.forEach(v => { if (typeof v !== "number" || !Number.isFinite(v)) throw new Error(`"${name}" contains something that is not a number: ${JSON.stringify(v)}`); });
    return x.slice();
  }
  const num = (x, name) => { if (typeof x !== "number" || !Number.isFinite(x)) throw new Error(`"${name}" must be a number`); return x; };
  const int = (x, name, lo, hi) => { if (!Number.isInteger(x) || x < lo || x > hi) throw new Error(`"${name}" must be a whole number from ${lo} to ${hi}`); return x; };
  const str = (x, name, lo, hi) => { if (typeof x !== "string") throw new Error(`"${name}" must be a string`); if (x.length < lo || x.length > hi) throw new Error(`"${name}" must have ${lo} to ${hi} characters`); return x; };
  function sorted(a) { for (let i = 1; i < a.length; i++) if (a[i] < a[i - 1]) throw new Error(`"data" must be sorted in increasing order for this algorithm (a[${i - 1}] = ${a[i - 1]} > a[${i}] = ${a[i]})`); return a; }
  function parseNums(s, name = "list") {
    const t = String(s).split(/[\s,;]+/).filter(Boolean);
    return t.map(x => { const v = Number(x); if (!Number.isFinite(v)) throw new Error(`${name}: "${x}" is not a number`); return v; });
  }
  function parseNum(s, name) { const t = String(s).trim(); const v = Number(t); if (!t || !Number.isFinite(v)) throw new Error(`${name}: "${s}" is not a number`); return v; }
  function parseNode(tok, g) {
    if (g && Array.isArray(g.labels)) { if (g.labels.map(String).includes(tok)) return tok; throw new Error(`unknown node "${tok}" (nodes are ${g.labels.join(", ")})`); }
    const v = Number(tok); if (!Number.isInteger(v)) throw new Error(`"${tok}" is not a node number`); return v;
  }
  function parseEdges(s, g) {
    return String(s).split(/[,;\n]+/).map(x => x.trim()).filter(Boolean).map(item => {
      const t = item.split(/[\s:]+/).filter(Boolean);
      if (t.length < 2 || t.length > 3) throw new Error(`edge "${item}" should look like "u v" or "u v weight"`);
      const e = [parseNode(t[0], g), parseNode(t[1], g)]; if (t.length === 3) e.push(parseNum(t[2], `weight in "${item}"`)); return e;
    });
  }
  const labOf = (g, x) => (typeof x === "number" && g && Array.isArray(g.labels) ? g.labels[x] : x);
  const fmtEdges = g => ((g && g.edges) || []).map(e => `${labOf(g, e[0])} ${labOf(g, e[1])}${e.length > 2 ? " " + e[2] : ""}`).join(", ");

  /* ---------------- graph model ---------------- */
  function graphOf(g) {
    if (!g || typeof g !== "object") throw new Error(`"graph" is missing`);
    const labels = Array.isArray(g.labels) ? g.labels.map(String) : null, n = labels ? labels.length : g.n;
    if (!Number.isInteger(n) || n < 1 || n > 16) throw new Error(`the graph needs 1 to 16 nodes (give "n" or "labels")`);
    if (labels && new Set(labels).size !== n) throw new Error(`node labels must be different`);
    const idx = x => {
      if (Number.isInteger(x) && x >= 0 && x < n) return x;
      if (labels && labels.includes(String(x))) return labels.indexOf(String(x));
      throw new Error(`unknown node ${JSON.stringify(x)} in the graph`);
    };
    if (!Array.isArray(g.edges)) throw new Error(`"graph.edges" must be an array of [u, v] or [u, v, w]`);
    if (g.edges.length > 40) throw new Error(`at most 40 edges`);
    const edges = g.edges.map((e, k) => {
      if (!Array.isArray(e) || e.length < 2 || e.length > 3) throw new Error(`edge ${k} must be [u, v] or [u, v, w]`);
      const w = e.length > 2 ? e[2] : 1; if (typeof w !== "number" || !Number.isFinite(w)) throw new Error(`edge ${k} has a weight that is not a number`);
      return {u: idx(e[0]), v: idx(e[1]), w, k, hasW: e.length > 2};
    });
    const directed = !!g.directed, adj = Array.from({length: n}, () => []);
    edges.forEach(e => { adj[e.u].push({to: e.v, w: e.w, k: e.k}); if (!directed && e.u !== e.v) adj[e.v].push({to: e.u, w: e.w, k: e.k}); });
    adj.forEach(l => l.sort((a, b) => a.to - b.to || a.k - b.k));
    const start = g.start === undefined ? 0 : idx(g.start);
    if (g.pos !== undefined && (!Array.isArray(g.pos) || g.pos.length !== n || g.pos.some(p => !Array.isArray(p) || p.length !== 2 || !p.every(Number.isFinite)))) throw new Error(`"graph.pos" must list one [x, y] pair (0 to 100) per node`);
    const L = i => (labels ? labels[i] : String(i));
    return {n, labels, L, edges, directed, adj, start, pos: g.pos || null, weighted: edges.some(e => e.hasW), ar: directed ? "→" : "–"};
  }

  /* =============== array algorithms =============== */
  function sorter(a, keys) {
    const R = rec(keys), done = new Set();
    const F = (note, roles = {}, ptr = {}, rows) => { const r = {}; done.forEach(i => { r[i] = "done"; }); R.push({a: a.slice(), roles: Object.assign(r, roles), ptr, rows, note}); };
    return {R, done, F, all() { for (let i = 0; i < a.length; i++) done.add(i); }};
  }
  function bubble(a) {
    a = a.slice(); const n = a.length, {R, done, F, all} = sorter(a, ["comparisons", "swaps"]);
    F("Bubble sort: walk left to right and swap neighbours that are out of order. After each pass the largest remaining value has bubbled to the end.");
    for (let p = 0; p < n - 1; p++) {
      let swapped = false;
      for (let j = 0; j < n - 1 - p; j++) {
        const x = a[j], y = a[j + 1], P = {j, "j+1": j + 1}, C = {[j]: "cmp", [j + 1]: "cmp"}; R.add("comparisons");
        if (x > y) { F(`Compare ${fv(x)} and ${fv(y)}: ${fv(x)} > ${fv(y)}, so swap.`, C, P); a[j] = y; a[j + 1] = x; R.add("swaps"); swapped = true; F(`Swapped: ${fv(y)} now comes before ${fv(x)}.`, {[j]: "swap", [j + 1]: "swap"}, P); }
        else F(`Compare ${fv(x)} and ${fv(y)}: ${fv(x)} ≤ ${fv(y)}, so leave them.`, C, P);
      }
      done.add(n - 1 - p);
      if (!swapped) { all(); F(`Pass ${p + 1} made no swaps, so the array is already sorted: stop early. ${R.cnt.comparisons} comparisons, ${R.cnt.swaps} swaps.`); return {frames: R.frames, result: a}; }
      F(`End of pass ${p + 1}: ${fv(a[n - 1 - p])} is now in its final place.`);
    }
    all(); F(`Sorted after ${R.cnt.comparisons} comparisons and ${R.cnt.swaps} swaps. Bubble sort is O(n²).`);
    return {frames: R.frames, result: a};
  }
  function insertion(a) {
    a = a.slice(); const n = a.length, {R, F, all} = sorter(a, ["comparisons", "swaps"]);
    F("Insertion sort: the left part is kept sorted. Take the next value and slide it left until the value before it is not bigger.", n ? {0: "part"} : {});
    for (let i = 1; i < n; i++) {
      F(`Insert ${fv(a[i])} into the sorted part a[0..${i - 1}].`, rng(0, i - 1, "part", {[i]: "active"}), {i});
      let j = i;
      while (j > 0) {
        R.add("comparisons"); const x = a[j - 1], y = a[j], base = rng(0, i, "part");
        if (x > y) {
          F(`Compare ${fv(x)} and ${fv(y)}: ${fv(x)} > ${fv(y)}, so swap them (${fv(y)} moves left).`, Object.assign(base, {[j - 1]: "cmp", [j]: "cmp"}), {i, j});
          a[j - 1] = y; a[j] = x; R.add("swaps"); j--;
          if (j === 0) F(`${fv(y)} reached the front: it is the smallest so far.`, Object.assign(rng(0, i, "part"), {0: "swap"}), {i, j});
        } else { F(`Compare ${fv(x)} and ${fv(y)}: ${fv(x)} ≤ ${fv(y)}, so ${fv(y)} stays here. a[0..${i}] is sorted.`, Object.assign(base, {[j - 1]: "cmp", [j]: "cmp"}), {i, j}); break; }
      }
    }
    all(); F(`Sorted after ${R.cnt.comparisons} comparisons and ${R.cnt.swaps} swaps. Insertion sort is O(n²) in the worst case but fast on nearly sorted input.`);
    return {frames: R.frames, result: a};
  }
  function selection(a) {
    a = a.slice(); const n = a.length, {R, done, F, all} = sorter(a, ["comparisons", "swaps"]);
    F("Selection sort: find the smallest value in the unsorted part and swap it to the front of that part.");
    for (let i = 0; i < n - 1; i++) {
      let m = i; F(`Pass ${i + 1}: find the smallest value in a[${i}..${n - 1}]. Start with ${fv(a[i])} as the minimum.`, {[i]: "active"}, {i, min: m});
      for (let j = i + 1; j < n; j++) {
        R.add("comparisons");
        if (a[j] < a[m]) { F(`Compare ${fv(a[j])} with the current minimum ${fv(a[m])}: ${fv(a[j])} < ${fv(a[m])}, so ${fv(a[j])} is the new minimum.`, {[j]: "cmp", [m]: "cmp"}, {i, j, min: j}); m = j; }
        else F(`Compare ${fv(a[j])} with the current minimum ${fv(a[m])}: ${fv(a[j])} ≥ ${fv(a[m])}, keep ${fv(a[m])}.`, {[j]: "cmp", [m]: "cmp"}, {i, j, min: m});
      }
      if (m !== i) { const t = a[i]; a[i] = a[m]; a[m] = t; R.add("swaps"); done.add(i); F(`Swap the minimum ${fv(a[i])} into position ${i}. It is now final.`, {[i]: "swap", [m]: "swap"}, {i, min: m}); }
      else { done.add(i); F(`${fv(a[i])} is already the minimum and already at position ${i}: no swap needed.`, {}, {i}); }
    }
    all(); F(`Sorted after ${R.cnt.comparisons} comparisons and ${R.cnt.swaps} swaps. Selection sort always makes n(n−1)/2 comparisons but at most n − 1 swaps.`);
    return {frames: R.frames, result: a};
  }
  function mergeSort(a) {
    a = a.slice(); const n = a.length, R = rec(["comparisons", "writes"]);
    const F = (note, roles = {}, ptr = {}, rows) => R.push({a: a.slice(), roles, ptr, rows, note});
    F("Merge sort: split the array in halves, sort each half, then merge the two sorted halves by repeatedly taking the smaller front value.");
    (function ms(l, r) {
      if (l >= r) return;
      const m = (l + r) >> 1;
      F(`Split a[${l}..${r}] into a[${l}..${m}] and a[${m + 1}..${r}].`, dimOut(n, l, r, Object.assign(rng(l, m, "part"), rng(m + 1, r, "win"))), {l, r});
      ms(l, m); ms(m + 1, r);
      const buf = [], row = () => [{label: "merged", vals: buf.slice(), align: true, off: l}];
      let i = l, j = m + 1;
      F(`Merge the sorted halves a[${l}..${m}] and a[${m + 1}..${r}].`, dimOut(n, l, r, Object.assign(rng(l, m, "part"), rng(m + 1, r, "win"))), {i, j}, row());
      while (i <= m && j <= r) {
        R.add("comparisons"); R.add("writes");
        if (a[i] <= a[j]) { buf.push(a[i]); F(`Compare ${fv(a[i])} and ${fv(a[j])}: ${fv(a[i])} ≤ ${fv(a[j])}, take ${fv(a[i])} from the left half.`, dimOut(n, l, r, {[i]: "swap", [j]: "cmp"}), {i, j}, row()); i++; }
        else { buf.push(a[j]); F(`Compare ${fv(a[i])} and ${fv(a[j])}: ${fv(a[i])} > ${fv(a[j])}, take ${fv(a[j])} from the right half.`, dimOut(n, l, r, {[i]: "cmp", [j]: "swap"}), {i, j}, row()); j++; }
      }
      if (i <= m || j <= r) {
        const rest = i <= m ? a.slice(i, m + 1) : a.slice(j, r + 1); rest.forEach(v => buf.push(v)); R.add("writes", rest.length);
        F(`The ${i <= m ? "right" : "left"} half is used up, so copy what is left of the ${i <= m ? "left" : "right"} half: ${rest.map(fv).join(", ")}.`, dimOut(n, l, r), {}, row());
      }
      for (let k = 0; k < buf.length; k++) a[l + k] = buf[k];
      F(`Copy the merged run back: a[${l}..${r}] is now sorted.`, dimOut(n, l, r, rng(l, r, "part")), {});
    })(0, n - 1);
    F(`Sorted with ${R.cnt.comparisons} comparisons. Merge sort is O(n log n) and stable.`, rng(0, n - 1, "done"));
    return {frames: R.frames, result: a};
  }
  function quickSort(a) {
    a = a.slice(); const n = a.length, {R, done, F, all} = sorter(a, ["comparisons", "swaps"]);
    const dimmed = (lo, hi, roles) => { const r = dimOut(n, lo, hi); done.forEach(i => { delete r[i]; }); return Object.assign(r, roles); };
    F("Quick sort (Lomuto partition): pick the last element as pivot, move every smaller value to its left, put the pivot between, then sort both sides.");
    (function qs(lo, hi) {
      if (lo > hi) return;
      if (lo === hi) { done.add(lo); F(`a[${lo}..${hi}] has one element, ${fv(a[lo])}, so it is already in place.`, dimmed(lo, hi, {}), {lo}); return; }
      const p = a[hi]; let i = lo;
      F(`Partition a[${lo}..${hi}] around the pivot ${fv(p)} (the last element). i marks where the next value smaller than the pivot will go.`, dimmed(lo, hi, {[hi]: "pivot"}), {i, pivot: hi});
      for (let j = lo; j < hi; j++) {
        R.add("comparisons"); const x = a[j];
        if (x < p) {
          if (i !== j) { a[j] = a[i]; a[i] = x; R.add("swaps"); F(`Compare ${fv(x)} with pivot ${fv(p)}: ${fv(x)} < ${fv(p)}, so swap it into position i = ${i}, then move i right.`, dimmed(lo, hi, {[hi]: "pivot", [i]: "swap", [j]: "swap"}), {i: i + 1, j, pivot: hi}); }
          else F(`Compare ${fv(x)} with pivot ${fv(p)}: ${fv(x)} < ${fv(p)} and it is already at position i = ${i}; just move i right.`, dimmed(lo, hi, {[hi]: "pivot", [j]: "cmp"}), {i: i + 1, j, pivot: hi});
          i++;
        } else F(`Compare ${fv(x)} with pivot ${fv(p)}: ${fv(x)} ≥ ${fv(p)}, so it stays on the right side.`, dimmed(lo, hi, {[hi]: "pivot", [j]: "cmp"}), {i, j, pivot: hi});
      }
      if (i !== hi) { a[hi] = a[i]; a[i] = p; R.add("swaps"); }
      done.add(i);
      F(`Put the pivot ${fv(p)} at position ${i}: everything left of it is smaller, everything right of it is ≥ ${fv(p)}. The pivot is now in its final place.`, dimmed(lo, hi, {[i]: "pivot"}), {i});
      qs(lo, i - 1); qs(i + 1, hi);
    })(0, n - 1);
    all(); F(`Sorted with ${R.cnt.comparisons} comparisons and ${R.cnt.swaps} swaps. Quick sort averages O(n log n), but a bad pivot (e.g. already sorted input) gives O(n²).`);
    return {frames: R.frames, result: a};
  }
  function countingSort(a) {
    a.forEach(v => { if (!Number.isInteger(v) || v < 0 || v > 40) throw new Error(`counting sort needs whole numbers from 0 to 40 (got ${v})`); });
    const n = a.length, K = Math.max(...a), cnt = Array(K + 1).fill(0), out = [], R = rec(["reads", "writes"]);
    const rows = (hi = {}) => [{label: "count", vals: cnt.slice(), sub: cnt.map((_, v) => v), roles: hi}, {label: "output", vals: out.slice(), align: true, off: 0}];
    R.push({a: a.slice(), roles: {}, ptr: {}, rows: rows(), note: `Counting sort: count how many times each value 0..${K} appears, then write the values out in order. No comparisons between elements.`});
    for (let i = 0; i < n; i++) { const v = a[i]; cnt[v]++; R.add("reads"); R.push({a: a.slice(), roles: {[i]: "active"}, ptr: {i}, rows: rows({[v]: "swap"}), note: `Read a[${i}] = ${v}, so count[${v}] becomes ${cnt[v]}.`}); }
    for (let v = 0; v <= K; v++) {
      if (!cnt[v]) continue;
      for (let t = 0; t < cnt[v]; t++) out.push(v); R.add("writes", cnt[v]);
      R.push({a: a.slice(), roles: {}, ptr: {}, rows: rows({[v]: "cmp"}), note: `count[${v}] = ${cnt[v]}: write ${v} to the output ${cnt[v] === 1 ? "once" : cnt[v] + " times"}.`});
    }
    R.push({a: out.slice(), roles: rng(0, n - 1, "done"), ptr: {}, rows: rows(), note: `Copy the output back: sorted in O(n + K) = O(${n} + ${K + 1}) steps.`});
    return {frames: R.frames, result: out};
  }
  function binarySearch(a, t) {
    const n = a.length, R = rec(["comparisons"]); let lo = 0, hi = n - 1;
    R.push({a, roles: {}, ptr: {lo, hi}, note: `Search for ${fv(t)} in the sorted array. If it is there, it lies between lo = ${lo} and hi = ${hi}.`});
    while (lo <= hi) {
      const mid = (lo + hi) >> 1, x = a[mid]; R.add("comparisons");
      const pre = `mid = ⌊(${lo} + ${hi}) / 2⌋ = ${mid}. `;
      if (x === t) { R.push({a, roles: dimOut(n, lo, hi, {[mid]: "found"}), ptr: {lo, mid, hi}, note: pre + `a[${mid}] = ${fv(x)} equals ${fv(t)}: found it at index ${mid} after ${R.cnt.comparisons} comparison${R.cnt.comparisons > 1 ? "s" : ""}.`}); return {frames: R.frames, result: mid}; }
      if (x < t) { R.push({a, roles: dimOut(n, lo, hi, {[mid]: "cmp"}), ptr: {lo, mid, hi}, note: pre + `a[${mid}] = ${fv(x)} < ${fv(t)}, so the target must be to the right: set lo = mid + 1 = ${mid + 1}.`}); lo = mid + 1; }
      else { R.push({a, roles: dimOut(n, lo, hi, {[mid]: "cmp"}), ptr: {lo, mid, hi}, note: pre + `a[${mid}] = ${fv(x)} > ${fv(t)}, so the target must be to the left: set hi = mid − 1 = ${mid - 1}.`}); hi = mid - 1; }
    }
    R.push({a, roles: rng(0, n - 1, "dim"), ptr: {}, note: `lo = ${lo} > hi = ${hi}: the range is empty, so ${fv(t)} is not in the array. Each step halved the range: O(log n).`});
    return {frames: R.frames, result: -1};
  }
  function lowerBound(a, t) {
    const n = a.length, R = rec(["comparisons"]); let lo = 0, hi = n;
    R.push({a, roles: {}, ptr: {lo, hi}, note: `lower_bound: find the first index i with a[i] ≥ ${fv(t)}. The answer always lies in [lo, hi]; hi = n = ${n} means "after the end".`});
    while (lo < hi) {
      const mid = (lo + hi) >> 1, x = a[mid]; R.add("comparisons");
      const pre = `mid = ⌊(${lo} + ${hi}) / 2⌋ = ${mid}. `;
      if (x < t) { R.push({a, roles: dimOut(n, lo, hi, {[mid]: "cmp"}), ptr: {lo, mid, hi}, note: pre + `a[${mid}] = ${fv(x)} < ${fv(t)}, so the answer is after mid: lo = mid + 1 = ${mid + 1}.`}); lo = mid + 1; }
      else { R.push({a, roles: dimOut(n, lo, hi, {[mid]: "cmp"}), ptr: {lo, mid, hi}, note: pre + `a[${mid}] = ${fv(x)} ≥ ${fv(t)}, so mid could be the answer: hi = mid = ${mid}.`}); hi = mid; }
    }
    R.push({a, roles: lo < n ? dimOut(n, lo, lo, {[lo]: "found"}) : rng(0, n - 1, "dim"), ptr: {"lo=hi": lo}, note: `lo = hi = ${lo}. ` + (lo < n ? `The first value ≥ ${fv(t)} is a[${lo}] = ${fv(a[lo])}; ${lo} values are smaller than ${fv(t)}.` : `Every value is smaller than ${fv(t)}, so the answer is n = ${n}.`)});
    return {frames: R.frames, result: lo};
  }
  function twoPointers(a, t) {
    const n = a.length, R = rec(["sums checked"]); let i = 0, j = n - 1;
    R.push({a, roles: {}, ptr: {i, j}, note: `Find two values that add up to ${fv(t)}. Start with i at the smallest value and j at the largest.`});
    while (i < j) {
      const s = a[i] + a[j]; R.add("sums checked"); const roles = dimOut(n, i, j, {[i]: "cmp", [j]: "cmp"});
      if (s === t) { R.push({a, roles: dimOut(n, i, j, {[i]: "found", [j]: "found"}), ptr: {i, j}, note: `a[${i}] + a[${j}] = ${fv(a[i])} + ${fv(a[j])} = ${fv(s)}: found the pair (${i}, ${j}). The scan is O(n).`}); return {frames: R.frames, result: [i, j]}; }
      if (s < t) { R.push({a, roles, ptr: {i, j}, note: `${fv(a[i])} + ${fv(a[j])} = ${fv(s)} < ${fv(t)}: too small. a[j] is the largest value left, so a[${i}] cannot pair with anything: move i right.`}); i++; }
      else { R.push({a, roles, ptr: {i, j}, note: `${fv(a[i])} + ${fv(a[j])} = ${fv(s)} > ${fv(t)}: too big. a[i] is the smallest value left, so a[${j}] cannot pair with anything: move j left.`}); j--; }
    }
    R.push({a, roles: rng(0, n - 1, "dim"), ptr: n ? {"i=j": i} : {}, note: `i and j have met: no pair adds up to ${fv(t)}.`});
    return {frames: R.frames, result: null};
  }
  function slidingWindow(a, k) {
    const n = a.length; int(k, "k", 1, n);
    const R = rec(["additions", "window sum", "best sum"]);
    let sum = 0; for (let i = 0; i < k; i++) { sum += a[i]; R.add("additions"); }
    let best = sum, bi = 0; R.set("window sum", sum); R.set("best sum", best);
    R.push({a, roles: rng(0, k - 1, "win"), ptr: {L: 0, R: k - 1}, note: `First window a[0..${k - 1}]: sum = ${a.slice(0, k).map(fv).join(" + ")} = ${fv(sum)}. This is the best so far.`});
    for (let i = k; i < n; i++) {
      const old = sum; sum += a[i] - a[i - k]; R.add("additions", 2); R.set("window sum", sum);
      const better = sum > best; if (better) { best = sum; bi = i - k + 1; R.set("best sum", best); }
      R.push({a, roles: rng(i - k + 1, i - 1, "win", {[i - k]: "dim", [i]: "swap"}), ptr: {L: i - k + 1, R: i}, note: `Slide right: add a[${i}] = ${fv(a[i])}, remove a[${i - k}] = ${fv(a[i - k])}. Sum = ${fv(old)} + ${fv(a[i])} − ${fv(a[i - k])} = ${fv(sum)}.` + (better ? " New best!" : ` Best is still ${fv(best)}.`)});
    }
    R.push({a, roles: rng(bi, bi + k - 1, "found"), ptr: {L: bi, R: bi + k - 1}, note: `Done: the maximum sum of ${k} consecutive values is ${fv(best)}, at a[${bi}..${bi + k - 1}]. Each slide costs O(1), so the scan is O(n) instead of O(n·k).`});
    return {frames: R.frames, result: {best, start: bi}};
  }
  function prefixSum(a, query) {
    const n = a.length, P = Array(n + 1).fill(""), R = rec(["additions"]); P[0] = 0;
    const row = roles => [{label: "P", vals: P.slice(), sub: P.map((_, i) => i), roles}];
    R.push({a, roles: {}, ptr: {}, rows: row({0: "swap"}), note: "Prefix sums: P[i] = a[0] + … + a[i−1]. Start with P[0] = 0 (the empty sum)."});
    for (let i = 0; i < n; i++) { P[i + 1] = P[i] + a[i]; R.add("additions"); R.push({a, roles: {[i]: "active"}, ptr: {i}, rows: row({[i]: "cmp", [i + 1]: "swap"}), note: `P[${i + 1}] = P[${i}] + a[${i}] = ${fv(P[i])} + ${fv(a[i])} = ${fv(P[i + 1])}.`}); }
    let ans = null;
    if (query !== undefined) {
      if (!Array.isArray(query) || query.length !== 2) throw new Error(`"query" must be [l, r]`);
      const [l, r] = query; int(l, "query l", 0, n - 1); int(r, "query r", l, n - 1);
      ans = P[r + 1] - P[l];
      R.push({a, roles: rng(l, r, "win"), ptr: {l, r}, rows: row({[l]: "cmp", [r + 1]: "cmp"}), note: `Query: sum of a[${l}..${r}] = P[${r + 1}] − P[${l}] = ${fv(P[r + 1])} − ${fv(P[l])} = ${fv(ans)}. One subtraction, no loop: O(1) per query after O(n) set-up.`});
    } else R.push({a, roles: {}, ptr: {}, rows: row({}), note: `Done in O(n). Now any range sum a[l..r] is P[r+1] − P[l], one subtraction.`});
    return {frames: R.frames, result: {P: P.slice(), sum: ans}};
  }
  function brackets(s) {
    const OPEN = "([{", CLOSE = ")]}", R = rec(["pushes", "pops"]), st = [], matched = {}, ch = [...s];
    const F = (note, roles, i, ok) => R.push({a: ch, roles: Object.assign({}, matched, roles), ptr: i === undefined ? {} : {i}, rows: [{label: "stack", vals: st.map(x => x.c), sub: st.map(x => x.i), roles: ok}], note});
    F("Scan left to right. Push every opening bracket; a closing bracket must match the bracket on top of the stack.", {});
    for (let i = 0; i < ch.length; i++) {
      const c = ch[i];
      if (OPEN.includes(c)) { st.push({c, i}); R.add("pushes"); F(`${q(c)} opens a bracket: push it.`, {[i]: "active"}, i, {[st.length - 1]: "swap"}); }
      else if (CLOSE.includes(c)) {
        const want = OPEN[CLOSE.indexOf(c)];
        if (!st.length) { F(`${q(c)} closes a bracket, but the stack is empty: there is nothing to match. Not balanced.`, {[i]: "bad"}, i); return {frames: R.frames, result: false}; }
        const top = st[st.length - 1];
        if (top.c !== want) { F(`${q(c)} does not match ${q(top.c)} on top of the stack (from position ${top.i}). Not balanced.`, {[i]: "bad", [top.i]: "bad"}, i, {[st.length - 1]: "bad"}); return {frames: R.frames, result: false}; }
        st.pop(); R.add("pops"); matched[i] = matched[top.i] = "done";
        F(`${q(c)} matches ${q(top.c)} on top of the stack (from position ${top.i}): pop it.`, {[i]: "found", [top.i]: "found"}, i);
      } else F(`${q(c)} is not a bracket: skip it.`, {[i]: "dim"}, i);
    }
    if (!st.length) { F("End of the text and the stack is empty: every bracket was matched. Balanced.", {}); return {frames: R.frames, result: true}; }
    F(`End of the text but ${st.length} bracket${st.length > 1 ? "s are" : " is"} still open on the stack. Not balanced.`, Object.fromEntries(st.map(x => [x.i, "bad"])), undefined, Object.fromEntries(st.map((_, k) => [k, "bad"])));
    return {frames: R.frames, result: false};
  }
  function monoStack(a) {
    const n = a.length, R = rec(["pushes", "pops"]), st = [], ans = Array(n).fill("");
    const F = (note, roles, ptr, sr) => R.push({a, roles, ptr, rows: [{label: "stack", vals: st.map(k => a[k]), sub: st.map(k => "i=" + k), roles: sr}, {label: "next greater", vals: ans.slice(), align: true, off: 0}], note});
    F("Next greater element: for each value find the first larger value to its right. The stack holds indices still waiting for an answer; their values decrease from bottom to top.", {}, {});
    for (let i = 0; i < n; i++) {
      while (st.length && a[st[st.length - 1]] < a[i]) {
        const t = st[st.length - 1]; ans[t] = a[i];
        F(`a[${i}] = ${fv(a[i])} > a[${t}] = ${fv(a[t])} on top of the stack, so ${fv(a[i])} is the next greater element of a[${t}]. Pop ${t}.`, {[i]: "active", [t]: "found"}, {i}, {[st.length - 1]: "swap"});
        st.pop(); R.add("pops");
      }
      const stopped = st.length ? ` The top value a[${st[st.length - 1]}] = ${fv(a[st[st.length - 1]])} is not smaller than ${fv(a[i])}, so popping stops.` : "";
      st.push(i); R.add("pushes");
      F(`Push index ${i} (value ${fv(a[i])}): it waits for a larger value.` + stopped, {[i]: "active"}, {i}, {[st.length - 1]: "cmp"});
    }
    const left = st.slice(); left.forEach(k => { ans[k] = -1; });
    F(`End of the array: ${left.length ? "indices " + left.join(", ") + " never met a larger value, so their answer is −1. " : ""}Each index is pushed and popped at most once, so this is O(n).`, Object.fromEntries(left.map(k => [k, "dim"])), {});
    return {frames: R.frames, result: ans};
  }

  /* =============== graph algorithms =============== */
  function gpush(R, o) { R.push(Object.assign({ns: [], es: {}, lab: [], rows: [], note: ""}, o)); }
  const nodesCur = (st, cur) => st.map((s, i) => ((Array.isArray(cur) ? cur.includes(i) : i === cur) ? "c" : s));
  function bfs(G) {
    const {n, adj, L, start, ar} = G, R = rec(["dequeued", "edges checked"]);
    const dist = Array(n).fill(INF), st = Array(n).fill("u"), es = {}, Q = [], order = [];
    const F = (note, cur, ce) => gpush(R, {ns: nodesCur(st, cur), es: Object.assign({}, es), ce, lab: dist.map(d => (d === INF ? "" : "d=" + d)), rows: [{label: "queue", vals: Q.map(L)}, {label: "order", vals: order.map(L)}], note});
    dist[start] = 0; st[start] = "q"; Q.push(start);
    F(`Start at ${L(start)}: dist[${L(start)}] = 0. Put it in the queue. BFS visits nodes in order of distance (number of edges).`);
    while (Q.length) {
      const u = Q.shift(); R.add("dequeued"); order.push(u); st[u] = "v";
      F(`Dequeue ${L(u)} (distance ${dist[u]}) and look at its neighbours.`, u);
      for (const e of adj[u]) {
        const v = e.to; R.add("edges checked");
        if (dist[v] === INF) { dist[v] = dist[u] + 1; st[v] = "q"; Q.push(v); es[e.k] = "tree"; F(`Edge ${L(u)}${ar}${L(v)}: ${L(v)} is new, so dist[${L(v)}] = ${dist[u]} + 1 = ${dist[v]}; enqueue ${L(v)}.`, u, e.k); }
        else F(`Edge ${L(u)}${ar}${L(v)}: ${L(v)} was already discovered (dist ${dist[v]}), so skip it.`, u, e.k);
      }
    }
    const un = dist.map((d, i) => (d === INF ? L(i) : null)).filter(x => x !== null);
    F(`The queue is empty. BFS order: ${order.map(L).join(", ")}. ` + (un.length ? `Not reachable from ${L(start)}: ${un.join(", ")}.` : "The green edges form a BFS tree of shortest paths."));
    return {frames: R.frames, result: {dist, order}};
  }
  function dfs(G) {
    const {n, adj, L, start, ar, directed} = G, R = rec(["calls", "edges checked"]);
    const st = Array(n).fill("u"), es = {}, cs = [], order = [], tin = Array(n).fill(0), tout = Array(n).fill(0); let time = 0;
    const F = (note, cur, ce) => gpush(R, {ns: nodesCur(st, cur), es: Object.assign({}, es), ce, lab: tin.map((t, i) => (t ? `${t}/${tout[i] || "–"}` : "")), rows: [{label: "call stack", vals: cs.map(L)}, {label: "visit order", vals: order.map(L)}], note});
    F(`Depth-first search from ${L(start)} by recursion. Under each node: discovery time / finish time.`);
    (function go(u, from) {
      cs.push(u); R.add("calls"); st[u] = "q"; order.push(u); tin[u] = ++time;
      F(`Call dfs(${L(u)}): mark ${L(u)} visited` + (from === undefined ? "." : ` (reached from ${L(from)}).`) + ` Discovery time ${tin[u]}.`, u);
      for (const e of adj[u]) {
        const v = e.to; R.add("edges checked");
        if (st[v] === "u") { es[e.k] = "tree"; F(`Edge ${L(u)}${ar}${L(v)}: ${L(v)} is unvisited, so go deeper: call dfs(${L(v)}).`, u, e.k); go(v, u); F(`Back in dfs(${L(u)}) after dfs(${L(v)}) returned.`, u); }
        else F(`Edge ${L(u)}${ar}${L(v)}: ${L(v)} is already visited` + (!directed && v === from ? " (it is where we came from)" : st[v] === "q" ? " and still on the call stack" : "") + ", so skip it.", u, e.k);
      }
      st[u] = "v"; tout[u] = ++time;
      F(`dfs(${L(u)}) has no more neighbours to try: ${L(u)} is finished at time ${tout[u]}. Return.`, u);
      cs.pop();
    })(start);
    const un = st.map((s, i) => (s === "u" ? L(i) : null)).filter(x => x !== null);
    F(`DFS order: ${order.map(L).join(", ")}. ` + (un.length ? `Not reachable from ${L(start)}: ${un.join(", ")}.` : "The green edges form the DFS tree."));
    return {frames: R.frames, result: {order, tin, tout}};
  }
  function dijkstra(G) {
    const {n, adj, L, start, ar, edges} = G, R = rec(["pops", "edges checked", "relaxations"]);
    if (edges.some(e => e.w < 0)) throw new Error("Dijkstra needs non-negative weights; use bellman-ford for negative weights");
    const dist = Array(n).fill(INF), par = Array(n).fill(-1), st = Array(n).fill("u"); let pq = [];
    const F = (note, cur, ce) => { const es = {}; par.forEach(k => { if (k >= 0) es[k] = "tree"; }); gpush(R, {ns: nodesCur(st, cur), es, ce, lab: dist.map(fv), rows: [{label: "dist", vals: dist.map(fv), sub: dist.map((_, i) => L(i))}, {label: "queue (d:v)", vals: pq.map(([d, v]) => `${fv(d)}:${L(v)}`), roles: {0: "cmp"}}], note}); };
    const sortPQ = () => { pq.sort((x, y) => x[0] - y[0] || x[1] - y[1]); };
    dist[start] = 0; pq.push([0, start]); st[start] = "q";
    F(`dist[${L(start)}] = 0 and every other distance starts at ∞. Push (0, ${L(start)}) into the priority queue.`);
    while (pq.length) {
      sortPQ(); const [d, u] = pq.shift(); R.add("pops");
      if (st[u] === "v") { F(`Pop (${fv(d)}, ${L(u)}): ${L(u)} is already final with distance ${fv(dist[u])}, so this entry is stale. Skip it.`, u); continue; }
      st[u] = "v"; F(`Pop (${fv(d)}, ${L(u)}), the smallest distance in the queue. dist[${L(u)}] = ${fv(d)} is now final.`, u);
      for (const e of adj[u]) {
        const v = e.to; R.add("edges checked");
        if (st[v] === "v") { F(`Edge ${L(u)}${ar}${L(v)}: ${L(v)} is already final, skip it.`, u, e.k); continue; }
        const nd = d + e.w, old = dist[v];
        if (nd < old) { dist[v] = nd; par[v] = e.k; pq.push([nd, v]); st[v] = "q"; R.add("relaxations"); sortPQ(); F(`Relax ${L(u)}${ar}${L(v)} (w = ${fv(e.w)}): ${fv(d)} + ${fv(e.w)} = ${fv(nd)} < ${fv(old)}, so dist[${L(v)}] becomes ${fv(nd)}. Push (${fv(nd)}, ${L(v)}).`, u, e.k); }
        else F(`Edge ${L(u)}${ar}${L(v)} (w = ${fv(e.w)}): ${fv(d)} + ${fv(e.w)} = ${fv(nd)} ≥ dist[${L(v)}] = ${fv(old)}, no improvement.`, u, e.k);
      }
    }
    F(`The queue is empty: every shortest distance from ${L(start)} is final. The green edges form the shortest-path tree. O((V + E) log V).`);
    return {frames: R.frames, result: {dist, par}};
  }
  function bellmanFord(G) {
    const {n, L, start, edges, directed} = G, R = rec(["rounds", "edges checked", "relaxations"]);
    if (!directed && edges.some(e => e.w < 0)) throw new Error("an undirected edge with negative weight is a negative cycle by itself (go there and back); make the graph directed");
    const de = []; edges.forEach(e => { de.push([e.u, e.v, e.w, e.k]); if (!directed) de.push([e.v, e.u, e.w, e.k]); });
    const dist = Array(n).fill(INF), par = Array(n).fill(-1), ar = G.ar;
    const F = (note, cur, ce) => { const es = {}; par.forEach(k => { if (k >= 0) es[k] = "tree"; }); gpush(R, {ns: dist.map((d, i) => (i === cur ? "c" : d === INF ? "u" : "v")), es, ce, lab: dist.map(fv), rows: [{label: "dist", vals: dist.map(fv), sub: dist.map((_, i) => L(i))}], note}); };
    dist[start] = 0;
    F(`Bellman–Ford: relax every edge, up to n − 1 = ${n - 1} times. dist[${L(start)}] = 0, the others ∞. Works with negative weights.`);
    let changed = true, round = 0;
    for (round = 1; round <= n - 1 && changed; round++) {
      changed = false; R.add("rounds");
      for (const [u, v, w, k] of de) {
        R.add("edges checked");
        if (dist[u] === INF) { F(`Round ${round}, edge ${L(u)}${ar}${L(v)}: dist[${L(u)}] = ∞, nothing to relax yet.`, u, k); continue; }
        const nd = dist[u] + w, old = dist[v];
        if (nd < old) { dist[v] = nd; par[v] = k; changed = true; R.add("relaxations"); F(`Round ${round}, relax ${L(u)}${ar}${L(v)} (w = ${fv(w)}): ${fv(dist[u])} + ${fv(w)} = ${fv(nd)} < ${fv(old)}, so dist[${L(v)}] = ${fv(nd)}.`, u, k); }
        else F(`Round ${round}, edge ${L(u)}${ar}${L(v)} (w = ${fv(w)}): ${fv(dist[u])} + ${fv(w)} = ${fv(nd)} ≥ ${fv(old)}, no change.`, u, k);
      }
      F(`End of round ${round}: ` + (changed ? "some distances improved." : "no distance changed, so all of them are final. Stop early."));
    }
    let neg = false;
    if (changed) {
      for (const [u, v, w, k] of de) if (dist[u] !== INF && dist[u] + w < dist[v]) { neg = true; F(`Extra check round: edge ${L(u)}${ar}${L(v)} can still be relaxed (${fv(dist[u])} + ${fv(w)} < ${fv(dist[v])}). After n − 1 rounds that is only possible with a negative cycle reachable from ${L(start)}.`, u, k); break; }
      if (!neg) F("Extra check round: no edge can be relaxed any more, so there is no negative cycle. The distances are final.");
    }
    F(neg ? "Shortest distances are not defined here: a negative cycle can be looped forever." : `Done: shortest distances from ${L(start)} found in O(V·E).`);
    return {frames: R.frames, result: {dist, negCycle: neg}};
  }
  function topoSort(G) {
    const {n, adj, L, edges, directed} = G, R = rec(["dequeued", "edges removed"]);
    if (!directed) throw new Error(`topo-sort needs a directed graph ("directed": true)`);
    const indeg = Array(n).fill(0); edges.forEach(e => { indeg[e.v]++; });
    const st = Array(n).fill("u"), es = {}, Q = [], order = [];
    const F = (note, cur, ce) => gpush(R, {ns: nodesCur(st, cur), es: Object.assign({}, es), ce, lab: indeg.map((d, i) => (st[i] === "v" ? "" : "in " + d)), rows: [{label: "in-degree", vals: indeg.slice(), sub: indeg.map((_, i) => L(i))}, {label: "queue", vals: Q.map(L)}, {label: "order", vals: order.map(L)}], note});
    for (let i = 0; i < n; i++) if (!indeg[i]) { Q.push(i); st[i] = "q"; }
    F(`Kahn's algorithm: count each node's in-degree (edges coming in). Nodes with in-degree 0 have no prerequisites: ${Q.length ? "put " + Q.map(L).join(", ") + " in the queue." : "there are none, so there must be a cycle."}`);
    while (Q.length) {
      const u = Q.shift(); R.add("dequeued"); order.push(u); st[u] = "v";
      F(`Take ${L(u)} from the queue and append it to the order.`, u);
      for (const e of adj[u]) {
        const v = e.to; indeg[v]--; R.add("edges removed"); es[e.k] = "rej";
        if (!indeg[v]) { Q.push(v); st[v] = "q"; F(`Remove edge ${L(u)}→${L(v)}: the in-degree of ${L(v)} drops to 0, so ${L(v)} is ready. Enqueue it.`, u, e.k); }
        else F(`Remove edge ${L(u)}→${L(v)}: the in-degree of ${L(v)} drops to ${indeg[v]}.`, u, e.k);
      }
    }
    const left = st.map((s, i) => (s === "v" ? null : L(i))).filter(x => x !== null);
    F(left.length ? `The queue is empty but ${left.join(", ")} remain, all with in-degree > 0: the graph has a cycle, so no topological order exists.` : `All ${n} nodes are ordered: ${order.map(L).join(", ")}. Every edge points forward in this order. O(V + E).`);
    return {frames: R.frames, result: left.length ? null : order};
  }
  function dsu(G) {
    const {n, L, edges} = G, R = rec(["finds", "unions", "parent hops"]);
    const par = [...Array(n).keys()], size = Array(n).fill(1);
    const F = (note, cur = [], path = []) => R.push({par: par.slice(), ns: par.map((_, i) => (cur.includes(i) ? "c" : path.includes(i) ? "q" : "u")), lab: par.map((p, i) => (p === i ? "size " + size[i] : "")), rows: [{label: "parent", vals: par.map(L), sub: par.map((_, i) => L(i))}, {label: "size", vals: par.map((p, i) => (p === i ? size[i] : "")), sub: par.map((_, i) => L(i))}], note});
    const find = (x, cur) => {
      R.add("finds"); const path = [x]; while (par[path[path.length - 1]] !== path[path.length - 1]) { path.push(par[path[path.length - 1]]); R.add("parent hops"); }
      const r = path[path.length - 1];
      F(path.length === 1 ? `find(${L(x)}): ${L(x)} is its own parent, so it is a root.` : `find(${L(x)}): follow parents ${path.map(L).join(" → ")}; the root is ${L(r)}.`, cur, path);
      const moved = path.slice(0, -1).filter(v => par[v] !== r);
      if (moved.length) { moved.forEach(v => { par[v] = r; }); F(`Path compression: point ${moved.map(L).join(", ")} straight at the root ${L(r)}, so later finds are faster.`, cur, path); }
      return r;
    };
    F("Every node starts as its own set: parent[i] = i, size 1. Arrows point from a node to its parent.");
    edges.forEach(e => {
      const cur = [e.u, e.v];
      F(`union(${L(e.u)}, ${L(e.v)}): find the root of each.`, cur);
      const a = find(e.u, cur), b = find(e.v, cur);
      if (a === b) { F(`${L(e.u)} and ${L(e.v)} have the same root ${L(a)}: already in the same set, nothing to do.`, cur, [a]); return; }
      const sa = size[a], sb = size[b], [big, small] = sa >= sb ? [a, b] : [b, a];
      par[small] = big; size[big] = sa + sb; R.add("unions");
      F(`Roots ${L(a)} (size ${sa}) and ${L(b)} (size ${sb}) differ. Union by size: hang the ${sa === sb ? "second" : "smaller"} tree's root ${L(small)} under ${L(big)}; size[${L(big)}] becomes ${sa + sb}.`, cur, [small, big]);
    });
    const groups = {}; for (let i = 0; i < n; i++) { let r = i; while (par[r] !== r) r = par[r]; (groups[r] = groups[r] || []).push(L(i)); }
    const sets = Object.values(groups);
    F(`All unions done: ${sets.length} set${sets.length > 1 ? "s" : ""}: ${sets.map(s => "{" + s.join(", ") + "}").join(" ")}. With both tricks each operation is almost O(1).`);
    return {frames: R.frames, result: {parent: par.slice(), sets: sets.length}};
  }
  function dsuPlain(n) { const p = [...Array(n).keys()], sz = Array(n).fill(1); const f = x => { while (p[x] !== x) { p[x] = p[p[x]]; x = p[x]; } return x; }; return {f, u(a, b) { a = f(a); b = f(b); if (a === b) return false; if (sz[a] < sz[b]) [a, b] = [b, a]; p[b] = a; sz[a] += sz[b]; return true; }}; }
  function kruskal(G) {
    const {n, L, edges, directed} = G, R = rec(["edges checked", "edges taken", "total weight"]);
    if (directed) throw new Error("kruskal needs an undirected graph");
    const order = edges.slice().sort((x, y) => x.w - y.w || x.k - y.k), D = dsuPlain(n), es = {}, inT = Array(n).fill(false), rr = {};
    let total = 0, taken = 0;
    const F = (note, cur, ce, pos) => gpush(R, {ns: inT.map((t, i) => (cur && cur.includes(i) ? "c" : t ? "v" : "u")), es: Object.assign({}, es), ce, lab: inT.map((_, i) => "set " + L(D.f(i))), rows: [{label: "sorted edges", vals: order.map(e => `${L(e.u)}–${L(e.v)}:${fv(e.w)}`), roles: Object.assign({}, rr, pos === undefined ? {} : {[pos]: "cmp"})}], note});
    F(`Kruskal: sort the edges by weight and take each one unless it would close a cycle. A disjoint-set union (DSU) tells whether two nodes are already connected.`);
    for (let p = 0; p < order.length && taken < n - 1; p++) {
      const e = order[p]; R.add("edges checked");
      if (D.u(e.u, e.v)) { es[e.k] = "tree"; rr[p] = "done"; inT[e.u] = inT[e.v] = true; total += e.w; taken++; R.set("edges taken", taken); R.set("total weight", total); F(`Edge ${L(e.u)}–${L(e.v)} (w = ${fv(e.w)}): the ends are in different sets, so take it and merge the sets. Total weight ${fv(total)}.`, [e.u, e.v], e.k, p); }
      else { es[e.k] = "rej"; rr[p] = "dim"; F(`Edge ${L(e.u)}–${L(e.v)} (w = ${fv(e.w)}): ${L(e.u)} and ${L(e.v)} are already connected, so this edge would make a cycle. Skip it.`, [e.u, e.v], e.k, p); }
    }
    F(taken === n - 1 ? `We have n − 1 = ${n - 1} edges: the minimum spanning tree is complete, total weight ${fv(total)}. O(E log E) for the sort.` : `Out of edges with only ${taken} taken: the graph is disconnected, so this is a minimum spanning forest of weight ${fv(total)}.`);
    return {frames: R.frames, result: {weight: total, edges: Object.keys(es).filter(k => es[k] === "tree").map(Number)}};
  }
  function prim(G) {
    const {n, adj, L, start, directed} = G, R = rec(["pops", "pushes", "total weight"]);
    if (directed) throw new Error("prim needs an undirected graph");
    const inT = Array(n).fill(false), es = {}; let pq = [], total = 0, taken = 0;
    const F = (note, cur, ce) => gpush(R, {ns: inT.map((t, i) => (cur && cur.includes(i) ? "c" : t ? "v" : pq.some(x => x[2] === i) ? "q" : "u")), es: Object.assign({}, es), ce, lab: [], rows: [{label: "queue (edge:w)", vals: pq.map(([w, a, b]) => `${L(a)}–${L(b)}:${fv(w)}`), roles: {0: "cmp"}}], note});
    const add = u => { inT[u] = true; adj[u].forEach(e => { if (!inT[e.to]) { pq.push([e.w, u, e.to, e.k]); R.add("pushes"); } }); pq.sort((x, y) => x[0] - y[0] || x[2] - y[2] || x[3] - y[3]); };
    add(start);
    F(`Prim: grow one tree from ${L(start)}. Put ${L(start)} in the tree and push its edges into the priority queue (cheapest first).`, [start]);
    while (pq.length && taken < n - 1) {
      const [w, a, b, k] = pq.shift(); R.add("pops");
      if (inT[b]) { if (es[k] !== "tree") es[k] = "rej"; F(`Pop ${L(a)}–${L(b)} (w = ${fv(w)}): ${L(b)} is already in the tree, so skip it.`, [b], k); continue; }
      es[k] = "tree"; total += w; taken++; R.set("total weight", total); add(b);
      F(`Pop ${L(a)}–${L(b)} (w = ${fv(w)}), the cheapest edge leaving the tree. Add ${L(b)}; total weight ${fv(total)}. Push ${L(b)}'s edges to nodes outside the tree.`, [b], k);
    }
    F(taken === n - 1 ? `All ${n} nodes are in the tree: minimum spanning tree weight ${fv(total)}. O(E log E) with a binary heap.` : `The queue is empty but only ${taken + 1} of ${n} nodes are in the tree: the graph is disconnected. The tree from ${L(start)} weighs ${fv(total)}.`);
    return {frames: R.frames, result: {weight: total}};
  }
  function floyd(G) {
    const {n, L, edges, directed} = G, R = rec(["comparisons", "updates"]);
    if (n > 8) throw new Error("floyd-warshall: use at most 8 nodes so the matrix stays readable");
    const d = Array.from({length: n}, (_, i) => Array.from({length: n}, (_, j) => (i === j ? 0 : INF)));
    edges.forEach(e => { d[e.u][e.v] = Math.min(d[e.u][e.v], e.w); if (!directed) d[e.v][e.u] = Math.min(d[e.v][e.u], e.w); });
    const F = (note, k, i, j) => R.push({matrix: {m: d.map(r => r.slice()), k, cur: i === undefined ? null : [i, j], deps: i === undefined ? [] : [[i, k], [k, j]]}, ns: d.map((_, v) => (v === k ? "c" : v === i || v === j ? "q" : "u")), es: {}, lab: [], rows: [], note});
    F("Start: dist[i][j] is the weight of the direct edge i → j (∞ if there is none, 0 on the diagonal).");
    for (let k = 0; k < n; k++) {
      F(`Now allow ${L(k)} as an intermediate stop. For every pair (i, j), check whether i → ${L(k)} → j is shorter.`, k);
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
        if (i === k || j === k || i === j) continue;
        R.add("comparisons"); const old = d[i][j], a = d[i][k], b = d[k][j], nm = `dist[${L(i)}][${L(j)}]`;
        if (a === INF || b === INF) { F(`${nm}: dist[${L(i)}][${L(k)}] or dist[${L(k)}][${L(j)}] is ∞, so going through ${L(k)} cannot help.`, k, i, j); continue; }
        if (a + b < old) { d[i][j] = a + b; R.add("updates"); F(`${nm} = min(${fv(old)}, dist[${L(i)}][${L(k)}] + dist[${L(k)}][${L(j)}]) = min(${fv(old)}, ${fv(a)} + ${fv(b)}) = ${fv(a + b)}. Updated.`, k, i, j); }
        else F(`${nm} = min(${fv(old)}, ${fv(a)} + ${fv(b)}) = ${fv(old)}. No change.`, k, i, j);
      }
    }
    const neg = d.some((r, i) => r[i] < 0);
    F(neg ? "A diagonal entry is negative: the graph has a negative cycle, so some distances are not defined." : `Done: the matrix holds all-pairs shortest distances. Three nested loops: O(n³) = ${n}³ = ${n ** 3}.`);
    return {frames: R.frames, result: {dist: d, negCycle: neg}};
  }

  /* ---------------- algorithm table ---------------- */
  const D = c => nums(c.data), T = c => num(c.target, "target");
  const ALGOS = {
    "bubble-sort": {kind: "arr", title: "bubble sort", run: c => bubble(D(c)), fields: ["data"]},
    "insertion-sort": {kind: "arr", title: "insertion sort", run: c => insertion(D(c)), fields: ["data"]},
    "selection-sort": {kind: "arr", title: "selection sort", run: c => selection(D(c)), fields: ["data"]},
    "merge-sort": {kind: "arr", title: "merge sort", run: c => mergeSort(D(c)), fields: ["data"], legend: {part: "left half / merged run", win: "right half"}},
    "quick-sort": {kind: "arr", title: "quick sort", run: c => quickSort(D(c)), fields: ["data"]},
    "counting-sort": {kind: "arr", title: "counting sort", run: c => countingSort(nums(c.data, "data", 1, 24)), fields: ["data"]},
    "binary-search": {kind: "arr", title: "binary search", run: c => binarySearch(sorted(D(c)), T(c)), fields: ["data", "target"]},
    "lower-bound": {kind: "arr", title: "lower bound", run: c => lowerBound(sorted(D(c)), T(c)), fields: ["data", "target"]},
    "two-pointers": {kind: "arr", title: "two pointers", run: c => twoPointers(sorted(D(c)), T(c)), fields: ["data", "target"]},
    "sliding-window": {kind: "arr", title: "sliding window", run: c => slidingWindow(D(c), c.k), fields: ["data", "k"], legend: {swap: "entering the window", dim: "leaving the window"}},
    "prefix-sum": {kind: "arr", title: "prefix sums", run: c => prefixSum(D(c), c.query), fields: ["data", "query"], legend: {swap: "being written", cmp: "used"}},
    "stack-brackets": {kind: "text", title: "bracket matching", run: c => brackets(str(c.text, "text", 1, 32)), fields: ["text"], legend: {found: "matched now", done: "matched", active: "pushed"}},
    "monotonic-stack": {kind: "arr", title: "monotonic stack", run: c => monoStack(D(c)), fields: ["data"], legend: {found: "answer found", cmp: "pushed", swap: "popped"}},
    "bfs": {kind: "graph", title: "breadth-first search", run: c => bfs(graphOf(c.graph)), fields: ["edges", "start"], legend: {q: "in queue", v: "dequeued"}},
    "dfs": {kind: "graph", title: "depth-first search", run: c => dfs(graphOf(c.graph)), fields: ["edges", "start"], legend: {q: "on call stack", v: "finished"}},
    "dijkstra": {kind: "graph", title: "Dijkstra", run: c => dijkstra(graphOf(c.graph)), fields: ["edges", "start"], legend: {q: "in priority queue", v: "final", tree: "shortest-path tree"}},
    "bellman-ford": {kind: "graph", title: "Bellman–Ford", run: c => bellmanFord(graphOf(c.graph)), fields: ["edges", "start"], legend: {v: "reached", tree: "shortest-path tree"}},
    "topo-sort": {kind: "graph", title: "topological sort", run: c => topoSort(graphOf(c.graph)), fields: ["edges"], legend: {q: "in queue (in-degree 0)", v: "ordered", rej: "removed"}},
    "dsu": {kind: "forest", title: "disjoint-set union", run: c => dsu(graphOf(c.graph)), fields: ["edges"], legend: {c: "in this union", q: "on the find path", u: "node"}},
    "kruskal": {kind: "graph", title: "Kruskal", run: c => kruskal(graphOf(c.graph)), fields: ["edges"], legend: {v: "touched by the tree", tree: "in the MST", rej: "rejected (cycle)", cmp: "edge being checked", done: "taken", dim: "skipped"}},
    "prim": {kind: "graph", title: "Prim", run: c => prim(graphOf(c.graph)), fields: ["edges", "start"], legend: {v: "in the tree", q: "reachable by a queued edge", tree: "in the MST", rej: "skipped"}},
    "floyd-warshall": {kind: "graph", title: "Floyd–Warshall", run: c => floyd(graphOf(c.graph)), fields: ["edges"], legend: {c: "intermediate k", q: "pair (i, j)"}}
  };
  function runAlgo(b) {
    const m = ALGOS[b && b.algo];
    if (!m) throw new Error(`unknown "algo" ${JSON.stringify(b && b.algo)}; use one of ${Object.keys(ALGOS).join(", ")}`);
    const r = m.run(b); if (!r.frames.length) throw new Error("the algorithm produced no steps"); return r;
  }

  /* =============== dynamic programming =============== */
  const K = (r, c) => r + "," + c;
  const tbl = (R, C, v = null) => Array.from({length: R}, () => Array(C).fill(v));
  function dpRec(T) { const R = rec(["cells filled"]); R.F = (note, hl = {}) => R.push({t: T.map(r => r.slice()), hl, note}); return R; }
  const pathHl = (path, cur, extra) => { const h = {}; path.forEach(([r, c]) => { h[K(r, c)] = "path"; }); Object.assign(h, extra || {}); if (cur) h[K(cur[0], cur[1])] = "cur"; return h; };
  function knapsack(w, v, cap) {
    const n = w.length, T = tbl(n + 1, cap + 1), R = dpRec(T);
    for (let x = 0; x <= cap; x++) T[0][x] = 0; R.add("cells filled", cap + 1);
    R.F(`dp[i][w] = best value using only items 1..i with total weight ≤ w. Row 0: with no items the best value is 0 for every capacity.`);
    for (let i = 1; i <= n; i++) for (let x = 0; x <= cap; x++) {
      const wi = w[i - 1], vi = v[i - 1]; R.add("cells filled");
      if (wi > x) { T[i][x] = T[i - 1][x]; R.F(`dp[${i}][${x}] = dp[${i - 1}][${x}] = ${fv(T[i][x])} (item ${i} weighs ${wi} > ${x}, so it cannot be taken).`, {[K(i, x)]: "cur", [K(i - 1, x)]: "dep"}); }
      else {
        const a = T[i - 1][x], b = T[i - 1][x - wi], val = Math.max(a, b + vi); T[i][x] = val;
        R.F(`dp[${i}][${x}] = max(dp[${i - 1}][${x}], dp[${i - 1}][${x - wi}] + ${fv(vi)}) = max(${fv(a)}, ${fv(b)} + ${fv(vi)}) = ${fv(val)}` + (b + vi > a ? `: taking item ${i} is better.` : a > b + vi ? `: skipping item ${i} is better.` : ": a tie."), {[K(i, x)]: "cur", [K(i - 1, x)]: "dep", [K(i - 1, x - wi)]: "dep"});
      }
    }
    let x = cap; const items = [], path = [];
    for (let i = n; i >= 1; i--) {
      path.push([i, x]);
      if (T[i][x] !== T[i - 1][x]) { items.push(i); R.F(`Trace back: dp[${i}][${x}] = ${fv(T[i][x])} ≠ dp[${i - 1}][${x}] = ${fv(T[i - 1][x])}, so item ${i} was taken. Continue from dp[${i - 1}][${x - w[i - 1]}].`, pathHl(path, [i, x], {[K(i - 1, x - w[i - 1])]: "dep"})); x -= w[i - 1]; }
      else R.F(`Trace back: dp[${i}][${x}] = dp[${i - 1}][${x}] = ${fv(T[i][x])}, so item ${i} is not needed. Move up.`, pathHl(path, [i, x], {[K(i - 1, x)]: "dep"}));
    }
    path.push([0, x]); items.reverse();
    const tw = items.reduce((s, i) => s + w[i - 1], 0);
    R.F(`Best value ${fv(T[n][cap])} using ${items.length ? "items " + items.join(", ") : "no items"} (total weight ${tw} ≤ ${cap}). Time O(n·W) = ${n}·${cap}.`, pathHl(path));
    return {frames: R.frames, result: {best: T[n][cap], items}, rowLab: ["none", ...w.map((wi, i) => `${i + 1}: w${wi} v${fv(v[i])}`)], colLab: [...Array(cap + 1).keys()], corner: "item \\ w"};
  }
  function lcs(a, b) {
    const m = a.length, n = b.length, T = tbl(m + 1, n + 1), R = dpRec(T);
    for (let i = 0; i <= m; i++) T[i][0] = 0; for (let j = 0; j <= n; j++) T[0][j] = 0; R.add("cells filled", m + n + 1);
    R.F("dp[i][j] = length of the longest common subsequence of the first i letters of a and the first j letters of b (letters are numbered from 1). Row 0 and column 0 are 0: nothing is common with an empty string.");
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
      R.add("cells filled"); const x = a[i - 1], y = b[j - 1];
      if (x === y) { T[i][j] = T[i - 1][j - 1] + 1; R.F(`a[${i}] = ${q(x)} equals b[${j}] = ${q(y)}, so dp[${i}][${j}] = dp[${i - 1}][${j - 1}] + 1 = ${T[i - 1][j - 1]} + 1 = ${T[i][j]}.`, {[K(i, j)]: "cur", [K(i - 1, j - 1)]: "dep"}); }
      else { T[i][j] = Math.max(T[i - 1][j], T[i][j - 1]); R.F(`a[${i}] = ${q(x)} ≠ b[${j}] = ${q(y)}, so dp[${i}][${j}] = max(dp[${i - 1}][${j}], dp[${i}][${j - 1}]) = max(${T[i - 1][j]}, ${T[i][j - 1]}) = ${T[i][j]}.`, {[K(i, j)]: "cur", [K(i - 1, j)]: "dep", [K(i, j - 1)]: "dep"}); }
    }
    let i = m, j = n; const out = [], path = [], match = {};
    while (i > 0 && j > 0) {
      path.push([i, j]);
      if (a[i - 1] === b[j - 1]) { out.unshift(a[i - 1]); match[K(i, j)] = "match"; R.F(`Trace back at dp[${i}][${j}]: a[${i}] = b[${j}] = ${q(a[i - 1])}, so this letter is in the LCS. Move diagonally.`, pathHl(path, [i, j], match)); i--; j--; }
      else if (T[i - 1][j] >= T[i][j - 1]) { R.F(`Trace back at dp[${i}][${j}]: the letters differ and dp[${i - 1}][${j}] = ${T[i - 1][j]} ≥ dp[${i}][${j - 1}] = ${T[i][j - 1]}, so move up.`, pathHl(path, [i, j], match)); i--; }
      else { R.F(`Trace back at dp[${i}][${j}]: the letters differ and dp[${i}][${j - 1}] = ${T[i][j - 1]} > dp[${i - 1}][${j}] = ${T[i - 1][j]}, so move left.`, pathHl(path, [i, j], match)); j--; }
    }
    path.push([i, j]);
    const s = out.join("");
    R.F(`LCS length ${T[m][n]}: ${s ? `"${s}"` : "the strings share no letter"}. Time O(m·n) = ${m}·${n}.`, pathHl(path, null, match));
    return {frames: R.frames, result: {length: T[m][n], lcs: s}, rowLab: ["∅", ...[...a].map((c, k) => `${k + 1} ${c}`)], colLab: ["∅", ...b], corner: "a \\ b"};
  }
  function editDistance(a, b) {
    const m = a.length, n = b.length, T = tbl(m + 1, n + 1), R = dpRec(T);
    for (let i = 0; i <= m; i++) T[i][0] = i; for (let j = 0; j <= n; j++) T[0][j] = j; R.add("cells filled", m + n + 1);
    R.F("dp[i][j] = fewest edits (insert, delete, replace one letter) turning the first i letters of a into the first j letters of b. Column 0: delete all i letters. Row 0: insert all j letters.");
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
      R.add("cells filled"); const x = a[i - 1], y = b[j - 1], del = T[i - 1][j], ins = T[i][j - 1], rep = T[i - 1][j - 1];
      const hl = {[K(i, j)]: "cur", [K(i - 1, j)]: "dep", [K(i, j - 1)]: "dep", [K(i - 1, j - 1)]: "dep"};
      if (x === y) { T[i][j] = Math.min(del + 1, ins + 1, rep); R.F(`a[${i}] = b[${j}] = ${q(x)}: dp[${i}][${j}] = min(dp[${i - 1}][${j}] + 1, dp[${i}][${j - 1}] + 1, dp[${i - 1}][${j - 1}]) = min(${del + 1}, ${ins + 1}, ${rep}) = ${T[i][j]}.`, hl); }
      else { T[i][j] = 1 + Math.min(del, ins, rep); R.F(`a[${i}] = ${q(x)} ≠ b[${j}] = ${q(y)}: dp[${i}][${j}] = 1 + min(dp[${i - 1}][${j}] (delete), dp[${i}][${j - 1}] (insert), dp[${i - 1}][${j - 1}] (replace)) = 1 + min(${del}, ${ins}, ${rep}) = ${T[i][j]}.`, hl); }
    }
    let i = m, j = n; const ops = [], path = [];
    while (i > 0 || j > 0) {
      path.push([i, j]); let note;
      if (i > 0 && j > 0 && a[i - 1] === b[j - 1] && T[i][j] === T[i - 1][j - 1]) { note = `${q(a[i - 1])} is the same in both: keep it, move diagonally.`; i--; j--; }
      else if (i > 0 && j > 0 && T[i][j] === T[i - 1][j - 1] + 1) { ops.unshift(`replace ${q(a[i - 1])} by ${q(b[j - 1])}`); note = `Replace ${q(a[i - 1])} by ${q(b[j - 1])}, move diagonally.`; i--; j--; }
      else if (i > 0 && T[i][j] === T[i - 1][j] + 1) { ops.unshift(`delete ${q(a[i - 1])}`); note = `Delete ${q(a[i - 1])}, move up.`; i--; }
      else { ops.unshift(`insert ${q(b[j - 1])}`); note = `Insert ${q(b[j - 1])}, move left.`; j--; }
      R.F(`Trace back at dp[${path[path.length - 1].join("][")}]: ${note}`, pathHl(path, path[path.length - 1]));
    }
    path.push([0, 0]);
    R.F(`Edit distance ${T[m][n]}` + (ops.length ? `: ${ops.join(", ")}.` : ": the strings are equal.") + ` Time O(m·n).`, pathHl(path));
    return {frames: R.frames, result: {distance: T[m][n], ops}, rowLab: ["∅", ...[...a].map((c, k) => `${k + 1} ${c}`)], colLab: ["∅", ...b], corner: "a \\ b"};
  }
  function lis(a) {
    const n = a.length, T = [a.slice(), Array(n).fill(null)], R = dpRec(T), prev = Array(n).fill(-1);
    R.F("Row a holds the values. dp[i] = length of the longest strictly increasing subsequence that ends exactly at a[i]. O(n²) version.");
    for (let i = 0; i < n; i++) {
      R.add("cells filled"); let best = 0, bj = -1; const deps = [];
      for (let j = 0; j < i; j++) if (a[j] < a[i]) { deps.push(j); if (T[1][j] > best) { best = T[1][j]; bj = j; } }
      T[1][i] = best + 1; prev[i] = bj; const hl = {[K(1, i)]: "cur", [K(0, i)]: "dep"}; deps.forEach(j => { hl[K(1, j)] = "dep"; });
      R.F(deps.length ? `dp[${i}]: earlier values smaller than ${fv(a[i])} are ${deps.map(j => `a[${j}] = ${fv(a[j])}`).join(", ")}. The largest dp among them is dp[${bj}] = ${best}, so dp[${i}] = ${best} + 1 = ${best + 1}.` : `dp[${i}] = 1: no earlier value is smaller than ${fv(a[i])}, so a subsequence ending here starts here.`, hl);
    }
    let end = 0; for (let i = 1; i < n; i++) if (T[1][i] > T[1][end]) end = i;
    const chain = [], path = []; for (let k = end; k >= 0; k = prev[k]) chain.unshift(k);
    R.F(`The longest has length ${T[1][end]} and ends at a[${end}] = ${fv(a[end])} (the largest dp). Follow the predecessor links back.`, {[K(1, end)]: "cur"});
    for (let t = chain.length - 1; t >= 0; t--) { const k = chain[t]; path.push([0, k], [1, k]); R.F(t ? `a[${k}] = ${fv(a[k])} came after a[${chain[t - 1]}] = ${fv(a[chain[t - 1]])} (dp ${T[1][chain[t - 1]]} + 1 = ${T[1][k]}).` : `a[${k}] = ${fv(a[k])} starts the subsequence (dp = 1).`, pathHl(path, [1, k])); }
    R.F(`One longest increasing subsequence: ${chain.map(k => fv(a[k])).join(", ")} (length ${chain.length}).`, pathHl(path));
    return {frames: R.frames, result: {length: chain.length, seq: chain.map(k => a[k])}, rowLab: ["a", "dp"], colLab: [...Array(n).keys()], corner: "i", given: 0};
  }
  function coinChange(cs, amount, mode) {
    const k = cs.length, T = tbl(k + 1, amount + 1), R = dpRec(T), MIN = mode === "min";
    for (let x = 0; x <= amount; x++) T[0][x] = x === 0 ? (MIN ? 0 : 1) : (MIN ? INF : 0); R.add("cells filled", amount + 1);
    R.F(MIN ? "dp[i][x] = fewest coins that make x using the first i coin types (unlimited supply). Row 0: 0 coins make 0; every other amount is impossible (∞)."
      : "dp[i][x] = number of ways to make x with the first i coin types (order does not matter). Row 0: one way to make 0 (take nothing), no way to make anything else.");
    for (let i = 1; i <= k; i++) for (let x = 0; x <= amount; x++) {
      const c = cs[i - 1], up = T[i - 1][x]; R.add("cells filled");
      if (c > x) { T[i][x] = up; R.F(`dp[${i}][${x}] = dp[${i - 1}][${x}] = ${fv(up)} (a ${c} coin is bigger than ${x}).`, {[K(i, x)]: "cur", [K(i - 1, x)]: "dep"}); continue; }
      const left = T[i][x - c], hl = {[K(i, x)]: "cur", [K(i - 1, x)]: "dep", [K(i, x - c)]: "dep"};
      if (MIN) { T[i][x] = Math.min(up, left + 1); R.F(`dp[${i}][${x}] = min(dp[${i - 1}][${x}], dp[${i}][${x - c}] + 1) = min(${fv(up)}, ${fv(left)} + 1) = ${fv(T[i][x])}` + (left + 1 < up ? `: using a ${c} coin is better.` : "."), hl); }
      else { T[i][x] = up + left; R.F(`dp[${i}][${x}] = dp[${i - 1}][${x}] + dp[${i}][${x - c}] = ${up} + ${left} = ${T[i][x]} (ways with no ${c} coin, plus ways that use at least one ${c}).`, hl); }
    }
    const res = T[k][amount], picked = [], path = [];
    if (MIN ? res === INF : res === 0) R.F(MIN ? `dp[${k}][${amount}] = ∞: ${amount} cannot be made from these coins.` : `dp[${k}][${amount}] = 0: there is no way to make ${amount} from these coins.`, {[K(k, amount)]: "cur"});
    else {
      let i = k, x = amount;
      while (x > 0 && i > 0) {
        path.push([i, x]); const c = cs[i - 1];
        const use = x >= c && (MIN ? T[i][x - c] + 1 === T[i][x] : T[i][x - c] > 0);
        if (use) { picked.push(c); R.F(`At dp[${i}][${x}]: use a ${c} coin and step left to dp[${i}][${x - c}].`, pathHl(path, [i, x])); x -= c; }
        else { R.F(`At dp[${i}][${x}]: no more ${c} coins in this example; move up to row ${i - 1}.`, pathHl(path, [i, x])); i--; }
      }
      path.push([i, x]);
      R.F(MIN ? `The fewest coins for ${amount} is ${res}: ${picked.join(" + ")}.` : `There ${res === 1 ? "is 1 way" : `are ${res} ways`} to make ${amount}. The highlighted path builds one of them: ${picked.join(" + ")}.`, pathHl(path));
    }
    return {frames: R.frames, result: MIN ? {min: res, coins: picked} : {ways: res, coins: picked}, rowLab: ["{}", ...cs.map((_, i) => "{" + cs.slice(0, i + 1).join(",") + "}")], colLab: [...Array(amount + 1).keys()], corner: "coins \\ x"};
  }
  function gridPaths(rows, cols, blocked) {
    const T = tbl(rows, cols), R = dpRec(T), B = new Set(blocked.map(([r, c]) => K(r, c)));
    B.forEach(s => { const [r, c] = s.split(",").map(Number); T[r][c] = "#"; });
    const val = (r, c) => (B.has(K(r, c)) ? 0 : T[r][c]);
    R.F("Count the paths from the top-left to the bottom-right cell moving only right or down. dp[r][c] = number of ways to reach (r, c). Blocked cells (#) hold 0 ways.");
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      if (B.has(K(r, c))) continue; R.add("cells filled");
      if (!r && !c) { T[0][0] = 1; R.F("dp[0][0] = 1: the path starts here.", {[K(0, 0)]: "cur"}); continue; }
      const hl = {[K(r, c)]: "cur"};
      if (r && c) { const u = val(r - 1, c), l = val(r, c - 1); T[r][c] = u + l; hl[K(r - 1, c)] = hl[K(r, c - 1)] = "dep"; R.F(`dp[${r}][${c}] = dp[${r - 1}][${c}] (from above) + dp[${r}][${c - 1}] (from the left) = ${u} + ${l} = ${T[r][c]}.`, hl); }
      else if (!r) { T[r][c] = val(0, c - 1); hl[K(0, c - 1)] = "dep"; R.F(`dp[0][${c}] = dp[0][${c - 1}] = ${T[r][c]}: in the top row you can only arrive from the left.`, hl); }
      else { T[r][c] = val(r - 1, 0); hl[K(r - 1, 0)] = "dep"; R.F(`dp[${r}][0] = dp[${r - 1}][0] = ${T[r][c]}: in the left column you can only arrive from above.`, hl); }
    }
    const res = val(rows - 1, cols - 1), path = [];
    if (res > 0) {
      let r = rows - 1, c = cols - 1; path.push([r, c]);
      while (r || c) { if (r && val(r - 1, c) > 0) r--; else c--; path.push([r, c]); }
      R.F(`There ${res === 1 ? "is 1 path" : `are ${res} paths`}. Walking back through cells with a non-zero count gives one example (highlighted). O(rows·cols).`, pathHl(path));
    } else R.F(`dp[${rows - 1}][${cols - 1}] = 0: the blocked cells cut every path.`, {[K(rows - 1, cols - 1)]: "cur"});
    return {frames: R.frames, result: {paths: res, path}, rowLab: [...Array(rows).keys()].map(r => "r" + r), colLab: [...Array(cols).keys()].map(c => "c" + c), corner: "r \\ c"};
  }
  function coinList(x) {
    const c = nums(x, "coins", 1, 8); c.forEach(v => { if (!Number.isInteger(v) || v < 1 || v > 30) throw new Error(`"coins" must be whole numbers from 1 to 30`); });
    if (new Set(c).size !== c.length) throw new Error(`"coins" must not repeat a value`); return c;
  }
  function cellList(x, rows, cols) {
    if (x === undefined) return [];
    if (!Array.isArray(x)) throw new Error(`"blocked" must be a list of [row, col] pairs`);
    return x.map(p => { if (!Array.isArray(p) || p.length !== 2) throw new Error(`"blocked" must be a list of [row, col] pairs`); int(p[0], "blocked row", 0, rows - 1); int(p[1], "blocked col", 0, cols - 1); return p.slice(); });
  }
  const DP = {
    knapsack: {title: "0/1 knapsack", fields: ["weights", "values", "capacity"], run: c => { const w = nums(c.weights, "weights", 1, 10), v = nums(c.values, "values", 1, 10); w.forEach(x => int(x, "each weight", 1, 30)); if (v.length !== w.length) throw new Error(`"weights" and "values" must have the same length`); return knapsack(w, v, int(c.capacity, "capacity", 1, 30)); }},
    lcs: {title: "longest common subsequence", fields: ["a", "b"], run: c => lcs(str(c.a, "a", 1, 12), str(c.b, "b", 1, 12))},
    "edit-distance": {title: "edit distance", fields: ["a", "b"], run: c => editDistance(str(c.a, "a", 0, 12), str(c.b, "b", 0, 12))},
    lis: {title: "longest increasing subsequence", fields: ["data"], run: c => lis(nums(c.data, "data", 1, 20))},
    "coin-change": {title: "coin change", fields: ["coins", "amount"], run: c => { if (c.mode !== undefined && c.mode !== "ways" && c.mode !== "min") throw new Error(`"mode" must be "ways" or "min"`); return coinChange(coinList(c.coins), int(c.amount, "amount", 1, 30), c.mode === "min" ? "min" : "ways"); }},
    "grid-paths": {title: "grid paths", fields: ["rows", "cols", "blocked"], run: c => { const r = int(c.rows, "rows", 1, 10), k = int(c.cols, "cols", 1, 12); return gridPaths(r, k, cellList(c.blocked, r, k)); }}
  };
  function runDP(b) {
    const m = DP[b && b.problem];
    if (!m) throw new Error(`unknown "problem" ${JSON.stringify(b && b.problem)}; use one of ${Object.keys(DP).join(", ")}`);
    return m.run(b);
  }

  /* =============== trace =============== */
  function checkTrace(b) {
    const e = [];
    if (!Array.isArray(b.code) || !b.code.length || b.code.some(s => typeof s !== "string")) e.push(`"code" must be a non-empty array of strings (one per line)`);
    if (!Array.isArray(b.steps) || !b.steps.length) e.push(`"steps" must be a non-empty array`);
    if (e.length) return e;
    b.steps.forEach((s, i) => {
      if (!s || typeof s !== "object") { e.push(`step ${i} must be an object`); return; }
      if (!Number.isInteger(s.line) || s.line < 0 || s.line >= b.code.length) e.push(`step ${i}: "line" must be a line index from 0 to ${b.code.length - 1}`);
      if (s.vars !== undefined && (typeof s.vars !== "object" || s.vars === null || Array.isArray(s.vars))) e.push(`step ${i}: "vars" must be an object`);
      if (s.out !== undefined && typeof s.out !== "string" && typeof s.out !== "number") e.push(`step ${i}: "out" must be text`);
      if (s.note !== undefined && typeof s.note !== "string") e.push(`step ${i}: "note" must be text`);
    });
    return e;
  }
  const showVal = v => (v === null || v === undefined ? "–" : Array.isArray(v) ? "[" + v.map(showVal).join(", ") + "]" : typeof v === "string" ? `"${v}"` : typeof v === "number" ? fv(v) : typeof v === "object" ? JSON.stringify(v) : String(v));

  /* =============== rendering (browser only) =============== */
  const RNAME = {cmp: "comparing", swap: "swapped / moved", done: "final position", part: "sorted part", dim: "ruled out", found: "answer", win: "window", pivot: "pivot", active: "current", bad: "mismatch"};
  const NNAME = {u: "not visited", q: "discovered", v: "visited", c: "current"};
  const ENAME = {tree: "tree edge", cur: "edge being checked", rej: "removed"};
  const DNAME = {cur: "cell being filled", dep: "cells the formula uses", path: "trace-back path", match: "matching letter"};
  const COL = {cmp: "var(--c4)", swap: "var(--c1)", done: "var(--c2)", part: "var(--c5)", dim: "var(--line)", found: "var(--c2)", win: "var(--c5)", pivot: "var(--c3)", active: "var(--c3)", bad: "var(--bad)",
    "n-u": "var(--card)", "n-q": "var(--c4)", "n-v": "var(--c2)", "n-c": "var(--c1)", "e-tree": "var(--c2)", "e-cur": "var(--c1)", "e-rej": "var(--muted)", "d-cur": "var(--c1)", "d-dep": "var(--c4)", "d-path": "var(--c2)", "d-match": "var(--c3)"};
  const clear = svg => { while (svg.firstChild) svg.removeChild(svg.firstChild); };
  function tx(g, x, y, s, cls, anchor, fs) { const t = S.el("text", {x: +x.toFixed(1), y: +y.toFixed(1), class: cls, "text-anchor": anchor || "middle"}, g); if (fs) t.setAttribute("font-size", +fs.toFixed(1)); t.textContent = s; return t; }
  const rect = (g, x, y, w, h, cls) => S.el("rect", {x: +x.toFixed(1), y: +y.toFixed(1), width: +Math.max(0, w).toFixed(1), height: +Math.max(0, h).toFixed(1), rx: 3, class: cls}, g);

  function layoutGraph(G) {
    if (G.pos) return G.pos.map(([x, y]) => [40 + x * 5.2, 26 + y * 2.4]);
    if (G.n === 1) return [[300, 145]];
    return [...Array(G.n).keys()].map(i => { const a = -Math.PI / 2 + 2 * Math.PI * i / G.n; return [300 + 200 * Math.cos(a), 145 + 115 * Math.sin(a)]; });
  }
  function forestPos(par) {
    const n = par.length, kids = Array.from({length: n}, () => []), roots = [], pos = [];
    par.forEach((p, i) => (p === i ? roots.push(i) : kids[p].push(i)));
    let leaf = 0, maxD = 0;
    const walk = (u, d) => { maxD = Math.max(maxD, d); if (!kids[u].length) { pos[u] = [leaf++, d]; return; } kids[u].forEach(v => walk(v, d + 1)); const xs = kids[u].map(v => pos[v][0]); pos[u] = [(xs[0] + xs[xs.length - 1]) / 2, d]; };
    roots.forEach(r => walk(r, 0));
    const dx = (W - 60) / Math.max(1, leaf), dy = Math.min(70, 220 / Math.max(1, maxD));
    return pos.map(([x, d]) => [30 + dx * (x + 0.5), 32 + d * dy]);
  }
  function makeCtx(frames, kind, G) {
    const c = {kind, G, rowsN: 0, pd: 0, slots: 0, vmin: 0, vmax: 0, mn: 0};
    frames.forEach(f => {
      c.rowsN = Math.max(c.rowsN, (f.rows || []).length);
      if (f.a) {
        c.slots = Math.max(c.slots, f.a.length); f.a.forEach(v => { if (typeof v === "number") { c.vmin = Math.min(c.vmin, v); c.vmax = Math.max(c.vmax, v); } });
        const at = {}; for (const k in f.ptr || {}) { const p = f.ptr[k]; at[p] = (at[p] || 0) + 1; c.pd = Math.max(c.pd, at[p]); c.slots = Math.max(c.slots, p + 1); }
      }
      if (f.matrix) c.mn = f.matrix.m.length;
    });
    c.bw = (W - X0 - 12) / Math.max(1, c.slots);
    c.mainH = kind === "arr" ? 166 + 16 * c.pd + 22 : kind === "text" ? 60 + 16 * c.pd + 22 : GH;
    c.cell = c.mn ? Math.min(40, (W - 40) / (c.mn + 1)) : 0;
    c.H = 6 + c.mainH + c.rowsN * ROWH + (c.mn ? c.cell * (c.mn + 1) + 14 : 0) + 4;
    if (G && kind !== "forest") c.pos = layoutGraph(G);
    c.r = G && G.n > 10 ? 13 : 17;
    return c;
  }
  function drawArray(g, f, y0, c) {
    const a = f.a, bw = c.bw, sx = i => X0 + i * bw, roles = f.roles || {};
    tx(g, 8, y0 + (c.kind === "text" ? 32 : 100), c.kind === "text" ? "text" : "a", "cs-rowlab", "start");
    let yb;
    if (c.kind === "text") {
      const fs = Math.min(18, bw * 0.7);
      a.forEach((v, i) => { rect(g, sx(i) + 1, y0 + 8, bw - 2, 36, "cs-box" + (roles[i] ? " cs-r-" + roles[i] : "")); tx(g, sx(i) + bw / 2, y0 + 26 + fs * 0.35, v, "cs-t cs-mono", "middle", fs); });
      yb = y0 + 44;
    } else {
      const top = y0 + 18, hgt = 130, span = (c.vmax - c.vmin) || 1, sc = hgt / span, zero = top + c.vmax * sc, fs = Math.min(13, bw * 0.45);
      a.forEach((v, i) => {
        const vy = zero - v * sc, y = Math.min(zero, vy);
        rect(g, sx(i) + bw * 0.1, y, bw * 0.8, Math.max(1.5, Math.abs(v) * sc), "cs-bar" + (roles[i] ? " cs-r-" + roles[i] : ""));
        tx(g, sx(i) + bw / 2, v >= 0 ? vy - 4 : vy + 12, fv(v), "cs-val", "middle", fs);
      });
      if (c.vmin < 0) S.el("line", {x1: X0, x2: W - 12, y1: zero, y2: zero, class: "cs-base"}, g);
      yb = top + hgt;
    }
    for (let i = 0; i < c.slots; i++) tx(g, sx(i) + bw / 2, yb + 14, String(i), "cs-idx", "middle", Math.min(11, bw * 0.5));
    const at = {}; for (const k in f.ptr || {}) { const p = f.ptr[k], n = at[p] = (at[p] || 0) + 1; tx(g, sx(p) + bw / 2, yb + 14 + 16 * n, (n === 1 ? "▲" : "") + k, "cs-ptr", "middle", Math.min(12, Math.max(9, bw * 0.55))); }
  }
  function drawRow(g, row, y, c) {
    tx(g, 8, y + 25, row.label, "cs-rowlab", "start");
    let vals = row.vals.map(fv), more = 0; if (vals.length > 20 && !row.align) { more = vals.length - 19; vals = vals.slice(0, 19); }
    const len = vals.length + (more ? 1 : 0), roles = row.roles || {};
    let bw, x;
    if (row.align) { bw = c.bw; x = k => X0 + ((row.off || 0) + k) * bw; }
    else { const ml = Math.max(1, ...vals.map(s => s.length)); bw = Math.min(64, Math.max(28, ml * 8 + 12)); if (X0 + len * bw > W - 8) bw = (W - 8 - X0) / Math.max(1, len); x = k => X0 + k * bw; }
    if (!vals.length) { tx(g, X0, y + 25, "(empty)", "cs-idx", "start"); return; }
    vals.forEach((s, k) => {
      rect(g, x(k) + 1, y + 6, bw - 2, 26, "cs-box" + (roles[k] ? " cs-r-" + roles[k] : ""));
      tx(g, x(k) + bw / 2, y + 23, s, "cs-t", "middle", Math.min(13, bw * 0.5, (bw - 4) * 1.7 / Math.max(1, s.length)));
      if (row.sub) tx(g, x(k) + bw / 2, y + 45, fv(row.sub[k]), "cs-idx", "middle", Math.min(10.5, bw * 0.45));
    });
    if (more) tx(g, x(vals.length) + 4, y + 23, `+${more}`, "cs-idx", "start");
  }
  function edgeGeom(p1, p2, r, bend) {
    const [x1, y1] = p1, [x2, y2] = p2, L = Math.hypot(x2 - x1, y2 - y1) || 1, nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
    const cx = (x1 + x2) / 2 + nx * bend, cy = (y1 + y2) / 2 + ny * bend, u = (ax, ay, bx, by) => { const l = Math.hypot(bx - ax, by - ay) || 1; return [(bx - ax) / l, (by - ay) / l]; };
    const [d1x, d1y] = u(x1, y1, cx, cy), [d2x, d2y] = u(x2, y2, cx, cy), sx = x1 + d1x * r, sy = y1 + d1y * r, ex = x2 + d2x * (r + 1), ey = y2 + d2y * (r + 1);
    const f = v => +v.toFixed(1);
    return {d: bend ? `M${f(sx)} ${f(sy)}Q${f(cx)} ${f(cy)} ${f(ex)} ${f(ey)}` : `M${f(sx)} ${f(sy)}L${f(ex)} ${f(ey)}`, ex, ey, ux: -d2x, uy: -d2y, mx: bend ? 0.25 * sx + 0.5 * cx + 0.25 * ex : (sx + ex) / 2, my: bend ? 0.25 * sy + 0.5 * cy + 0.25 * ey : (sy + ey) / 2};
  }
  function drawGraph(g, f, y0, c) {
    const G = c.G, r = c.r, forest = !!f.par;
    const P = (forest ? forestPos(f.par) : c.pos).map(([x, y]) => [x, y + y0]);
    const line = (a, b, role, directed, bend, w) => {
      if (a === b) { const [x, y] = P[a]; S.el("path", {d: `M${x - 7} ${y - r + 2}C${x - 22} ${y - r - 26} ${x + 22} ${y - r - 26} ${x + 7} ${y - r + 2}`, class: "cs-edge" + (role ? " cs-e-" + role : "")}, g); if (w !== undefined) tx(g, x, y - r - 22, w, "cs-wt"); return; }
      const e = edgeGeom(P[a], P[b], r, bend);
      S.el("path", {d: e.d, class: "cs-edge" + (role ? " cs-e-" + role : "")}, g);
      if (directed) { const h = 9, s = 4.5, bx = e.ex - e.ux * h, by = e.ey - e.uy * h; S.el("path", {d: `M${e.ex.toFixed(1)} ${e.ey.toFixed(1)}L${(bx - e.uy * s).toFixed(1)} ${(by + e.ux * s).toFixed(1)}L${(bx + e.uy * s).toFixed(1)} ${(by - e.ux * s).toFixed(1)}Z`, class: "cs-ah" + (role ? " cs-e-" + role : "")}, g); }
      if (w !== undefined) { const wl = String(w).length * 7 + 6; rect(g, e.mx - wl / 2, e.my - 8, wl, 15, "cs-wbg"); tx(g, e.mx, e.my + 4, w, "cs-wt"); }
    };
    if (forest) f.par.forEach((p, i) => { if (p !== i) line(i, p, "", true, 0); });
    else {
      const key = new Set(G.edges.map(e => e.u + ">" + e.v));
      G.edges.forEach(e => line(e.u, e.v, f.ce === e.k ? "cur" : (f.es && f.es[e.k]) || "", G.directed, G.directed && key.has(e.v + ">" + e.u) ? 16 : 0, G.weighted ? fv(e.w) : undefined));
    }
    P.forEach(([x, y], i) => {
      const gg = S.el("g", {class: "cs-node cs-n-" + ((f.ns && f.ns[i]) || "u")}, g);
      S.el("circle", {cx: +x.toFixed(1), cy: +y.toFixed(1), r}, gg);
      tx(gg, x, y + 4.5, G.L(i), "cs-nt", "middle", r > 15 ? 13 : 11);
      if (f.lab && f.lab[i]) tx(g, x, y + r + 13, f.lab[i], "cs-nlab");
    });
  }
  function drawMatrix(g, M, y0, c) {
    const n = M.m.length, s = c.cell, x0 = (W - s * (n + 1)) / 2, L = c.G.L, fs = Math.min(13, s * 0.4);
    const role = (i, j) => { if (M.cur && M.cur[0] === i && M.cur[1] === j) return "cur"; if (M.deps.some(([a, b]) => a === i && b === j)) return "dep"; if (M.k !== undefined && (i === M.k || j === M.k)) return "k"; return ""; };
    tx(g, x0 + s / 2, y0 + s * 0.62, "i \\ j", "cs-idx", "middle", Math.min(10, s * 0.3));
    for (let j = 0; j < n; j++) tx(g, x0 + (j + 1.5) * s, y0 + s * 0.62, L(j), "cs-rowlab", "middle", fs);
    for (let i = 0; i < n; i++) {
      tx(g, x0 + s / 2, y0 + (i + 1.62) * s, L(i), "cs-rowlab", "middle", fs);
      for (let j = 0; j < n; j++) { const rl = role(i, j); rect(g, x0 + (j + 1) * s + 1, y0 + (i + 1) * s + 1, s - 2, s - 2, "cs-cellv" + (rl ? " cs-d-" + rl : "")); tx(g, x0 + (j + 1.5) * s, y0 + (i + 1.5) * s + fs * 0.35, fv(M.m[i][j]), "cs-t", "middle", fs); }
    }
  }
  function drawFrame(svg, f, c) {
    clear(svg); const g = S.el("g", {}, svg); let y = 6;
    if (c.kind === "arr" || c.kind === "text") drawArray(g, f, y, c); else drawGraph(g, f, y, c);
    y += c.mainH; (f.rows || []).forEach((r, k) => drawRow(g, r, y + k * ROWH, c));
    if (f.matrix) drawMatrix(g, f.matrix, y + c.rowsN * ROWH + 6, c);
  }
  function dpCtx(res) {
    const R = res.rowLab.length, C = res.colLab.length, lw = Math.min(150, Math.max(44, Math.max(...res.rowLab.map(s => String(s).length), String(res.corner).length) * 7 + 14));
    const cw = Math.min(46, (W - lw - 8) / C), ch = Math.min(30, Math.max(22, cw * 0.8));
    return {res, R, C, lw, cw, ch, H: 30 + R * ch + 8};
  }
  function drawDP(svg, f, c) {
    clear(svg); const g = S.el("g", {}, svg), {res, cw, ch, lw} = c, y0 = 28, fs = Math.min(13, cw * 0.42, ch * 0.5);
    tx(g, lw - 6, 18, res.corner, "cs-idx", "end");
    res.colLab.forEach((s, j) => tx(g, lw + (j + 0.5) * cw, 18, String(s), "cs-rowlab", "middle", Math.min(12, cw * 0.5)));
    res.rowLab.forEach((s, i) => tx(g, lw - 6, y0 + (i + 0.5) * ch + 4, String(s), "cs-rowlab", "end", 11.5));
    f.t.forEach((row, i) => row.forEach((v, j) => {
      const rl = f.hl[K(i, j)], cls = "cs-cellv" + (v === null ? " cs-empty" : v === "#" ? " cs-blk" : "") + (res.given === i && !rl ? " cs-given" : "") + (rl ? " cs-d-" + rl : "");
      rect(g, lw + j * cw + 1, y0 + i * ch + 1, cw - 2, ch - 2, cls);
      if (v !== null) tx(g, lw + (j + 0.5) * cw, y0 + (i + 0.5) * ch + fs * 0.35, fv(v), "cs-t", "middle", fs);
    }));
  }
  function counters(el, cnt) { el.innerHTML = ""; for (const k in cnt || {}) { const d = S.h("div", "sim-ro", el); S.h("span", "sim-ro-l", d, k + ": "); S.h("b", "", d, fv(cnt[k])); } }
  function legend(el, items) {
    el.innerHTML = "";
    items.forEach(([key, name, shape]) => { const s = S.h("span", "cs-key", el); const sw = S.h("i", "cs-sw" + (shape ? " cs-sw-" + shape : ""), s); sw.style.background = COL[key] || "var(--card)"; if (shape === "line") { sw.style.background = "none"; sw.style.borderTopColor = COL[key]; } s.appendChild(document.createTextNode(" " + name)); });
  }
  function algoLegend(frames, meta) {
    const ov = meta.legend || {}, seen = new Set(), items = [];
    frames.forEach(f => {
      if (meta.kind === "arr" || meta.kind === "text") Object.values(f.roles || {}).forEach(r => seen.add("r:" + r));
      else { (f.ns || []).forEach(s => seen.add("n:" + s)); Object.values(f.es || {}).forEach(r => seen.add("e:" + r)); if (f.ce !== undefined) seen.add("e:cur"); }
      (f.rows || []).forEach(r => Object.values(r.roles || {}).forEach(x => seen.add("r:" + x)));
      if (f.matrix && f.matrix.cur) { seen.add("d:cur"); seen.add("d:dep"); }
    });
    ["n:u", "n:q", "n:c", "n:v"].forEach(k => { if (seen.has(k)) { const s = k.slice(2); items.push(["n-" + s, ov[s] || NNAME[s], "dot"]); } });
    ["e:cur", "e:tree", "e:rej"].forEach(k => { if (seen.has(k)) { const s = k.slice(2); items.push(["e-" + s, ov[s] || ENAME[s], "line"]); } });
    Object.keys(RNAME).forEach(s => { if (seen.has("r:" + s)) items.push([s, ov[s] || RNAME[s]]); });
    if (seen.has("d:cur")) items.push(["d-cur", "dist[i][j] being checked"], ["d-dep", "dist[i][k], dist[k][j]"]);
    return items;
  }

  /* ---------------- shared player ---------------- */
  function player(wrap, count, show) {
    const ctrl = S.h("div", "sim-ctrl cs-ctrl", wrap), btns = S.h("div", "sim-btns", ctrl);
    const mk = (t, cls, lab) => { const x = S.h("button", cls, btns, t); x.type = "button"; x.setAttribute("aria-label", lab); return x; };
    const back = mk("◀ Back", "btn small quiet", "Previous step"), next = mk("Next ▶", "btn small", "Next step"), play = mk("▶ Play", "btn small", "Play"), reset = mk("↺ Reset", "btn small quiet", "Go back to the first step");
    const stepOut = S.h("span", "sim-time", btns);
    const sl = S.h("label", "sim-slider cs-speed", ctrl); S.h("span", "sim-sl-name", sl, "Speed");
    const sp = S.h("input", "", sl); Object.assign(sp, {type: "range", min: 0.5, max: 10, step: 0.5, value: 2}); sp.setAttribute("aria-label", "Playback speed in steps per second");
    const spv = S.h("span", "sim-sl-val", sl);
    let i = 0, playing = false, raf = 0, last = 0, acc = 0;
    const speed = () => +sp.value || 2, showSp = () => { spv.textContent = fv(speed()) + " steps/s"; };
    showSp(); sp.addEventListener("input", showSp);
    function go(k) { const n = count(); i = Math.max(0, Math.min(n - 1, k)); show(i); stepOut.textContent = `step ${i + 1} of ${n}`; back.disabled = i === 0; next.disabled = i >= n - 1; }
    function pause() { playing = false; cancelAnimationFrame(raf); play.textContent = "▶ Play"; play.setAttribute("aria-label", "Play"); }
    function tick(ts) {
      if (!playing) return; const dt = Math.min(0.25, (ts - (last || ts)) / 1000); last = ts; acc += dt * speed();
      while (acc >= 1 && playing) { acc -= 1; go(i + 1); if (i >= count() - 1) pause(); }
      if (playing) raf = requestAnimationFrame(tick);
    }
    function start() { if (i >= count() - 1) go(0); playing = true; last = 0; acc = 0; play.textContent = "❚❚ Pause"; play.setAttribute("aria-label", "Pause"); raf = requestAnimationFrame(tick); }
    back.onclick = () => { pause(); go(i - 1); }; next.onclick = () => { pause(); go(i + 1); };
    play.onclick = () => (playing ? pause() : start()); reset.onclick = () => { pause(); go(0); };
    return {go, reset: () => { pause(); go(0); }, pause};
  }

  /* ---------------- editable inputs ---------------- */
  const FIELD = {
    data: {label: "Array", get: c => (c.data || []).join(", "), set: (c, s) => { c.data = parseNums(s, "Array"); }},
    target: {label: "Target", get: c => (c.target ?? ""), set: (c, s) => { c.target = parseNum(s, "Target"); }},
    k: {label: "Window k", get: c => (c.k ?? ""), set: (c, s) => { c.k = parseNum(s, "Window k"); }},
    query: {label: "Query l r", get: c => (c.query ? c.query.join(" ") : ""), set: (c, s) => { const t = parseNums(s, "Query"); if (t.length && t.length !== 2) throw new Error("Query: give two indices l r, or leave it empty"); c.query = t.length ? t : undefined; }},
    text: {label: "Text", get: c => c.text || "", set: (c, s) => { c.text = s; }},
    edges: {label: "Edges (u v w, …)", wide: true, get: c => fmtEdges(c.graph), set: (c, s) => { c.graph = Object.assign({}, c.graph, {edges: parseEdges(s, c.graph)}); }},
    start: {label: "Start", get: c => (c.graph && c.graph.start !== undefined ? labOf(c.graph, c.graph.start) : labOf(c.graph, 0)), set: (c, s) => { c.graph = Object.assign({}, c.graph, {start: parseNode(String(s).trim(), c.graph)}); }},
    weights: {label: "Weights", get: c => (c.weights || []).join(", "), set: (c, s) => { c.weights = parseNums(s, "Weights"); }},
    values: {label: "Values", get: c => (c.values || []).join(", "), set: (c, s) => { c.values = parseNums(s, "Values"); }},
    capacity: {label: "Capacity", get: c => (c.capacity ?? ""), set: (c, s) => { c.capacity = parseNum(s, "Capacity"); }},
    a: {label: "a", get: c => c.a || "", set: (c, s) => { c.a = s.trim(); }},
    b: {label: "b", get: c => c.b || "", set: (c, s) => { c.b = s.trim(); }},
    coins: {label: "Coins", get: c => (c.coins || []).join(", "), set: (c, s) => { c.coins = parseNums(s, "Coins"); }},
    amount: {label: "Amount", get: c => (c.amount ?? ""), set: (c, s) => { c.amount = parseNum(s, "Amount"); }},
    rows: {label: "Rows", get: c => (c.rows ?? ""), set: (c, s) => { c.rows = parseNum(s, "Rows"); }},
    cols: {label: "Cols", get: c => (c.cols ?? ""), set: (c, s) => { c.cols = parseNum(s, "Cols"); }},
    blocked: {label: "Blocked (r c; …)", wide: true, get: c => (c.blocked || []).map(p => p.join(" ")).join("; "), set: (c, s) => { c.blocked = String(s).split(/[;\n]+/).map(x => x.trim()).filter(Boolean).map(x => { const p = parseNums(x, "Blocked"); if (p.length !== 2) throw new Error(`Blocked: "${x}" should be "row col"`); return p; }); }}
  };
  function editor(wrap, fields, getCfg, apply) {
    const box = S.h("div", "cs-edit", wrap), inputs = {};
    fields.forEach(k => { const F = FIELD[k], lab = S.h("label", "cs-field" + (F.wide ? " cs-wide" : ""), box); S.h("span", "sim-sl-name", lab, F.label); const inp = S.h("input", "sim-input", lab); inp.type = "text"; inp.value = String(F.get(getCfg())); inp.setAttribute("aria-label", F.label); inputs[k] = inp; inp.addEventListener("keydown", e => { if (e.key === "Enter") go(); }); });
    const btn = S.h("button", "btn small", box, "Rebuild"); btn.type = "button"; const err = S.h("span", "cs-err", box); err.setAttribute("aria-live", "polite");
    function go() {
      const c = JSON.parse(JSON.stringify(getCfg()));
      try { fields.forEach(k => FIELD[k].set(c, inputs[k].value)); apply(c); err.textContent = ""; }
      catch (e) { err.textContent = e.message; }
    }
    btn.onclick = go;
    return {go, inputs, err};
  }

  /* ---------------- widgets ---------------- */
  function algoWidget(stage, b) {
    const meta = ALGOS[b.algo]; let cfg = Object.assign({}, b), res;
    try { res = runAlgo(cfg); } catch (e) { stage.textContent = "This visualiser could not start: " + e.message; return; }
    const wrap = S.h("div", "sim cs", stage);
    const svg = S.el("svg", {class: "sim-svg cs-svg", role: "img", "aria-label": `Step-by-step ${meta.title} visualisation`}, wrap);
    const leg = S.h("div", "cs-legend", wrap), note = S.h("div", "sim-note", wrap), read = S.h("div", "sim-read", wrap);
    note.setAttribute("aria-live", "polite");
    let c;
    const setup = () => { c = makeCtx(res.frames, meta.kind, meta.kind === "graph" || meta.kind === "forest" ? graphOf(cfg.graph) : null); svg.setAttribute("viewBox", `0 0 ${W} ${Math.ceil(c.H)}`); legend(leg, algoLegend(res.frames, meta)); };
    const P = player(wrap, () => res.frames.length, i => { const f = res.frames[i]; try { drawFrame(svg, f, c); } catch (e) { clear(svg); } note.textContent = f.note; counters(read, f.cnt); });
    setup(); P.go(0);
    if (b.editable) editor(wrap, meta.fields, () => cfg, nc => { const r = runAlgo(nc); cfg = nc; res = r; setup(); P.reset(); });
  }
  function dpWidget(stage, b) {
    const meta = DP[b.problem]; let cfg = Object.assign({}, b), res;
    try { res = runDP(cfg); } catch (e) { stage.textContent = "This DP table could not start: " + e.message; return; }
    const wrap = S.h("div", "sim cs", stage);
    const svg = S.el("svg", {class: "sim-svg cs-svg", role: "img", "aria-label": `Dynamic-programming table for ${meta.title}`}, wrap);
    const leg = S.h("div", "cs-legend", wrap), note = S.h("div", "sim-note", wrap), read = S.h("div", "sim-read", wrap);
    note.setAttribute("aria-live", "polite");
    legend(leg, [["d-cur", DNAME.cur], ["d-dep", DNAME.dep], ["d-path", DNAME.path]].concat(b.problem === "lcs" ? [["d-match", DNAME.match]] : []));
    let c;
    const setup = () => { c = dpCtx(res); svg.setAttribute("viewBox", `0 0 ${W} ${Math.ceil(c.H)}`); };
    const P = player(wrap, () => res.frames.length, i => { const f = res.frames[i]; drawDP(svg, f, c); note.textContent = f.note; counters(read, f.cnt); });
    setup(); P.go(0);
    if (b.editable) editor(wrap, meta.fields, () => cfg, nc => { const r = runDP(nc); cfg = nc; res = r; setup(); P.reset(); });
  }
  function traceWidget(stage, b) {
    const errs = checkTrace(b || {}); if (errs.length) { stage.textContent = "This code trace could not start: " + errs[0]; return; }
    const wrap = S.h("div", "sim cs", stage), grid = S.h("div", "cs-trace", wrap), code = S.h("div", "cs-code", grid);
    code.setAttribute("aria-label", "Program");
    const lines = b.code.map((s, i) => { const d = S.h("div", "cs-line", code); S.h("span", "cs-ln", d, String(i + 1)); S.h("span", "cs-src", d, s || " "); return d; });
    const side = S.h("div", "cs-side", grid); S.h("div", "cs-h", side, "Variables"); const tbl_ = S.h("table", "cs-vars", side);
    S.h("div", "cs-h", side, "Output"); const out = S.h("pre", "cs-out", side);
    const note = S.h("div", "sim-note", wrap); note.setAttribute("aria-live", "polite");
    const merged = [], outs = []; let cur = {}, acc = "";
    b.steps.forEach(s => { cur = Object.assign({}, cur, s.vars || {}); merged.push(cur); if (s.out !== undefined) acc += (acc ? "\n" : "") + String(s.out); outs.push(acc); });
    player(wrap, () => b.steps.length, i => {
      const s = b.steps[i]; lines.forEach((d, k) => { d.className = "cs-line" + (k === s.line ? " cs-cur" : ""); });
      tbl_.innerHTML = ""; const vs = merged[i], pv = i ? merged[i - 1] : {};
      const keys = Object.keys(vs);
      if (!keys.length) S.h("tr", "", tbl_).appendChild(S.h("td", "cs-idx", null, "(none yet)"));
      keys.forEach(k => { const chg = i === 0 ? (s.vars && k in s.vars) : JSON.stringify(vs[k]) !== JSON.stringify(pv[k]); const tr = S.h("tr", chg ? "cs-chg" : "", tbl_); S.h("td", "cs-vn", tr, k); S.h("td", "cs-vv", tr, showVal(vs[k])); });
      out.textContent = outs[i] || ""; note.textContent = s.note || `Line ${s.line + 1}: ${b.code[s.line].trim()}`;
    }).go(0);
  }

  /* ---------------- registration ---------------- */
  const tryRun = (fn, b) => { try { fn(b); return []; } catch (e) { return [e.message]; } };
  const API = {ALGOS, DP, runAlgo, runDP, checkTrace, graphOf, parseNums, parseEdges, fmtEdges, forestPos, layoutGraph, fv,
    algos: {bubble, insertion, selection, mergeSort, quickSort, countingSort, binarySearch, lowerBound, twoPointers, slidingWindow, prefixSum, brackets, monoStack, bfs, dfs, dijkstra, bellmanFord, topoSort, dsu, kruskal, prim, floyd},
    dp: {knapsack, lcs, editDistance, lis, coinChange, gridPaths}};
  if (S) {
    S.cs = API;
    S.checkers = S.checkers || {};
    S.checkers.algo = b => tryRun(runAlgo, b || {});
    S.checkers.dp = b => tryRun(runDP, b || {});
    S.checkers.trace = b => checkTrace(b || {});
    if (typeof document !== "undefined" && root.GAIX && root.GAIX.register) {
      root.GAIX.register("algo", algoWidget); root.GAIX.register("dp", dpWidget); root.GAIX.register("trace", traceWidget);
    }
  }
  if (typeof module !== "undefined") module.exports = API;
})(typeof window !== "undefined" ? window : globalThis);
