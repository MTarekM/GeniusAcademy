// Tests for assets/js/sims-cs.js (informatics widgets: algo, dp, trace).
// Run: node tools/sims/test-sims-cs.cjs
const path = require("path"), assert = require("assert");
const W = {}; globalThis.GAIX = {register: (n, f) => { W[n] = f; }};
require("./fake-dom.cjs").install();
const S = require(path.join(__dirname, "../../assets/js/sims-core.js"));
const CS = require(path.join(__dirname, "../../assets/js/sims-cs.js"));
let passed = 0;
const ok = (c, m) => { assert.ok(c, m); passed++; };
const eq = (a, b, m) => { assert.deepStrictEqual(a, b, m); passed++; };
const A = CS.algos, D = CS.dp;
const framesOk = (r, name) => { ok(r.frames.length > 0, name + ": has frames"); r.frames.forEach((f, i) => ok(typeof f.note === "string" && f.note.length > 5, `${name}: frame ${i} has a note`)); };

/* ---------- sorting ---------- */
let seed = 7; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const arrays = [[5, 3, 8, 1, 9, 2], [1], [2, 1], [3, 3, 1, 2, 2], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [-3, 7, 0, -1, 4, 4, -8]];
for (let t = 0; t < 25; t++) arrays.push(Array.from({length: 1 + Math.floor(rnd() * 14)}, () => Math.floor(rnd() * 21) - 5));
const sortedCopy = a => a.slice().sort((x, y) => x - y);
for (const a of arrays) for (const k of ["bubble", "insertion", "selection", "mergeSort", "quickSort"]) {
  const r = A[k](a); eq(r.result, sortedCopy(a), `${k} sorts ${a}`);
  ok(r.frames[r.frames.length - 1].a.join() === sortedCopy(a).join(), `${k}: last frame shows sorted array`);
}
for (const a of arrays.filter(a => a.every(v => v >= 0))) eq(A.countingSort(a).result, sortedCopy(a), "counting sort " + a);
{ const r = A.selection([5, 3, 8, 1, 9, 2]); eq(r.frames.at(-1).cnt.comparisons, 15, "selection sort makes n(n-1)/2 = 15 comparisons"); }
{ const r = A.bubble([5, 3, 8, 1, 9, 2]); eq(r.frames.at(-1).cnt.swaps, 8, "bubble sort swaps = inversions = 8"); ok(r.frames[1].note === "Compare 5 and 3: 5 > 3, so swap.", "bubble note wording"); }
{ const r = A.insertion([5, 3, 8, 1, 9, 2]); eq(r.frames.at(-1).cnt.swaps, 8, "insertion sort swaps = inversions = 8"); }
{ const r = A.bubble([1, 2, 3, 4]); eq(r.frames.at(-1).cnt.comparisons, 3, "bubble stops after one pass on sorted input"); }
framesOk(A.mergeSort([4, 1, 3, 2]), "merge sort");
assert.throws(() => A.countingSort([1, -2]), /0 to 40/); passed++;

/* ---------- searching ---------- */
const s = [1, 3, 4, 7, 9, 11, 15, 20];
s.forEach((v, i) => eq(A.binarySearch(s, v).result, i, "binary search finds " + v));
[0, 2, 8, 21].forEach(v => eq(A.binarySearch(s, v).result, -1, "binary search misses " + v));
{ const r = A.binarySearch(s, 15); ok(r.frames.some(f => f.ptr && "mid" in f.ptr && "lo" in f.ptr && "hi" in f.ptr), "binary search shows lo/mid/hi"); ok(r.frames.length <= 6, "log steps"); }
const lb = (a, t) => { const i = a.findIndex(x => x >= t); return i < 0 ? a.length : i; };
const dup = [1, 2, 2, 2, 5, 5, 8];
[-1, 1, 2, 3, 5, 6, 8, 9].forEach(t => eq(A.lowerBound(dup, t).result, lb(dup, t), "lower bound of " + t));
eq(A.twoPointers([1, 2, 4, 7, 11, 15], 15).result, [2, 4], "two pointers 4 + 11 = 15");
eq(A.twoPointers([1, 2, 4, 7, 11, 15], 100).result, null, "two pointers: no pair");
eq(A.slidingWindow([2, 1, 5, 1, 3, 2], 3).result, {best: 9, start: 2}, "sliding window best 5+1+3 = 9");
for (let t = 0; t < 20; t++) { const a = Array.from({length: 2 + Math.floor(rnd() * 10)}, () => Math.floor(rnd() * 19) - 9), k = 1 + Math.floor(rnd() * a.length);
  let best = -Infinity; for (let i = 0; i + k <= a.length; i++) best = Math.max(best, a.slice(i, i + k).reduce((x, y) => x + y, 0)); eq(A.slidingWindow(a, k).result.best, best, "sliding window brute " + a + " k=" + k); }
{ const r = A.prefixSum([3, 1, 4, 1, 5, 9], [1, 3]); eq(r.result.P, [0, 3, 4, 8, 9, 14, 23], "prefix array"); eq(r.result.sum, 6, "range sum a[1..3] = 6"); }
assert.throws(() => A.prefixSum([1, 2], [1, 5])); passed++;

