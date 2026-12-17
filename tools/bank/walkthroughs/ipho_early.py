"""Early IPhO theory problems (1967-1972): our own restatements and solutions.

Rewritten in our own words, sometimes with our own numbers where the original
leaves values to a figure ("Our version"). Every result recomputed by code on
2026-12-17 and checked against the official solutions. The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1967-T1",
  "A small ball of mass M = 0.2 kg rests on top of a vertical post 5 m high. A bullet of mass m = 0.01 kg flying horizontally at 500 m/s passes through the centre of the ball. "
  "The ball lands 20 m from the foot of the post. Take g = 10 m/s².\n"
  "(a) Where does the bullet land?\n(b) What fraction of the bullet's kinetic energy turned into heat?",
  "(a) 100 m from the post; (b) 92.8 %.",
  "During the very short hit only horizontal momentum is shared; afterwards ball and bullet are two separate projectiles falling from the same height in the same time.",
  ["Both fall 5 m, which takes t = √(2h/g) = 1 s, so horizontal speed = landing distance ÷ 1 s.",
   "The ball's speed is V = 20 m/s. Momentum: mv0 = mv + MV gives v = 500 − (0.2/0.01) × 20 = 100 m/s.",
   "(a) The bullet lands v t = 100 m from the post.",
   "(b) Energy before: ½ × 0.01 × 500² = 1250 J. After: ½ × 0.01 × 100² + ½ × 0.2 × 20² = 50 + 40 = 90 J. Heat = 1160 J, which is 1160/1250 = 92.8 %."],
  "Momentum check: 0.01 × 500 = 5 = 0.01 × 100 + 0.2 × 20 ✓.",
  "Using energy conservation for the collision. A bullet tearing through a ball is very inelastic; only momentum is conserved.")

q("OFF-IPHO-1967-T2",
  "An endless ladder of identical resistors r: each rung of the ladder adds one resistor r along the top rail and one resistor r across the two rails, repeated forever. "
  "Find the resistance between the two input terminals A and B.",
  "R_AB = r(1 + √5)/2 ≈ 1.618 r.",
  "Removing the first section of an endless ladder leaves the same endless ladder, so the rest can be replaced by R_AB itself.",
  ["Call the answer R. The first section is r in series with (r in parallel with the remaining ladder, which is again R).",
   "So R = r + rR/(r + R).",
   "Multiply out: R(r + R) = r(r + R) + rR, which simplifies to R² − rR − r² = 0.",
   "R = r(1 ± √5)/2. A resistance cannot be negative, so R = r(1 + √5)/2 ≈ 1.618 r."],
  "Cutting the ladder after 1, 2, 3 sections gives 2r, 1.667r, 1.625r, 1.619r, … which approaches 1.618r ✓.",
  "Keeping the negative root, or guessing that an endless ladder must have infinite resistance. The rungs across the rails shunt the current, so it stays finite.")

q("OFF-IPHO-1967-T3",
  "Two identical lead balls of radius 0.1 m get exactly the same amount of heat, 50 kcal (about 209 kJ). Ball A hangs from a thread; ball B rests on a table. "
  "Lead: density 11 300 kg/m³, specific heat 130 J/(kg·K), linear expansion coefficient 29 × 10⁻⁶ K⁻¹; g = 9.8 m/s². "
  "Ignore heat losses and work against the air. Which ball ends up hotter, and by roughly how much?",
  "Ball A (hanging) ends up hotter, by about 1.5 × 10⁻⁵ K (each warms by about 34 K).",
  "When a ball expands, its centre moves. The hanging ball's centre drops (gravity gives energy back), the standing ball's centre rises (some heat is spent lifting it).",
  ["Mass of each ball: 11 300 × (4/3)π(0.1)³ ≈ 47.3 kg. A temperature rise Δt makes the radius grow by rαΔt, so the centre moves by rαΔt.",
   "Ball A: the centre drops, so Q + mgrαΔtA = mcΔtA, giving ΔtA = Q/(mc − mgrα).",
   "Ball B: the centre rises, so Q = mcΔtB + mgrαΔtB, giving ΔtB = Q/(mc + mgrα).",
   "Each is about Q/(mc) = 34 K. The difference, to first order in α, is ΔtA − ΔtB ≈ 2Qgrα/(mc²) ≈ 1.5 × 10⁻⁵ K."],
  "Exact formulas and the approximation both give 1.487 × 10⁻⁵ K in code ✓. Far too small to measure, but the direction is certain.",
  "Saying 'same heat, same mass, same temperature'. That ignores where the heat goes: part of B's heat lifts its own centre.")

q("OFF-IPHO-1968-T1",
  "A solid uniform cylinder of mass 8 kg and a block of mass 4 kg are on a slope of 30°, joined by a light cord parallel to the slope, with the cylinder lower down. "
  "The cylinder rolls without slipping; the block slides with friction coefficient 0.2. g = 9.81 m/s².\n"
  "(a) Find the common acceleration, the cord tension, and the friction force on the cylinder.\n"
  "(b) Above what slope angle does the system start to move? Above what angle does the cord go slack?",
  "(a) a ≈ 3.25 m/s², tension ≈ 0.19 N, friction on cylinder ≈ 13.0 N; (b) moves for angles above about 3.8°, cord slack above about 31.0°.",
  "Treat the pair as one system joined by an unknown tension; the cylinder's rolling adds an effective extra mass ½m1 (its moment of inertia ½m1r²).",
  ["Block: m2a = m2g sinα − μm2g cosα + F. Cylinder: m1a = m1g sinα − S − F, and rolling gives Sr = ½m1r²(a/r), so S = ½m1a.",
   "Add the equations: a = g[(m1 + m2)sinα − μm2cosα]/(m2 + 1.5m1) = g(6 − 0.693)/16 = 0.332g ≈ 3.25 m/s².",
   "Then S = ½ × 8 × 3.25 ≈ 13.0 N and F = m1g sinα − 1.5m1a ≈ 0.19 N (a small pull: the cylinder alone would run a bit faster).",
   "(b) It moves when a > 0: tanα > μm2/(m1 + m2) = 0.0667, so α > 3.8°.",
   "The cord goes slack when the cylinder alone, (2/3)g sinα, is no faster than the block alone, g(sinα − μcosα): tanα = 3μ = 0.6, α ≈ 31.0°."],
  "At 30° the tension is tiny (0.19 N), which fits: 30° is just under the 31° where it vanishes ✓.",
  "Using a = g sinα for the cylinder. A rolling cylinder must also spin up, so it accelerates only (2/3)g sinα on its own.")

q("OFF-IPHO-1968-T2",
  "Our version. Two portions of toluene are mixed with no heat loss: 300 cm³ at 20 °C and 110 cm³ at 80 °C. Toluene's volume expansion coefficient is β = 1.0 × 10⁻³ K⁻¹. "
  "What is the volume of the mixture once its temperature is even?",
  "Exactly 410 cm³, the sum of the two volumes (true for any temperatures and any β, with constant β and specific heat).",
  "Mass is conserved, and the heat balance is weighted by mass; both turn out to be the same weighting as the 'volume at 0 °C', so expansions and contractions cancel exactly.",
  ["Each portion's volume at 0 °C is Vi0 = Vi/(1 + βti), and its mass is proportional to Vi0.",
   "Heat balance gives the mixing temperature t = (V10t1 + V20t2)/(V10 + V20) ≈ 35.4 °C.",
   "Mixture volume: (V10 + V20)(1 + βt) = V10 + V20 + β(V10t1 + V20t2) = V10(1 + βt1) + V20(1 + βt2) = V1 + V2 = 410 cm³."],
  "Numerically: V10 = 294.1 cm³, V20 = 101.9 cm³, t = 35.43 °C, (V10 + V20)(1 + βt) = 410.0 cm³ ✓.",
  "Expecting the mixture to shrink because 'hot liquid contracts as it cools'. The cold part expands by exactly the same amount.")

q("OFF-IPHO-1969-T1",
  "A large cart C (mass 1.5 kg) has a light pulley on the edge of its flat top. Cart B (0.2 kg) sits on top of C; cart A (0.3 kg) hangs on the cord that runs from B over the pulley, "
  "touching the side of C. Ignore all friction and the pulley's mass. g = 9.81 m/s².\n"
  "(a) What horizontal force F must push C so that A and B do not move relative to C? Find the cord tension.\n"
  "(b) Now C is held fixed. Find the acceleration of A and B and the cord tension.",
  "(a) F = (m1 + m2 + m3)(m1/m2)g ≈ 29.4 N, tension 2.94 N, acceleration 14.7 m/s²; (b) a = m1g/(m1 + m2) ≈ 5.89 m/s², tension m1m2g/(m1 + m2) ≈ 1.18 N.",
  "If nothing moves relative to C, everything shares C's acceleration; A hangs straight, so the cord holds A's full weight, and that tension is what accelerates B.",
  ["(a) A has no vertical acceleration, so T = m1g = 2.94 N. The only horizontal force on B is T, so its acceleration is a = T/m2 = (m1/m2)g = 14.7 m/s².",
   "All three move together, so F = (m1 + m2 + m3)a = 2.0 × 14.7 ≈ 29.4 N. (C's side wall pushes A along.)",
   "(b) With C fixed: A falls, B slides. m1g − T = m1a and T = m2a, so a = m1g/(m1 + m2) = 5.89 m/s² and T = m2a = 1.18 N."],
  "In (b) the tension 1.18 N is less than A's weight 2.94 N, as it must be for A to speed up ✓.",
  "In (b), taking the tension equal to A's weight. A is accelerating downward, so the cord holds less than its weight.")

q("OFF-IPHO-1969-T2",
  "A copper calorimeter (1.00 kg, specific heat 0.1 kcal/(kg·K)) holds 1.00 kg of water, both at 10 °C. 2.00 kg of ice at −20 °C is dropped in. "
  "Ice: specific heat 0.492 kcal/(kg·K), melting heat 78.7 kcal/kg; water 1 kcal/(kg·K). No heat losses, normal pressure. Describe the final state.",
  "Final temperature 0 °C; about 0.11 kg of water freezes, leaving about 0.89 kg of water and 2.11 kg of ice.",
  "Check which phase change is even possible by comparing the heat each side can give or needs to reach 0 °C.",
  ["Calorimeter and water cooling to 0 °C give out (1 × 0.1 + 1 × 1) × 10 = 11 kcal.",
   "Warming the ice to 0 °C needs 2 × 0.492 × 20 = 19.68 kcal. That is more than 11 kcal, so no ice can melt.",
   "If no water froze, the common temperature would be about −4.2 °C, impossible while liquid water remains. So the mixture stops at 0 °C and some water freezes.",
   "Freezing gives out the missing 19.68 − 11 = 8.68 kcal: mass frozen = 8.68/78.7 ≈ 0.110 kg."],
  "0.110 kg is between 0 and the 1 kg of water available, so the assumption 'partly frozen at 0 °C' is consistent ✓.",
  "Assuming some ice melts because the water is warmer. Here the very cold ice wins.")

q("OFF-IPHO-1969-T3",
  "A thin ring of radius R = 5.0 cm carries charge Q = 9.0 × 10⁻⁸ C spread evenly. A small ball of mass 1.0 g with the same charge q = 9.0 × 10⁻⁸ C hangs from a light thread tied to the ring, "
  "and in equilibrium it sits on the ring's axis. ε0 = 8.85 × 10⁻¹² F/m, g = 9.8 m/s². How long is the thread?",
  "l = ∛(qQR/(4πε0mg)) ≈ 7.2 cm.",
  "The thread runs from the ring to the ball, so the thread, the radius and the axis form a right triangle; the thread must line up with the total of gravity and the electric push.",
  ["On the axis at distance x the ring's field is E = kQx/l³ with l² = x² + R² (only the parts along the axis add up). Note l is exactly the thread length.",
   "The thread's direction gives tan: (electric force)/(weight) = x/R, so qkQx/l³ = mg x/R.",
   "x cancels: l³ = kqQR/(mg) = qQR/(4πε0mg), so l = ∛(3.72 × 10⁻⁴ m³) ≈ 0.072 m."],
  "The answer does not depend on x, and l = 7.2 cm > R = 5 cm, so a real equilibrium point exists ✓.",
  "Using the point-charge formula kQq/x² for the ring. Close to a ring that is far off; the axis field has the extra factor x/l.")

q("OFF-IPHO-1970-T1",
  "Our version of the first part. A long bar lies on a frictionless table. A small carriage stands on the bar's left end and is pulled by a thread so that it always moves at 0.1 m/s relative to the table. "
  "Friction between carriage and bar makes the bar speed up at 0.02 m/s² while they slip. The bar is 0.5 m long and starts at rest. "
  "How long until they stop slipping, how far has the carriage moved along the bar by then, and does it reach the far end?",
  "They stop slipping after 5 s; by then the carriage has moved 0.25 m along the bar, so it does not reach the far end (0.5 m); afterwards both move together at 0.1 m/s.",
  "Slipping lasts until the bar catches up with the carriage's speed; what matters for falling off is the motion relative to the bar.",
  ["The bar's speed grows as 0.02t. It matches 0.1 m/s at t = 0.1/0.02 = 5 s.",
   "In that time the carriage goes 0.1 × 5 = 0.5 m and the bar ½ × 0.02 × 5² = 0.25 m (both relative to the table).",
   "Relative to the bar the carriage moved 0.5 − 0.25 = 0.25 m < 0.5 m, so it stays on; then friction stops and they move together."],
  "Average relative speed during slipping is (0.1 + 0)/2 = 0.05 m/s for 5 s, which is 0.25 m ✓.",
  "Measuring the carriage's 0.5 m along the table and concluding it reaches the end of the bar. The bar moved too.")

q("OFF-IPHO-1970-T2",
  "Table salt (NaCl) has a cubic unit cell: Cl ions at the 8 corners and the 6 face centres, Na ions at the middle of the 12 edges and one at the very centre. "
  "Relative atomic masses Na 22.99 and Cl 35.45, atomic mass unit 1.66 × 10⁻²⁷ kg, density of salt 2165 kg/m³.\n"
  "How many Na and Cl ions belong to one cell, and how long is the cell's edge?",
  "4 Na and 4 Cl per cell; edge a ≈ 5.64 × 10⁻¹⁰ m.",
  "An ion on a corner, edge or face is shared with neighbouring cells, so it only counts as a fraction.",
  ["Na: centre counts 1; each of 12 edge ions is shared by 4 cells: 1 + 12 × ¼ = 4.",
   "Cl: each of 8 corner ions is shared by 8 cells, each of 6 face ions by 2: 8 × ⅛ + 6 × ½ = 4.",
   "Cell mass m = 4 × (22.99 + 35.45) × 1.66 × 10⁻²⁷ kg = 3.88 × 10⁻²⁵ kg, and a³ = m/ρ gives a ≈ 5.64 × 10⁻¹⁰ m."],
  "Equal numbers of Na and Cl, as the formula NaCl demands; and a ≈ 0.564 nm matches the measured lattice constant ✓.",
  "Counting all 14 Cl ions drawn in the picture as belonging to the cell.")

q("OFF-IPHO-1970-T3",
  "Our version. A hollow metal sphere of radius R = 0.2 m is charged to a potential of 450 V. A smaller uncharged metal ball of radius r = 0.1 m sits at its centre, and is then connected to the earth "
  "by a thin wire through a small hole. ε0 = 8.85 × 10⁻¹² F/m.\n"
  "What charge flows onto the inner ball, what is the outer sphere's potential afterwards, and what is the capacitance of the whole arrangement?",
  "q = −(r/R)Q = −Q/2 ≈ −5.0 × 10⁻⁹ C (Q ≈ 1.0 × 10⁻⁸ C); outer potential 225 V; capacitance 8πε0R ≈ 44.5 pF.",
  "Potentials of concentric spheres just add: each sphere contributes kq/(its radius) inside itself and kq/(distance) outside.",
  ["The outer charge: Q = 4πε0R × 450 V ≈ 1.0 × 10⁻⁸ C.",
   "Inner ball grounded means its potential is zero: kq/r + kQ/R = 0, so q = −(r/R)Q = −Q/2.",
   "Outer sphere's potential: k(Q + q)/R = (450 V)(1 − r/R) = 225 V.",
   "Capacitance (charge Q on the outside, potential 225 V): C = Q/V = 4πε0R/(1 − r/R) = 8πε0R ≈ 44.5 pF, double the lone sphere's."],
  "It acts like the outer sphere's own capacitance to earth (22 pF) in parallel with the spherical capacitor between the two spheres (also 22 pF here) ✓.",
  "Thinking a grounded ball must end up uncharged. Grounding fixes the potential at zero, not the charge.")

q("OFF-IPHO-1971-T1",
  "A wedge (prism) of mass M stands on a frictionless floor. Its two sloping faces make angles α1 and α2 with the floor. Blocks m1 and m2 sit on the two faces, joined by a light cord over a light pulley at the top. "
  "There is no friction anywhere.\n"
  "(a) When does the wedge stay at rest?\n(b) If the blocks slide with acceleration a relative to the wedge, how fast does the wedge accelerate?",
  "(a) When m1 sinα1 = m2 sinα2 (the blocks then stay still too); (b) a0 = a(m1cosα1 + m2cosα2)/(M + m1 + m2), opposite to the blocks' horizontal motion.",
  "No outside force acts horizontally on the whole system, so its total horizontal momentum stays zero.",
  ["(a) If the blocks don't slide, the cord tension must hold each along its face: T = m1g sinα1 = m2g sinα2. Then no block moves, nothing pushes the wedge sideways overall, and it stays still.",
   "If m1 sinα1 > m2 sinα2, block 1 slides down and block 2 up; both then move horizontally the same way (toward block 1's side).",
   "(b) Horizontal momentum: M a0 + m1(a0 − a cosα1) + m2(a0 − a cosα2) = 0 (taking a0 positive away from block 1's side).",
   "So a0 = a(m1cosα1 + m2cosα2)/(M + m1 + m2): the wedge recoils the other way, like a boat when you walk on it."],
  "If M is huge, a0 → 0 (a fixed wedge) ✓; if the blocks don't slide (a = 0), a0 = 0, matching (a) ✓.",
  "Comparing m1 with m2 instead of m1 sinα1 with m2 sinα2. Only the part of the weight along each face pulls the cord.")

q("OFF-IPHO-1972-T1",
  "Our version. Three cylinders have the same mass m, the same outer radius R and the same length. A is a heavy tube with a hole of radius R/2; B is solid and uniform; "
  "C is a light shell of negligible mass around a dense solid core of radius R/2. They are released on a slope of angle α with friction coefficient μ.\n"
  "(a) If none slips, rank their accelerations.\n(b) For each, up to what slope does it roll without slipping?",
  "(a) aA ≈ 0.615 g sinα < aB ≈ 0.667 g sinα < aC ≈ 0.889 g sinα; (b) no slipping while tanα ≤ μ(1 + mR²/I): A up to tanα = 2.6μ, B 3μ, C 9μ.",
  "Same mass and radius, so only how the mass is spread (the moment of inertia I) differs: the more mass far from the axis, the more energy goes into spinning and the slower it rolls.",
  ["Moments of inertia: IA = ½m(R² + R²/4) = 0.625mR², IB = 0.5mR², IC = ½m(R/2)² = 0.125mR².",
   "Rolling: mg sinα − f = ma and fR = Ia/R give a = g sinα/(1 + I/(mR²)): 0.615, 0.667 and 0.889 times g sinα.",
   "The friction needed is f = mg sinα × I/(I + mR²). It must not exceed μmg cosα, so tanα ≤ μ(1 + mR²/I): 2.6μ for A, 3μ for B, 9μ for C.",
   "Beyond its limit a cylinder slides, and then its centre accelerates at g(sinα − μcosα)."],
  "Energy check for B: ½mv² + ½(½mR²)(v/R)² = ¾mv², and ¾mv² = mgh gives v² = (4/3)gh, matching a = (2/3)g sinα ✓.",
  "Thinking all three arrive together because they have equal mass. Mass cancels; the shape factor I/(mR²) decides.")
