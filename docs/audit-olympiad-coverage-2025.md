# Olympiad coverage check, 2025 papers

Checked 15 December 2026 against the repository at commit a687033.

This audit asks one question: if a student finished every lesson we have today, which ideas from the 2025 international papers would they still never have been taught? Problems are referred to by competition, year and number only. No problem text is copied here.

## How to read the marks

The plan is the 712-topic list in `docs/curriculum-map.md`. Each idea a problem needs is matched to a topic in that plan.

- **W**: taught in a written lesson of its own (unit id given).
- **T**: only touched inside one of the older broad units (M01 to M10, P01 to P03, PH01 to PH09, C01 to C09, B01 to B09, I01 to I09). These units cover a topic in a few paragraphs, so a student meets the fact but not the full teaching.
- **P**: in the plan, but no lesson written yet.
- **X**: not in the plan at all.

Counts at the time of the check: maths has 119 lesson files, of which 104 match a planned topic one to one; physics, chemistry, biology and informatics have 9 broad units each, and none of their 292 planned topics has its own lesson yet.

## Mathematics

### AIME I and II 2025 (30 problems)

| Problem | Key ideas | Status |
|---|---|---|
| I 1 | Numbers in base b; divisibility trick (rewrite as multiple plus remainder) | W MIN01, T M01 |
| I 2 | Area ratios for triangles sharing an angle; shoelace or reflection | W MIG03, W MIG20 |
| I 3 | Counting ordered triples with constraints, multinomial counting | T M07, W MIC03 |
| I 4 | Factoring a two-variable quadratic form; integer solutions in a box | T M02 (special factorisations), W MIN13 |
| I 5 | Divisibility by 11 (alternating sums) plus counting arrangements | T M06, W MIC06 |
| I 6 | Tangential trapezoid (Pitot), Pythagoras | W MIG10, T M09 |
| I 7 | Probability with random pairings, careful casework | W MIC07 to MIC09 |
| I 8 | Complex numbers as points; circle tangent to a line | W MXA03, W MXA05 |
| I 9 | Rotating a curve by 60 degrees; solving a quartic | W MIG19, W MXA04; rotation formulas P (Precalculus 14 to 16) |
| I 10 | Counting fillings of a grid with block rules | W MIC06, W MXC04 |
| I 11 | Periodic piecewise function meeting a parabola | W MXA19 |
| I 12 | Regions cut out by inequalities, area of a planar region | W MIA15, W MIG20 |
| I 13 | Regions made by chords (Euler formula) plus linearity of expectation | W MXC07, W MXC16 |
| I 14 | Minimising a sum of distances (Fermat point, reflections) | P Olympiad techniques 6 (geometric maxima and minima), P Olympiad geometry 4 |
| I 15 | Cubes modulo 3^7, valuations, lifting solutions mod higher powers | T M06 (valuations); P IMO topics 6 (LTE); **X Hensel lifting** |
| II 1 | Points on a line, coordinates, area | W MIG20 |
| II 2 | Divisibility with a polynomial: work modulo n + 2 | T M06 |
| II 3 | Colouring edges of a grid, casework | W MXC04 |
| II 4 | Telescoping product with change of base for logs | W MXA16, W MXA25 |
| II 5 | Nine-point circle, arcs and inscribed angles | P Olympiad techniques 28, T M09 |
| II 6 | Coordinates in a circle, optimising a rectangle | W MIG20, W MXA05 |
| II 7 | Divisors, lcm, inclusion-exclusion probability | W MXN04, W MXC02 |
| II 8 | When does the greedy coin method fail | W MIN12; greedy reasoning also in informatics (P Bronze 9) |
| II 9 | Counting solutions of a trig equation | P Precalculus 2 and 3 |
| II 10 | Seats with no three in a row (recursion or stars and bars) | W MXC08, W MXC10 |
| II 11 | Equal-length chords pairing up a polygon's vertices (gcd and cycles) | W MXC16, T M06 |
| II 12 | Polygon side lengths with law of cosines | P Precalculus 5; T M03 |
| II 13 | Rational recurrence, finding a pattern then proving it | W MXA14; P IMO topics 15 |
| II 14 | Equilateral triangle in a right triangle, area by trig | W MIG22; P Precalculus 6 |
| II 15 | Rational function with exactly two minimum points (double roots) | W MXA12; P Calculus 7 |

AIME verdict: 21 of 30 rest only on written lessons. The other 9 lean on Precalculus (trig, law of cosines, rotations), olympiad geometry beyond the basics, and lifting solutions to higher prime powers.

### IMO 2025 (6 problems)

