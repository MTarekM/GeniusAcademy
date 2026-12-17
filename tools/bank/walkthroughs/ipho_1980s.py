"""IPhO theory problems from the 1980s: our own restatements and solutions.

Rewritten in our own words; results recomputed by code on 2026-12-17 and
checked against the official solutions. The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1983-T1",
  "A particle moves along a line toward and away from a wall at x = 0, where it bounces back with no loss of speed. A constant force of 10 N always pushes it toward the wall, "
  "and sliding friction of 1 N always opposes its motion. It starts at x0 = 1 m with 10 J of kinetic energy.\n"
  "(a) What total distance does it travel before it stops for good?\n"
  "(b) If it first moves toward the wall, how far out does it get after the first bounce, and how do the later turning points shrink?",
  "(a) 20 m (whichever way it starts); (b) first turning point 19/11 m ≈ 1.73 m; each next turning point is 9/11 of the previous one.",
  "Friction is the only thing that removes energy, and it removes exactly 1 J per metre travelled. The particle can only come to rest at the wall, because 10 N beats 1 N of friction anywhere else.",
  ["Potential energy of the 10 N push: U = 10x J. At the start U = 10 J, plus 10 J kinetic, so 20 J in total.",
   "It ends at rest at x = 0 with U = 0, so all 20 J go into friction: distance = 20 J/1 N = 20 m.",
   "(b) Going in from x0 = 1 m: kinetic energy at the wall = 20 − 1 × 1 = 19 J (the push gives 10 J, friction takes 1 J).",
   "Going out, the push and friction both slow it: 11 N in total, so it stops at x1 = 19/11 m.",
   "From a turning point xk: it reaches the wall with 9xk joules (10 N push minus 1 N friction) and then climbs out against 11 N to x(k+1) = (9/11)xk.",
   "Check the total: turning points add to x1/(1 − 9/11) = 19/2 m; the path is 1 m in plus twice that sum = 1 + 19 = 20 m ✓."],
  "If it starts moving away instead, the first turning point is 21/11 m and the sum of turning points 21/2 m, path 2 × 21/2 − 1 = 20 m: the same, as energy says ✓.",
  "Expecting it to stop at some point away from the wall. Friction (1 N) can never hold it against the 10 N push.")

q("OFF-IPHO-1984-T1",
  "(a) A transparent layer has a refractive index that changes with height only. Show that a ray obeys nA sin α = nB sin β between any two heights (angles measured from the vertical).\n"
  "(b) Explain the 'water' seen far ahead on a hot desert road that moves away as you approach.\n"
  "(c) Your eyes are 1.60 m above the ground and the 'water' starts 250 m away. Air above 1 m is at 30 °C. For air, n − 1 is proportional to density; at 15 °C and 101.3 kPa, n = 1.000276. "
  "Estimate the air temperature right at the ground.",
  "(a) apply Snell's law to thin layers and chain them; (b) a mirage: light from the sky bends upward in hot, thin air near the ground (total reflection); (c) about 329 K, roughly 56 °C.",
  "Hot air is thinner, so it bends light less; a ray coming down at a shallow angle can be turned back up before it reaches the ground, and you see the sky as if reflected in water.",
  ["(a) For thin flat layers, Snell's law at each boundary gives n1 sin α1 = n2 sin α2 = n3 sin α3 = … so the product n sin(angle) is the same at all heights.",
   "(b) Near a hot road n is smallest at the ground. A ray from the sky heading down at a shallow angle turns until it runs flat (angle 90°), then rises into your eye. The 'water' is the sky's image; it always appears where rays just graze the ground, so it keeps moving ahead.",
   "(c) At constant pressure density ∝ 1/T, so n(T) = 1 + k/T with k = 0.000276 × 288 K ≈ 0.0795 K.",
   "The grazing ray reaches your eye at angle α from the vertical with sin α = L/√(L² + h²) (L = 250 m, h = 1.60 m), coming from air at 30 °C.",
   "Condition for just grazing: n(303 K) sin α = n(T_ground) × sin 90°. Solving gives T ≈ 328.8 K ≈ 56 °C."],
  "Small-angle form: T ≈ 303[1 + 303h²/(2kL²)] ≈ 328 K, the same to 1 K ✓. Such ground temperatures on a sunny desert road are realistic.",
  "Thinking the mirage comes from reflection off a real surface. It is bending by changing density, with nothing shiny there.")

q("OFF-IPHO-1984-T2",
  "Water of depth h fills a long rectangular basin of length L. When it sloshes back and forth (a 'seiche'), model the surface as a tilted flat plane that rocks about the middle, with the ends rising and falling by ξ (ξ ≪ h).\n"
  "(a) Using only the horizontal motion of the water's centre of mass, find the period.\n"
  "(b) In a lab tank with L = 479 mm, measured periods were 1.40 s at h = 50 mm and 0.82 s at h = 142 mm. Compare.\n"
  "(c) Estimate the seiche period of Lake Vättern, 123 km long and 50 m deep on average.",
  "(a) T = πL/√(3gh); (b) the model gives 1.24 s and 0.74 s, about 10 % short of the measurements; (c) about 2.8 h from the model, about 3 h after the 10 % correction.",
  "Treat the whole body of water as one heavy point (its centre of mass) on a spring: write its kinetic and potential energy and read off ω like a mass on a spring.",
  ["Tilting moves a triangular wedge of water from one end to the other. The centre of mass moves sideways by x = ξL/(6h) and rises only by ξ²/(6h), which is tiny.",
   "Kinetic energy ≈ ½Mẋ² = ML²ξ̇²/(72h²). Potential energy (the raised wedge) = Mgξ²/(6h).",
   "Write both in the spring form ½(mass-like)ξ̇² + ½(stiffness)ξ²: mass-like = ML²/(36h²), stiffness = Mg/(3h). Then ω² = stiffness/mass-like = 12gh/L², so ω = √(12gh)/L and T = 2π/ω = πL/√(3gh).",
   "(b) L = 0.479 m: h = 0.05 m gives 1.24 s (measured 1.40 s); h = 0.142 m gives 0.74 s (measured 0.82 s). Measured ≈ 1.1 × model.",
   "(c) Vättern: T = π × 123 000/√(3 × 9.81 × 50) ≈ 10 000 s ≈ 2.8 h, so about 3 h with the 10 % correction."],
  "Dimensions: L/√(gh) is length over speed = time ✓. Shallow-water waves move at √(gh), and the exact first seiche period, 2L/√(gh), is only 10 % longer than our model's πL/√(3gh) = 1.81L/√(gh), which explains the 10 % gap ✓.",
  "Including the vertical motion of the centre of mass in the kinetic energy at first order. It is second order in ξ and can be dropped.")

q("OFF-IPHO-1985-T1",
  "Our version. A radio station receives 27 MHz signals (wavelength 11.1 m) with two vertical rod antennas a distance a apart. "
  "The signals from the two rods are added, with the second rod's signal delayed by a phase δ. "
  "We want the strongest reception from bearing 72° (measured from north) and zero reception from bearing 157°.\n"
  "(a) In general: if the maximum and the zero must be an angle φ apart, what is the smallest rod spacing, and how must the rods and the delay be arranged?\n"
  "(b) Give the numbers for this station.",
  "(a) a_min = λ/(4 sin(φ/2)); the maximum and the zero lie at ±φ/2 on either side of the perpendicular to the line joining the rods, and δ = π/2 (a quarter period). "
  "(b) φ = 85°, a ≈ 4.1 m; the perpendicular to the rods' line points along 114.5°, so the rods lie along the 24.5°–204.5° line.",
  "A wave from angle ϑ (measured from the perpendicular to the rods' line) reaches the two rods with a path difference a sin ϑ. Add the delay δ, and ask for phases that add (maximum) or cancel (zero).",
  ["Maximum at ϑA: (2πa/λ) sin ϑA − δ = 2πN. Zero at ϑB: (2πa/λ) sin ϑB − δ = 2πN′ + π.",
   "Subtract to remove δ: a(sin ϑA − sin ϑB) = λ(N − N′ − ½).",
   "With ϑA − ϑB = φ: sin ϑA − sin ϑB = 2 cos(ϑA − φ/2) sin(φ/2). To make a small, make this as big as possible (cos = 1, so ϑA = φ/2, ϑB = −φ/2) and take N − N′ = 1.",
   "Then a = λ/(4 sin(φ/2)), and putting it back: (2πa/λ) sin(φ/2) = π/2, so δ = π/2 with N = 0.",
   "(b) φ = 157° − 72° = 85°: a = 11.1/(4 sin 42.5°) ≈ 4.1 m. The middle direction is 72° + 42.5° = 114.5°, which must be perpendicular to the line of the rods."],
  "At ϑ = +42.5° the path difference is a sin 42.5° = λ/4, exactly cancelled by the quarter-period delay (maximum); at −42.5° they add to λ/2 (zero) ✓.",
  "Measuring the angle from the line joining the rods instead of from its perpendicular, which swaps sine and cosine.")

q("OFF-IPHO-1985-T2",
  "Our version. A semiconductor strip, 10 mm wide and 1 mm thick, carries a current of 40 mA along its length. It has 1.0 × 10²¹ free electrons per m³ with mobility 7.8 m²/(V·s) "
  "(drift speed = mobility × electric field). A magnetic field of 0.1 T is applied across the thickness.\n"
  "(a) Find the electrons' drift speed and the electric field needed along the strip.\n"
  "(b) Find the sideways (Hall) field and voltage, and the total field's size and direction.\n"
  "(c) Now both the current and the field alternate: I = I0 sin ωt and B = B0 sin(ωt + δ). What steady (average) Hall voltage remains?",
  "(a) v = 25 m/s, E along = 3.2 V/m; (b) E⊥ = vB = 2.5 V/m, Hall voltage 25 mV, total field ≈ 4.06 V/m at about 38° to the strip; (c) ⟨U_H⟩ = I0B0 cos δ/(2ne c), with c the thickness.",
  "In steady state the magnetic push on each moving electron is balanced by a sideways electric field built up by charges piling on the edges: eE⊥ = evB.",
  ["(a) I = n e v × (width × thickness), so v = 0.040/(10²¹ × 1.6 × 10⁻¹⁹ × 10⁻⁵) = 25 m/s. The field along the strip is v/μ = 25/7.8 ≈ 3.2 V/m.",
   "(b) Sideways balance: E⊥ = vB = 2.5 V/m, and across 10 mm: U_H = 2.5 × 0.01 = 25 mV.",
   "Total field: √(3.2² + 2.5²) ≈ 4.06 V/m, tilted by arctan(2.5/3.2) ≈ 38° from the strip's length.",
   "(c) U_H = E⊥ × width = vB × width = IB/(n e c) at every instant, so U_H(t) = (I0B0/(nec)) sin ωt sin(ωt + δ).",
   "The average of sin ωt sin(ωt + δ) over a period is ½cos δ, so ⟨U_H⟩ = I0B0 cos δ/(2nec): a steady voltage, largest when the current and the field are in step."],
  "U_H = IB/(nec) = 0.040 × 0.1/(10²¹ × 1.6 × 10⁻¹⁹ × 10⁻³) = 25 mV, matching (b) ✓.",
  "Using the full strip cross-section in U_H = IB/(n e × …). Only the thickness along B appears, because the width cancels.")

q("OFF-IPHO-1985-T3",
  "A probe is launched from Earth to leave the Solar System. Earth's orbital speed is 29.8 km/s; Mars orbits 1.52 times farther from the Sun. Ignore Earth's and Mars's own gravity except during a close fly-by, and treat orbits as circles in one plane.\n"
  "(a) What is the smallest launch speed relative to Earth for a direct escape, and in which direction?\n"
  "(b) Instead, the probe is launched along Earth's motion just fast enough that a fly-by of Mars can then fling it out of the Solar System. What launch speed relative to Earth is needed?\n"
  "(c) What fraction of the launch energy does this save?",
  "(a) (√2 − 1)vE ≈ 12.3 km/s, along Earth's motion; (b) about 5.5 km/s; (c) about 80 %.",
  "Escape needs a speed of √2 times the local circular speed. In a fly-by the speed relative to Mars stays the same but its direction can turn, so you can borrow Mars's orbital speed.",
  ["(a) At Earth's distance escape needs √2 vE. Launching along Earth's motion adds the speeds, so the launch speed is (√2 − 1)vE = 12.3 km/s.",
   "(b) Launched at speed vb = v0 + vE along Earth's motion, the probe reaches Mars's orbit (k = 1/1.52) with tangential speed k vb (angular momentum) and total speed² = vb² − 2vE²(1 − k) (energy), so its radial speed² is vb²(1 − k²) − 2vE²(1 − k).",
   "Mars moves at vM = √k vE ≈ 24.2 km/s. In Mars's frame the probe has tangential part kvb − vM and that radial part.",
   "The best fly-by turns this relative velocity to point along Mars's motion, giving vM + (relative speed) in the Sun's frame. Escape there needs √2 vM, so the relative speed must be (√2 − 1)vM.",
   "Solving (radial)² + (kvb − vM)² = ((√2 − 1)vM)² for vb gives v0 = vE[k^(3/2) − 1 + √(k³ + 2 − 2√2 k)] ≈ 5.5 km/s.",
   "(c) Launch energy goes as v0²: 1 − (5.5/12.3)² ≈ 0.80."],
  "The radial speed² at Mars comes out positive (about 99 km²/s²), so the probe does reach Mars's orbit as assumed ✓.",
  "Expecting the fly-by to add speed in Mars's own frame. Relative to Mars the speed in equals the speed out; the gain appears only in the Sun's frame.")

q("OFF-IPHO-1986-T3",
  "Three equal masses m sit in a row on a smooth surface, joined by two identical springs of stiffness k; the ends are free. Let ω0 = √(k/m).\n"
  "(a) Find the frequencies at which all three can move in step (normal modes) and how each mode looks.\n"
  "(b) For a long chain of N such masses, what range of frequencies is possible?\n"
  "(c) Now very light masses m′ are placed between the heavy ones (alternating heavy and light, same springs). What new frequencies appear?",
  "(a) ω = 0 (all slide together), ω = ω0 (ends opposite, middle still), ω = √3ω0 (ends together, middle opposite with twice the swing); "
  "(b) ωs = 2ω0 sin(sπ/2N), s = 0 … N−1, filling the band 0 to 2ω0; (c) a separate high band near √(2k/m′), far above 2ω0, with a gap between the bands.",
  "Try a motion where every mass swings at the same frequency ω with its own amplitude; Newton's law then becomes a set of plain equations whose solutions give the allowed ω.",
  ["(a) Newton for each mass: mü1 = k(u2 − u1), mü2 = k(u1 − 2u2 + u3), mü3 = k(u2 − u3).",
   "Put un = An cos ωt. The equations only have non-zero solutions when ω(ω² − ω0²)(ω² − 3ω0²) = 0.",
   "So ω = 0 with shape (1, 1, 1); ω = ω0 with (1, 0, −1); ω = √3ω0 with (1, −2, 1). Each shape satisfies all three equations (check: for (1, −2, 1), the end mass feels k(−2 − 1) = −3k = −mω²).",
   "(b) In a long chain each mass obeys mün = k(un+1 − 2un + un−1). Waves un ∝ cos((2n − 1)sπ/2N) fit the free ends and give ωs = 2ω0 sin(sπ/2N).",
   "These run from 0 up to almost 2ω0; the top mode has neighbours moving opposite each other.",
   "(c) A light mass between two heavy ones sees the heavy ones as almost still, with two springs pulling: ω′ ≈ √(2k/m′), much larger than 2ω0. These modes form their own high band, separated from the low band by a gap where no wave can travel."],
  "For N = 3 the chain formula gives 2ω0 sin 0 = 0, 2ω0 sin 30° = ω0 and 2ω0 sin 60° = √3ω0, matching (a) ✓.",
  "Forgetting the ω = 0 mode. With free ends the whole chain can slide without any spring being stretched.")

q("OFF-IPHO-1987-T2",
  "Our version of the first two parts. Electrons accelerated through 3.0 kV are sent into a doughnut-shaped (toroidal) tube of mean radius R = 50 mm, along the tube, as a narrow beam that spreads by a tiny angle. "
  "Electron mass 9.11 × 10⁻³¹ kg, charge 1.60 × 10⁻¹⁹ C.\n"
  "(a) A magnetic field B along the tube's direction makes the electrons spiral. The beam spreads and refocuses again and again; it must come to a focus four times per trip around the ring. Find B.\n"
  "(b) Instead, a field B1 at right angles to the ring's plane is used to keep the electrons on the circle of radius R. Find B1.",
  "(a) B = (4/R)√(2mV0/e) ≈ 1.48 × 10⁻² T; (b) B1 = (1/R)√(2mV0/e) ≈ 3.7 × 10⁻³ T, a quarter of B.",
  "In a field, an electron circles across the field in a time 2πm/(eB) that does not depend on its sideways speed. So all slightly tilted electrons return to the beam's axis together: the beam refocuses once per turn.",
  ["Speed: ½mv0² = eV0, so mv0 = √(2meV0) ≈ 2.96 × 10⁻²³ kg·m/s.",
   "(a) The sideways motion repeats every T = 2πm/(eB); during it the electron moves along the field by b = v0T (the tilt is tiny, so the forward speed is ≈ v0).",
   "Four foci per trip means b = 2πR/4 = πR/2. So 2πmv0/(eB) = πR/2, giving B = 4mv0/(eR) = (4/R)√(2mV0/e) ≈ 0.0148 T.",
   "(b) For a circle of radius R: mv0²/R = ev0B1, so B1 = mv0/(eR) = (1/R)√(2mV0/e) ≈ 3.7 × 10⁻³ T."],
  "Ratio B/B1 = 4 exactly: the focusing field makes the electrons circle four times as fast as the ring's own circle ✓.",
  "Thinking the spiral's radius matters for focusing. The return time is the same for every spiral radius, which is exactly why it focuses.")

q("OFF-IPHO-1987-T3",
  "An endless chain of identical cells: each cell has an inductor L in the line and a capacitor C from the line to ground, the cells repeating at spacing A. "
  "A wave travels along it so that the capacitor voltages are Vn = V0 sin(ωt + nφ): each cell lags its neighbour by the same phase φ.\n"
  "(a) Find φ in terms of ω, L and C. For which frequencies can such a wave exist?\n(b) How fast does the wave move along the chain?\n(c) What happens at low frequency?\n(d) Is energy conserved, and what mechanical system does this resemble?",
  "(a) ω²LC = 4 sin²(φ/2), so φ = 2 arcsin(ω√(LC)/2), possible only for ω ≤ 2/√(LC); (b) v = ωA/φ; (c) for ω√(LC) ≪ 1, v → A/√(LC), the same for all low frequencies; "
  "(d) yes, W = ½Σ(CVn² + LIn²); it is the electrical twin of a chain of masses and springs (L like mass, 1/C like stiffness).",
  "Each capacitor's charge changes by the difference between the currents flowing in and out; each inductor's current changes by the difference of the neighbouring voltages. Combining them gives the same equation as balls joined by springs.",
  ["Kirchhoff: C dVn/dt = I(n) − I(n+1), and L dI(n)/dt = V(n−1) − V(n).",
   "Combining: LC d²Vn/dt² = V(n+1) − 2Vn + V(n−1).",
   "Put Vn = V0 sin(ωt + nφ): the right side becomes V0 sin(ωt + nφ) × (2cos φ − 2) = −4 sin²(φ/2) × Vn, and the left side is −ω²LC × Vn.",
   "(a) So ω²LC = 4 sin²(φ/2). Since sin² ≤ 1, waves exist only for ω ≤ 2/√(LC); above that the chain cannot carry a wave (it is a low-pass filter).",
   "(b) A given phase moves by one cell (distance A) in time φ/ω, so v = ωA/φ = ωA/(2 arcsin(ω√(LC)/2)).",
   "(c) For small ω, arcsin x ≈ x, so v → A/√(LC): all low frequencies travel at the same speed, so a slow signal keeps its shape.",
   "(d) No resistors, so no loss: the energy stored in capacitors and inductors, ½Σ(CVn² + LIn²), stays constant, like kinetic plus spring energy in a mass–spring chain."],
  "At the top frequency ω = 2/√(LC), φ = π: neighbours swing exactly opposite, just like the highest mode of a mass–spring chain ✓.",
  "Expecting every frequency to pass. A chain of cells has a cut-off frequency, unlike a smooth cable.")

q("OFF-IPHO-1988-T2",
  "Our version. A wheel of mass 0.40 kg (a uniform disc of radius R = 6.1 cm) has a thin axle of radius r = 3.0 mm. Two strings wound on the axle hold it up, and it is released so that it spins down as the strings unwind (a 'yo-yo'), "
  "falling 0.50 m. g = 9.81 m/s².\n"
  "(a) Find its spin rate at the bottom and split its energy into falling motion and spinning.\n(b) Find the tension in each string while it falls.\n"
  "(c) At the bottom the wheel swings around the strings' ends and climbs back up. If the two strings together can hold at most 20 N, what is the longest drop allowed?",
  "(a) ω ≈ 72.4 rad/s; of the 1.962 J released, only about 0.009 J is in falling motion and about 1.953 J in spin; (b) about 1.95 N per string (almost half the weight); (c) about 1.28 m.",
  "The wheel rolls down its strings: each instant it turns about the point where the strings leave the axle, so its centre moves only ωr while the rim spins fast.",
  ["Moment of inertia about the contact line: I_A = M(r² + R²/2) ≈ 7.49 × 10⁻⁴ kg·m².",
   "(a) Energy: Mgs = ½I_Aω², so ω = √(2Mgs/I_A) ≈ 72.4 rad/s. Falling energy ½M(ωr)² ≈ 0.009 J; spinning ½(½MR²)ω² ≈ 1.953 J.",
   "(b) The centre's acceleration is a = g r²/(r² + R²/2), tiny. Then 2T = M(g − a), so T ≈ 1.95 N per string.",
   "(c) At the bottom the centre swings round a circle of radius r at speed ωr, so the strings must give Mg + Mω²r in total.",
   "With ω² = 2Mgs/I_A: Mg + 2M²gsr/I_A ≤ 20 N gives s ≤ (20 − Mg)I_A/(2M²gr) ≈ 1.28 m."],
  "Energy shares: 0.009 + 1.953 = 1.962 J = Mgs ✓. The tiny axle makes nearly all the energy go into spin.",
  "Using the disc's own moment of inertia ½MR² in the energy. The wheel turns about the string's contact line, which adds Mr² (small here, but needed).")

q("OFF-IPHO-1989-T1",
  "Two liquids A and B that do not mix are poured into a vessel kept at outside pressure p0: 100 g of A at the bottom and 100 g of B above it, with a thin layer of a non-evaporating liquid on top of B "
  "so that nothing evaporates from the top surface. Their vapour pressures follow ln(p/p0) = α/T + β (T in kelvin). Measured values of p/p0: "
  "A: 1.476 at 90 °C and 0.284 at 40 °C; B: 0.6918 at 90 °C and 0.0728 at 40 °C. One mole of A is 8 times heavier than one mole of B. The vessel is heated slowly.\n"
  "(a) Find each liquid's own boiling point at p0.\n"
  "(b) At what temperature does boiling start, and where?\n"
  "(c) What is the mass ratio of A to B in the escaping vapour, how much of each is left when that boiling stops, and at what temperature does boiling start again?",
  "(a) A boils at about 77 °C, B at about 100 °C; (b) at about 67 °C, at the boundary between A and B; (c) the vapour carries A and B in mass ratio about 22 : 1, so all 100 g of A leaves with about 4.5 g of B, "
  "leaving about 95.5 g of B, which then boils at about 100 °C.",
  "A bubble at the boundary between two liquids contains both vapours, so it can grow as soon as their pressures together reach p0, before either liquid reaches its own boiling point.",
  ["(a) From two data points: α = ln(p1/p2)/(1/T1 − 1/T2) and β = ln(p1/p0) − α/T1. A: α ≈ −3748 K, β ≈ 10.71; B: α ≈ −5121 K, β ≈ 13.73.",
   "A liquid boils when p = p0, i.e. ln 1 = 0 = α/T + β, so T = −α/β: A ≈ 350 K (77 °C), B ≈ 373 K (100 °C).",
   "(b) Inside A or inside B, a bubble holds only one vapour and needs that liquid's own boiling point. At the boundary it holds both, so it grows once pA + pB = p0.",
   "Solving pA(T) + pB(T) = p0 numerically gives T ≈ 340 K (67 °C), with pA ≈ 0.734p0 and pB ≈ 0.266p0.",
   "(c) In the vapour, the moles are in the ratio of the partial pressures, so the masses are in ratio (pA/pB) × (μA/μB) ≈ 2.76 × 8 ≈ 22.",
   "So while 100 g of A boils away at 67 °C, only 100/22 ≈ 4.5 g of B goes with it. Then only B is left (95.5 g), and it must be heated to its own boiling point, 100 °C."],
  "At 67 °C, both pressures are below p0 on their own (0.73p0 and 0.27p0), but they add to p0 ✓. This 'boiling below both boiling points' is how steam distillation works.",
  "Thinking nothing can boil until the lower boiling point (77 °C) is reached. At the boundary the two vapour pressures add.")

q("OFF-IPHO-1989-T2",
  "Three point masses m1, m2, m3 attract each other by gravity only. Find all ways they can keep fixed distances from each other while the whole group turns at a steady rate ω about an axis through its centre of mass, "
  "perpendicular to the plane they lie in. Give ω in terms of the distances and the total mass M.",
  "They must form an equilateral triangle of side a (any masses), turning at ω = √(GM/a³), i.e. a³ω² = GM.",
  "For a rigid turning, every mass needs exactly the pull toward the centre of mass that its circle requires, mω²r, and no sideways pull. Gravity from two other masses must supply exactly that.",
  ["Put the centre of mass at the origin. Mass i needs the force −miω²ri.",
   "The gravity on m1 is Gm1[m2(r2 − r1)/a12³ + m3(r3 − r1)/a13³].",
   "Use the centre of mass, m1r1 + m2r2 + m3r3 = 0, to write r2 and r3 in terms of r1 and one other vector. Matching the force to −m1ω²r1 needs both pieces to fit, which forces Gm2/a12³ = Gm3/a13³ … and in the end GM/a12³ = GM/a13³ = ω².",
   "Doing the same for each mass gives a12 = a13 = a23 = a and ω² = GM/a³.",
   "So only the equilateral triangle works (for three masses not in a line), with a³ω² = G(m1 + m2 + m3): Kepler's third law with the total mass."],
  "With m3 → 0 this becomes two bodies orbiting at distance a with ω² = G(m1 + m2)/a³, the usual Kepler law, and the tiny third mass sits at a Lagrange point (L4 or L5) ✓.",
  "Expecting the heavy mass to sit at the centre. Every mass circles the common centre of mass, and the triangle stays equilateral whatever the masses.")

q("OFF-IPHO-1989-T3",
  "Electrons in an electron microscope are accelerated from rest through 511 kV and steered by magnetic coils carrying currents i1, i2, …. We want to replace the electrons by protons accelerated through the same voltage "
  "(proton mass = 1836 electron masses; the electron's rest energy is 511 keV).\n"
  "(a) How must the coil currents be changed so that the protons follow exactly the same paths?\n(b) How does the resolving power change?",
  "(a) Every current must be multiplied by about −35 (35 times larger and reversed, since the proton's charge is opposite); (b) the proton microscope resolves about 35 times finer details, because the protons' wavelength is 35 times shorter.",
  "A magnetic force never changes a particle's speed, only its direction, and the path's curvature is eB/p. Same path means the same B/p (with the sign of the charge).",
  ["Magnetic force is perpendicular to the velocity, so the momentum's size p stays constant; the path bends with curvature eB/p at each point.",
   "Same paths for protons need B′/p′ = −B/p everywhere (the minus because the charge is opposite). The field is proportional to the coil currents, so i′ = −(p′/p) i.",
   "Electron: kinetic energy 511 keV equals its rest energy, so its total energy is 2E0 and pc = √((2E0)² − E0²) = √3 E0.",
   "Proton: total energy Ep + E0 (with Ep = 1836E0), so p′c = √((Ep + E0)² − Ep²) = √(2EpE0 + E0²).",
   "Ratio: p′/p = √((2 × 1836 + 1)/3) ≈ 35.0. So currents ×(−35).",
   "(b) Resolution is limited by the de Broglie wavelength λ = h/p; protons have 35 times the momentum, so their wavelength is 35 times shorter."],
  "The electron here is relativistic (speed 0.87c), the proton is not (speed about 0.033c), which is why the ratio is √(1224) and not simply √1836 ✓.",
  "Using p = √(2mE) for the electron. At 511 keV the electron is relativistic, and that formula would give the wrong ratio (about 43 instead of 35).")

q("OFF-IPHO-1987-T1",
  "Moist air flows over a mountain range without exchanging heat with its surroundings (adiabatically). Stations M0 (foot, windward side) and M3 (foot, far side) both measure 100 kPa; station M2 on the ridge measures 70 kPa. "
  "At M0 the air is at 20 °C. Rising air starts forming clouds at 84.5 kPa (station M1). Each square metre of ground has 2000 kg of air above it moving up the slope, and this air takes 1500 s to reach the ridge; on the way it rains out 2.45 g of water per kg of air. "
  "Treat air as an ideal gas with γ = 1.4, molar mass 29 g/mol, cp = 1005 J/(kg K); latent heat of water 2.5 × 10⁶ J/kg.\n"
  "(a) Find the temperature T1 at the cloud base.\n(b) Find the height of the cloud base above M0, assuming the air density falls linearly with height.\n"
  "(c) Find the temperature T2 at the ridge.\n(d) How much rain (in mm) falls in 3 hours, spread evenly between M1 and M2?\n(e) Find the temperature T3 at M3 and compare it with M0.",
  "(a) about 279 K (6 °C); (b) about 1410 m; (c) about 271 K (−2 °C); (d) about 35 mm; (e) about 300 K (27 °C): the air arrives on the far side about 7 K warmer and drier than it started (a föhn wind).",
  "Rising air expands and cools: T ∝ p^((γ − 1)/γ). Once clouds form, the condensing water gives back its latent heat, so the air cools less. Going down the far side it warms at the full dry rate, so it ends up warmer.",
  ["(a) Dry adiabatic rise: T1 = T0(p1/p0)^(0.4/1.4) = 293.15 × 0.845^0.286 ≈ 279.4 K.",
   "(b) Densities from pV = nRT: ρ0 = p0M/(RT0) = 1.190 kg/m³, ρ1 = 1.055 kg/m³. With a linear fall, p0 − p1 = ½(ρ0 + ρ1)gh1, so h1 = 15 500/(1.122 × 9.81) ≈ 1410 m.",
   "(c) Without condensation the air would cool to Tx = T1(70/84.5)^0.286 ≈ 264.7 K.",
   "Condensing 2.45 g of water per kg releases 2.45e-3 × 2.5e6 = 6.1 kJ per kg of air, which warms it by 6.1e3/1005 ≈ 6.1 K. So T2 ≈ 270.8 K.",
   "(d) Water rained per square metre: 2000 kg × 2.45 g/kg = 4.9 kg every 1500 s. In 3 h (10 800 s): 4.9 × 7.2 = 35.3 kg per m², i.e. a 35 mm layer of water.",
   "(e) Descending to 100 kPa without clouds (dry adiabatic): T3 = T2(100/70)^0.286 ≈ 299.9 K, about 6.7 K warmer than at M0."],
  "The extra warmth on the far side, cp × 6.7 K ≈ 6.8 kJ/kg, matches the latent heat left behind by the rain (6.1 kJ/kg) within rounding ✓. This is the warm, dry föhn wind of the Alps.",
  "Using the dry rate all the way up. Above the cloud base, condensation heats the air, so it must be added separately.")
