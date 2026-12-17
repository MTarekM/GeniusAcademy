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