| Problem | Key ideas | Status |
|---|---|---|
| P1 | Lines covering lattice points; induction on the size; extremal choice of a line | T M05 (induction); P IMO topics 9 (extremal), 12 (combinatorial geometry) |
| P2 | Circle geometry proof: tangency, angle chasing, power of a point; coordinates or complex numbers as a fallback | W MG16, T M09; P Olympiad geometry 3 (homothety), IMO topics 14 (complex and barycentric) |
| P3 | Functional equation over positive integers with a divisibility condition; Fermat's little theorem, orders, valuations | T M06; P IMO topics 5 (olympiad functional equations), 6 (LTE) |
| P4 | Sequence built from the three largest proper divisors; tracking which primes divide each term | T M01, T M07 (monovariants); P IMO topics 15 |
| P5 | Two-player game with a parameter; strategy stealing by inequalities (QM-AM, Cauchy-Schwarz) | T M08; P IMO topics 10 (combinatorial games), Olympiad techniques 3 |
| P6 | Minimum number of tiles in a grid with one hole per row and column; permutations, longest increasing subsequence, a matching construction | **X Erdős–Szekeres / increasing subsequences**; P IMO topics 19 (constructions), Olympiad techniques 25 (double counting) |

IMO verdict: no IMO 2025 problem rests only on written lessons. Every one needs topics from the "IMO topics beyond the AoPS courses" block, which has none of its 19 lessons written.

### Maths gaps, in the order to write them

1. **Precalculus (22 planned, 0 written).** Trig identities and graphs, law of sines and cosines, rotations, vectors and complex exponential form. Needed by 5 AIME 2025 problems and quietly assumed by the geometry lessons MIG07, MIG08, MIG19 to MIG21, which already use vectors.
2. **IMO topics beyond the AoPS courses (19 planned, 0 written as own lessons).** Start with olympiad functional equations, LTE, extremal principle, combinatorial games, combinatorial geometry, constructions, olympiad sequences. Every IMO 2025 problem needs at least two of these.
3. **Olympiad geometry (13 planned, 2 written).** Homothety, triangle centres, trigonometry in geometry, complex and barycentric coordinates.
4. **Olympiad techniques block (29 planned, 0 written).** First: geometric maxima and minima, nine-point circle, double counting, Hölder and power means.
5. **Calculus (25 planned, 0 written).** Needed for AIME II 15 and, much more, for physics (see below).

### Missing from the plan (add these)

- **Hensel lifting / solving congruences modulo prime powers** (AIME I 15).
- **Monotone subsequences: Erdős–Szekeres and longest increasing subsequence as a maths idea** (IMO P6). Informatics has LIS as an algorithm, maths has nothing.
- **Negative numbers and integer arithmetic for beginners** (found in the walk-through: used from MPR15 on, never taught).

## Physics: IPhO 2025

Theory: mass distribution of the Milky Way; a clock powered by changes in air pressure; champagne bubbles. Experiments: craters made by balls dropped into sand; measuring Earth's magnetic field with a home-built Gouy balance.