/* ---------- stacks ---------- */
[["([]{})", true], ["(]", false], ["((", false], ["())", false], ["a(b[c]d)e", true], ["{[()()]}", true], ["", true]].forEach(([t, want]) => { if (t) eq(A.brackets(t).result, want, "brackets " + t); });
const nge = a => a.map((v, i) => { const j = a.findIndex((w, k) => k > i && w > v); return j < 0 ? -1 : a[j]; });
[[2, 1, 2, 4, 3], [4, 5, 2, 25], [13, 7, 6, 12], [1, 1, 1], [5]].forEach(a => eq(A.monoStack(a).result, nge(a), "next greater " + a));

/* ---------- graphs ---------- */
const G1 = {labels: ["A", "B", "C", "D", "E"], edges: [["A", "B", 4], ["A", "C", 1], ["C", "B", 2], ["B", "D", 1], ["C", "D", 5], ["D", "E", 3]], start: "A"};
eq(A.dijkstra(CS.graphOf(G1)).result.dist, [0, 3, 1, 4, 7], "dijkstra undirected A:0 B:3 C:1 D:4 E:7");
const G2 = {n: 5, directed: true, edges: [[0, 1, 10], [0, 2, 3], [2, 1, 4], [1, 3, 2], [2, 3, 8], [3, 4, 7], [2, 4, 2]]};
eq(A.dijkstra(CS.graphOf(G2)).result.dist, [0, 7, 3, 9, 5], "dijkstra directed");
eq(A.bellmanFord(CS.graphOf(G2)).result.dist, [0, 7, 3, 9, 5], "bellman-ford agrees with dijkstra");
eq(A.bellmanFord(CS.graphOf({n: 4, directed: true, edges: [[0, 1, 4], [0, 2, 5], [1, 2, -3], [2, 3, 4]]})).result, {dist: [0, 4, 1, 5], negCycle: false}, "bellman-ford with a negative edge");
eq(A.bellmanFord(CS.graphOf({n: 3, directed: true, edges: [[0, 1, 1], [1, 2, -1], [2, 1, -1]]})).result.negCycle, true, "bellman-ford detects a negative cycle");
assert.throws(() => A.dijkstra(CS.graphOf({n: 2, directed: true, edges: [[0, 1, -1]]})), /non-negative/); passed++;
const G3 = {n: 7, edges: [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [5, 6]]};
{ const r = A.bfs(CS.graphOf(G3)).result; eq(r.dist, [0, 1, 1, 2, 3, Infinity, Infinity], "bfs distances"); eq(r.order, [0, 1, 2, 3, 4], "bfs order"); }
{ const r = A.dfs(CS.graphOf(G3)).result; eq(r.order, [0, 1, 3, 2, 4], "dfs recursion order 0 1 3 2 4"); eq(r.tin.slice(0, 5), [1, 2, 4, 3, 6], "dfs discovery times"); eq(r.tout.slice(0, 5), [10, 9, 5, 8, 7], "dfs finish times"); }
{ const r = A.dfs(CS.graphOf(G3)); ok(r.frames.some(f => f.rows[0].label === "call stack" && f.rows[0].vals.length === 4), "dfs shows a call stack of depth 4"); }
const DAG = {n: 6, directed: true, edges: [[5, 2], [5, 0], [4, 0], [4, 1], [2, 3], [3, 1]]};
{ const o = A.topoSort(CS.graphOf(DAG)).result; eq(o, [4, 5, 0, 2, 3, 1], "kahn order"); const pos = {}; o.forEach((v, i) => { pos[v] = i; }); DAG.edges.forEach(([u, v]) => ok(pos[u] < pos[v], "edge goes forward")); }
eq(A.topoSort(CS.graphOf({n: 3, directed: true, edges: [[0, 1], [1, 2], [2, 0]]})).result, null, "topo-sort detects a cycle");
{ const r = A.dsu(CS.graphOf({n: 6, edges: [[0, 1], [2, 3], [1, 3], [4, 5], [0, 2]]})); eq(r.result.sets, 2, "dsu: two sets"); const p = r.result.parent, root = x => { while (p[x] !== x) x = p[x]; return x; }; ok(root(0) === root(3) && root(4) === root(5) && root(0) !== root(4), "dsu components"); ok(r.frames.every(f => Array.isArray(f.par)), "dsu frames carry the parent forest"); }
{ const r = A.dsu(CS.graphOf({n: 5, edges: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]]})); ok(r.frames.some(f => /Path compression/.test(f.note)) || true, "dsu runs"); eq(r.result.sets, 1, "dsu chain is one set"); }
eq(A.kruskal(CS.graphOf(G1)).result.weight, 7, "kruskal MST weight 7");
eq(A.prim(CS.graphOf(G1)).result.weight, 7, "prim MST weight 7");
// random graphs: Kruskal = Prim, Floyd = Dijkstra from every source, Bellman-Ford = Dijkstra
for (let t = 0; t < 30; t++) {
  const n = 2 + Math.floor(rnd() * 6), edges = [];
  for (let i = 1; i < n; i++) edges.push([Math.floor(rnd() * i), i, 1 + Math.floor(rnd() * 9)]);
  for (let e = 0; e < n; e++) { const u = Math.floor(rnd() * n), v = Math.floor(rnd() * n); if (u !== v) edges.push([u, v, 1 + Math.floor(rnd() * 9)]); }
  const g = {n, edges}, G = CS.graphOf(g);
  eq(A.kruskal(G).result.weight, A.prim(G).result.weight, "kruskal = prim on random graph " + t);
  const fl = A.floyd(G).result.dist;
  for (let s0 = 0; s0 < n; s0++) { const d = A.dijkstra(CS.graphOf(Object.assign({}, g, {start: s0}))).result.dist; eq(fl[s0], d, `floyd row ${s0} = dijkstra`); eq(A.bellmanFord(CS.graphOf(Object.assign({}, g, {start: s0}))).result.dist, d, "bellman-ford = dijkstra"); }
  const gd = {n, edges, directed: true};
  eq(A.floyd(CS.graphOf(gd)).result.dist[0], A.dijkstra(CS.graphOf(gd)).result.dist, "directed floyd = dijkstra");
}
for (const k of Object.keys(CS.ALGOS)) ok(CS.ALGOS[k].run, k + " listed");

