/* Genius Academy simulation toolkit: chemistry and physics widgets (namespace GASim.chem).
   Widgets: molecule (3D ball-and-stick + VSEPR), particles (2D hard-disc gas, diffusion/osmosis, reactions, Brownian motion),
   aufbau (electron configurations and orbital boxes), titration (exact charge-balance pH curves),
   lens (thin lens and spherical mirror ray diagrams), field (2D electrostatics: field lines and equipotentials).
   Pure logic lives in plain functions exported as GASim.chem so it can be tested in Node. See docs/sims/sims-chem.md. */
(function (root) {
  "use strict";
  const S = root.GASim;
  if (!S) { if (typeof console !== "undefined") console.warn("sims-chem.js needs sims-core.js loaded first"); return; }
  const fmt = S.fmt;
  const SUPD = "⁰¹²³⁴⁵⁶⁷⁸⁹", SUBD = "₀₁₂₃₄₅₆₇₈₉";
  const sup = s => String(s).replace(/[0-9]/g, d => SUPD[d]).replace(/\+/g, "⁺").replace(/-/g, "⁻");
  const sub = s => String(s).replace(/[0-9]/g, d => SUBD[d]);
  const fx = (v, d) => (Number.isFinite(v) ? v.toFixed(d).replace("-", "−") : v === Infinity ? "∞" : v === -Infinity ? "−∞" : "–");
  const isNum = v => typeof v === "number" && Number.isFinite(v);
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const DEG = Math.PI / 180;
  let UID = 0;

  /* ================= small 3D vector kit ================= */
  const vadd = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
  const vsub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const vmul = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const vdot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const vcross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const vlen = a => Math.hypot(a[0], a[1], a[2]);
  const vunit = a => { const l = vlen(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  const angleDeg = (a, c, b) => { const u = vsub(a, c), w = vsub(b, c); return Math.acos(clamp(vdot(u, w) / (vlen(u) * vlen(w) || 1), -1, 1)) / DEG; };
  const matMul = (A, B) => A.map(r => [0, 1, 2].map(j => r[0] * B[0][j] + r[1] * B[1][j] + r[2] * B[2][j]));
  const matVec = (A, v) => [vdot(A[0], v), vdot(A[1], v), vdot(A[2], v)];
  const rotX = t => [[1, 0, 0], [0, Math.cos(t), -Math.sin(t)], [0, Math.sin(t), Math.cos(t)]];
  const rotY = t => [[Math.cos(t), 0, Math.sin(t)], [0, 1, 0], [-Math.sin(t), 0, Math.cos(t)]];

  /* ================= 1. molecule: data and geometry ================= */
  // CPK-like colours. r = drawn ball radius in Å (not the covalent radius); dark = needs a light label.
  const ELEM = {
    H: {c: "#f2f2f2", r: 0.26}, He: {c: "#d9ffff", r: 0.3}, Li: {c: "#cc80ff", r: 0.45, dark: 1}, Be: {c: "#c2ff00", r: 0.4}, B: {c: "#ffb5b5", r: 0.4},
    C: {c: "#505050", r: 0.38, dark: 1}, N: {c: "#3050f8", r: 0.38, dark: 1}, O: {c: "#e8261e", r: 0.38, dark: 1}, F: {c: "#90e050", r: 0.36}, Ne: {c: "#b3e3f5", r: 0.36},
    Na: {c: "#ab5cf2", r: 0.5, dark: 1}, Mg: {c: "#8aff00", r: 0.48}, Al: {c: "#bfa6a6", r: 0.48}, Si: {c: "#f0c8a0", r: 0.46}, P: {c: "#ff8000", r: 0.46},
    S: {c: "#e6c619", r: 0.46}, Cl: {c: "#1fd01f", r: 0.46}, Ar: {c: "#80d1e3", r: 0.46}, K: {c: "#8f40d4", r: 0.55, dark: 1}, Ca: {c: "#3dff00", r: 0.52},
    Ti: {c: "#bfc2c7", r: 0.5}, Fe: {c: "#e06633", r: 0.5, dark: 1}, Cu: {c: "#c88033", r: 0.5, dark: 1}, Zn: {c: "#7d80b0", r: 0.5, dark: 1},
    Ge: {c: "#668f8f", r: 0.5, dark: 1}, As: {c: "#bd80e3", r: 0.5}, Se: {c: "#ffa100", r: 0.5}, Br: {c: "#a62929", r: 0.5, dark: 1}, Kr: {c: "#5cb8d1", r: 0.5},
    Sn: {c: "#668080", r: 0.55, dark: 1}, Sb: {c: "#9e63b5", r: 0.55, dark: 1}, Te: {c: "#d47a00", r: 0.55, dark: 1}, I: {c: "#940094", r: 0.55, dark: 1}, Xe: {c: "#429eb0", r: 0.55, dark: 1}
  };
  const sph = (b, a) => [Math.sin(b * DEG) * Math.cos(a * DEG), Math.cos(b * DEG), Math.sin(b * DEG) * Math.sin(a * DEG)]; // polar angle b from +y (up), azimuth a in the xz plane
  function vsepr(c, X, list, lps, order) {
    const atoms = [[c, 0, 0, 0]], bonds = [];
    list.forEach(([dir, len], i) => { const u = vunit(dir); atoms.push([X, u[0] * len, u[1] * len, u[2] * len]); bonds.push([0, i + 1, order || 1]); });
    return {atoms, bonds, lonePairs: (lps || []).map(d => [0, ...vunit(d)])};
  }
  // three bonds at mutual angle alpha around the -y axis (pyramid, lone pair up): polar angle from +y
  const pyramidPolar = alpha => Math.acos(-Math.sqrt((Math.cos(alpha * DEG) + 0.5) / 1.5)) / DEG;
  // Z-matrix (internal coordinates) to Cartesian using the NeRF construction. Rows: [el], [el,a,r], [el,a,r,b,theta], [el,a,r,b,theta,c,phi].
  function zmat(rows) {
    const P = [];
    rows.forEach((row, i) => {
      const [, a, r, b, th, c, ph] = row;
      if (i === 0) { P.push([0, 0, 0]); return; }
      if (i === 1) { P.push(vadd(P[a], [r, 0, 0])); return; }
      const C = P[a], B = P[b];
      let A;
      if (c === undefined) { const bc = vunit(vsub(C, B)); A = vadd(B, Math.abs(bc[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]); } else A = P[c];
      const t = th * DEG, f = (ph || 0) * DEG, bc = vunit(vsub(C, B)), n = vunit(vcross(vsub(B, A), bc)), m = vcross(n, bc);
      const d = [-r * Math.cos(t), r * Math.sin(t) * Math.cos(f), r * Math.sin(t) * Math.sin(f)];
      P.push([C[0] + d[0] * bc[0] + d[1] * m[0] + d[2] * n[0], C[1] + d[0] * bc[1] + d[1] * m[1] + d[2] * n[1], C[2] + d[0] * bc[2] + d[1] * m[2] + d[2] * n[2]]);
    });
    return rows.map((row, i) => [row[0], ...P[i]]);
  }
  const B1 = pairs => pairs.map(p => (p.length === 2 ? [p[0], p[1], 1] : p));
  function cyclohexane() {
    const d = 1.535, th = 111.4 * DEG, R = Math.sqrt(2 * d * d * (1 - Math.cos(th)) / 3), hz = Math.sqrt(d * d - R * R) / 2;
    const atoms = [], bonds = [];
    for (let k = 0; k < 6; k++) atoms.push(["C", R * Math.cos(k * Math.PI / 3), k % 2 ? -hz : hz, R * Math.sin(k * Math.PI / 3)]);
    for (let k = 0; k < 6; k++) bonds.push([k, (k + 1) % 6, 1]);
    for (let k = 0; k < 6; k++) {
      const P = atoms[k].slice(1), u1 = vunit(vsub(atoms[(k + 5) % 6].slice(1), P)), u2 = vunit(vsub(atoms[(k + 1) % 6].slice(1), P));
      const bis = vunit(vmul(vadd(u1, u2), -1)), n = vunit(vcross(u1, u2)), a = 54.75 * DEG;
      [1, -1].forEach(s => { const dir = vadd(vmul(bis, Math.cos(a)), vmul(n, s * Math.sin(a))); atoms.push(["H", ...vadd(P, vmul(dir, 1.09))]); bonds.push([k, atoms.length - 1, 1]); });
    }
    return {atoms, bonds};
  }
  function benzene() {
    const atoms = [], bonds = [];
    for (let k = 0; k < 6; k++) atoms.push(["C", 1.397 * Math.cos(k * Math.PI / 3), 1.397 * Math.sin(k * Math.PI / 3), 0]);
    for (let k = 0; k < 6; k++) atoms.push(["H", 2.481 * Math.cos(k * Math.PI / 3), 2.481 * Math.sin(k * Math.PI / 3), 0]);
    for (let k = 0; k < 6; k++) { bonds.push([k, (k + 1) % 6, 1.5]); bonds.push([k, k + 6, 1]); }
    return {atoms, bonds};
  }
  const cs = (a, s) => [Math.cos(a * DEG), s * Math.sin(a * DEG), 0];
  const PRESETS = [
    {id: "AX2", formula: "CO₂", name: "carbon dioxide", axe: "AX₂", eg: "linear", shape: "linear", ideal: "180°",
      build: () => vsepr("C", "O", [[[1, 0, 0], 1.16], [[-1, 0, 0], 1.16]], [], 2)},
    {id: "AX3", formula: "BF₃", name: "boron trifluoride", axe: "AX₃", eg: "trigonal planar", shape: "trigonal planar", ideal: "120°",
      build: () => vsepr("B", "F", [[[0, 1, 0], 1.313], [cs(210, 1), 1.313], [cs(330, 1), 1.313]])},
    {id: "AX2E", formula: "SO₂", name: "sulfur dioxide", axe: "AX₂E", eg: "trigonal planar", shape: "bent (angular)", ideal: "just under 120° (observed 119.5°)",
      build: () => vsepr("S", "O", [[[Math.sin(59.75 * DEG), -Math.cos(59.75 * DEG), 0], 1.431], [[-Math.sin(59.75 * DEG), -Math.cos(59.75 * DEG), 0], 1.431]], [[0, 1, 0]], 2)},
    {id: "AX4", formula: "CH₄", name: "methane", axe: "AX₄", eg: "tetrahedral", shape: "tetrahedral", ideal: "109.5°",
      build: () => vsepr("C", "H", [[[0, 1, 0], 1.087], [sph(109.4712, 30), 1.087], [sph(109.4712, 150), 1.087], [sph(109.4712, 270), 1.087]])},
    {id: "AX3E", formula: "NH₃", name: "ammonia", axe: "AX₃E", eg: "tetrahedral", shape: "trigonal pyramidal", ideal: "below 109.5° (observed 107.8°)",
      build: () => { const b = pyramidPolar(107.8); return vsepr("N", "H", [[sph(b, 30), 1.012], [sph(b, 150), 1.012], [sph(b, 270), 1.012]], [[0, 1, 0]]); }},
    {id: "AX2E2", formula: "H₂O", name: "water", axe: "AX₂E₂", eg: "tetrahedral", shape: "bent (angular)", ideal: "below 109.5° (observed 104.5°)",
      build: () => vsepr("O", "H", [[[Math.sin(52.25 * DEG), -Math.cos(52.25 * DEG), 0], 0.958], [[-Math.sin(52.25 * DEG), -Math.cos(52.25 * DEG), 0], 0.958]], [[0, Math.cos(57.5 * DEG), Math.sin(57.5 * DEG)], [0, Math.cos(57.5 * DEG), -Math.sin(57.5 * DEG)]])},
    {id: "AX5", formula: "PCl₅", name: "phosphorus pentachloride", axe: "AX₅", eg: "trigonal bipyramidal", shape: "trigonal bipyramidal", ideal: "90° (axial–equatorial), 120° (equatorial–equatorial), 180° (axial–axial)",
      build: () => vsepr("P", "Cl", [[[0, 1, 0], 2.14], [[0, -1, 0], 2.14], [sph(90, 0), 2.02], [sph(90, 120), 2.02], [sph(90, 240), 2.02]])},
    {id: "AX4E", formula: "SF₄", name: "sulfur tetrafluoride", axe: "AX₄E", eg: "trigonal bipyramidal", shape: "seesaw", ideal: "below 90° and 120°: lone pair is equatorial (observed F–S–F 173.1° axial, 101.6° equatorial)",
      build: () => vsepr("S", "F", [[[-Math.sin(3.45 * DEG), Math.cos(3.45 * DEG), 0], 1.646], [[-Math.sin(3.45 * DEG), -Math.cos(3.45 * DEG), 0], 1.646], [[-Math.cos(50.8 * DEG), 0, Math.sin(50.8 * DEG)], 1.545], [[-Math.cos(50.8 * DEG), 0, -Math.sin(50.8 * DEG)], 1.545]], [[1, 0, 0]])},
    {id: "AX3E2", formula: "ClF₃", name: "chlorine trifluoride", axe: "AX₃E₂", eg: "trigonal bipyramidal", shape: "T-shaped", ideal: "below 90° (observed 87.5°)",
      build: () => vsepr("Cl", "F", [[[-1, 0, 0], 1.598], [[-Math.cos(87.5 * DEG), Math.sin(87.5 * DEG), 0], 1.698], [[-Math.cos(87.5 * DEG), -Math.sin(87.5 * DEG), 0], 1.698]], [[Math.cos(60 * DEG), 0, Math.sin(60 * DEG)], [Math.cos(60 * DEG), 0, -Math.sin(60 * DEG)]])},
    {id: "AX2E3", formula: "XeF₂", name: "xenon difluoride", axe: "AX₂E₃", eg: "trigonal bipyramidal", shape: "linear", ideal: "180° (three lone pairs equatorial)",
      build: () => vsepr("Xe", "F", [[[0, 1, 0], 1.977], [[0, -1, 0], 1.977]], [sph(90, 0), sph(90, 120), sph(90, 240)])},
    {id: "AX6", formula: "SF₆", name: "sulfur hexafluoride", axe: "AX₆", eg: "octahedral", shape: "octahedral", ideal: "90° (and 180°)",
      build: () => vsepr("S", "F", [[[1, 0, 0], 1.561], [[-1, 0, 0], 1.561], [[0, 1, 0], 1.561], [[0, -1, 0], 1.561], [[0, 0, 1], 1.561], [[0, 0, -1], 1.561]])},
    {id: "AX5E", formula: "BrF₅", name: "bromine pentafluoride", axe: "AX₅E", eg: "octahedral", shape: "square pyramidal", ideal: "below 90° (observed F(axial)–Br–F(basal) 84.8°)",
      build: () => vsepr("Br", "F", [[[0, -1, 0], 1.689], [sph(95.2, 45), 1.774], [sph(95.2, 135), 1.774], [sph(95.2, 225), 1.774], [sph(95.2, 315), 1.774]], [[0, 1, 0]])},
    {id: "AX4E2", formula: "XeF₄", name: "xenon tetrafluoride", axe: "AX₄E₂", eg: "octahedral", shape: "square planar", ideal: "90° (and 180°); the two lone pairs sit opposite each other",
      build: () => vsepr("Xe", "F", [[[1, 0, 0], 1.953], [[-1, 0, 0], 1.953], [[0, 0, 1], 1.953], [[0, 0, -1], 1.953]], [[0, 1, 0], [0, -1, 0]])},
    {id: "ethene", formula: "C₂H₄", name: "ethene", shape: "trigonal planar at each C (sp²); the whole molecule is flat", ideal: "120° (observed H–C–H 117.4°)",
      build: () => { const c = 0.6695, a = 121.3 * DEG, d = 1.087; return {atoms: [["C", -c, 0, 0], ["C", c, 0, 0], ["H", -c + d * Math.cos(a), d * Math.sin(a), 0], ["H", -c + d * Math.cos(a), -d * Math.sin(a), 0], ["H", c - d * Math.cos(a), d * Math.sin(a), 0], ["H", c - d * Math.cos(a), -d * Math.sin(a), 0]], bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]]}; }},
    {id: "ethyne", formula: "C₂H₂", name: "ethyne (acetylene)", shape: "linear (sp at each C)", ideal: "180°",
      build: () => ({atoms: [["C", -0.6015, 0, 0], ["C", 0.6015, 0, 0], ["H", -1.6645, 0, 0], ["H", 1.6645, 0, 0]], bonds: [[0, 1, 3], [0, 2, 1], [1, 3, 1]]})},
    {id: "benzene", formula: "C₆H₆", name: "benzene", shape: "planar hexagon, trigonal planar at each C (sp²); all six C–C bonds equal (1.40 Å, aromatic)", ideal: "120°",
      build: benzene},
    {id: "methanol", formula: "CH₃OH", name: "methanol", shape: "tetrahedral at C; bent at O (AX₂E₂)", ideal: "109.5° at C; C–O–H observed 108.9°",
      build: () => ({atoms: zmat([["C"], ["O", 0, 1.427], ["H", 1, 0.956, 0, 108.9], ["H", 0, 1.093, 1, 109.5, 2, 180], ["H", 0, 1.093, 1, 109.5, 2, 60], ["H", 0, 1.093, 1, 109.5, 2, -60]]), bonds: B1([[0, 1], [1, 2], [0, 3], [0, 4], [0, 5]])})},
    {id: "ethanol", formula: "C₂H₅OH", name: "ethanol", shape: "tetrahedral at both C; bent at O (AX₂E₂)", ideal: "109.5° at C; C–O–H observed 108.5°",
      build: () => ({atoms: zmat([["C"], ["C", 0, 1.512], ["O", 1, 1.43, 0, 107.8], ["H", 2, 0.96, 1, 108.5, 0, 180], ["H", 1, 1.095, 0, 110, 2, 120], ["H", 1, 1.095, 0, 110, 2, -120], ["H", 0, 1.093, 1, 110.5, 2, 180], ["H", 0, 1.093, 1, 110.5, 2, 60], ["H", 0, 1.093, 1, 110.5, 2, -60]]), bonds: B1([[0, 1], [1, 2], [2, 3], [1, 4], [1, 5], [0, 6], [0, 7], [0, 8]])})},
    {id: "formaldehyde", formula: "H₂CO", name: "formaldehyde (methanal)", shape: "trigonal planar at C (sp²)", ideal: "120° (observed H–C–H 116.5°)",
      build: () => ({atoms: zmat([["C"], ["O", 0, 1.205], ["H", 0, 1.111, 1, 121.75], ["H", 0, 1.111, 1, 121.75, 2, 180]]), bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1]]})},
    {id: "acetic-acid", formula: "CH₃COOH", name: "acetic acid (ethanoic acid)", shape: "tetrahedral CH₃; trigonal planar carboxyl C (sp²); bent at the OH oxygen", ideal: "109.5° (CH₃) and 120° (COOH; O=C–O observed 123°)",
      build: () => ({atoms: zmat([["C"], ["C", 0, 1.52], ["O", 1, 1.214, 0, 126], ["O", 1, 1.364, 0, 111, 2, 180], ["H", 3, 0.97, 1, 107, 0, 180], ["H", 0, 1.09, 1, 109.5, 2, 0], ["H", 0, 1.09, 1, 109.5, 2, 120], ["H", 0, 1.09, 1, 109.5, 2, -120]]), bonds: B1([[0, 1], [1, 2, 2], [1, 3], [3, 4], [0, 5], [0, 6], [0, 7]])})},
    {id: "glycine", formula: "H₂NCH₂COOH", name: "glycine (neutral form)", shape: "tetrahedral at Cα, pyramidal NH₂, trigonal planar COOH", ideal: "109.5° and 120°", note: "Shown as the neutral molecule (gas phase). In water and in the crystal glycine exists as the zwitterion H₃N⁺–CH₂–COO⁻.",
      build: () => ({atoms: zmat([["N"], ["C", 0, 1.45], ["C", 1, 1.52, 0, 112], ["O", 2, 1.21, 1, 125, 0, 0], ["O", 2, 1.355, 1, 111.5, 3, 180], ["H", 4, 0.97, 2, 107, 3, 0], ["H", 1, 1.09, 2, 108, 0, 121], ["H", 1, 1.09, 2, 108, 0, -121], ["H", 0, 1.01, 1, 110, 2, 121], ["H", 0, 1.01, 1, 110, 2, -121]]), bonds: B1([[0, 1], [1, 2], [2, 3, 2], [2, 4], [4, 5], [1, 6], [1, 7], [0, 8], [0, 9]])})},
    {id: "cyclohexane", formula: "C₆H₁₂", name: "cyclohexane (chair)", shape: "chair: every C tetrahedral, so the ring has almost no angle strain; each C has one axial and one equatorial H", ideal: "109.5° (observed C–C–C ≈ 111°)",
      build: cyclohexane},
    {id: "H2O2", formula: "H₂O₂", name: "hydrogen peroxide", shape: "bent at each O (AX₂E₂); non-planar 'open book' (H–O–O–H dihedral ≈ 111.5° in the gas)", ideal: "below 109.5° (observed O–O–H 94.8°)",
      build: () => ({atoms: zmat([["O"], ["O", 0, 1.475], ["H", 0, 0.95, 1, 94.8], ["H", 1, 0.95, 0, 94.8, 2, 111.5]]), bonds: B1([[0, 1], [0, 2], [1, 3]])})}
  ];
  const PRESET = {}; PRESETS.forEach(p => { PRESET[p.id] = p; PRESET[p.id.toLowerCase()] = p; });
  const ALIAS = {co2: "AX2", bf3: "AX3", so2: "AX2E", ch4: "AX4", nh3: "AX3E", h2o: "AX2E2", pcl5: "AX5", sf4: "AX4E", clf3: "AX3E2", xef2: "AX2E3", sf6: "AX6", brf5: "AX5E", xef4: "AX4E2", h2o2: "H2O2", "acetic acid": "acetic-acid", aceticacid: "acetic-acid", "cyclohexane-chair": "cyclohexane"};
  const findPreset = id => { if (typeof id !== "string") return null; const k = id.trim(); return PRESET[k] || PRESET[k.toLowerCase()] || PRESET[ALIAS[k.toLowerCase()]] || null; };

  // Hill-system formula: C first, then H, then alphabetical (alphabetical for everything if there is no C).
  function hillFormula(atoms) {
    const n = {}; atoms.forEach(a => { n[a[0]] = (n[a[0]] || 0) + 1; });
    const keys = Object.keys(n).sort(); let order = keys;
    if (n.C) order = ["C", ...(n.H ? ["H"] : []), ...keys.filter(k => k !== "C" && k !== "H")];
    return order.map(k => k + (n[k] > 1 ? sub(n[k]) : "")).join("");
  }
  function neighbours(mol) { const nb = mol.atoms.map(() => []); mol.bonds.forEach(([i, j]) => { nb[i].push(j); nb[j].push(i); }); return nb; }
  // All bond angles X–A–Y, grouped by label and value (0.1° resolution).
  function bondAngles(mol) {
    const nb = neighbours(mol), P = mol.atoms.map(a => a.slice(1, 4)), groups = [];
    mol.atoms.forEach((a, c) => {
      const L = nb[c];
      for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
        const e1 = mol.atoms[L[i]][0], e2 = mol.atoms[L[j]][0], lab = [e1, e2].sort().join(`–${a[0]}–`), v = angleDeg(P[L[i]], P[c], P[L[j]]);
        const g = groups.find(q => q.label === lab && Math.abs(q.deg - v) < 0.25);
        if (g) g.count++; else groups.push({label: lab, deg: v, count: 1});
      }
    });
    return groups.sort((x, y) => x.label.localeCompare(y.label) || x.deg - y.deg);
  }
  // Normalise a molecule config: preset or explicit atoms/bonds/lonePairs. Returns {mol, info} or throws.
  function buildMolecule(b) {
    let mol, info;
    if (b.atoms) {
      mol = {atoms: b.atoms.map(a => [a[0], +a[1], +a[2], +a[3]]), bonds: (b.bonds || []).map(x => [x[0], x[1], x[2] ?? 1]), lonePairs: (b.lonePairs || []).map(x => [x[0], ...vunit([+x[1], +x[2], +x[3]])])};
      info = {id: "custom", formula: b.formula || hillFormula(mol.atoms), name: b.title || b.moleculeName || "custom molecule", shape: b.shape || "", ideal: b.ideal || "", axe: b.axe || "", eg: b.eg || ""};
    } else {
      const p = findPreset(b.preset || "AX4"); if (!p) throw new Error(`unknown molecule preset "${b.preset}"`);
      const m = p.build(); mol = {atoms: m.atoms, bonds: m.bonds, lonePairs: m.lonePairs || []}; info = p;
    }
    // centre on the centroid of the atoms
    const c = [0, 0, 0]; mol.atoms.forEach(a => { c[0] += a[1]; c[1] += a[2]; c[2] += a[3]; });
    const k = 1 / Math.max(1, mol.atoms.length); mol.atoms = mol.atoms.map(a => [a[0], a[1] - c[0] * k, a[2] - c[1] * k, a[3] - c[2] * k]);
    return {mol, info};
  }
  function checkMolecule(b) {
    const errs = [];
    if (b.atoms !== undefined) {
      if (!Array.isArray(b.atoms) || !b.atoms.length) return ["atoms must be a non-empty array of [element, x, y, z]"];
      b.atoms.forEach((a, i) => { if (!Array.isArray(a) || a.length < 4) errs.push(`atoms[${i}] must be [element, x, y, z]`); else { if (!ELEM[a[0]]) errs.push(`atoms[${i}]: unknown element "${a[0]}"`); if (![a[1], a[2], a[3]].every(isNum)) errs.push(`atoms[${i}]: x, y, z must be numbers (Å)`); } });
      if (b.bonds !== undefined && !Array.isArray(b.bonds)) errs.push("bonds must be an array of [i, j, order]");
      (b.bonds || []).forEach((x, i) => { if (!Array.isArray(x) || !Number.isInteger(x[0]) || !Number.isInteger(x[1]) || x[0] < 0 || x[1] < 0 || x[0] >= b.atoms.length || x[1] >= b.atoms.length || x[0] === x[1]) errs.push(`bonds[${i}] must be [i, j, order] with valid atom indices`); else if (x[2] !== undefined && ![1, 1.5, 2, 3].includes(x[2])) errs.push(`bonds[${i}]: order must be 1, 1.5, 2 or 3`); });
      (b.lonePairs || []).forEach((x, i) => { if (!Array.isArray(x) || !Number.isInteger(x[0]) || x[0] < 0 || x[0] >= b.atoms.length || ![x[1], x[2], x[3]].every(isNum) || Math.hypot(x[1], x[2], x[3]) === 0) errs.push(`lonePairs[${i}] must be [atomIndex, dx, dy, dz] with a non-zero direction`); });
    } else if (b.preset !== undefined && !findPreset(b.preset)) errs.push(`unknown preset "${b.preset}"; use one of ${PRESETS.map(p => p.id).join(", ")}`);
    if (!errs.length) { try { const {mol} = buildMolecule(b); bondAngles(mol); if (mol.atoms.some(a => !a.slice(1).every(Number.isFinite))) errs.push("geometry produced non-finite coordinates"); } catch (e) { errs.push(e.message); } }
    return errs;
  }

  /* ================= 2. particles: pure engine ================= */
  function mulberry(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  const PDEF = {
    gas: {T: 1, W: 100, start: "equal"},
    diffusion: {T: 1, W: 160, solute: 0.4, pores: 6, poreWidth: 4},
    reaction: {T: 1, Ea: 2, kb: 0.02, W: 120, tau: 2},
    brownian: {T: 1, W: 140, M: 100, R: 8}
  };
  const PN = {gas: 80, diffusion: 120, reaction: 120, brownian: 150};
  // 2D elastic discs, reduced units: k_B = 1, small-particle mass m = 1, lengths in box units (box height 100).
  function Particles(cfg) {
    cfg = cfg || {};
    const mode = cfg.mode || "gas"; this.mode = mode;
    const pr = Object.assign({}, PDEF[mode] || PDEF.gas, cfg.params || {});
    if (cfg.membrane !== undefined) pr.membrane = cfg.membrane;
    if (cfg.reversible !== undefined) pr.reversible = cfg.reversible;
    this.p = pr; this.n = clamp(Math.round(cfg.n || pr.N || PN[mode] || 80), 2, 400);
    this.rand = mulberry(cfg.seed !== undefined ? cfg.seed : (Math.random() * 4294967296) >>> 0);
    this.H = 100; this.W = pr.W; this.r = 1.5; this.dt = 0.04; this.reset();
  }
  Particles.prototype.gauss = function () { let u = 0; while (!u) u = this.rand(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * this.rand()); };
  Particles.prototype.reset = function () {
    const p = this.p, R = this.rand; this.t = 0; this.parts = []; this.big = null; this.wall = this.mode === "diffusion" ? "solid" : null;
    this.imp = {L: 0, R: 0, T: 0, B: 0}; this.win = []; this.histAcc = null; this.history = []; this.lastRec = -1;
    this.stats = {abColl: 0, react: 0, back: 0, keBig: 0, keSmall: 0, keN: 0, qSum: 0, qN: 0};
    const W = this.W, H = this.H, r = this.r, n = this.n;
    if (this.mode === "brownian") { this.big = {x: W / 2, y: H / 2, vx: 0, vy: 0, m: p.M, r: p.R, sp: 3}; this.trail = [[W / 2, H / 2]]; this.start = [W / 2, H / 2]; }
    const place = (x0, x1, sp) => {
      for (let tries = 0; tries < 400; tries++) {
        const x = x0 + r + R() * (x1 - x0 - 2 * r), y = r + R() * (H - 2 * r);
        if (this.big && Math.hypot(x - this.big.x, y - this.big.y) < this.big.r + r + 0.2) continue;
        if (this.parts.every(q => (q.x - x) ** 2 + (q.y - y) ** 2 > (q.r + r + 0.1) ** 2) || tries === 399) return this.addPart(x, y, sp);
      }
    };
    if (this.mode === "diffusion") {
      const half = Math.floor(n / 2), nB = p.membrane === "semi" ? Math.round(clamp(p.solute, 0, 1) * (n - half)) : n - half;
      for (let i = 0; i < half; i++) place(0, W / 2, 0);
      for (let i = 0; i < n - half; i++) place(W / 2, W, p.membrane === "semi" ? (i < nB ? 1 : 0) : 1);
    } else if (this.mode === "reaction") { for (let i = 0; i < n; i++) place(0, W, i % 2); }
    else for (let i = 0; i < n; i++) place(0, W, 0);
    // velocities: equal speeds (gas "equal" start) or Maxwell-Boltzmann at T
    const T = p.T;
    this.parts.forEach(q => {
      if (this.mode === "gas" && p.start !== "mb") { const a = 2 * Math.PI * R(), s = Math.sqrt(2 * T / q.m); q.vx = s * Math.cos(a); q.vy = s * Math.sin(a); }
      else { const s = Math.sqrt(T / q.m); q.vx = s * this.gauss(); q.vy = s * this.gauss(); }
    });
    if (this.mode !== "gas" || p.start === "mb") this.setT(T);
    this.record();
  };
  Particles.prototype.addPart = function (x, y, sp) { const q = {x, y, vx: 0, vy: 0, m: sp === 2 ? 2 : 1, r: sp === 2 ? this.r * Math.SQRT2 : this.r, sp, side: x < this.W / 2 ? -1 : 1, dead: false}; this.parts.push(q); return q; };
  Particles.prototype.kinetic = function () { let e = 0; this.parts.forEach(q => { e += 0.5 * q.m * (q.vx * q.vx + q.vy * q.vy); }); return e; };
  Particles.prototype.tempNow = function () { return this.parts.length ? this.kinetic() / this.parts.length : 0; }; // 2D: <KE> = kT per particle
  Particles.prototype.setT = function (T) { const Tn = this.tempNow(); if (Tn > 0) { const s = Math.sqrt(T / Tn); this.parts.forEach(q => { q.vx *= s; q.vy *= s; }); } this.p.T = T; this.clearAverages(); };
  Particles.prototype.setW = function (W) {
    this.W = W; this.p.W = W;
    this.parts.forEach(q => { if (q.x > W - q.r) q.x = W - q.r - this.rand() * Math.min(5, W / 4); });
    if (this.big && this.big.x > W - this.big.r) this.big.x = W - this.big.r;
    this.clearAverages();
  };
  Particles.prototype.clearAverages = function () { this.win = []; this.histAcc = null; this.stats.keBig = this.stats.keSmall = this.stats.keN = 0; this.stats.qSum = this.stats.qN = 0; this.stats.abColl = this.stats.react = 0; };
  Particles.prototype.openWall = function () { if (this.mode !== "diffusion") return; this.wall = this.p.membrane === "semi" ? "membrane" : null; this.clearAverages(); };
  Particles.prototype.inPore = function (y) {
    const n = Math.max(1, this.p.pores | 0), pw = this.p.poreWidth;
    for (let k = 0; k < n; k++) { const yc = this.H * (k + 0.5) / n; if (Math.abs(y - yc) < pw / 2 - this.r * 0.2) return true; }
    return false;
  };
  Particles.prototype.wallsFor = function (q) {
    const W = this.W, H = this.H, r = q.r;
    if (q.x < r) { q.x = 2 * r - q.x; if (q.vx < 0) { this.imp.L += -2 * q.m * q.vx; q.vx = -q.vx; } }
    if (q.x > W - r) { q.x = 2 * (W - r) - q.x; if (q.vx > 0) { this.imp.R += 2 * q.m * q.vx; q.vx = -q.vx; } }
    if (q.y < r) { q.y = 2 * r - q.y; if (q.vy < 0) { this.imp.B += -2 * q.m * q.vy; q.vy = -q.vy; } }
    if (q.y > H - r) { q.y = 2 * (H - r) - q.y; if (q.vy > 0) { this.imp.T += 2 * q.m * q.vy; q.vy = -q.vy; } }
    q.x = clamp(q.x, r, W - r); q.y = clamp(q.y, r, H - r);
    if (this.wall && q !== this.big) {
      const xw = W / 2, pass = this.wall === "membrane" && q.sp === 0 && this.inPore(q.y);
      if (!pass) {
        if (q.side < 0 && q.x > xw - r) { q.x = Math.min(q.x, 2 * (xw - r) - q.x); if (q.vx > 0) q.vx = -q.vx; }
        else if (q.side > 0 && q.x < xw + r) { q.x = Math.max(q.x, 2 * (xw + r) - q.x); if (q.vx < 0) q.vx = -q.vx; }
      }
    }
    q.side = q.x < W / 2 ? -1 : 1;
  };
  Particles.prototype.collide = function (a, b) {
    const dx = b.x - a.x, dy = b.y - a.y, R = a.r + b.r, d2 = dx * dx + dy * dy;
    if (d2 >= R * R || d2 === 0) return;
    const d = Math.sqrt(d2), nx = dx / d, ny = dy / d, ov = R - d, M = a.m + b.m;
    a.x -= nx * ov * b.m / M; a.y -= ny * ov * b.m / M; b.x += nx * ov * a.m / M; b.y += ny * ov * a.m / M;
    const vn = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny; if (vn <= 0) return; // separating
    if (this.mode === "reaction" && a.sp + b.sp === 1 && a.sp < 2 && b.sp < 2 && !a.dead && !b.dead) {
      this.stats.abColl++;
      const mu = a.m * b.m / M; // reduced mass; energy of approach along the line of centres
      if (0.5 * mu * vn * vn >= this.p.Ea) { this.stats.react++; a.dead = b.dead = true; this.born.push({x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, vx: (a.m * a.vx + b.m * b.vx) / M, vy: (a.m * a.vy + b.m * b.vy) / M}); return; }
    }
    const J = 2 * a.m * b.m / M * vn;
    a.vx -= J / a.m * nx; a.vy -= J / a.m * ny; b.vx += J / b.m * nx; b.vy += J / b.m * ny;
  };
  Particles.prototype.step = function () {
    const dt = this.dt, P = this.parts, W = this.W, H = this.H; this.born = [];
    for (const q of P) { q.x += q.vx * dt; q.y += q.vy * dt; }
    if (this.big) { this.big.x += this.big.vx * dt; this.big.y += this.big.vy * dt; }
    // neighbour grid for the small discs
    const cs = 2 * this.r * Math.SQRT2 + 0.01, gx = Math.max(1, Math.ceil(W / cs)), gy = Math.max(1, Math.ceil(H / cs)), head = new Int32Array(gx * gy).fill(-1), next = new Int32Array(P.length);
    const cell = q => clamp(Math.floor(q.x / cs), 0, gx - 1) + gx * clamp(Math.floor(q.y / cs), 0, gy - 1);
    P.forEach((q, i) => { const c = cell(q); next[i] = head[c]; head[c] = i; });
    for (let i = 0; i < P.length; i++) {
      const a = P[i], cx = clamp(Math.floor(a.x / cs), 0, gx - 1), cy = clamp(Math.floor(a.y / cs), 0, gy - 1);
      for (let ix = cx - 1; ix <= cx + 1; ix++) for (let iy = cy - 1; iy <= cy + 1; iy++) {
        if (ix < 0 || iy < 0 || ix >= gx || iy >= gy) continue;
        for (let j = head[ix + gx * iy]; j >= 0; j = next[j]) if (j > i) this.collide(a, P[j]);
      }
      if (this.big) this.collide(a, this.big);
    }
    if (this.big) this.wallsFor(this.big);
    for (const q of P) this.wallsFor(q);
    if (this.mode === "reaction") {
      if (this.born.length) { this.parts = P.filter(q => !q.dead); this.born.forEach(c => { const q = this.addPart(c.x, c.y, 2); q.vx = c.vx; q.vy = c.vy; }); }
      if (this.p.reversible && this.p.kb > 0) {
        const pb = 1 - Math.exp(-this.p.kb * dt), out = [];
        this.parts.forEach(q => { if (q.sp === 2 && this.rand() < pb) out.push(q); });
        if (out.length) {
          this.parts = this.parts.filter(q => out.indexOf(q) < 0);
          out.forEach(c => { const a = 2 * Math.PI * this.rand(), ex = Math.cos(a), ey = Math.sin(a), s = Math.sqrt(this.p.T); this.stats.back++;
            const A = this.addPart(c.x - ex * this.r * 1.05, c.y - ey * this.r * 1.05, 0), B = this.addPart(c.x + ex * this.r * 1.05, c.y + ey * this.r * 1.05, 1);
            A.vx = c.vx - s * ex; A.vy = c.vy - s * ey; B.vx = c.vx + s * ex; B.vy = c.vy + s * ey; this.wallsFor(A); this.wallsFor(B); });
        }
      }
      // weak-coupling (Berendsen) heat bath keeps the temperature at T
      const Tn = this.tempNow(); if (Tn > 0) { const lam = Math.sqrt(Math.max(0.5, 1 + dt / this.p.tau * (this.p.T / Tn - 1))); this.parts.forEach(q => { q.vx *= lam; q.vy *= lam; }); }
      const c = this.counts(); if (c.A && c.B) { this.stats.qSum += c.C * this.area() / (c.A * c.B); this.stats.qN++; }
    }
    if (this.big) { const b = this.big; this.stats.keBig += 0.5 * b.m * (b.vx * b.vx + b.vy * b.vy); this.stats.keSmall += this.tempNow(); this.stats.keN++; this.trail.push([b.x, b.y]); if (this.trail.length > 3000) this.trail.shift(); }
    this.t += dt;
  };
  Particles.prototype.area = function () { return (this.W - 2 * this.r) * (this.H - 2 * this.r); };
  Particles.prototype.counts = function () {
    const c = {A: 0, B: 0, C: 0, AL: 0, AR: 0, BL: 0, BR: 0, L: 0, Rt: 0}, xw = this.W / 2;
    this.parts.forEach(q => { const k = "ABC"[q.sp]; c[k]++; if (q.sp < 2) c[k + (q.x < xw ? "L" : "R")]++; if (q.x < xw) c.L++; else c.Rt++; });
    return c;
  };
  // Advance by n steps, then close one averaging bin (impulses on the walls over that time).
  Particles.prototype.advance = function (n) {
    this.imp = {L: 0, R: 0, T: 0, B: 0};
    for (let i = 0; i < n; i++) this.step();
    this.win.push({dt: n * this.dt, imp: this.imp}); let tw = 0; for (let i = this.win.length - 1; i >= 0; i--) { tw += this.win[i].dt; if (tw > this.windowT()) { this.win.splice(0, i); break; } }
    this.binSpeeds(); this.record();
  };
  Particles.prototype.windowT = function () { return this.mode === "diffusion" ? 60 : 40; };
  // Pressure in 2D = force per unit length = impulse / (wall length × time). Walls are the lines the disc centres reach.
  Particles.prototype.pressure = function () {
    let tw = 0; const s = {L: 0, R: 0, T: 0, B: 0}; this.win.forEach(w => { tw += w.dt; for (const k in s) s[k] += w.imp[k]; });
    const r = this.r, lx = this.W - 2 * r, ly = this.H - 2 * r;
    if (!tw) return {all: NaN, left: NaN, right: NaN, time: 0};
    return {all: (s.L + s.R + s.T + s.B) / ((2 * lx + 2 * ly) * tw), left: s.L / (ly * tw), right: s.R / (ly * tw), time: tw};
  };
  Particles.prototype.binSpeeds = function () {
    const nb = 24, vmax = 4 * Math.sqrt(this.p.T); if (!this.histAcc || this.histAcc.vmax !== vmax) this.histAcc = {vmax, n: nb, c: new Float64Array(nb), tot: 0};
    const H = this.histAcc; for (let i = 0; i < nb; i++) H.c[i] *= 0.97; H.tot *= 0.97;
    this.parts.forEach(q => { const v = Math.hypot(q.vx, q.vy), k = Math.floor(v / vmax * nb); if (k >= 0 && k < nb) H.c[k] += 1; H.tot += 1; });
  };
  Particles.prototype.histogram = function () { const H = this.histAcc; if (!H || !H.tot) return []; const bw = H.vmax / H.n; return Array.from(H.c, (c, i) => [(i + 0.5) * bw, c / (H.tot * bw)]); };
  Particles.prototype.meanSpeed = function () { let s = 0; this.parts.forEach(q => { s += Math.hypot(q.vx, q.vy); }); return this.parts.length ? s / this.parts.length : 0; };
  Particles.prototype.record = function () {
    if (this.t - this.lastRec < 0.4 && this.history.length) return; this.lastRec = this.t;
    const c = this.counts(), row = {t: this.t, A: c.A, B: c.B, C: c.C, AL: c.AL, AR: c.AR, BL: c.BL, BR: c.BR, L: c.L, R: c.Rt};
    if (this.big) row.d2 = (this.big.x - this.start[0]) ** 2 + (this.big.y - this.start[1]) ** 2;
    this.history.push(row); if (this.history.length > 800) this.history = this.history.filter((_, i) => i % 2 === 0);
  };
  const mb2d = (v, T) => (v / T) * Math.exp(-v * v / (2 * T)); // 2D Maxwell-Boltzmann speed density, m = k = 1
  function checkParticles(b) {
    const errs = [], mode = b.mode || "gas";
    if (!PDEF[mode]) return [`mode must be one of gas, diffusion, reaction, brownian (got "${mode}")`];
    if (b.n !== undefined && (!Number.isInteger(b.n) || b.n < 2 || b.n > 250)) errs.push("n must be an integer from 2 to 250");
    const p = b.params || {};
    if (p !== null && typeof p !== "object") errs.push("params must be an object");
    for (const k of ["T", "W", "Ea", "kb", "M", "R", "solute"]) if (p[k] !== undefined && !isNum(p[k])) errs.push(`params.${k} must be a number`);
    if (p.T !== undefined && !(p.T > 0)) errs.push("params.T must be positive");
    if (p.W !== undefined && !(p.W >= 40 && p.W <= 220)) errs.push("params.W (box width) must be between 40 and 220");
    if (p.Ea !== undefined && p.Ea < 0) errs.push("params.Ea must be ≥ 0");
    if (p.M !== undefined && !(p.M >= 1)) errs.push("params.M must be ≥ 1");
    if (p.R !== undefined && !(p.R >= 2 && p.R <= 20)) errs.push("params.R must be between 2 and 20");
    if (p.solute !== undefined && !(p.solute >= 0 && p.solute <= 1)) errs.push("params.solute must be between 0 and 1");
    const mem = b.membrane ?? p.membrane; if (mem !== undefined && !["none", "semi"].includes(mem)) errs.push('membrane must be "none" or "semi"');
    if (!errs.length) { try { const s = new Particles(Object.assign({}, b, {seed: 7})); if (s.mode === "diffusion") s.openWall(); for (let i = 0; i < 10; i++) s.advance(5); if (!Number.isFinite(s.kinetic())) errs.push("simulation became non-finite"); } catch (e) { errs.push("run: " + e.message); } }
    return errs;
  }

  /* ================= 3. aufbau: electron configurations ================= */
  const SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe".split(" ");
  const NAMES = "hydrogen helium lithium beryllium boron carbon nitrogen oxygen fluorine neon sodium magnesium aluminium silicon phosphorus sulfur chlorine argon potassium calcium scandium titanium vanadium chromium manganese iron cobalt nickel copper zinc gallium germanium arsenic selenium bromine krypton rubidium strontium yttrium zirconium niobium molybdenum technetium ruthenium rhodium palladium silver cadmium indium tin antimony tellurium iodine xenon".split(" ");
  const SUBSHELLS = [[1, 0], [2, 0], [2, 1], [3, 0], [3, 1], [4, 0], [3, 2], [4, 1], [5, 0], [4, 2], [5, 1]].map(([n, l]) => ({n, l, key: n + "spdf"[l], cap: 4 * l + 2})); // Madelung (n + l, then n) order up to 5p
  const EXCEPTIONS = {24: {"3d": 5, "4s": 1}, 29: {"3d": 10, "4s": 1}, 41: {"4d": 4, "5s": 1}, 42: {"4d": 5, "5s": 1}, 44: {"4d": 7, "5s": 1}, 45: {"4d": 8, "5s": 1}, 46: {"4d": 10, "5s": 0}, 47: {"4d": 10, "5s": 1}};
  const NOBLE = [2, 10, 18, 36, 54];
  function madelungFill(ne) { const occ = {}; let left = ne; SUBSHELLS.forEach(s => { const k = Math.min(s.cap, Math.max(0, left)); occ[s.key] = k; left -= k; }); return occ; }
  function neutralConfig(Z) { const occ = madelungFill(Z); if (EXCEPTIONS[Z]) Object.assign(occ, EXCEPTIONS[Z]); return occ; }
  // Ions: cations lose electrons from the highest n first (then highest l), so 4s/5s empty before 3d/4d; anions gain in aufbau order.
  function ionConfig(Z, charge) {
    const occ = neutralConfig(Z); let q = charge;
    const byOuter = SUBSHELLS.slice().sort((a, b) => b.n - a.n || b.l - a.l);
    while (q > 0) { const s = byOuter.find(x => occ[x.key] > 0); if (!s) break; occ[s.key]--; q--; }
    while (q < 0) { const s = SUBSHELLS.find(x => occ[x.key] < x.cap); if (!s) break; occ[s.key]++; q++; }
    return occ;
  }
  const nlOrder = SUBSHELLS.slice().sort((a, b) => a.n - b.n || a.l - b.l);
  const total = occ => SUBSHELLS.reduce((s, x) => s + (occ[x.key] || 0), 0);
  function configString(occ, opts) {
    opts = opts || {}; const plain = !!opts.plain, order = opts.order === "filling" ? SUBSHELLS : nlOrder;
    const ne = total(occ); let core = 0;
    if (opts.short !== false) for (const z of NOBLE) { if (z >= ne) break; const c = madelungFill(z); if (SUBSHELLS.every(s => !c[s.key] || occ[s.key] === s.cap)) core = z; }
    const coreKeys = core ? SUBSHELLS.filter(s => madelungFill(core)[s.key] > 0).map(s => s.key) : [];
    const parts = order.filter(s => occ[s.key] > 0 && !coreKeys.includes(s.key)).map(s => s.key + (plain ? occ[s.key] : sup(occ[s.key])));
    if (core) parts.unshift(`[${SYM[core - 1]}]`);
    return parts.join(" ") || (ne === 0 ? "(no electrons)" : "");
  }
  const unpairedOf = occ => SUBSHELLS.reduce((s, x) => { const e = occ[x.key] || 0, k = x.cap / 2; return s + (e <= k ? e : 2 * k - e); }, 0);
  // Period, block and group of the neutral element (block from the last subshell filled in aufbau order).
  function placeOf(Z) {
    const occ = madelungFill(Z); let last = null; SUBSHELLS.forEach(s => { if (occ[s.key] > 0) last = s; });
    const period = Math.max(...SUBSHELLS.filter(s => occ[s.key] > 0).map(s => s.n)), block = "spdf"[last.l];
    const ns = occ[period + "s"] || 0; let group;
    if (Z === 2) group = 18; else if (block === "s") group = ns; else if (block === "p") group = 12 + ns + occ[period + "p"] - 2 + 2; else group = ns + occ[(period - 1) + "d"];
    if (block === "p") group = 10 + ns + occ[period + "p"];
    return {period, block, group, last: last.key};
  }
  function aufbau(Z, charge) {
    charge = charge || 0; const ne = Z - charge;
    if (!(Z >= 1 && Z <= 54) || !Number.isInteger(Z)) throw new Error("Z must be an integer from 1 to 54");
    if (!Number.isInteger(charge)) throw new Error("charge must be an integer");
    if (ne < 0) throw new Error(`${SYM[Z - 1]} has only ${Z} electrons, so the charge cannot exceed +${Z}`);
    if (ne > 54) throw new Error("this builder covers configurations up to 54 electrons (Xe)");
    const occ = charge ? ionConfig(Z, charge) : neutralConfig(Z), u = unpairedOf(occ);
    const iso = NOBLE.includes(ne) ? SYM[ne - 1] : null;
    return {Z, charge, ne, symbol: SYM[Z - 1], name: NAMES[Z - 1], label: SYM[Z - 1] + (charge ? sup((Math.abs(charge) > 1 ? Math.abs(charge) : "") + (charge > 0 ? "+" : "-")) : ""),
      occ, full: configString(occ, {short: false}), short: configString(occ), filling: configString(occ, {order: "filling"}), plain: configString(occ, {plain: true}), plainFull: configString(occ, {plain: true, short: false}),
      unpaired: u, magnetic: u ? "paramagnetic" : "diamagnetic", muSpin: Math.sqrt(u * (u + 2)), exception: !charge && !!EXCEPTIONS[Z], place: placeOf(Z), isoelectronic: iso && charge ? iso : null};
  }
  function checkAufbau(b) {
    const errs = [], z = b.z ?? 26, q = b.charge ?? 0;
    if (!Number.isInteger(z) || z < 1 || z > 54) errs.push("z must be an integer from 1 (H) to 54 (Xe)");
    if (!Number.isInteger(q) || q < -3 || q > 8) errs.push("charge must be an integer from −3 to +8");
    if (!errs.length) { try { aufbau(z, q); } catch (e) { errs.push(e.message); } }
    return errs;
  }

  /* ================= 4. titration: exact charge balance ================= */
  const KW = 1e-14;
  function titrationModel(b) {
    const analyte = b.analyte === "base" ? "base" : "acid";
    let pKa = Array.isArray(b.pKa) ? b.pKa.slice() : [];
    if (analyte === "base" && !pKa.length && Array.isArray(b.pKb)) pKa = b.pKb.map(x => 14 - x);
    pKa.sort((x, y) => x - y);
    const n = pKa.length, K = pKa.map(p => Math.pow(10, -p)), Ca = b.Ca ?? 0.1, Va = b.Va ?? 25, Cb = b.Cb ?? 0.1, Vmax = b.Vmax ?? 50, strong = n === 0;
    // alpha_i: fraction of the analyte that has lost i protons from its fully protonated form
    function alphas(h) {
      if (strong) return [1];
      const t = [1]; let prod = 1; for (let i = 1; i <= n; i++) { prod *= K[i - 1]; t.push(prod / Math.pow(h, i)); }
      const s = t.reduce((a, x) => a + x, 0); return t.map(x => x / s);
    }
    function balance(h, V) {
      const Vt = Va + V, C = Ca * Va / Vt, T = Cb * V / Vt, a = alphas(h);
      if (analyte === "acid") { const neg = strong ? C : C * a.reduce((s, x, i) => s + i * x, 0); return h + T - KW / h - neg; }
      const pos = strong ? C : C * a.reduce((s, x, i) => s + (n - i) * x, 0); return h + pos - KW / h - T;
    }
    function pH(V) {
      let lo = -16, hi = 2; // log10[H+]; the balance increases with [H+]
      for (let k = 0; k < 100; k++) { const mid = (lo + hi) / 2; if (balance(Math.pow(10, mid), V) > 0) hi = mid; else lo = mid; }
      return -(lo + hi) / 2;
    }
    const nEq = strong ? 1 : n, V1 = Ca * Va / Cb, eqV = [], halfV = [];
    for (let k = 1; k <= nEq; k++) eqV.push(k * V1);
    if (!strong) for (let k = 1; k <= n; k++) halfV.push({V: (k - 0.5) * V1, pKa: analyte === "acid" ? pKa[k - 1] : pKa[n - k]});
    const species = (analyte === "acid" ? (strong ? ["A⁻ (strong acid, fully ionised)"] : [["HA", "A⁻"], ["H₂A", "HA⁻", "A²⁻"], ["H₃A", "H₂A⁻", "HA²⁻", "A³⁻"]][n - 1])
      : (strong ? ["strong base (fully ionised)"] : [["BH⁺", "B"], ["H₂B²⁺", "HB⁺", "B"], ["H₃B³⁺", "H₂B²⁺", "HB⁺", "B"]][n - 1]));
    function region(V) {
      const x = V / V1, tol = 0.02;
      if (V <= 1e-9) return strong ? (analyte === "acid" ? "Start: strong acid only, [H⁺] = Cₐ" : "Start: strong base only, [OH⁻] = C") : (analyte === "acid" ? "Start: weak acid only (pH from Kₐ and Cₐ)" : "Start: weak base only (pH from K_b and C)");
      for (let k = 1; k <= nEq; k++) if (Math.abs(x - k) < tol) return `Equivalence point ${nEq > 1 ? k + " " : ""}(moles of titrant = ${k > 1 ? k + " × " : ""}moles of analyte)`;
      if (x > nEq) return analyte === "acid" ? "Past equivalence: excess OH⁻ from the titrant sets the pH" : "Past equivalence: excess H⁺ from the titrant sets the pH";
      if (strong) return analyte === "acid" ? "Before equivalence: the unreacted strong acid sets the pH" : "Before equivalence: the unreacted strong base sets the pH";
      const k = Math.floor(x), f = x - k;
      const pair = analyte === "acid" ? [species[k], species[k + 1]] : [species[n - k], species[n - k - 1]];
      const half = Math.abs(f - 0.5) < tol ? " — half-equivalence: the two forms are equal, so pH ≈ pKₐ" : "";
      return `Buffer region: ${pair[0]} / ${pair[1]} (Henderson–Hasselbalch)${half}`;
    }
    function curve(N) {
      N = N || 500; const vs = []; for (let i = 0; i <= N; i++) vs.push(Vmax * i / N);
      eqV.forEach(v => { if (v < Vmax) for (const d of [-0.002, -0.0005, 0, 0.0005, 0.002]) vs.push(v * (1 + d)); });
      return vs.filter(v => v >= 0 && v <= Vmax).sort((a, b) => a - b).map(v => [v, pH(v)]);
    }
    const hAt = V => Math.pow(10, -pH(V));
    return {analyte, pKa, n, strong, Ca, Va, Cb, Vmax, pH, alphas: V => alphas(hAt(V)), eqV, halfV, species, region, curve, titrant: analyte === "acid" ? "NaOH" : "HCl"};
  }
  const INDICATORS = [
    {name: "methyl orange", lo: 3.1, hi: 4.4, acid: "red", base: "yellow", c0: "#e53935", c1: "#fbc02d"},
    {name: "bromothymol blue", lo: 6.0, hi: 7.6, acid: "yellow", base: "blue", c0: "#fdd835", c1: "#1e88e5"},
    {name: "phenolphthalein", lo: 8.2, hi: 10.0, acid: "colourless", base: "pink", c0: null, c1: "#e91e8c"}
  ];
  const indicatorColour = (ind, pH) => (pH < ind.lo ? ind.acid : pH > ind.hi ? ind.base : `changing (${ind.acid} → ${ind.base})`);
  function checkTitration(b) {
    const errs = [];
    if (b.analyte !== undefined && !["acid", "base"].includes(b.analyte)) errs.push('analyte must be "acid" or "base"');
    if (b.pKa !== undefined && (!Array.isArray(b.pKa) || b.pKa.length > 3 || !b.pKa.every(isNum))) errs.push("pKa must be an array of up to 3 numbers ([] or omitted = strong)");
    if (b.pKb !== undefined && (!Array.isArray(b.pKb) || b.pKb.length > 3 || !b.pKb.every(isNum))) errs.push("pKb must be an array of up to 3 numbers");
    for (const k of ["Ca", "Va", "Cb", "Vmax"]) if (b[k] !== undefined && !(isNum(b[k]) && b[k] > 0)) errs.push(`${k} must be a positive number`);
    if (b.Ca > 5 || b.Cb > 5) errs.push("Ca and Cb should be at most 5 mol/L");
    if (Array.isArray(b.pKa)) b.pKa.forEach((p, i) => { if (isNum(p) && (p < -2 || p > 16)) errs.push(`pKa[${i}] should be between −2 and 16`); });
    if (!errs.length) {
      try { const m = titrationModel(b); const pts = m.curve(120); if (!pts.every(p => Number.isFinite(p[1]))) errs.push("pH could not be computed"); m.eqV.forEach(v => { if (!Number.isFinite(m.pH(v))) errs.push("equivalence pH is not finite"); }); }
      catch (e) { errs.push("run: " + e.message); }
    }
    return errs;
  }

  /* ================= 5. lens / mirror: thin-lens geometry ================= */
  // Real-is-positive convention: u > 0 for a real object, v > 0 for a real image, f > 0 converging lens / concave mirror. 1/u + 1/v = 1/f, m = −v/u.
  function optics(f, u, h) {
    const inv = 1 / f - 1 / u, v = Math.abs(inv) < 1e-12 ? Infinity : 1 / inv, m = Number.isFinite(v) ? -v / u : Infinity;
    return {f, u, h, v, m, hi: m * h, infinite: !Number.isFinite(v), real: Number.isFinite(v) && v > 0, upright: m > 0, magnified: Math.abs(m) > 1};
  }
  // Ray segments in world coordinates (lens or mirror at x = 0, object on the left at x = −u). kind: real | virtual | guide.
  function opticsRays(element, f, u, h, xL, xR) {
    const o = optics(f, u, h), segs = [], P = [-u, h], mirror = element === "mirror";
    const imgX = o.infinite ? null : (mirror ? -o.v : o.v), imgY = o.hi;
    const out = (ray, x0, y0, dx, dy) => { // outgoing ray from (x0,y0) to the edge, plus a virtual extension back to the image
      const xe = dx > 0 ? xR : xL, t = (xe - x0) / dx; segs.push({ray, kind: "real", x1: x0, y1: y0, x2: xe, y2: y0 + dy * t});
      if (!o.infinite && !o.real) { const t2 = (imgX - x0) / dx; if (Number.isFinite(t2)) segs.push({ray, kind: "virtual", x1: x0, y1: y0, x2: imgX, y2: y0 + dy * t2}); }
    };
    const sg = Math.sign(f);
    // 1: parallel to the axis, then through (or from) the focal point
    segs.push({ray: 0, kind: "real", x1: P[0], y1: P[1], x2: 0, y2: h});
    if (mirror) out(0, 0, h, sg * -f, sg * -h); else out(0, 0, h, sg * f, sg * -h);
    if (f < 0) segs.push({ray: 0, kind: "guide", x1: 0, y1: h, x2: mirror ? -f : f, y2: 0});
    // 2: through the optical centre (lens: undeviated) / to the pole (mirror: reflected symmetrically)
    segs.push({ray: 1, kind: "real", x1: P[0], y1: P[1], x2: 0, y2: 0});
    if (mirror) out(1, 0, 0, -u, -h); else out(1, 0, 0, u, -h);
    // 3: towards (or from) the front focal point, then parallel to the axis
    if (Math.abs(u - f) > 1e-6 * Math.abs(f)) {
      const y3 = -h * f / (u - f);
      segs.push({ray: 2, kind: "real", x1: P[0], y1: P[1], x2: 0, y2: y3});
      if (f > 0 && u < f) segs.push({ray: 2, kind: "guide", x1: -f, y1: 0, x2: P[0], y2: P[1]});
      if (f < 0) segs.push({ray: 2, kind: "guide", x1: 0, y1: y3, x2: -f, y2: 0});
      out(2, 0, y3, mirror ? -1 : 1, 0);
    }
    return {o, segs, imgX, imgY};
  }
  function checkLens(b) {
    const errs = [];
    if (b.element !== undefined && !["lens", "mirror"].includes(b.element)) errs.push('element must be "lens" or "mirror"');
    if (b.f !== undefined && !(isNum(b.f) && b.f !== 0)) errs.push("f must be a non-zero number (negative = diverging lens / convex mirror)");
    if (b.u !== undefined && !(isNum(b.u) && b.u > 0)) errs.push("u must be a positive number (object distance)");
    if (b.h !== undefined && !(isNum(b.h) && b.h !== 0)) errs.push("h must be a non-zero number (object height)");
    if (!errs.length) { const r = opticsRays(b.element || "lens", b.f ?? 10, b.u ?? 25, b.h ?? 4, -100, 100); if (!r.segs.every(s => [s.x1, s.y1, s.x2, s.y2].every(Number.isFinite))) errs.push("ray construction produced non-finite points"); }
    return errs;
  }

  /* ================= 6. field: 2D electrostatics (k = 1) ================= */
  function fieldAt(Q, x, y) {
    let Ex = 0, Ey = 0, V = 0;
    for (const c of Q) { const dx = x - c.x, dy = y - c.y, r2 = dx * dx + dy * dy, r = Math.sqrt(r2); if (r < 1e-9) return {Ex: NaN, Ey: NaN, V: c.q > 0 ? Infinity : -Infinity, E: Infinity}; const k = c.q / (r2 * r); Ex += k * dx; Ey += k * dy; V += c.q / r; }
    return {Ex, Ey, V, E: Math.hypot(Ex, Ey)};
  }
  // Field lines start on positive charges (8 per unit charge) and are traced with RK4 along E; lines from negative charges are traced against E
  // and kept only if they do not end on a positive charge (those are already drawn), so lines to/from infinity appear too.
  function fieldLines(Q, box, opts) {
    opts = opts || {}; const per = opts.perUnit || 8, ds = opts.ds || 0.05, maxSteps = opts.maxSteps || 700, r0 = 0.12, [x0, x1, y0, y1] = box, mx = (x1 - x0) * 0.5, my = (y1 - y0) * 0.5;
    const dir = (x, y, s) => { const f = fieldAt(Q, x, y); if (!Number.isFinite(f.E) || f.E === 0) return null; return [s * f.Ex / f.E, s * f.Ey / f.E]; };
    const lines = [];
    function trace(c, ang, s) {
      let x = c.x + r0 * Math.cos(ang), y = c.y + r0 * Math.sin(ang); const pts = [[c.x, c.y], [x, y]]; let end = null;
      for (let i = 0; i < maxSteps; i++) {
        const k1 = dir(x, y, s); if (!k1) break; const k2 = dir(x + k1[0] * ds / 2, y + k1[1] * ds / 2, s); if (!k2) break;
        const k3 = dir(x + k2[0] * ds / 2, y + k2[1] * ds / 2, s); if (!k3) break; const k4 = dir(x + k3[0] * ds, y + k3[1] * ds, s); if (!k4) break;
        x += ds / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); y += ds / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); pts.push([x, y]);
        const hit = Q.find(q => q !== c && q.q * s < 0 && Math.hypot(q.x - x, q.y - y) < r0); if (hit) { pts.push([hit.x, hit.y]); end = hit; break; }
        if (x < x0 - mx || x > x1 + mx || y < y0 - my || y > y1 + my) break;
      }
      return {pts, end};
    }
    Q.forEach(c => {
      if (!c.q) return; const s = c.q > 0 ? 1 : -1, nl = Math.max(1, Math.round(per * Math.abs(c.q)));
      for (let k = 0; k < nl; k++) {
        const t = trace(c, 2 * Math.PI * (k + 0.5) / nl, s);
        if (s < 0 && t.end) continue; // duplicate of a line drawn from the positive charge
        lines.push({pts: s > 0 ? t.pts : t.pts.slice().reverse(), from: s > 0 ? c : null});
      }
    });
    return lines;
  }
  // Marching squares on a grid of V. Returns {level, segs:[[x1,y1,x2,y2],...]} per level.
  function equipotentials(Q, box, levels, nx, ny) {
    nx = nx || 96; ny = ny || 64; const [x0, x1, y0, y1] = box, dx = (x1 - x0) / nx, dy = (y1 - y0) / ny, G = [];
    for (let j = 0; j <= ny; j++) { const row = []; for (let i = 0; i <= nx; i++) row.push(fieldAt(Q, x0 + i * dx, y0 + j * dy).V); G.push(row); }
    return levels.map(L => {
      const segs = [];
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
        const v = [G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]]; if (!v.every(Number.isFinite) || v.some(a => Math.abs(a) > 60)) continue;
        const X = [x0 + i * dx, x0 + (i + 1) * dx, x0 + (i + 1) * dx, x0 + i * dx], Y = [y0 + j * dy, y0 + j * dy, y0 + (j + 1) * dy, y0 + (j + 1) * dy];
        let code = 0; for (let k = 0; k < 4; k++) if (v[k] > L) code |= 1 << k; if (code === 0 || code === 15) continue;
        const ep = e => { const a = e, b = (e + 1) % 4, t = (L - v[a]) / (v[b] - v[a]); return [X[a] + (X[b] - X[a]) * t, Y[a] + (Y[b] - Y[a]) * t]; };
        const cross = []; for (let e = 0; e < 4; e++) if (((code >> e) & 1) !== ((code >> ((e + 1) % 4)) & 1)) cross.push(e);
        if (cross.length === 2) { const p = ep(cross[0]), q = ep(cross[1]); segs.push([p[0], p[1], q[0], q[1]]); }
        else if (cross.length === 4) { const centre = (v[0] + v[1] + v[2] + v[3]) / 4 > L, c0 = (code & 1) === 1, pairs = centre === c0 ? [[0, 1], [2, 3]] : [[3, 0], [1, 2]];
          pairs.forEach(([e1, e2]) => { const p = ep(cross[e1]), q = ep(cross[e2]); segs.push([p[0], p[1], q[0], q[1]]); }); }
      }
      return {level: L, segs};
    });
  }
  function potentialLevels(Q) {
    const qm = Math.max(1e-9, ...Q.map(c => Math.abs(c.q))), base = [0.25, 0.5, 1, 2, 4].map(x => x * qm), hasP = Q.some(c => c.q > 0), hasN = Q.some(c => c.q < 0), L = [];
    if (hasN) base.slice().reverse().forEach(x => L.push(-x)); if (hasP && hasN) L.push(0); if (hasP) base.forEach(x => L.push(x));
    if (!hasP && !hasN) return []; return L;
  }
  function checkField(b) {
    const errs = [];
    if (b.charges !== undefined) {
      if (!Array.isArray(b.charges)) return ["charges must be an array of {q, x, y}"];
      if (b.charges.length > 12) errs.push("at most 12 charges");
      b.charges.forEach((c, i) => { if (!c || ![c.q, c.x, c.y].every(isNum)) errs.push(`charges[${i}] needs numbers q, x, y`); else if (Math.abs(c.x) > 6 || Math.abs(c.y) > 4) errs.push(`charges[${i}] must lie inside −6 ≤ x ≤ 6, −4 ≤ y ≤ 4`); });
    }
    if (b.test !== undefined && !(b.test && isNum(b.test.x) && isNum(b.test.y))) errs.push("test must be {x, y}");
    if (!errs.length) { try { const Q = (b.charges || DEFAULT_CHARGES).map(c => ({q: c.q, x: c.x, y: c.y})); fieldLines(Q, FIELD_BOX, {maxSteps: 200}); equipotentials(Q, FIELD_BOX, potentialLevels(Q), 40, 28); } catch (e) { errs.push("run: " + e.message); } }
    return errs;
  }
  const FIELD_BOX = [-6, 6, -4, 4], DEFAULT_CHARGES = [{q: 1, x: -2, y: 0}, {q: -1, x: 2, y: 0}];

  /* ================= shared UI helpers (browser) ================= */
  const el = (t, a, p) => S.el(t, a, p), h = (t, c, p, x) => S.h(t, c, p, x);
  function slider(parent, label, o, onInput) {
    const row = h("label", "sim-slider", parent); h("span", "sim-sl-name", row, label);
    const inp = h("input", "", row); inp.type = "range"; inp.min = o.min; inp.max = o.max; inp.step = o.step; inp.value = o.value; inp.setAttribute("aria-label", label);
    const val = h("span", "sim-sl-val", row);
    const show = () => { val.textContent = (o.show ? o.show(+inp.value) : fmt(+inp.value)) + (o.unit ? " " + o.unit : ""); };
    inp.addEventListener("input", () => { if (o.step >= 1) inp.value = Math.round(+inp.value); show(); onInput(+inp.value); }); show();
    return {inp, row, set(v) { inp.value = v; show(); }};
  }
  function button(parent, text, onClick, quiet) { const bt = h("button", "btn small" + (quiet ? " quiet" : ""), parent, text); bt.type = "button"; bt.addEventListener("click", onClick); return bt; }
  function toggle(parent, label, on, onChange) { const row = h("label", "sim-toggle", parent); const inp = h("input", "", row); inp.type = "checkbox"; inp.checked = !!on; h("span", "", row, " " + label); inp.addEventListener("change", () => onChange(!!inp.checked)); return inp; }
  function choice(parent, label, opts, value, onChange) {
    const row = h("label", "sim-choice", parent); h("span", "sim-sl-name", row, label); const s = h("select", "", row); s.setAttribute("aria-label", label);
    opts.forEach(o => { const op = h("option", "", s, o.text); op.value = o.value; }); s.value = value; s.addEventListener("change", () => onChange(s.value)); return s;
  }
  function readouts(parent) {
    const box = h("div", "sim-read", parent);
    return rows => { box.textContent = ""; rows.forEach(([l, v, cl]) => { const d = h("div", "sim-ro" + (cl ? " " + cl : ""), box); h("span", "sim-ro-l", d, l + ": "); h("b", "", d, String(v)); }); };
  }
  function svgPoint(svg, ev, VW, VH) {
    const r = svg.getBoundingClientRect ? svg.getBoundingClientRect() : null; const w = (r && r.width) || VW, hh = (r && r.height) || VH;
    const s = Math.min(w / VW, hh / VH) || 1, ox = ((r && r.left) || 0) + (w - VW * s) / 2, oy = ((r && r.top) || 0) + (hh - VH * s) / 2;
    return [(ev.clientX - ox) / s, (ev.clientY - oy) / s];
  }
  function dragOn(node, svg, VW, VH, onMove, onDown, onUp) {
    let on = false;
    node.addEventListener("pointerdown", e => { on = true; try { node.setPointerCapture(e.pointerId); } catch (_) { /* ignore */ } if (e.preventDefault) e.preventDefault(); if (e.stopPropagation) e.stopPropagation(); const p = svgPoint(svg, e, VW, VH); if (onDown) onDown(p, e); });
    node.addEventListener("pointermove", e => { if (on) onMove(svgPoint(svg, e, VW, VH), e); });
    const end = () => { if (on) { on = false; if (onUp) onUp(); } };
    node.addEventListener("pointerup", end); node.addEventListener("pointercancel", end);
    node.style.cursor = "grab"; node.style.touchAction = "none";
  }
  function guard(stage, name, check, b, build) {
    let errs; try { errs = check(b); } catch (e) { errs = [e.message]; }
    if (errs.length) { const d = h("div", "sim-note chem-err", stage, `This ${name} widget has a configuration problem: ${errs.join("; ")}`); return d; }
    try { build(); } catch (e) { stage.textContent = `This ${name} widget could not start: ${e.message}`; }
  }
  // Generic x-y plot into an <svg>, redrawn from scratch. series: [{pts:[[x,y]], color, dash, label, bars}]
  function drawPlot(svg, W, H, box, o, series, extra) {
    svg.textContent = "";
    if (o.title) el("text", {x: W / 2, y: 14, class: "sim-title", "text-anchor": "middle"}, svg).textContent = o.title;
    const F = S.Frame(svg, box, W, H, [o.title ? 22 : 10, 12, 38, 52], false); const g = el("g", {}, svg); S.axes(g, F, {xlabel: o.xlabel, ylabel: o.ylabel});
    if (extra && extra.under) extra.under(svg, F);
    series.forEach((s, i) => {
      const c = S.cls(s.color, i);
      if (s.bars) { const bw = s.bw * F.sx; el("path", {class: `sim-curve sim-bars ${c}`, d: s.pts.map(([x, y]) => `M${(F.X(x) - bw / 2).toFixed(1)} ${F.Y(0).toFixed(1)}H${(F.X(x) + bw / 2).toFixed(1)}V${F.Y(Math.min(y, box[3])).toFixed(1)}H${(F.X(x) - bw / 2).toFixed(1)}Z`).join("")}, svg); return; }
      const d = s.pts.map((p, k) => (k ? "L" : "M") + F.X(p[0]).toFixed(1) + " " + F.Y(clamp(p[1], box[2] - (box[3] - box[2]), box[3] + (box[3] - box[2]))).toFixed(1)).join("");
      if (d) el("path", {class: `sim-curve ${c}${s.dash ? " sim-dash" : ""}`, d}, svg);
    });
    const leg = series.filter(s => s.label); let lx = F.X(box[0]) + 8;
    leg.forEach(s => { const i = series.indexOf(s); el("rect", {x: lx, y: F.Y(box[3]) + 6, width: 12, height: 4, class: "sim-key " + S.cls(s.color, i)}, svg); el("text", {x: lx + 16, y: F.Y(box[3]) + 12, class: "sim-legend"}, svg).textContent = s.label; lx += 26 + s.label.length * 6.3; });
    if (extra && extra.over) extra.over(svg, F);
    return F;
  }
  // Animation loop that stops when paused or when the widget leaves the document.
  function animator(stepFn) {
    let on = false, raf = 0, last = 0;
    const frame = ts => { if (!on) return; const dt = Math.min(0.05, (ts - (last || ts)) / 1000); last = ts; if (stepFn(dt) === false) { on = false; return; } raf = requestAnimationFrame(frame); };
    return {get on() { return on; }, start() { if (on) return; on = true; last = 0; raf = requestAnimationFrame(frame); }, stop() { on = false; cancelAnimationFrame(raf); }};
  }

  /* ================= widget: molecule ================= */
  function moleculeWidget(stage, b) {
    guard(stage, "molecule", checkMolecule, b, () => {
      const wrap = h("div", "sim chem-mol", stage), VW = 560, VH = 380;
      const svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg chem-molsvg", role: "img", "aria-label": "3D ball-and-stick model; drag to rotate"}, wrap);
      const g = el("g", {}, svg), hint = el("text", {x: 10, y: VH - 10, class: "sim-tick"}, svg); hint.textContent = "Drag to rotate";
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap);
      let mol, info, R = matMul(rotX(16 * DEG), rotY(-28 * DEG)), scale = 60, showAngles = !!b.showAngles;
      function load(cfg) { const r = buildMolecule(cfg); mol = r.mol; info = r.info; let m = 0.5; mol.atoms.forEach(a => { m = Math.max(m, vlen(a.slice(1)) + (ELEM[a[0]] || {r: 0.4}).r); }); if (mol.lonePairs.length) m = Math.max(m, ...mol.lonePairs.map(lp => vlen(mol.atoms[lp[0]].slice(1)) + 1.05)); scale = Math.min(95, 158 / m); draw(); text(); }
      function draw() {
        g.textContent = ""; const items = [], D = 14, P = mol.atoms.map(a => matVec(R, a.slice(1))), cx = VW / 2, cy = VH / 2 - 6;
        const pf = z => D / (D - z), X = p => cx + p[0] * scale * pf(p[2]), Y = p => cy - p[1] * scale * pf(p[2]);
        const zs = P.map(p => p[2]), zmin = Math.min(...zs), zmax = Math.max(...zs), depth = z => (zmax - zmin < 1e-6 ? 1 : (z - zmin) / (zmax - zmin));
        mol.bonds.forEach(([i, j, ord]) => items.push({z: (P[i][2] + P[j][2]) / 2, draw() {
          const x1 = X(P[i]), y1 = Y(P[i]), x2 = X(P[j]), y2 = Y(P[j]), L = Math.hypot(x2 - x1, y2 - y1), nx = L > 2 ? -(y2 - y1) / L : 1, ny = L > 2 ? (x2 - x1) / L : 0;
          const w = Math.max(2, 0.11 * scale), gap = Math.max(3.5, 0.12 * scale), op = (0.55 + 0.45 * depth(this.z)).toFixed(2);
          const offs = ord === 3 ? [-gap, 0, gap] : ord === 2 || ord === 1.5 ? [-gap / 2, gap / 2] : [0];
          offs.forEach((o, k) => el("line", {x1: x1 + nx * o, y1: y1 + ny * o, x2: x2 + nx * o, y2: y2 + ny * o, class: "chem-bond" + (ord === 1.5 && k === 1 ? " chem-bond-arom" : ""), "stroke-width": (ord >= 2 ? w * 0.7 : w).toFixed(1), opacity: op}, g));
        }}));
        mol.lonePairs.forEach(([i, ...d]) => { const dd = matVec(R, d), A = P[i], c = vadd(A, vmul(dd, 0.6)); items.push({z: c[2], draw() {
          const ex = dd[0], ey = dd[1], lxy = Math.hypot(ex, ey), ang = Math.atan2(-ey, ex) / DEG, px = X(c), py = Y(c), rx = 0.5 * scale * Math.max(0.42, lxy), ry = 0.27 * scale;
          el("ellipse", {cx: px.toFixed(1), cy: py.toFixed(1), rx: rx.toFixed(1), ry: ry.toFixed(1), transform: `rotate(${ang.toFixed(1)} ${px.toFixed(1)} ${py.toFixed(1)})`, class: "chem-lp"}, g);
          const t = vadd(A, vmul(dd, 0.78)), qx = X(t), qy = Y(t), ux = lxy > 0.05 ? -ey / lxy : 1, uy = lxy > 0.05 ? -ex / lxy : 0, s = 0.08 * scale;
          [-1, 1].forEach(k => el("circle", {cx: (qx + ux * s * k).toFixed(1), cy: (qy + uy * s * k).toFixed(1), r: Math.max(1.6, 0.04 * scale).toFixed(1), class: "chem-lp-e"}, g));
        }}); });
        mol.atoms.forEach((a, i) => items.push({z: P[i][2], draw() {
          const e = ELEM[a[0]] || {c: "#c080c0", r: 0.4}, rr = Math.max(5, e.r * scale * pf(P[i][2])), x = X(P[i]), y = Y(P[i]);
          el("circle", {cx: x.toFixed(1), cy: y.toFixed(1), r: rr.toFixed(1), fill: e.c, class: "chem-atom"}, g);
          el("circle", {cx: (x - rr * 0.32).toFixed(1), cy: (y - rr * 0.34).toFixed(1), r: (rr * 0.38).toFixed(1), class: "chem-shine"}, g);
          const sh = 0.5 * (1 - depth(P[i][2])); if (sh > 0.01) el("circle", {cx: x.toFixed(1), cy: y.toFixed(1), r: rr.toFixed(1), class: "chem-shade", "fill-opacity": sh.toFixed(2)}, g);
          const t = el("text", {x: x.toFixed(1), y: (y + Math.min(15, Math.max(8, rr * 0.75)) * 0.36).toFixed(1), "text-anchor": "middle", class: "chem-atom-l " + (e.dark ? "chem-on-dark" : "chem-on-light"), "font-size": Math.min(15, Math.max(8, rr * 0.75)).toFixed(1)}, g);
          t.textContent = a[0];
        }}));
        items.sort((p, q) => p.z - q.z).forEach(it => it.draw());
      }
      function text() {
        const rows = [["Molecule", info.name + (info.formula ? ` (${info.formula})` : "")]];
        if (info.axe) rows.push(["VSEPR class", `${info.axe} (A = central atom, X = bonded atoms, E = lone pairs)`]);
        if (info.eg) rows.push(["Electron-domain geometry", info.eg]);
        if (info.shape) rows.push(["Molecular shape", info.shape]);
        if (info.ideal) rows.push(["Ideal bond angle", info.ideal]);
        if (showAngles) { const A = bondAngles(mol); const s = A.slice(0, 10).map(q => `${q.label} ${q.deg.toFixed(1)}°${q.count > 1 ? " ×" + q.count : ""}`).join("; "); rows.push(["Bond angles in this model", s || "none (fewer than two bonds on any atom)"]); }
        ro(rows);
        note.textContent = (info.note ? info.note + " " : "") + (mol.lonePairs.length ? "Translucent lobes are lone pairs: they take up more room than bonding pairs and squeeze the bond angles." : "Double bonds are drawn as two lines, triple as three, aromatic as one solid and one dashed line.");
      }
      // controls
      if (b.selector) {
        const opts = PRESETS.map(p => ({value: p.id, text: p.axe ? `${p.axe}: ${p.formula} (${p.shape})` : `${p.name} (${p.formula})`}));
        choice(ctrl, "Molecule", opts, (findPreset(b.preset || "AX4") || PRESETS[3]).id, v => { load({preset: v}); });
      }
      let spin = animator(dt => { R = matMul(rotY(0.7 * dt), R); draw(); });
      toggle(ctrl, "Auto-spin", !!b.spin, on => (on ? spin.start() : spin.stop()));
      toggle(ctrl, "Show bond angles", showAngles, on => { showAngles = on; text(); });
      button(ctrl, "↺ Reset view", () => { R = matMul(rotX(16 * DEG), rotY(-28 * DEG)); draw(); }, true);
      let last = null;
      dragOn(svg, svg, VW, VH, p => { if (!last) { last = p; return; } const dx = p[0] - last[0], dy = p[1] - last[1]; last = p; R = matMul(rotX(dy * 0.012), matMul(rotY(dx * 0.012), R)); draw(); }, p => { last = p; }, () => { last = null; });
      load(b);
      if (b.spin) spin.start();
    });
  }

  /* ================= widget: particles ================= */
  function particlesWidget(stage, b) {
    guard(stage, "particles", checkParticles, b, () => {
      const mode = b.mode || "gas", wrap = h("div", "sim chem-part", stage), views = h("div", "sim-views", wrap);
      let sim = new Particles(b);
      const k = mode === "gas" ? 2.6 : Math.min(2.6, 520 / sim.W), VW = 560, VH = Math.round(sim.H * k + 20), ox = (VW - (mode === "gas" ? 200 : sim.W) * k) / 2, oy = 10;
      const svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg", role: "img", "aria-label": `Particle simulation (${mode})`}, views);
      const SX = x => ox + x * k, SY = y => oy + (sim.H - y) * k;
      const gBox = el("g", {}, svg), gTrail = el("path", {class: "sim-trail sim-c3"}, svg), gP = el("g", {}, svg);
      const plot = el("svg", {viewBox: "0 0 560 230", class: "sim-svg sim-plot", role: "img", "aria-label": "Live graph"}, views);
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap);
      let nodes = [];
      function drawBox() {
        gBox.textContent = ""; const W = sim.W, H = sim.H;
        el("rect", {x: SX(0), y: SY(H), width: W * k, height: H * k, class: "chem-box"}, gBox);
        if (mode === "gas") el("rect", {x: SX(W) - 3, y: SY(H) - 6, width: 6, height: H * k + 12, class: "chem-piston"}, gBox);
        if (sim.wall) {
          const xw = SX(W / 2);
          if (sim.wall === "solid") el("line", {x1: xw, x2: xw, y1: SY(H), y2: SY(0), class: "chem-wall"}, gBox);
          else { const n = sim.p.pores, pw = sim.p.poreWidth; let yPrev = 0; for (let q = 0; q < n; q++) { const yc = H * (q + 0.5) / n; el("line", {x1: xw, x2: xw, y1: SY(yPrev), y2: SY(yc - pw / 2), class: "chem-wall chem-membrane"}, gBox); yPrev = yc + pw / 2; } el("line", {x1: xw, x2: xw, y1: SY(yPrev), y2: SY(H), class: "chem-wall chem-membrane"}, gBox); }
        }
        if (mode === "gas") { const t = el("text", {x: SX(W) + 8, y: SY(H / 2), class: "sim-tick"}, gBox); t.textContent = "piston"; }
      }
      function drawParts() {
        const P = sim.parts;
        while (nodes.length < P.length) nodes.push(el("circle", {}, gP));
        while (nodes.length > P.length) gP.removeChild(nodes.pop());
        P.forEach((q, i) => { const nd = nodes[i]; nd.setAttribute("cx", SX(q.x).toFixed(1)); nd.setAttribute("cy", SY(q.y).toFixed(1)); nd.setAttribute("r", (q.r * k).toFixed(1)); nd.setAttribute("class", "chem-disc " + S.cls(q.sp)); });
        if (sim.big) {
          if (!bigNode) bigNode = el("circle", {class: "chem-disc chem-big sim-c3"}, svg);
          bigNode.setAttribute("cx", SX(sim.big.x).toFixed(1)); bigNode.setAttribute("cy", SY(sim.big.y).toFixed(1)); bigNode.setAttribute("r", (sim.big.r * k).toFixed(1));
          gTrail.setAttribute("d", sim.trail.filter((_, i) => i % 3 === 0 || i === sim.trail.length - 1).map((p, i) => (i ? "L" : "M") + SX(p[0]).toFixed(1) + " " + SY(p[1]).toFixed(1)).join(""));
        }
      }
      let bigNode = null, frameNo = 0;
      function drawPlotNow() {
        const H = sim.history, tmax = Math.max(10, sim.t);
        if (mode === "gas") {
          const T = sim.p.T, vmax = 4 * Math.sqrt(T), hist = sim.histogram(), mbPts = []; for (let i = 0; i <= 80; i++) { const v = vmax * i / 80; mbPts.push([v, mb2d(v, T)]); }
          const ymax = 1.25 * Math.max(mb2d(Math.sqrt(T), T), ...hist.map(p => p[1]));
          drawPlot(plot, 560, 230, [0, vmax, 0, ymax], {title: "Speed distribution: simulation vs 2D Maxwell–Boltzmann", xlabel: "speed v (reduced units)", ylabel: "probability density"},
            [{pts: hist, bars: true, bw: vmax / 24, color: 0, label: "simulation (recent average)"}, {pts: mbPts, color: 1, label: "f(v) = (mv/kT)·e^(−mv²/2kT)"}]);
        } else if (mode === "diffusion") {
          const n = Math.max(1, sim.n), semi = sim.p.membrane === "semi";
          const series = semi ? [{pts: H.map(r => [r.t, r.L]), color: 0, label: "particles on the left"}, {pts: H.map(r => [r.t, r.R]), color: 1, label: "particles on the right"}]
            : [{pts: H.map(r => [r.t, r.AL]), color: 0, label: "red-team (A) on the left"}, {pts: H.map(r => [r.t, r.AR]), color: 0, dash: true, label: "A on the right"}, {pts: H.map(r => [r.t, r.BR]), color: 1, label: "B on the right"}, {pts: H.map(r => [r.t, r.BL]), color: 1, dash: true, label: "B on the left"}];
          drawPlot(plot, 560, 230, [0, tmax, 0, semi ? n : n / 2 + 2], {title: semi ? "Total particles on each side of the membrane" : "Where each colour is", xlabel: "time (reduced units)", ylabel: "number"}, series);
        } else if (mode === "reaction") {
          drawPlot(plot, 560, 230, [0, tmax, 0, sim.n / 2 + 2], {title: "A + B ⇌ C: counts over time", xlabel: "time (reduced units)", ylabel: "number of particles"},
            [{pts: H.map(r => [r.t, r.A]), color: 0, label: "A"}, {pts: H.map(r => [r.t, r.B]), color: 1, label: "B"}, {pts: H.map(r => [r.t, r.C]), color: 2, label: "C"}]);
        } else {
          const ymax = Math.max(10, ...H.map(r => r.d2 || 0)) * 1.1;
          drawPlot(plot, 560, 230, [0, tmax, 0, ymax], {title: "Big particle: squared distance from its start", xlabel: "time (reduced units)", ylabel: "|Δr|²"}, [{pts: H.map(r => [r.t, r.d2 || 0]), color: 3, label: "|Δr|² (one random walk)"}]);
        }
      }
      function text() {
        const c = sim.counts(), T = sim.p.T, rows = [];
        if (mode === "gas") {
          const P = sim.pressure(), A = sim.area(), N = sim.parts.length, Pid = N * T / A, sig = 2 * sim.r, Zv = 1 + Math.PI * sig * sig * N / (2 * A);
          rows.push(["N", N], ["T set", fx(T, 2)], ["T from ⟨KE⟩", fx(sim.tempNow(), 2)], ["Area available to centres A", fx(A, 0)]);
          rows.push(["Measured P (wall impulses)", P.time > 2 ? fx(P.all, 4) : "measuring…"], ["Ideal P = NkT/A", fx(Pid, 4)], ["Z = PA/NkT", P.time > 2 ? fx(P.all / Pid, 3) : "–"], ["Hard-disc estimate Z ≈ 1 + πσ²N/2A", fx(Zv, 3)]);
          rows.push(["Mean speed", fx(sim.meanSpeed(), 3)], ["Theory √(πkT/2m)", fx(Math.sqrt(Math.PI * T / 2), 3)]);
          note.textContent = "Reduced units: k_B = 1, m = 1, lengths in box units (box height 100). In 2D, pressure is force per unit length and ⟨½mv²⟩ = kT. " + (sim.p.start !== "mb" ? "Every disc starts with the same speed; collisions spread the speeds into the Maxwell–Boltzmann shape." : "");
        } else if (mode === "diffusion") {
          const semi = sim.p.membrane === "semi";
          if (semi) {
            const P = sim.pressure(), Ar = (sim.W / 2 - 2 * sim.r) * (sim.H - 2 * sim.r), nB = c.BR / Ar;
            rows.push(["Left: solvent", c.AL], ["Right: solvent + solute", `${c.AR} + ${c.BR}`], ["P left wall", P.time > 2 ? fx(P.left, 4) : "measuring…"], ["P right wall", P.time > 2 ? fx(P.right, 4) : "measuring…"], ["Measured ΔP", P.time > 2 ? fx(P.right - P.left, 4) : "–"], ["van 't Hoff Π = n_solute·kT", fx(nB * T, 4)]);
            note.textContent = sim.wall === "solid" ? "Both sides start with the same total number of particles. Open the pores: only the solvent (colour A) fits through, so solvent moves into the solution side (osmosis) until solvent concentration is equal on both sides; the solution side then pushes harder on its wall by about the osmotic pressure Π = n_solute kT (reduced units, k_B = 1)." : "Solvent particles cross through the pores; solute particles bounce off the membrane. Watch the right side gain particles and its wall pressure rise.";
          } else {
            rows.push(["A left / right", `${c.AL} / ${c.AR}`], ["B left / right", `${c.BL} / ${c.BR}`], ["Time", fx(sim.t, 1)]);
            note.textContent = sim.wall ? "Remove the wall and watch the two colours mix. No force pushes them: random collisions alone spread each colour until it fills the box evenly (entropy increases)." : "Each colour drifts down its own concentration gradient until both halves hold equal numbers on average; the fluctuations that remain shrink like 1/√N.";
          }
        } else if (mode === "reaction") {
          const fr = sim.stats.abColl ? sim.stats.react / sim.stats.abColl : NaN;
          rows.push(["A", c.A], ["B", c.B], ["C", c.C], ["Reacting fraction of A–B collisions", sim.stats.abColl ? `${fx(fr, 3)} (${sim.stats.react}/${sim.stats.abColl})` : "–"], ["Theory e^(−Ea/kT)", fx(Math.exp(-sim.p.Ea / T), 3)]);
          if (sim.p.reversible) rows.push(["Q = N_C·A/(N_A·N_B), time average", sim.stats.qN ? fx(sim.stats.qSum / sim.stats.qN, 3) : "–"]);
          note.textContent = "A collision reacts when the kinetic energy of approach along the line of centres, ½μv_n², is at least Ea. In 2D that fraction of collisions is exactly e^(−Ea/kT) (Arrhenius factor). A heat bath keeps T fixed. " + (sim.p.reversible ? "C splits back into A + B at a first-order rate k_b, so the counts level off at equilibrium where forward and backward rates are equal." : "Reduced units: k_B = 1, m = 1.");
        } else {
          const kb = sim.stats.keN ? sim.stats.keBig / sim.stats.keN : NaN, ks = sim.stats.keN ? sim.stats.keSmall / sim.stats.keN : NaN;
          rows.push(["⟨½MV²⟩ big particle", fx(kb, 3)], ["⟨½mv²⟩ small particles", fx(ks, 3)], ["kT", fx(T, 3)], ["Big/small mass ratio", fx(sim.big.m, 0)], ["Time", fx(sim.t, 1)]);
          note.textContent = "Equipartition: the heavy particle gets the same average kinetic energy (kT in 2D) as each small one, so it moves √(M/m) times slower. Its jittery path is a random walk: |Δr|² grows on average linearly with time (Brownian motion). Reduced units: k_B = 1, m = 1.";
        }
        ro(rows);
      }
      function redraw(full) { drawParts(); if (full || frameNo % 6 === 0) { drawPlotNow(); text(); } }
      const anim = animator(() => { sim.advance(8); frameNo++; redraw(false); });
      const btns = h("div", "sim-btns", ctrl), playB = button(btns, "▶ Play", () => { if (anim.on) pause(); else { anim.start(); playB.textContent = "❚❚ Pause"; } });
      function pause() { anim.stop(); playB.textContent = "▶ Play"; }
      let wallB = null;
      button(btns, "↺ Reset", () => { pause(); const W = sim.W, T = sim.p.T, extra = {}; if (mode === "reaction") { extra.Ea = sim.p.Ea; extra.kb = sim.p.kb; } sim = new Particles(Object.assign({}, b, {n: nSel, params: Object.assign({}, b.params || {}, {W, T}, extra)})); if (bigNode) { bigNode.remove(); bigNode = null; } if (wallB) wallB.textContent = sim.p.membrane === "semi" ? "Open the membrane pores" : "Remove the wall"; drawBox(); redraw(true); }, true);
      if (mode === "diffusion") wallB = button(btns, sim.p.membrane === "semi" ? "Open the membrane pores" : "Remove the wall", () => { if (sim.wall === "solid") { sim.openWall(); wallB.textContent = sim.p.membrane === "semi" ? "Pores open" : "Wall removed"; drawBox(); redraw(true); if (!anim.on) { anim.start(); playB.textContent = "❚❚ Pause"; } } });
      let nSel = sim.n;
      slider(ctrl, "Temperature T", {min: 0.2, max: 4, step: 0.05, value: sim.p.T, show: v => fx(v, 2)}, v => { sim.setT(v); redraw(true); });
      if (mode === "gas") {
        slider(ctrl, "Volume (box width)", {min: 50, max: 200, step: 1, value: sim.W, show: v => fx(v, 0)}, v => { sim.setW(v); drawBox(); redraw(true); });
        slider(ctrl, "Number N", {min: 10, max: 200, step: 1, value: sim.n, show: v => fx(v, 0)}, v => { nSel = v; sim = new Particles(Object.assign({}, b, {n: v, params: Object.assign({}, b.params || {}, {W: sim.W, T: sim.p.T})})); redraw(true); });
      }
      if (mode === "reaction") {
        slider(ctrl, "Activation energy Ea", {min: 0, max: 6, step: 0.1, value: sim.p.Ea, show: v => fx(v, 1)}, v => { sim.p.Ea = v; sim.clearAverages(); redraw(true); });
        if (sim.p.reversible) slider(ctrl, "Back rate k_b (C → A + B)", {min: 0, max: 0.2, step: 0.005, value: sim.p.kb, show: v => fx(v, 3)}, v => { sim.p.kb = v; sim.clearAverages(); redraw(true); });
      }
      if (mode === "brownian") slider(ctrl, "Mass of big particle M", {min: 10, max: 400, step: 10, value: sim.p.M, show: v => fx(v, 0)}, v => { sim.p.M = v; sim.big.m = v; sim.clearAverages(); redraw(true); });
      drawBox(); redraw(true);
    });
  }

  /* ================= widget: aufbau ================= */
  function aufbauWidget(stage, b) {
    guard(stage, "aufbau", checkAufbau, b, () => {
      const wrap = h("div", "sim chem-auf", stage);
      let Z = b.z ?? 26, q = b.charge ?? 0, animN = null;
      const head = h("div", "chem-auf-head", wrap), big = h("div", "chem-auf-sym", head), sub1 = h("div", "chem-auf-cfg", head);
      const VW = 560, rowH = 27, VH = SUBSHELLS.length * rowH + 34;
      const svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg", role: "img", "aria-label": "Orbital box diagram, filling order from bottom to top"}, wrap);
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap);
      const zS = slider(ctrl, "Atomic number Z", {min: 1, max: 54, step: 1, value: Z, show: v => `${v} (${SYM[v - 1]})`}, v => { Z = v; fixCharge(); stopAnim(); draw(); });
      const qS = slider(ctrl, "Ion charge", {min: -3, max: 8, step: 1, value: q, show: v => (v > 0 ? "+" + v : v < 0 ? "−" + -v : "0")}, v => { q = v; fixCharge(); stopAnim(); draw(); });
      function fixCharge() { if (Z - q < 0) { q = Z; qS.set(q); } if (Z - q > 54) { q = Z - 54; qS.set(q); } }
      const btns = h("div", "sim-btns", ctrl);
      let acc = 0;
      const anim = animator(dt => { acc += dt * 5; while (acc >= 1) { acc -= 1; animN++; } const ne = Z - q; if (animN >= ne) { animN = null; draw(); stepB.textContent = "▶ Fill step by step"; return false; } draw(); });
      const stepB = button(btns, "▶ Fill step by step", () => { if (anim.on) { stopAnim(); draw(); } else { animN = 0; acc = 0; stepB.textContent = "❚❚ Stop"; anim.start(); draw(); } });
      function stopAnim() { anim.stop(); animN = null; stepB.textContent = "▶ Fill step by step"; }
      function draw() {
        const A = aufbau(Z, q), occ = animN !== null ? madelungFill(animN) : A.occ;
        big.textContent = A.label; sub1.textContent = animN !== null ? `Filling: ${animN} of ${A.ne} electrons — ${configString(occ)}` : A.short;
        svg.textContent = "";
        el("text", {x: 14, y: 16, class: "sim-tick"}, svg).textContent = "↑ higher energy (aufbau filling order)";
        const shown = SUBSHELLS.filter((s, i) => i <= Math.max(...SUBSHELLS.map((x, j) => (occ[x.key] > 0 ? j : 0)), 0) + 1 || i === 0);
        let lastKey = null; if (animN !== null) { SUBSHELLS.forEach(s => { if (occ[s.key] > 0) lastKey = s.key; }); } else if (!q) lastKey = A.place.last;
        shown.forEach((s, i) => {
          const y = VH - 14 - (i + 1) * rowH, x0 = 120, bw = 30, e = occ[s.key] || 0, k = s.cap / 2;
          if (s.key === lastKey) el("rect", {x: 8, y: y - 2, width: x0 + 7 * bw + 30, height: rowH - 2, rx: 6, class: "sim-hl"}, svg);
          el("text", {x: 70, y: y + 17, class: "chem-auf-lab", "text-anchor": "end"}, svg).textContent = s.key;
          el("text", {x: 96, y: y + 17, class: "sim-tick", "text-anchor": "middle"}, svg).textContent = `${e}/${s.cap}`;
          for (let j = 0; j < k; j++) {
            const bx = x0 + j * bw; el("rect", {x: bx, y, width: bw - 2, height: rowH - 4, class: "chem-box-orb"}, svg);
            const up = j < Math.min(e, k), dn = j < e - k;
            if (up) el("path", {d: arrow(bx + 9, y + 3, y + rowH - 7, true), class: "chem-e chem-up"}, svg);
            if (dn) el("path", {d: arrow(bx + 19, y + 3, y + rowH - 7, false), class: "chem-e chem-dn"}, svg);
          }
          if (s.key === lastKey) el("text", {x: x0 + k * bw + 10, y: y + 17, class: "sim-tick"}, svg).textContent = animN !== null ? "← filling now" : "← last subshell filled (sets the block)";
        });
        const rows = [["Element", `${A.name} (${A.symbol}), Z = ${A.Z}`], ["Electrons", A.ne], ["Full configuration", A.full], ["Noble-gas shorthand", A.short], ["Written in filling order", A.filling],
          ["Unpaired electrons", `${A.unpaired} (${A.magnetic}${A.unpaired ? `, spin-only μ = √(n(n+2)) = ${fx(A.muSpin, 2)} BM` : ""})`],
          ["Period / block / group (of the element)", `${A.place.period} / ${A.place.block}-block / ${A.place.group}`]];
        ro(rows);
        let msg = "Arrows: Hund's rule puts one electron in each orbital of a subshell (parallel spins) before any pairing; a box holds at most two electrons of opposite spin (Pauli). Configurations are written in order of n (3d before 4s).";
        if (A.exception) msg = `Exception: aufbau predicts ${configString(madelungFill(Z))}, but the real ground state is ${A.short}. ${Z === 46 ? "Palladium moves both 5s electrons into 4d to fill it completely." : "One s electron moves into the d subshell, giving a half-filled or filled d subshell with lower total energy."} ` + msg;
        if (q > 0 && A.place.block === "d") msg = `Transition-metal cation: electrons leave the ${A.place.period}s orbital before the ${A.place.period - 1}d orbitals, because once the ion forms the (n−1)d level lies below ns. ` + msg;
        if (A.ne === 0) msg = "No electrons left: H⁺ is a bare proton.";
        if (A.isoelectronic) msg = `${A.label} has ${A.ne} electrons: isoelectronic with ${A.isoelectronic}. ` + msg;
        note.textContent = msg;
      }
      const arrow = (x, y1, y2, up) => (up ? `M${x} ${y2}L${x} ${y1}M${x} ${y1}L${x - 4} ${y1 + 6}M${x} ${y1}L${x + 4} ${y1 + 6}` : `M${x} ${y1}L${x} ${y2}M${x} ${y2}L${x - 4} ${y2 - 6}M${x} ${y2}L${x + 4} ${y2 - 6}`);
      draw();
    });
  }

  /* ================= widget: titration ================= */
  function titrationWidget(stage, b) {
    guard(stage, "titration", checkTitration, b, () => {
      const wrap = h("div", "sim chem-tit", stage), cfg = Object.assign({analyte: "acid", Ca: 0.1, Va: 25, Cb: 0.1, Vmax: 50}, b);
      cfg.pKa = Array.isArray(b.pKa) ? b.pKa.slice() : (b.analyte === "base" && Array.isArray(b.pKb) ? b.pKb.map(x => 14 - x) : []); delete cfg.pKb;
      let M = titrationModel(cfg), V = Math.min(cfg.Vmax, M.eqV[0] / 2), curve = M.curve();
      const VW = 560, VH = 330, svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg", role: "img", "aria-label": "Titration curve: pH against volume added. Drag to move the marker."}, wrap);
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap), uid = "chemind" + (++UID);
      let F = null;
      function draw() {
        F = drawPlot(svg, VW, VH, [0, cfg.Vmax, 0, 14], {title: `${M.strong ? "Strong" : "Weak"} ${cfg.analyte}${M.n > 1 ? ` (${M.n} pKa values)` : ""} titrated with ${M.titrant}`, xlabel: `Volume of ${M.titrant} added / mL`, ylabel: "pH"},
          [{pts: curve, color: 0}], {under(s, Fr) {
            if (cfg.indicators) {
              const defs = el("defs", {}, s);
              INDICATORS.forEach((ind, i) => {
                const gr = el("linearGradient", {id: uid + i, x1: 0, y1: 1, x2: 0, y2: 0}, defs);
                el("stop", {offset: "0", "stop-color": ind.c0 || ind.c1, "stop-opacity": ind.c0 ? 0.35 : 0}, gr); el("stop", {offset: "1", "stop-color": ind.c1, "stop-opacity": 0.35}, gr);
                el("rect", {x: Fr.X(0), y: Fr.Y(ind.hi), width: Fr.X(cfg.Vmax) - Fr.X(0), height: Fr.Y(ind.lo) - Fr.Y(ind.hi), fill: `url(#${uid + i})`}, s);
                el("text", {x: Fr.X(cfg.Vmax) - 6, y: Fr.Y((ind.lo + ind.hi) / 2) + 4, class: "sim-tick", "text-anchor": "end"}, s).textContent = `${ind.name} ${ind.lo}–${ind.hi}`;
              });
            }
            M.eqV.forEach((v, i) => { if (v > cfg.Vmax) return; el("line", {x1: Fr.X(v), x2: Fr.X(v), y1: Fr.Y(0), y2: Fr.Y(14), class: "chem-guide"}, s); });
          }, over(s, Fr) {
            M.eqV.forEach((v, i) => { if (v > cfg.Vmax) return; const p = M.pH(v); el("circle", {cx: Fr.X(v), cy: Fr.Y(p), r: 5, class: "chem-eq"}, s); el("text", {x: Fr.X(v) + 7, y: Fr.Y(p) + (p > 7 ? 16 : -8), class: "chem-tlab"}, s).textContent = `eq${M.eqV.length > 1 ? i + 1 : ""}: pH ${fx(p, 2)}`; });
            M.halfV.forEach(hv => { if (hv.V > cfg.Vmax) return; const p = M.pH(hv.V), X = Fr.X(hv.V), Y = Fr.Y(p); el("path", {d: `M${X} ${Y - 6}L${X + 6} ${Y}L${X} ${Y + 6}L${X - 6} ${Y}Z`, class: "chem-half"}, s); el("text", {x: X + 8, y: Y + 16, class: "chem-tlab"}, s).textContent = `½eq: pH ≈ pKa ${fx(hv.pKa, 2)}`; });
            const p = M.pH(V); el("line", {x1: Fr.X(V), x2: Fr.X(V), y1: Fr.Y(0), y2: Fr.Y(14), class: "chem-marker"}, s);
            const hd = el("circle", {cx: Fr.X(V), cy: Fr.Y(p), r: 8, class: "chem-handle"}, s); hd.setAttribute("aria-label", "Volume marker");
          }});
        text();
      }
      function text() {
        const p = M.pH(V), a = M.alphas(V), rows = [["Volume added", `${fx(V, 2)} mL`], ["pH", fx(p, 2)]];
        if (!M.strong) rows.push(["Species fractions α", M.species.map((s, i) => `${s} ${fx(a[i], 3)}`).join(", ")]);
        rows.push(["Equivalence", M.eqV.map(v => `${fx(v, 2)} mL (pH ${fx(M.pH(v), 2)})`).join("; ")]);
        if (cfg.indicators) rows.push(["Indicators here", INDICATORS.map(ind => `${ind.name}: ${indicatorColour(ind, p)}`).join("; ")]);
        ro(rows);
        note.textContent = M.region(V) + `. Exact pH from the charge balance (with water autoionisation, Kw = 1.0 × 10⁻¹⁴, activities ≈ concentrations), analyte ${fx(cfg.Ca, 3)} M × ${fx(cfg.Va, 1)} mL, titrant ${fx(cfg.Cb, 3)} M.` + (M.eqV.some(v => v > cfg.Vmax) ? " Some equivalence points lie beyond the plotted volume." : "");
      }
      function rebuild() { M = titrationModel(cfg); curve = M.curve(); draw(); }
      // drag anywhere on the plot to move the volume marker
      dragOn(svg, svg, VW, VH, pt => { if (!F) return; V = clamp(F.inv(pt[0], pt[1])[0], 0, cfg.Vmax); vS.set(V); draw(); }, pt => { if (!F) return; V = clamp(F.inv(pt[0], pt[1])[0], 0, cfg.Vmax); vS.set(V); draw(); });
      const vS = slider(ctrl, `Volume of ${M.titrant}`, {min: 0, max: cfg.Vmax, step: Math.max(0.01, cfg.Vmax / 1000), value: V, unit: "mL", show: v => fx(v, 2)}, v => { V = v; draw(); });
      slider(ctrl, "Analyte conc. Cₐ", {min: 0.001, max: 0.5, step: 0.001, value: cfg.Ca, unit: "M", show: v => fx(v, 3)}, v => { cfg.Ca = v; rebuild(); });
      slider(ctrl, `Titrant conc. (${M.titrant})`, {min: 0.01, max: 0.5, step: 0.001, value: cfg.Cb, unit: "M", show: v => fx(v, 3)}, v => { cfg.Cb = v; rebuild(); });
      cfg.pKa.slice().sort((x, y) => x - y).forEach((pk, i) => { cfg.pKa[i] = pk; slider(ctrl, `pKa${cfg.pKa.length > 1 ? i + 1 : ""}${cfg.analyte === "base" ? " (of BH⁺)" : ""}`, {min: 0, max: 14, step: 0.01, value: pk, show: v => fx(v, 2)}, v => { cfg.pKa[i] = v; rebuild(); }); });
      draw();
    });
  }

  /* ================= widget: lens / mirror ================= */
  function lensWidget(stage, b) {
    guard(stage, "lens", checkLens, b, () => {
      const wrap = h("div", "sim chem-lens", stage), mirror = b.element === "mirror";
      let f = b.f ?? 10, u = b.u ?? 25, hh = b.h ?? 4;
      const L = Math.max(3 * Math.abs(f), 1.4 * u, 20), VW = 560, VH = 320, box = [-L, L, -L * (VH - 20) / (VW - 20), L * (VH - 20) / (VW - 20)];
      const svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg", role: "img", "aria-label": (mirror ? "Mirror" : "Lens") + " ray diagram. Drag the object arrow."}, wrap);
      const F = S.Frame(svg, box, VW, VH, [10, 10, 10, 10], true), gStatic = el("g", {}, svg), gDyn = el("g", {}, svg);
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap);
      const fmax = Math.round(L * 0.66);
      const arrowPath = (x, y0, y1) => { const X = F.X(x), Y0 = F.Y(y0), Y1 = F.Y(y1), s = Y1 < Y0 ? 1 : -1; return `M${X} ${Y0}L${X} ${Y1}M${X} ${Y1}L${X - 5} ${Y1 + 9 * s}M${X} ${Y1}L${X + 5} ${Y1 + 9 * s}`; };
      function draw() {
        gStatic.textContent = ""; gDyn.textContent = "";
        el("line", {x1: F.X(box[0]), x2: F.X(box[1]), y1: F.Y(0), y2: F.Y(0), class: "sim-axis"}, gStatic);
        const yT = box[3] * 0.85;
        if (mirror) {
          const Rm = 2 * Math.abs(f) * F.sx, ht = yT * F.sy, X0 = F.X(0), Y0 = F.Y(0), sag = Math.min(14, (ht * ht) / (2 * Math.max(Rm, ht + 1)));
          const xs = f > 0 ? X0 + sag : X0 - sag;
          el("path", {d: `M${xs} ${Y0 - ht}Q${2 * X0 - xs} ${Y0} ${xs} ${Y0 + ht}`, class: "chem-optic"}, gStatic);
          for (let k = -6; k <= 6; k++) { const yy = Y0 + k * ht / 7, xx = xs + (X0 - xs) * (1 - (k / 7) ** 2) * 2 - (X0 - xs); el("line", {x1: xx + 1, y1: yy, x2: xx + 8, y2: yy - 6, class: "chem-hatch"}, gStatic); }
        } else {
          const X0 = F.X(0), y1 = F.Y(yT), y2 = F.Y(-yT), s = f > 0 ? 1 : -1;
          el("path", {d: `M${X0} ${y1}L${X0} ${y2}M${X0} ${y1}L${X0 - 7} ${y1 + 9 * s}M${X0} ${y1}L${X0 + 7} ${y1 + 9 * s}M${X0} ${y2}L${X0 - 7} ${y2 - 9 * s}M${X0} ${y2}L${X0 + 7} ${y2 - 9 * s}`, class: "chem-optic"}, gStatic);
        }
        const pts = mirror ? [[-f, "F"], [-2 * f, "C (2F)"]] : [[-f, "F"], [f, "F′"], [-2 * f, "2F"], [2 * f, "2F′"]];
        pts.forEach(([x, lab]) => { if (x < box[0] || x > box[1]) return; el("circle", {cx: F.X(x), cy: F.Y(0), r: 3.5, class: "chem-fpt"}, gStatic); el("text", {x: F.X(x), y: F.Y(0) + 16, class: "chem-tlab", "text-anchor": "middle"}, gStatic).textContent = lab; });
        const R = opticsRays(mirror ? "mirror" : "lens", f, u, hh, box[0], box[1]);
        R.segs.forEach(sg => el("line", {x1: F.X(sg.x1).toFixed(1), y1: F.Y(sg.y1).toFixed(1), x2: F.X(sg.x2).toFixed(1), y2: F.Y(sg.y2).toFixed(1), class: `chem-ray ${S.cls(sg.ray + 2)}${sg.kind !== "real" ? " sim-dash chem-virtual" : ""}`}, gDyn));
        el("path", {d: arrowPath(-u, 0, hh), class: "chem-obj sim-c0"}, gDyn);
        el("text", {x: F.X(-u), y: F.Y(hh) + (hh > 0 ? -8 : 18), class: "chem-tlab", "text-anchor": "middle"}, gDyn).textContent = "object";
        if (!R.o.infinite && Math.abs(R.imgY) < 1e6) { el("path", {d: arrowPath(R.imgX, 0, R.imgY), class: `chem-obj sim-c1${R.o.real ? "" : " sim-dash"}`}, gDyn); el("text", {x: F.X(R.imgX), y: clamp(F.Y(R.imgY) + (R.imgY > 0 ? -8 : 18), 12, VH - 4), class: "chem-tlab", "text-anchor": "middle"}, gDyn).textContent = R.o.real ? "real image" : "virtual image"; }
        handle = el("circle", {cx: F.X(-u), cy: F.Y(hh), r: 10, class: "chem-handle"}, gDyn); handle.setAttribute("aria-label", "Object (drag)");
        text(R.o);
      }
      let handle = null;
      function text(o) {
        const rows = [["f", `${fx(f, 2)} (${f > 0 ? (mirror ? "concave" : "converging") : (mirror ? "convex" : "diverging")})`], ["Object distance u", fx(u, 2)]];
        if (o.infinite) rows.push(["Image", "at infinity: the rays leave parallel (object at the focal point)"]);
        else rows.push(["Image distance v", fx(o.v, 2)], ["Magnification m = −v/u", fx(o.m, 3)], ["Image height", fx(o.hi, 2)], ["Nature", `${o.real ? "real" : "virtual"}, ${o.upright ? "upright" : "inverted"}, ${o.magnified ? "magnified" : Math.abs(Math.abs(o.m) - 1) < 1e-9 ? "same size" : "diminished"}`]);
        ro(rows);
        note.textContent = `Sign convention: real-is-positive. u and v are positive for real objects and images, negative for virtual ones; f > 0 for a ${mirror ? "concave mirror" : "converging lens"}, f < 0 for a ${mirror ? "convex mirror" : "diverging lens"}. 1/u + 1/v = 1/f. Solid lines are real rays; dashed lines are construction lines or backward extensions to a virtual image.` + (mirror ? " Paraxial model: rays reflect at the mirror's plane, radius of curvature R = 2f." : " Thin lens: rays bend at the lens plane.");
      }
      dragOn(svg, svg, VW, VH, pt => { const [x, y] = F.inv(pt[0], pt[1]); u = clamp(-x, 0.5, L * 0.98); hh = clamp(y, box[2] * 0.9, box[3] * 0.9); if (Math.abs(hh) < 0.3) hh = hh < 0 ? -0.3 : 0.3; uS.set(u); draw(); });
      slider(ctrl, `Focal length f${mirror ? " (− = convex)" : " (− = diverging)"}`, {min: -fmax, max: fmax, step: 0.5, value: f, show: v => fx(v, 1)}, v => { f = Math.abs(v) < 0.5 ? (v < 0 ? -0.5 : 0.5) : v; draw(); });
      const uS = slider(ctrl, "Object distance u", {min: 0.5, max: Math.round(L * 0.98), step: 0.1, value: u, show: v => fx(v, 1)}, v => { u = v; draw(); });
      draw();
    });
  }

  /* ================= widget: field ================= */
  function fieldWidget(stage, b) {
    guard(stage, "field", checkField, b, () => {
      const wrap = h("div", "sim chem-field", stage), VW = 560, VH = 380, box = FIELD_BOX;
      const Q = (b.charges || DEFAULT_CHARGES).map(c => ({q: c.q, x: c.x, y: c.y}));
      const test = {x: (b.test && b.test.x) ?? 0, y: (b.test && b.test.y) ?? 1.5};
      let showLines = b.lines !== false, showEq = b.equipotentials !== false, sel = Q.length ? 0 : -1, pending = false;
      const svg = el("svg", {viewBox: `0 0 ${VW} ${VH}`, class: "sim-svg", role: "img", "aria-label": "Point charges with field lines and equipotentials. Drag the charges and the test point."}, wrap);
      const F = S.Frame(svg, [box[0], box[1], box[2], box[3]], VW, VH, [6, 6, 6, 6], true);
      const gEq = el("g", {}, svg), gL = el("g", {}, svg), gQ = el("g", {}, svg), gT = el("g", {}, svg);
      const ctrl = h("div", "sim-ctrl", wrap), ro = readouts(wrap), note = h("div", "sim-note", wrap);
      note.textContent = "Units: k = 1 (E = kq/r², V = kq/r; point charges with Coulomb's law, drawn in one plane). Field lines start on + charges and end on − charges (or run off to infinity); the number of lines is proportional to |q|. Dashed curves are equipotentials: they cross field lines at right angles.";
      function drawField() {
        gEq.textContent = ""; gL.textContent = "";
        if (showEq) equipotentials(Q, box, potentialLevels(Q)).forEach(c => { if (!c.segs.length) return; el("path", {d: c.segs.map(s => `M${F.X(s[0]).toFixed(1)} ${F.Y(s[1]).toFixed(1)}L${F.X(s[2]).toFixed(1)} ${F.Y(s[3]).toFixed(1)}`).join(""), class: "chem-equi " + (c.level > 0 ? "sim-c1" : c.level < 0 ? "sim-c0" : "sim-c4")}, gEq); });
        if (showLines) fieldLines(Q, box).forEach(ln => {
          const p = ln.pts; el("path", {d: p.map((q, i) => (i ? "L" : "M") + F.X(q[0]).toFixed(1) + " " + F.Y(q[1]).toFixed(1)).join(""), class: "chem-fline"}, gL);
          const m = Math.floor(p.length / 2); if (p.length > 6) { const a = p[m - 1], c = p[m + 1], X = F.X(p[m][0]), Y = F.Y(p[m][1]), dx = F.X(c[0]) - F.X(a[0]), dy = F.Y(c[1]) - F.Y(a[1]), l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l; el("path", {d: `M${X + ux * 5} ${Y + uy * 5}L${X - ux * 4 - uy * 4} ${Y - uy * 4 + ux * 4}L${X - ux * 4 + uy * 4} ${Y - uy * 4 - ux * 4}Z`, class: "chem-farrow"}, gL); }
        });
      }
      let qNodes = [];
      function drawCharges() {
        gQ.textContent = ""; qNodes = [];
        Q.forEach((c, i) => {
          const g = el("g", {class: "chem-q" + (i === sel ? " chem-qsel" : "")}, gQ), X = F.X(c.x), Y = F.Y(c.y);
          el("circle", {cx: X, cy: Y, r: 13, class: c.q > 0 ? "chem-qpos" : c.q < 0 ? "chem-qneg" : "chem-qzero"}, g);
          el("text", {x: X, y: Y + 4.5, "text-anchor": "middle", class: "chem-qlab"}, g).textContent = (c.q > 0 ? "+" : c.q < 0 ? "−" : "") + (Math.abs(c.q) === 1 ? "" : fx(Math.abs(c.q), 1).replace(".0", ""));
          dragOn(g, svg, VW, VH, pt => { const [x, y] = F.inv(pt[0], pt[1]); c.x = clamp(x, box[0] + 0.2, box[1] - 0.2); c.y = clamp(y, box[2] + 0.2, box[3] - 0.2); schedule(); }, () => { sel = i; qSl.set(Q[i].q); schedule(); });
          qNodes.push(g);
        });
      }
      function drawTest() {
        gT.textContent = ""; const f = fieldAt(Q, test.x, test.y), X = F.X(test.x), Y = F.Y(test.y);
        if (Number.isFinite(f.E) && f.E > 0) { const Lw = Math.min(1.6, 0.7 * Math.sqrt(f.E)), ux = f.Ex / f.E, uy = f.Ey / f.E, X2 = F.X(test.x + ux * Lw), Y2 = F.Y(test.y + uy * Lw), dx = X2 - X, dy = Y2 - Y, l = Math.hypot(dx, dy) || 1, a = dx / l, c = dy / l;
          el("path", {d: `M${X} ${Y}L${X2} ${Y2}M${X2} ${Y2}L${X2 - 9 * a + 4.5 * c} ${Y2 - 9 * c - 4.5 * a}M${X2} ${Y2}L${X2 - 9 * a - 4.5 * c} ${Y2 - 9 * c + 4.5 * a}`, class: "chem-earrow"}, gT); }
        const tp = el("circle", {cx: X, cy: Y, r: 7, class: "chem-handle"}, gT); tp.setAttribute("aria-label", "Test point (drag)");
        el("text", {x: X + 10, y: Y - 9, class: "chem-tlab"}, gT).textContent = "P";
        dragOn(tp, svg, VW, VH, pt => { const [x, y] = F.inv(pt[0], pt[1]); test.x = clamp(x, box[0], box[1]); test.y = clamp(y, box[2], box[3]); drawTest(); text(); });
      }
      function text() {
        const f = fieldAt(Q, test.x, test.y), ang = Math.atan2(f.Ey, f.Ex) / DEG;
        ro([["Test point P", `(${fx(test.x, 2)}, ${fx(test.y, 2)})`], ["|E|", fx(f.E, 4)], ["Direction of E", Number.isFinite(ang) ? `${fx(ang, 1)}° from +x` : "–"], ["Eₓ, E_y", `${fx(f.Ex, 4)}, ${fx(f.Ey, 4)}`], ["V", fx(f.V, 4)], ["Charges", Q.map(c => (c.q > 0 ? "+" : "") + fx(c.q, 1)).join(", ") || "none"]]);
      }
      function redraw() { drawField(); drawCharges(); drawTest(); text(); }
      function schedule() { if (pending) return; pending = true; requestAnimationFrame(() => { pending = false; drawField(); drawCharges(); drawTest(); text(); }); }
      const btns = h("div", "sim-btns", ctrl);
      const add = s => { if (Q.length >= 12) return; const c = {q: s, x: clamp((Math.random() - 0.5) * 6, -5, 5), y: clamp((Math.random() - 0.5) * 4, -3.5, 3.5)}; Q.push(c); sel = Q.length - 1; qSl.set(s); redraw(); };
      button(btns, "+ Add positive charge", () => add(1)); button(btns, "− Add negative charge", () => add(-1));
      button(btns, "Remove selected", () => { if (sel >= 0 && sel < Q.length) { Q.splice(sel, 1); sel = Q.length - 1; if (sel >= 0) qSl.set(Q[sel].q); redraw(); } }, true);
      const qSl = slider(ctrl, "Selected charge q", {min: -3, max: 3, step: 0.5, value: sel >= 0 ? Q[sel].q : 1, show: v => (v > 0 ? "+" : "") + fx(v, 1)}, v => { if (sel >= 0 && sel < Q.length) { Q[sel].q = v; redraw(); } });
      toggle(ctrl, "Field lines", showLines, on => { showLines = on; drawField(); });
      toggle(ctrl, "Equipotentials", showEq, on => { showEq = on; drawField(); });
      redraw();
    });
  }

  /* ================= registration and exports ================= */
  const CHEM = {ELEM, PRESETS, findPreset, buildMolecule, bondAngles, hillFormula, zmat, checkMolecule,
    Particles, mb2d, checkParticles,
    SYM, NAMES, SUBSHELLS, EXCEPTIONS, madelungFill, neutralConfig, ionConfig, configString, aufbau, checkAufbau,
    titrationModel, INDICATORS, indicatorColour, checkTitration,
    optics, opticsRays, checkLens,
    fieldAt, fieldLines, equipotentials, potentialLevels, checkField};
  S.chem = CHEM;
  S.checkers = S.checkers || {};
  Object.assign(S.checkers, {molecule: checkMolecule, particles: checkParticles, aufbau: checkAufbau, titration: checkTitration, lens: checkLens, field: checkField});
  if (typeof document !== "undefined" && root.GAIX && root.GAIX.register) {
    root.GAIX.register("molecule", moleculeWidget); root.GAIX.register("particles", particlesWidget); root.GAIX.register("aufbau", aufbauWidget);
    root.GAIX.register("titration", titrationWidget); root.GAIX.register("lens", lensWidget); root.GAIX.register("field", fieldWidget);
  }
  if (typeof module !== "undefined") module.exports = CHEM;
})(typeof window !== "undefined" ? window : globalThis);
