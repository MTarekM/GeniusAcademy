"""IPhO theory problems 1974-1977: our own restatements and solutions.

Rewritten in our own words, with our own numbers where the original leaves
values to a figure ("Our version"). Results recomputed by code on 2026-12-17
and checked against the official solutions. The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1974-T2",
  "A flat transparent plate lies between the lines y = 0 and y = d. Its refractive index changes only across its width, with the distance x from one edge: n(x) = nA/(1 − x/r), with nA = 1.2 and r = 13 cm. "
  "A ray of light enters at the point A (x = 0, y = 0) travelling straight into the plate (along y), and leaves through the far face y = d at a point B, at an angle of 30° to the face's normal, into air.\n"
  "Find the refractive index at B, the path of the ray, and the thickness d.",
  "nB = 1.3; the ray follows the circle (x − r)² + y² = r² of radius 13 cm; it leaves at xB = 1 cm, and d = 5 cm.",
  "Split the plate into thin strips of constant n parallel to the ray's start. Snell's law across each strip says n × sin(angle to the x direction's normal) stays the same along the whole ray.",
  ["Let β be the angle between the ray and the x axis. Across strips where only x changes, Snell's law gives n(x) sin β = constant. At A the ray is along y, so sin β = 1 and the constant is nA = 1.2.",
   "At B the ray leaves through the face y = d. Inside, its angle to that face's normal (the y direction) is γ with sin γ = cos β. Snell at the face: nB sin γ = sin 30° = 0.5.",
   "Since nB sin β = nA, nB² cos²β = nB² − nA². So nB² − 1.44 = 0.25, nB = 1.3.",
   "Where is n = 1.3? 1.2/(1 − x/13) = 1.3 gives x = 1 cm.",
   "The path: sin β = nA/n = 1 − x/r. A circle centred at (r, 0) of radius r through A has exactly this property (its direction makes sin β = (r − x)/r with the x axis), so the ray runs along (x − r)² + y² = r².",
   "At x = 1 cm: y² = 13² − 12² = 25, so d = 5 cm."],
  "At B, sin γ = cos β = 5/13 and 1.3 × 5/13 = 0.5 = sin 30° ✓.",
  "Applying Snell's law only at the surfaces. Inside a plate whose index keeps changing, the ray bends all the way along.")

q("OFF-IPHO-1974-T3",
  "Our version. An engine uses a cylinder with a piston and two special membranes: one lets only gas G pass (not air), the other lets only air pass (not G). "
  "A large tank holds pure G at atmospheric pressure p0, and the outside air is also at p0; everything stays at the same temperature. "
  "Each cycle lets a volume V0 of G into the cylinder, lets it expand slowly to volume Vk while air also enters freely through its membrane, then sweeps the mixture out and repeats.\n"
  "(a) Find the work per cycle.\n(b) Is there a theoretical upper limit on the work (or power) of such an engine?\n(c) Does it break the second law of thermodynamics, since it uses no temperature difference?",
  "(a) W = p0V0 ln(Vk/V0); (b) no theoretical limit: the work grows without bound as Vk/V0 grows (and with V0); (c) no: the work comes from the irreversible mixing of G with air, not from a single heat source in a cycle.",
  "Through its own membrane the air keeps the same pressure on both sides, so it pushes nothing; only gas G, expanding at constant temperature from p0 down, does net work, exactly like an isothermal expansion.",
  ["(a) G behaves alone: its partial pressure falls as p = p0V0/V while it expands at constant temperature.",
   "Work = ∫ p dV from V0 to Vk = p0V0 ln(Vk/V0).",
   "(b) ln grows without bound. A simple picture: each doubling of the volume adds at least p0V0/2 of work, so n doublings give at least n × p0V0/2. Making V0 or Vk/V0 larger, or the cycle faster, gives as much work or power as you like in principle.",
   "(c) The heat taken from the surroundings becomes work, but the state of the world changes: G ends up mixed into the air. Undoing that mixing would cost at least the same work, so no law is broken."],
  "Units: p0V0 is pressure × volume = energy ✓. With Vk = V0 (no expansion) the work is ln 1 = 0 ✓.",
  "Counting the air's pressure as doing work on the piston. Air is on both sides of its membrane at p0, so its push cancels.")

q("OFF-IPHO-1975-T1",
  "A straight rod passes through a vertical axis and rotates about it at a constant rate ω, keeping a fixed angle α with the horizontal. A small bead can rest on the rod; "
  "the friction coefficient is μ = tan β.\n"
  "(a) If the rod does not turn, when does the bead stay put?\n"
  "(b) When the rod turns, for which distances r from the axis can the bead stay at rest on the rod?",
  "(a) When α ≤ β (tan α ≤ μ). (b) For g tan(α − β)/ω² ≤ r ≤ g tan(α + β)/ω² (if α ≤ β the lower limit is 0); the bead can sit anywhere along the rod within that band, at rod distance r/cos α.",
  "In the turning frame, add the outward 'centrifugal' force mω²r. With no friction the bead sits where the slope pull and outward pull balance (ω²r = g tan α); friction widens that point into a band.",
  ["(a) Along the rod, gravity pulls down the slope with mg sin α; the normal force is mg cos α, so friction can hold up to μmg cos α. It stays when tan α ≤ μ = tan β, i.e. α ≤ β.",
   "(b) Along the rod (up-slope positive): mω²r cos α − mg sin α. Normal force: N = mg cos α + mω²r sin α.",
   "It stays when |mω²r cos α − mg sin α| ≤ μN.",
   "If it tends to slide out: ω²r(cos α − μ sin α) ≤ g(sin α + μ cos α), which with μ = tan β gives ω²r ≤ g tan(α + β).",
   "If it tends to slide in: g(sin α − μ cos α) ≤ ω²r(cos α + μ sin α), giving ω²r ≥ g tan(α − β). When α ≤ β this is automatic, so any r from 0 works up to the upper limit."],
  "With no friction (β = 0) the band shrinks to the single radius r = g tan α/ω², the familiar balance point of a bead on a spinning rod ✓.",
  "Using the same normal force mg cos α as on a still rod. The outward pull also presses the bead into the rod, adding mω²r sin α.")

q("OFF-IPHO-1976-T2",
  "A horizontal cylinder is split by a valve. The left part (fixed volume 11.2 L) holds 12 g of helium at 273 K and 600 kPa. "
  "The right part holds 2 g of helium at 273 K and 100 kPa in 11.2 L, closed by a movable piston with the outside air (100 kPa) behind it. "
  "With the valve shut, we push the piston slowly and with no heat exchange until the right gas reaches 600 kPa; then we open the valve, and keep pushing until the total volume is 11.2 L. "
  "Helium: γ = 5/3, molar heat at constant volume 3R/2, R = 8.31 J/(mol·K). The cylinder lets no heat through. How much work do we do?",
  "About 3.6 kJ (4.75 kJ done on the gas, of which the outside air supplies 1.12 kJ).",
  "Each squeeze is adiabatic, so the work done on the gas equals the rise of its internal energy nCvΔT. Opening the valve does no work, and the total internal energy is shared.",
  ["Right gas (0.5 mol): adiabatic from 100 to 600 kPa. V = 11.2 × (1/6)^(3/5) = 3.82 L and T = 273 × 6^0.4 ≈ 559 K. Work on it: 0.5 × 12.47 × 286 ≈ 1.78 kJ.",
   "Open the valve (no work, no heat): internal energy is conserved, so 3 mol at 273 K and 0.5 mol at 559 K settle at T = (3 × 273 + 0.5 × 559)/3.5 ≈ 314 K.",
   "Now 3.5 mol fill 11.2 + 3.82 = 15.02 L. Adiabatic squeeze to 11.2 L: T × V^(2/3) stays the same, so T = 314 × (15.02/11.2)^(2/3) ≈ 382 K. Work on gas: 3.5 × 12.47 × 68 ≈ 2.96 kJ.",
   "Total on the gas ≈ 4.75 kJ. The piston moved a total of 11.2 L, and the outside air at 100 kPa pushed it by 100 kPa × 11.2 L = 1.12 kJ. We supply the rest: ≈ 3.6 kJ."],
  "Final pressure: 3.5 × 8.31 × 382/0.0112 ≈ 990 kPa, higher than 600 kPa, as a squeeze should give ✓.",
  "Forgetting the outside air. It pushes the piston too, so it does part of the work for us.")

q("OFF-IPHO-1977-T1",
  "An ideal four-stroke petrol engine cycle: the fuel–air mixture (an ideal gas with γ = 1.40) is drawn in at 0.10 MPa and 300 K, squeezed adiabatically to 1/9.5 of its volume, "
  "ignited so that its pressure doubles at constant volume, expands adiabatically back to the full volume, and is released at constant volume.\n"
  "(a) Find pressure and temperature at each corner of the cycle.\n(b) Find the efficiency.\n(c) Why is a real engine worse?",
  "(a) After compression 2.34 MPa, 738 K; after ignition 4.68 MPa, 1476 K; after expansion 0.20 MPa, 600 K; (b) η = 1 − 9.5^(−0.4) ≈ 59 %; "
  "(c) real gas is not ideal, the changes are not sudden or truly adiabatic, there is friction and heat loss, so the real diagram has rounded corners and less area.",
  "Use pV^γ = const and TV^(γ−1) = const on the adiabatic parts, and p ∝ T on the constant-volume parts.",
  ["Compression by ε = 9.5: p2 = 0.1 × 9.5^1.4 = 2.34 MPa and T2 = 300 × 9.5^0.4 = 738 K.",
   "Ignition at constant volume doubles p, so it doubles T: p3 = 4.68 MPa, T3 = 1476 K.",
   "Expansion by 9.5: p4 = p3/9.5^1.4 = 0.20 MPa and T4 = T3/9.5^0.4 = 600 K, exactly twice the start, so the release step brings it back to 300 K.",
   "Heat in (2→3): Cv(T3 − T2). Heat out (4→1): Cv(T4 − T1). Efficiency = 1 − (T4 − T1)/(T3 − T2) = 1 − 300/738 ≈ 0.594.",
   "This equals 1 − ε^(1−γ): it depends only on the squeeze ratio, not on how hot the ignition makes it."],
  "Carnot between the same extremes (300 K and 1476 K) would be 80 %; our cycle is lower, as it must be ✓.",
  "Using 1 − T1/T3 (the Carnot formula). The heat is not all taken in at the top temperature.")

q("OFF-IPHO-1977-T2",
  "Our version. A vertical soap film 2 cm × 3 cm (refractive index 1.33, density 1000 kg/m³) is lit by white light falling at 30° to its normal. "
  "We look at the reflected light and see green light of 500 nm reinforced.\n"
  "Which film thicknesses give this, and what is the film's mass for the three thinnest cases? Could you weigh it on a lab balance?",
  "Thicknesses dk = (2k + 1)d0 with d0 = λ/(4√(n² − sin²α)) ≈ 1.01 × 10⁻⁷ m; masses ≈ 0.061, 0.18 and 0.30 mg (ratio 1 : 3 : 5) — too light for an ordinary lab balance.",
  "Light reflected from the front and the back of the film interfere. The back reflection travels an extra 2nd cos β, and the front reflection gets an extra half-wave flip, so reinforcement needs that extra path to be an odd number of half-waves.",
  ["Inside the film the angle β satisfies sin 30° = 1.33 sin β, so n cos β = √(n² − sin²α) = √(1.769 − 0.25) ≈ 1.232.",
   "Reinforcement: 2d n cos β = (2k + 1)λ/2, so dk = (2k + 1)λ/(4 × 1.232).",
   "k = 0: d0 = 500 nm/4.93 ≈ 101 nm; then 304 nm and 507 nm.",
   "Mass = density × area × thickness = 1000 × 6 × 10⁻⁴ × dk: about 6.1 × 10⁻⁸ kg = 0.061 mg, then 0.18 mg and 0.30 mg. Ordinary balances read to about 0.1–1 mg, so this is hopeless to weigh."],
  "At normal incidence the thinnest film would be λ/(4n) = 94 nm; at 30° it must be a little thicker (101 nm), since the light crosses it at a slant ✓.",
  "Forgetting the half-wave flip at the front surface, which changes the condition from whole waves to odd half-waves.")

q("OFF-IPHO-1977-T3",
  "Electrons leave a gun after being accelerated through 1000 V, along a direction at α = 60° to a line, and must hit a target on that line 5.0 cm away. A uniform magnetic field is used to steer them. "
  "Electron mass 9.11 × 10⁻³¹ kg, charge 1.60 × 10⁻¹⁹ C.\n"
  "(a) The field points at right angles to the plane of the motion. What field strength makes the electrons hit the target?\n"
  "(b) Now the field points along the line from gun to target. Which field strengths work, if the field cannot exceed 0.03 T?",
  "(a) B = (2 sin α/d)√(2Um/e) ≈ 3.7 × 10⁻³ T; (b) B = N × (2π cos α/d)√(2Um/e) ≈ N × 6.7 × 10⁻³ T for N = 1, 2, 3, 4 (6.7, 13.4, 20.1 and 26.8 mT).",
  "A perpendicular field bends the beam into a circle; a field along the line makes a corkscrew whose turns must land exactly on the target.",
  ["Speed: ½mv² = eU gives v = √(2eU/m) ≈ 1.88 × 10⁷ m/s, and mv = √(2Ume) ≈ 1.71 × 10⁻²³ kg·m/s.",
   "(a) The circle must pass through gun and target, a chord of length d, leaving at angle α to it: chord = 2r sin α, so r = d/(2 sin α). With r = mv/(eB): B = 2 sin α × mv/(e d) ≈ 3.7 mT.",
   "(b) Along the field the electron keeps speed v cos α; across it, it circles with period 2πm/(eB). It meets the line again after each full turn.",
   "To land on the target after N turns: d = v cos α × N × 2πm/(eB), so B = N × 2π cos α × mv/(e d) ≈ N × 6.7 mT.",
   "B < 0.03 T allows N = 1, 2, 3, 4."],
  "For (a), r = 0.05/(2 × 0.866) = 2.9 cm, and mv/(eB) with B = 3.7 mT gives 2.9 cm ✓.",
  "In (b), using the full speed v for the travel along the field. Only the part v cos α carries the electron toward the target.")