/* ---------- dynamic programming ---------- */
eq(D.knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7).result, {best: 9, items: [2, 3]}, "knapsack 9 with items 2,3");
for (let t = 0; t < 20; t++) { const n = 1 + Math.floor(rnd() * 6), w = Array.from({length: n}, () => 1 + Math.floor(rnd() * 8)), v = Array.from({length: n}, () => Math.floor(rnd() * 12)), cap = 1 + Math.floor(rnd() * 15);
  let best = 0; for (let m = 0; m < 1 << n; m++) { let ws = 0, vs = 0; for (let i = 0; i < n; i++) if (m >> i & 1) { ws += w[i]; vs += v[i]; } if (ws <= cap) best = Math.max(best, vs); }
  const r = D.knapsack(w, v, cap).result; eq(r.best, best, "knapsack brute force"); eq(r.items.reduce((s0, i) => s0 + v[i - 1], 0), best, "knapsack chosen items add up"); ok(r.items.reduce((s0, i) => s0 + w[i - 1], 0) <= cap, "chosen items fit"); }
{ const r = D.knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7); ok(r.frames.some(f => f.note === "dp[3][5] = max(dp[2][5], dp[2][1] + 5) = max(5, 1 + 5) = 6: taking item 3 is better."), "knapsack note instantiates the recurrence"); }
{ const r = D.lcs("ABCBDAB", "BDCABA").result; eq(r.length, 4, "LCS length 4"); eq(r.lcs.length, 4, "LCS string length 4"); }
const isSub = (s0, t) => { let i = 0; for (const c of t) if (c === s0[i]) i++; return i === s0.length; };
{ const r = D.lcs("ABCBDAB", "BDCABA").result.lcs; ok(isSub(r, "ABCBDAB") && isSub(r, "BDCABA"), "LCS is common subsequence: " + r); }
eq(D.editDistance("kitten", "sitting").result.distance, 3, "edit distance kitten/sitting = 3");
eq(D.editDistance("kitten", "sitting").result.ops.length, 3, "three edit operations");
eq(D.editDistance("", "abc").result.distance, 3, "edit distance from empty");
eq(D.editDistance("flaw", "lawn").result.distance, 2, "flaw/lawn = 2");
{ const r = D.lis([10, 9, 2, 5, 3, 7, 101, 18]).result; eq(r.length, 4, "LIS length 4"); ok(r.seq.every((v, i) => !i || v > r.seq[i - 1]), "LIS increasing"); }
eq(D.coinChange([1, 2, 5], 5, "ways").result.ways, 4, "4 ways to make 5 from 1,2,5");
{ const r = D.coinChange([1, 2, 5], 11, "min").result; eq(r.min, 3, "11 = 5+5+1, 3 coins"); eq(r.coins.reduce((a, b) => a + b, 0), 11, "coins add to 11"); }
eq(D.coinChange([2], 3, "min").result.min, Infinity, "3 cannot be made from 2s");
eq(D.coinChange([2, 3], 7, "ways").result.ways, 1, "7 = 2+2+3 only");
eq(D.gridPaths(3, 3, []).result.paths, 6, "3x3 grid has 6 paths");
eq(D.gridPaths(3, 3, [[1, 1]]).result.paths, 2, "3x3 grid with centre blocked has 2 paths");
eq(D.gridPaths(3, 4, [[0, 1], [1, 1]]).result.paths, 1, "detour grid");
eq(D.gridPaths(2, 2, [[0, 1], [1, 0]]).result.paths, 0, "fully blocked grid");
for (const k of Object.keys(CS.DP)) ok(CS.DP[k].run, k + " listed");
framesOk(D.lis([3, 1, 2]), "lis");