| Problem | Key ideas | Status |
|---|---|---|
| T1 Milky Way | Circular orbits, gravity of extended masses (shell theorem, Gauss's law for gravity), rotation curves, dark matter | P M6 Gravity and orbits; T PH03 (circular motion); X Gauss's law for gravity |
| T2 Pressure clock | Ideal gas, pressure and buoyancy, work by a gas, torque, energy budget | T PH05; P M7 Fluids, Pre-olympiad 10 (torque) |
| T3 Champagne | Surface tension and Laplace pressure, gas solubility (Henry's law), diffusion, bubble rise with drag | P T3 Surface tension; X diffusion and Henry's law; T PH02 (drag) |
| E1 Sand craters | Dimensional analysis and scaling laws, friction versus drag models, log-log fitting | T PH01, T PH08; P Experimental 4 and 7 |
| E2 Gouy balance | Magnetic susceptibility and forces on materials, Earth's field, building an apparatus | P E3 Magnetostatics, E2 Electricity in materials, Experimental 5 |

Physics gaps, in order:
1. **Calculus for physics.** PH02 opens with v = dr/dt and areas under graphs, but no calculus lesson exists in any track yet. Write a short "calculus you need for physics" lesson before PH02.
2. **Gravity and orbits, fluids, surface tension** (M6, M7, T3): all three 2025 theory problems lean on them.
3. **Magnetostatics and magnetic materials** (E2, E3).
4. **Experimental design and fitting** (Experimental 4 to 7).
5. Add to the plan: **diffusion and transport**, **Gauss's law for gravity**.

## Chemistry: IChO 2025

| Problem | Key ideas | Status |
|---|---|---|
| 1 Terpene isomers | Carbocation rearrangements, acid-catalysed hydration, R/S assignment | T C06 (stereochemistry); P Organic 7, 3 |
| 2 Rapamycin | Felkin-Anh and Zimmerman-Traxler models, Newman projections, polyketide biosynthesis, isotope labelling | P Organic 3, 12, 13; X stereoselective addition models, X biosynthesis |
| 3 Pd metal cages | Coordination geometry, polyhedra and Euler's formula, counting chiral isomers | T C07; P Inorganic 4; maths W MXC16 helps |
| 4 Tennis balls | Gas laws, stoichiometry, first-order kinetics, Arrhenius, redox and complexes | T C03, C04; P Physical 4, 6, Inorganic 6 |
| 5 Desalination | Colligative properties, vapour pressure, Clausius-Clapeyron, energy balance | P General 13, Physical 14 |
| 6 CO2 reduction | ΔH, ΔS, ΔG and K; thermochemical cycles; band gaps and quantum yield | T C04, C05; P Physical 8; X photochemistry and semiconductors |
| 7 Crude oil | Mass-spectrum fragments and isotope patterns, gravimetry, UV-Vis, pH-dependent speciation | T C08; P Analytical 3, 6 |
| 8 Carbon monoxide | Catalytic redox, chemisorption, MO theory, IR, metal carbonyls | P General 10, Inorganic 9 |
| 9 Thiamine enzymes | Enzyme mechanisms, umpolung (benzoin type), carbohydrate pathways | P Organic 22; X enzyme mechanisms and cofactors |

Chemistry gaps, in order:
1. **Organic reactions core** (Organic 3, 7, 10, 12, 13): five of nine problems need them, and only C06 touches organic at all.
2. **Physical chemistry: integrated rate laws, Arrhenius, phase changes, colligative properties** (Physical 4, 6, 14; General 13).
3. **Bonding: molecular orbitals and organometallics** (General 10, Inorganic 9).
4. **Analytical: gravimetry, spectrophotometry, mass spectrometry** (Analytical 3, 6; Organic 20).
5. Add to the plan: **stereoselective addition models (Felkin-Anh, Zimmerman-Traxler)**, **biosynthesis and enzyme cofactors**, **photochemistry and semiconductors**.

## Biology: IBO 2025

The full IBO 2025 papers are not public in a form we could check, so this is lighter. Two of the four practical tasks are known: identifying bacteria by how they get energy, and the anatomy and ecology of coastal fish. The theory papers ran from molecular genetics to animal behaviour.

| Area | Status |
|---|---|
| Bacterial metabolism and identification | P Cell 12 (microbiology), Cell 5 (metabolism) |
| Fish anatomy and ecology | P Biosystematics 2 (animal diversity); T B08 (dissection), B07 |
| Behaviour | P Ethology 1 and 2 (5% of the theory paper, nothing written) |
| Molecular genetics | T B03; P Genetics 2 to 5 |

Biology gaps, in order: microbiology and metabolism, animal diversity with dissection practice, genetics extensions (pedigrees, linkage, mutations), ethology.

## Informatics: IOI 2025

| Task | Key ideas | Status |
|---|---|---|
| Souvenirs (day 1) | Interactive problem; designing queries that pin values down | T I08 |
| Triple Peaks (day 1) | Casework on the largest value; counting triangles in a graph; square-root decomposition; an output-only part | P Platinum 7; X triangle counting in graphs |
| World Map (day 1) | Constructive output; DFS tree, Euler tour order, back edges | T I05; P Gold 22 |
| Festival (day 2) | Greedy order by an exchange argument, then DP over choices | P Bronze 9, T I06, T I07 |
| Migrations (day 2) | Two-run communication task; keeping a tree's diameter as nodes arrive; compact encoding | P Gold 24, IOI 9; X communication (two-run) tasks |
| Obstacles for a Llama (day 2) | Offline queries with DSU, Kruskal reconstruction tree or binary lifting, sparse tables | T I03; P Platinum 8, 13 |

Informatics gaps, in order:
1. **Trees: Euler tour, LCA, diameter, binary jumping** (Gold 22 to 24, Platinum 8): three of six tasks.
2. **Greedy with exchange arguments** (Bronze 9, Silver 7).
3. **Square-root decomposition and offline DSU techniques** (Platinum 7, 13).
4. **Interactive and communication tasks** (IOI 9): split into its own lesson on two-run tasks.
5. Add to the plan: **counting triangles in graphs**, **communication (two-run) tasks**.

## Summary for the lesson writers

| Subject | Write next | Add to plan |
|---|---|---|
| Maths | Precalculus block; IMO topics (FE, LTE, extremal, games, combinatorial geometry, constructions); olympiad geometry | Hensel lifting; Erdős–Szekeres; negative numbers |
| Physics | Calculus for physics; gravity and orbits; fluids and surface tension; magnetostatics | Diffusion; Gauss's law for gravity |
| Chemistry | Organic reactions core; kinetics and phase changes; MO and organometallics | Felkin-Anh and Zimmerman-Traxler; enzyme cofactors; photochemistry |
| Biology | Microbiology and metabolism; animal diversity; ethology | none found |
| Informatics | Tree techniques; greedy exchange; sqrt decomposition and offline DSU | Triangle counting; communication tasks |

Sources for problem topics: our own AIME 2025 walkthroughs in `tools/bank/walkthroughs/aime_2025.py`; IPhO 2025 report in Physics Today; IChO 2025 theoretical paper as published by Moscow State University's olympiad pages; IOI 2025 task discussion on Codeforces; IBO 2025 report from Charles University.
