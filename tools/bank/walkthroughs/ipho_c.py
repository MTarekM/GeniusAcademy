"""IPhO theory problems: our own restatements and student-friendly solutions (batch C).

Written in our own words; every number recomputed by code on 2026-12-17 and
checked against the official solutions. The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1999-T3",
  "Our version of this problem (a gravity assist from Jupiter). Treat Jupiter's orbit as a circle of radius R = 7.78 × 10¹¹ m around the Sun. "
  "G = 6.67 × 10⁻¹¹ N·m²/kg², Sun's mass 1.99 × 10³⁰ kg, Jupiter's mass M = 1.90 × 10²⁷ kg, Jupiter's radius B = 6.98 × 10⁷ m. "
  "In the Sun's frame Jupiter moves along −x with speed V; a probe of mass 825 kg approaches moving along +y at v0 = 1.00 × 10⁴ m/s.\n"
  "(a) Find Jupiter's orbital speed V.\n"
  "(b) On the Sun–Jupiter line, how far from Jupiter do the two pulls on the probe balance?\n"
  "(c) Far from Jupiter, find the probe's speed v′ and its angle θ0 to the x axis in Jupiter's frame, and its energy E there.\n"
  "(d) The probe must not pass closer than 3B to Jupiter's centre. Find the smallest allowed aiming distance (impact parameter) b and the largest turning angle of its path in Jupiter's frame.\n"
  "(e) With that largest turn, what is the probe's final speed in the Sun's frame?",
  "(a) V ≈ 1.31 × 10⁴ m/s; (b) ≈ 2.33 × 10¹⁰ m (about 0.030 R); (c) v′ ≈ 1.65 × 10⁴ m/s, θ0 ≈ 37.4°, E ≈ 112 GJ; "
  "(d) b ≈ 4.90 × 10⁸ m (about 7B), turn ≈ 87.4°; (e) ≈ 2.62 × 10⁴ m/s.",
  "In Jupiter's frame the fly-by is an ordinary hyperbolic orbit: the probe leaves with the same speed it came in, only turned. "
  "Turning that velocity and then adding Jupiter's own motion back is what makes the probe faster in the Sun's frame.",
  ["(a) Circular orbit: V²/R = GM_sun/R², so V = √(GM_sun/R) = 1.306 × 10⁴ m/s.",
   "(b) GM/ρ² = GM_sun/(R − ρ)² gives ρ = R√M/(√M_sun + √M) = 0.0300R = 2.33 × 10¹⁰ m.",
   "(c) Change frames by subtracting Jupiter's velocity: v′x = V, v′y = v0. So v′ = √(V² + v0²) = 1.65 × 10⁴ m/s, θ0 = arctan(v0/V) = 37.4°, and far away E = ½mv′² = 112 GJ.",
   "(d) Angular momentum and energy are conserved in Jupiter's frame: b v′ = r_min v_max and ½v′² = ½v_max² − GM/r_min. "
   "Eliminating v_max: b² = r_min² + 2GM r_min/v′². With r_min = 3B this gives b = 4.90 × 10⁸ m.",
   "The orbit's eccentricity is ε = √(1 + b²v′⁴/(GM)²) ≈ 1.38, and a hyperbola turns the velocity by χ with sin(χ/2) = 1/ε, so χ ≈ 1.526 rad = 87.4°.",
   "(e) Turn the Jupiter-frame velocity by χ (in the sense that swings it toward Jupiter's direction of motion): angle θ0 + χ to the x axis. "
   "Add Jupiter's velocity (−V, 0): components v′cos(θ0 + χ) − V and v′sin(θ0 + χ). Their size is 2.62 × 10⁴ m/s."],
  "Energy bookkeeping: the probe's Sun-frame kinetic energy rises from ½m(1.00 × 10⁴)² to ½m(2.62 × 10⁴)², which Jupiter supplies from its orbital motion; "
  "with Jupiter's huge mass its speed changes by far less than a millimetre per second ✓.",
  "Expecting the probe to speed up in Jupiter's frame. It cannot: there it comes out with exactly the speed it went in with. All the gain comes from changing frames.")

q("OFF-IPHO-2005-T1",
  "Our version of this problem (a satellite that gets a sideways kick). Earth radius R_T = 6.37 × 10⁶ m, g = 9.81 m/s², sidereal day T0 = 24.0 h. "
  "A geostationary satellite of mass m moves on a circular equatorial orbit of radius r0.\n"
  "(a) Find r0, then the speed v0 in terms of g, R_T and r0, and the angular momentum L0 and energy E0 in terms of m, v0, g and R_T.\n"
  "(b) A faulty engine gives the satellite an extra speed Δv = βv0 pointing straight outward (radially), with β = 1/4. "
  "Find the new orbit's eccentricity, its farthest and nearest distances from Earth's centre, and its period.\n"
  "(c) What is the smallest β that lets the satellite escape? For that β, how close does it pass to Earth? For larger β, what speed does it keep far away?",
  "(a) r0 = (gR_T²T0²/4π²)^(1/3) ≈ 4.22 × 10⁷ m, v0 = R_T√(g/r0) ≈ 3.07 × 10³ m/s, L0 = mgR_T²/v0, E0 = −½mv0²; "
  "(b) eccentricity β = 0.25, r_max = r0/(1 − β) ≈ 5.63 × 10⁷ m, r_min = r0/(1 + β) ≈ 3.38 × 10⁷ m, period T0(1 − β²)^(−3/2) ≈ 26.4 h; "
  "(c) β = 1, closest approach r0/2 ≈ 2.11 × 10⁷ m, v∞ = v0√(β² − 1).",
  "A radial kick adds energy but no angular momentum, so the orbit keeps the same 'width' parameter r0 and only becomes more stretched.",
  ["(a) Gravity gives the centripetal force: GMm/r0² = mv0²/r0, with GM = gR_T² and v0 = 2πr0/T0. So r0³ = gR_T²T0²/(4π²): r0 = 4.22 × 10⁷ m.",
   "Then v0 = √(GM/r0) = R_T√(g/r0) = 3.07 × 10³ m/s, L0 = mr0v0 = mgR_T²/v0 (using r0 = gR_T²/v0²), and E0 = ½mv0² − mgR_T²/r0 = −½mv0².",
   "(b) The kick is perpendicular to the velocity, so L = L0 still. The energy becomes E = E0 + ½mβ²v0² = −½mv0²(1 − β²).",
   "For a Kepler ellipse the semi-latus rectum is l = L²/(m²GM) = r0 (unchanged), and E = −GMm(1 − ε²)/(2l) = −½mv0²(1 − ε²). Comparing: ε = β.",
   "So r = r0/(1 + β cos φ): r_max = r0/(1 − β) = 5.63 × 10⁷ m and r_min = r0/(1 + β) = 3.38 × 10⁷ m. The kick point (r = r0) is where the position is at 90° to the major axis.",
   "Semi-major axis a = r0/(1 − β²), and by Kepler's third law T = T0(a/r0)^(3/2) = T0(1 − β²)^(−3/2) = 26.4 h.",
   "(c) Escape needs E ≥ 0, i.e. β ≥ 1. At β = 1 the orbit is a parabola with l = r0, whose nearest point is l/2 = r0/2 = 2.11 × 10⁷ m.",
   "For β > 1 energy conservation far away gives ½mv∞² = ½mv0²(β² − 1), so v∞ = v0√(β² − 1)."],
  "At r_max the speed is L/(mr_max) = v0(1 − β) and at r_min it is v0(1 + β); both give the same energy −½mv0²(1 − β²) ✓.",
  "Thinking the outward kick raises the whole orbit. It does not: the satellite now swings both farther out and closer in, around the same r0.")

q("OFF-IPHO-2010-T1",
  "Our version of this problem (an image charge in a grounded metal sphere). A point charge q sits at distance d from the centre of a grounded metal sphere of radius R (d > R). "
  "Outside the sphere, the field of the charges induced on the metal equals that of one imaginary 'image' charge q′ inside it. Use k = 1/(4πε0).\n"
  "(a) What is the sphere's potential? Find q′ and its distance d′ from the centre.\n"
  "(b) Find the force on q. Is it attractive?\n"
  "(c) Point A lies on the line through the centre and q, beyond q, at distance r from the centre. Find the field at A, its form when r is very large, and when the sphere screens q completely.\n"
  "(d) Gravity is ignored. The charge (mass m) hangs on a thread of length L from a pivot at distance l from the centre, so at rest it is at distance l − L, on the line to the centre. "
  "Find the frequency of small swings.\n"
  "(e) Find the energy of interaction between q and the induced charges, the energy among the induced charges, and the total.",
  "(a) V = 0; q′ = −qR/d, d′ = R²/d; (b) F = kq²Rd/(d² − R²)², attractive; (c) E = kq/(r − d)² − k(qR/d)/(r − R²/d)², far away ≈ kq(1 − R/d)/r², zero when d → R; "
  "(d) ω = q/((l − L)² − R²) × √(Rl/(4πε0 mL)); (e) −kq²R/(d² − R²), +kq²R/(2(d² − R²)), total −kq²R/(2(d² − R²)).",
  "Choose q′ and d′ so that the potential is zero at every point of the sphere; outside, the image then gives exactly the true field.",
  ["(a) Grounded means V = 0. For a point at angle α on the sphere, zero potential needs q²(R² + d′² − 2Rd′cos α) = q′²(R² + d² − 2Rd cos α) for every α.",
   "Matching the cos α terms and the constant terms gives q′ = −qR/d and d′ = R²/d (inside the sphere, on the line to q).",
   "(b) The force on q is the attraction of q′ at distance d − d′ = (d² − R²)/d: F = k|qq′|/(d − d′)² = kq²Rd/(d² − R²)².",
   "(c) At A, q is at distance r − d and q′ at r − R²/d, both fields along the line: E = kq/(r − d)² − k(qR/d)/(r − R²/d)².",
   "For r ≫ d both distances are ≈ r, so E ≈ kq(1 − R/d)/r²: from far away the pair looks like one charge q(1 − R/d). This is zero when d → R, so the sphere then screens q completely.",
   "(d) For a small angle α, the force on q (toward the centre) makes an angle γ ≈ αl/(l − L) with the thread, so its part across the thread is F × αl/(l − L), with F taken at d = l − L.",
   "Newton's law along the swing: mLα'' = −F l α/(l − L). So ω² = Fl/(mL(l − L)) = kq²Rl/(mL((l − L)² − R²)²), which gives the stated ω.",
   "(e) Interaction of q with the induced charges equals its interaction with the image: kqq′/(d − d′) = −kq²R/(d² − R²).",
   "The induced charges sit where the potential (from q and themselves) is zero, so their mutual energy is minus half of their energy with q: +kq²R/(2(d² − R²)).",
   "Total: −kq²R/(2(d² − R²)). Check by work: −∫ from d to ∞ of F dx = −kq²R/(2(d² − R²)) ✓."],
  "We checked numerically that q′ = −qR/d, d′ = R²/d makes the potential zero all around the sphere (to 10⁻¹⁶), and a simulated pendulum gives the same ω as the formula to 8 digits ✓.",
  "Giving the total energy as kqq′/(d − d′). That counts the work twice: the induced charges also rearrange, which brings the factor ½.")