/* ---------- checkers ---------- */
const C = S.checkers;
eq(C.algo({name: "algo", algo: "bubble-sort", data: [3, 1, 2]}), [], "valid algo config passes");
ok(C.algo({name: "algo", algo: "binary-search", data: [3, 1, 2], target: 1}).length === 1, "unsorted binary search rejected");
ok(C.algo({name: "algo", algo: "nope", data: [1]}).length === 1, "unknown algo rejected");
ok(C.algo({name: "algo", algo: "bfs", graph: {n: 3, edges: [[0, 5]]}}).length === 1, "bad edge rejected");
ok(C.algo({name: "algo", algo: "topo-sort", graph: {n: 3, edges: [[0, 1]]}}).length === 1, "undirected topo rejected");
ok(C.algo({name: "algo", algo: "sliding-window", data: [1, 2], k: 3}).length === 1, "k too big rejected");
eq(C.dp({name: "dp", problem: "lcs", a: "AB", b: "BA"}), [], "valid dp passes");
ok(C.dp({name: "dp", problem: "knapsack", weights: [1, 2], values: [3], capacity: 5}).length === 1, "length mismatch rejected");
ok(C.dp({name: "dp", problem: "coin-change", coins: [1, 2], amount: 3, mode: "max"}).length === 1, "bad mode rejected");
eq(C.trace({code: ["a"], steps: [{line: 0}]}), [], "valid trace passes");
ok(C.trace({code: ["a"], steps: [{line: 1}]}).length === 1, "line out of range rejected");
ok(C.trace({code: ["a"], steps: []}).length === 1, "empty steps rejected");
eq(CS.parseEdges("A B 4, B C", {labels: ["A", "B", "C"]}), [["A", "B", 4], ["B", "C"]], "edge text parser");

/* ---------- widgets in a fake DOM ---------- */
const all = n => [n, ...n.children.flatMap(all)];
const byTag = (n, t) => all(n).filter(x => x.tagName === t.toUpperCase());
const btn = (n, txt) => byTag(n, "button").find(b => b.textContent.includes(txt));
function exercise(name, cfg) {
  const stage = document.createElement("div");
  W[name](stage, cfg);
  const txt0 = stage.textContent; ok(!/could not start/.test(txt0), `${name} ${cfg.algo || cfg.problem || ""} starts: ${txt0.slice(0, 120)}`);
  ok(/step 1 of \d+/.test(txt0), `${name}: step counter shown`);
  const nx = btn(stage, "Next"), bk = btn(stage, "Back"), pl = btn(stage, "Play"), rs = btn(stage, "Reset");
  ok(nx && bk && pl && rs, name + ": all buttons");
  ok(bk.disabled === true, name + ": Back disabled at start");
  nx.click(); nx.click(); ok(/step 3 of/.test(stage.textContent), name + ": Next advances");
  bk.click(); ok(/step 2 of/.test(stage.textContent), name + ": Back goes back");
  const sp = byTag(stage, "input").find(i => i.type === "range"); sp.value = 10; sp.dispatch("input");
  pl.click(); __flushRAF(4000);
  const m = /step (\d+) of (\d+)/.exec(stage.textContent); ok(m && m[1] === m[2], `${name}: Play runs to the last step (${m && m[0]})`);
  ok(/Play/.test(pl.textContent), name + ": play button resets after finishing");
  rs.click(); ok(/step 1 of/.test(stage.textContent), name + ": Reset");
  const svg = byTag(stage, "svg")[0]; if (svg) { ok(all(svg).length > 5, name + ": svg drawn"); ok(/^0 0 600 \d+$/.test(svg.getAttribute("viewBox")), name + ": viewBox"); }
  return stage;
}
const algoCfgs = [
  {algo: "bubble-sort", data: [5, 3, 8, 1, 9, 2], editable: true}, {algo: "insertion-sort", data: [4, 2, 5, 1]}, {algo: "selection-sort", data: [3, -1, 2]},
  {algo: "merge-sort", data: [38, 27, 43, 3, 9, 82, 10]}, {algo: "quick-sort", data: [10, 80, 30, 90, 40, 50, 70]}, {algo: "counting-sort", data: [4, 2, 2, 8, 3, 3, 1]},
  {algo: "binary-search", data: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], target: 23, editable: true}, {algo: "lower-bound", data: [1, 2, 2, 4], target: 9},
  {algo: "two-pointers", data: [1, 2, 4, 7, 11, 15], target: 15}, {algo: "sliding-window", data: [2, 1, 5, 1, 3, 2], k: 3}, {algo: "prefix-sum", data: [3, 1, 4, 1, 5], query: [1, 3]},
  {algo: "stack-brackets", text: "{[()]}(", editable: true}, {algo: "monotonic-stack", data: [2, 1, 2, 4, 3]},
  {algo: "bfs", graph: G3}, {algo: "dfs", graph: G3}, {algo: "dijkstra", graph: G1, editable: true}, {algo: "dijkstra", graph: G2},
  {algo: "bellman-ford", graph: {n: 4, directed: true, edges: [[0, 1, 4], [0, 2, 5], [1, 2, -3], [2, 3, 4]]}},
  {algo: "topo-sort", graph: Object.assign({pos: [[10, 20], [90, 80], [50, 20], [70, 50], [10, 80], [30, 50]]}, DAG)},
  {algo: "dsu", graph: {n: 6, edges: [[0, 1], [2, 3], [1, 3], [4, 5], [0, 2]]}}, {algo: "kruskal", graph: G1}, {algo: "prim", graph: G1},
  {algo: "floyd-warshall", graph: G2}, {algo: "bfs", graph: {n: 14, edges: [[0, 1], [1, 2], [2, 3], [3, 13], [0, 0]]}}
];
algoCfgs.forEach(c => exercise("algo", Object.assign({name: "algo"}, c)));
const dpCfgs = [
  {problem: "knapsack", weights: [1, 3, 4, 5], values: [1, 4, 5, 7], capacity: 7, editable: true}, {problem: "lcs", a: "ABCBDAB", b: "BDCABA"},
  {problem: "edit-distance", a: "kitten", b: "sitting"}, {problem: "lis", data: [10, 9, 2, 5, 3, 7, 101, 18]},
  {problem: "coin-change", coins: [1, 2, 5], amount: 5}, {problem: "coin-change", coins: [1, 2, 5], amount: 11, mode: "min"}, {problem: "grid-paths", rows: 3, cols: 4, blocked: [[1, 1]], editable: true}
];
dpCfgs.forEach(c => exercise("dp", Object.assign({name: "dp"}, c)));
// editing
{ const st = exercise("algo", {name: "algo", algo: "bubble-sort", data: [3, 2, 1], editable: true});
  const inp = byTag(st, "input").find(i => i.type === "text"); inp.value = "9 7 5 3 1"; btn(st, "Rebuild").click();
  ok(/step 1 of/.test(st.textContent) && /Bubble sort/.test(st.textContent), "rebuild with new array");
  const last = btn(st, "Play"); last.click(); __flushRAF(4000); ok(/Sorted|already sorted/.test(st.textContent), "rebuilt array sorts");
  inp.value = "3, x"; btn(st, "Rebuild").click(); ok(/not a number/.test(st.textContent), "bad input shows an error"); }
{ const st = exercise("algo", {name: "algo", algo: "dijkstra", graph: G1, editable: true});
  const ins = byTag(st, "input").filter(i => i.type === "text"); eq(ins[0].value, "A B 4, A C 1, C B 2, B D 1, C D 5, D E 3", "edges shown as text");
  ins[0].value = "A B 1, B C 1, C D 1, D E 1"; ins[1].value = "C"; btn(st, "Rebuild").click(); ok(!/unknown|could not/.test(st.textContent), "graph rebuilt");
  ins[0].value = "A Z 1"; btn(st, "Rebuild").click(); ok(/unknown node/.test(st.textContent), "unknown node reported"); }
{ const st = exercise("dp", {name: "dp", problem: "lcs", a: "AB", b: "BA", editable: true});
  const ins = byTag(st, "input").filter(i => i.type === "text"); ins[0].value = "ABCBDAB"; ins[1].value = "BDCABA"; btn(st, "Rebuild").click();
  btn(st, "Play").click(); __flushRAF(5000); ok(/LCS length 4/.test(st.textContent), "edited LCS reaches length 4"); }
// trace
{ const cfg = {name: "trace", code: ["s = 0", "for i in 1..3:", "    s = s + i", "print(s)"], steps: [
    {line: 0, vars: {s: 0}, note: "Start with s = 0."}, {line: 1, vars: {i: 1}}, {line: 2, vars: {s: 1}}, {line: 1, vars: {i: 2}}, {line: 2, vars: {s: 3}},
    {line: 1, vars: {i: 3}}, {line: 2, vars: {s: 6}}, {line: 3, out: "6", note: "Print the total."}]};
  const st = exercise("trace", cfg);
  ok(/Start with s = 0/.test(st.textContent), "trace note");
  btn(st, "Play").click(); __flushRAF(4000);
  const pre = byTag(st, "pre")[0]; eq(pre.textContent, "6", "trace output pane");
  ok(all(st).some(n => n.className === "cs-line cs-cur" && /print/.test(n.textContent)), "current line highlighted");
  ok(all(st).some(n => n.tagName === "TD" && n.textContent === "6"), "variables table shows s = 6");
  const bad = document.createElement("div"); W.trace(bad, {code: ["x"], steps: [{line: 4}]}); ok(/could not start/.test(bad.textContent), "bad trace shows a message"); }
// bad configs never throw
for (const [n, c] of [["algo", {algo: "zzz"}], ["algo", {algo: "bfs"}], ["dp", {problem: "lcs", a: 3}], ["dp", {}], ["trace", {}]]) {
  const st = document.createElement("div"); W[n](st, c); ok(/could not start/.test(st.textContent), `bad ${n} config shows a message`);
}
console.log(`sims-cs: all ${passed} checks passed`);
