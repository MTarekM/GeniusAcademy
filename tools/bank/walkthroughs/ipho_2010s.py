"""IPhO theory problems from the 2010s: our own restatements and solutions.

Rewritten in our own words; results recomputed by code on 2026-12-17 and
checked against the official solutions. Parts that need the original's
figures are replaced by our own data ("Our version"). The original stays as
the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-2013-T1",
  "Our version (the Maribo meteorite). In January 2009 a meteoroid was filmed crossing the sky; a 25 g piece of it was later found near Maribo, Denmark. "
  "From the video its speed on entering the atmosphere was v = 28.6 km/s.\n"
  "(a) Its rock needs 2.1 × 10⁶ J per kg to heat up and melt completely. How many times larger is its kinetic energy than that?\n"
  "(b) Rubidium-87 decays to strontium-87 (half-life 4.9 × 10¹⁰ years). Minerals from the meteorite give ⁸⁷Sr/⁸⁶Sr = 0.700 at ⁸⁷Rb/⁸⁶Sr = 0 and 0.712 at ⁸⁷Rb/⁸⁶Sr = 0.25, on a straight line. Find the meteorite's age.\n"
  "(c) Comet Encke, its possible parent, comes as close as 4.95 × 10¹⁰ m to the Sun and goes as far as 6.16 × 10¹¹ m. Find its period (Earth's orbit radius 1.496 × 10¹¹ m).\n"
  "(d) An asteroid of radius 5.0 km and density 3.0 × 10³ kg/m³ hits the Earth at 25 km/s and sticks. The Earth's moment of inertia is 0.83 × (2/5)MR² (M = 5.97 × 10²⁴ kg, R = 6.371 × 10⁶ m). "
  "Find the tilt of the Earth's axis if it hits the North Pole, and the change in day length if it hits the equator straight down or along the ground (east-west).\n"
  "(e) What is the largest possible speed with which a body from the solar system can hit the Earth?",
  "(a) about 200 times; (b) about 3.3 × 10⁹ years; (c) about 3.3 years; (d) axis tilt 4.3 × 10⁻⁸ rad (the pole moves 0.27 m); straight down: the day gets 68 µs longer; along the ground: up to about 3.7 ms shorter or longer; (e) about 73 km/s.",
  "Each part is a different conservation law: energy (melting), the decay law (dating), Kepler's third law (the comet), angular momentum (the impacts) and energy again (the fastest impact).",
  ["(a) Kinetic energy per kg = ½v² = ½ × (28 600)² = 4.1 × 10⁸ J/kg; divided by 2.1 × 10⁶ J/kg this is about 195. So most of the meteoroid melts and burns away.",
   "(b) Each decayed Rb-87 atom becomes Sr-87: Sr87(now) = Sr87(start) + Rb87(now) × (e^(λt) − 1). Dividing by Sr86 gives a straight line whose slope is e^(λt) − 1.",
   "Slope = (0.712 − 0.700)/0.25 = 0.048, so t = ln(1.048)/λ with λ = ln2/(4.9 × 10¹⁰ y): t ≈ 3.3 × 10⁹ years.",
   "(c) Semi-major axis a = ½(4.95e10 + 6.16e11) = 3.33 × 10¹¹ m. Kepler: T = (a/a_E)^1.5 × 1 year = (2.225)^1.5 ≈ 3.32 years.",
   "(d) I = 0.83 × 0.4 × 5.97e24 × (6.371e6)² = 8.05 × 10³⁷ kg m², ω = 2π/86 400 s, L = Iω = 5.85 × 10³³. Asteroid mass m = (4/3)π(5000)³ × 3000 = 1.57 × 10¹⁵ kg, its angular momentum about the centre if it hits tangentially: mvR = 2.50 × 10²⁶.",
   "At the North Pole the asteroid's angular momentum is sideways to the Earth's, so the axis tilts by L_ast/L = 4.3 × 10⁻⁸ rad; the pole moves R × that ≈ 0.27 m.",
   "Straight down at the equator: no angular momentum is added, but I grows by mR², ΔI/I = 7.9 × 10⁻¹⁰; the day lengthens by 86 400 s × 7.9e-10 ≈ 68 µs.",
   "Along the equator: the asteroid adds or removes L_ast, and the day changes by 86 400 s × L_ast/L ≈ 3.7 ms.",
   "(e) Fastest case: a body falling from far away (speed √(2GM_sun/a_E) = 42.1 km/s at Earth's orbit) hits the Earth head-on (Earth's orbital speed 29.8 km/s), then falls in the Earth's gravity: v = √((42.1 + 29.8)² + 11.2²) ≈ 72.8 km/s."],
  "Order-of-magnitude sense: even a dinosaur-killing asteroid changes the day by milliseconds, because the Earth's spin carries 10⁷ times more angular momentum ✓.",
  "(d) Expecting a straight-down hit to change nothing. It adds no angular momentum, but it adds mass far from the axis, so the Earth spins slightly slower, like a skater opening the arms.")

q("OFF-IPHO-2014-T3",
  "A gas between two flat electrodes (area S, distance L) carries a current only because an external ionizer creates Z electron–ion pairs per unit volume per second. "
  "Electrons and ions recombine at the rate r·ne·ni per unit volume per second. Both kinds of charge drift in a field E with speed βE (β is the 'mobility').\n"
  "(a) With no voltage, the ionizer is switched on at t = 0 with no charges present. Find ne(t).\n"
  "(b) One ionizer alone gives a steady density n1 = 1.20 × 10¹¹ cm⁻³ and another alone n2 = 1.60 × 10¹¹ cm⁻³. Find the steady density with both on.\n"
  "(c) A voltage U is applied. Assume the densities stay uniform, and that charges leave the gas only by recombining or by reaching the electrodes. Find the current I.\n"
  "(d) Find the resistivity of the gas at small voltage, and the largest current possible.",
  "(a) ne = √(Z/r) tanh(√(Zr) t); (b) √(n1² + n2²) = 2.00 × 10¹¹ cm⁻³; (c) I = (2eβ²U²S/(rL³))[√(1 + rZL⁴/(β²U²)) − 1]; (d) ρ = (1/(2eβ))√(r/Z); the current saturates at eZSL.",
  "Pairs are made at a steady rate and destroyed at a rate that grows like n². The density rises until the two rates balance, at n = √(Z/r).",
  ["(a) Electrons and ions are made and lost in pairs, so ne = ni = n and dn/dt = Z − rn². Try n = a tanh(bt): its derivative ab(1 − tanh²) must equal Z − ra²tanh², so ab = Z and ra² = ab.",
   "Hence a = √(Z/r) and b = √(Zr): n rises and levels off at √(Z/r) after a time of about 1/√(Zr).",
   "(b) Steady state: n² = Z/r. Ionizers add their Z's, so n² = n1² + n2² and n = √(1.44 + 2.56) × 10¹¹ = 2.00 × 10¹¹ cm⁻³ (a 'Pythagoras' of densities).",
   "(c) Count electrons in the whole gas each second: made = recombined + collected. Every electron that leaves reaches the anode, where it carries the whole current, so I/e leave per second: ZSL = rn²SL + I/e. In the middle of the gap electrons and ions share the current: I = 2enβ(U/L)S.",
   "Eliminating n gives a quadratic in I whose positive root is I = (2eβ²U²S/(rL³))[√(1 + rZL⁴/(β²U²)) − 1].",
   "(d) Small U: expand the square root: I ≈ 2eβ√(Z/r)·(U/L)·S, which is Ohm's law with conductivity 2eβn, so ρ = 1/(2eβ√(Z/r)). Large U: √(1 + ε) − 1 ≈ ε/2, so I → eZSL: every pair created is collected before it can recombine."],
  "Dimensions: Z/r has units (m⁻³ s⁻¹)/(m³ s⁻¹) = m⁻⁶, so √(Z/r) is a density ✓. The saturation current eZSL is just (charge per pair) × (pairs made per second) ✓.",
  "Thinking a gas obeys Ohm's law at all voltages. Once the field sweeps charges out faster than they recombine, more voltage gives no more current.")

q("OFF-IPHO-2015-T1",
  "Take the Sun's luminosity L = 3.85 × 10²⁶ W, radius R = 7.00 × 10⁸ m and distance d0 = 1.50 × 10¹¹ m.\n"
  "(a) Treating the Sun as a black body, find its surface temperature Ts.\n"
  "(b) Use Wien's form of the black-body spectrum: power per unit frequency reaching an area A on Earth is u(ν) = A(R²/d0²)(2πh/c²)ν³e^(−hν/kTs). Find the total power P_in on A.\n"
  "(c) A solar cell turns each photon with energy above its band gap Eg into exactly Eg of useful energy (the rest is lost as heat), and photons below Eg are wasted. With xg = Eg/(kTs), find the efficiency η(xg).\n"
  "(d) Find the best band gap and the largest efficiency.",
  "(a) Ts ≈ 5760 K; (b) P_in = 12πk⁴Ts⁴R²A/(c²h³d0²); (c) η = xg(xg² + 2xg + 2)e^(−xg)/6; (d) best xg ≈ 2.27, i.e. Eg ≈ 1.13 eV (close to silicon's 1.11 eV), giving η ≈ 46%.",
  "Count photons, not just energy. Each useful photon gives only Eg, so a small gap wastes the extra energy of blue photons, and a large gap throws away the many red photons. The best gap balances the two.",
  ["(a) Stefan's law: L = 4πR²σTs⁴, so Ts = (3.85e26/(4π × (7e8)² × 5.67e-8))^(1/4) ≈ 5.76 × 10³ K.",
   "(b) Put x = hν/(kTs): P_in = A(R²/d0²)(2πh/c²)(kTs/h)⁴ ∫x³e^(−x)dx, and ∫₀^∞ x³e^(−x)dx = 6. So P_in = 12πk⁴Ts⁴R²A/(c²h³d0²).",
   "(c) Photons per unit frequency: u(ν)/(hν) = A(R²/d0²)(2π/c²)ν²e^(−hν/kTs). Useful power = Eg × (number of photons above νg) = (same prefactor) × xg ∫_xg^∞ x²e^(−x)dx.",
   "∫_xg^∞ x²e^(−x)dx = (xg² + 2xg + 2)e^(−xg). Dividing by P_in: η = xg(xg² + 2xg + 2)e^(−xg)/6.",
   "(d) dη/dxg = 0 gives (−xg³ + xg² + 2xg + 2)e^(−xg) = 0, solved numerically: xg ≈ 2.27. Then Eg = 2.27 × kTs ≈ 1.13 eV and η ≈ 0.457."],
  "η(0) = 0 (every photon gives nothing) and η → 0 for a huge gap (no photons absorbed) ✓, so a maximum in between must exist. Real silicon cells reach about 25%, below this ideal 46%, because of further losses.",
  "Thinking a cell can use all of a photon's energy. Anything above the gap turns into heat within picoseconds, which is why one gap caps the efficiency.")

q("OFF-IPHO-2017-T2",
  "Our version (natural hazards in Indonesia).\n"
  "(a) In an explosive eruption, magma (mass mm, temperature Tm, specific heat cm) mixes suddenly with water (mass mw, temperature Tw, specific heat cw) at constant volume. Ignoring latent heats, find the mixture's temperature Te, "
  "and its pressure if it behaves as an ideal gas with molar volume v.\n"
  "(b) The speed of the erupting gas depends only on its pressure p, volume V and mass m. Find the form of this dependence by dimensional analysis.\n"
  "(c) An earthquake starts 15 km below the surface. A seismometer 22.5 km away horizontally from the point above it records the first (P) wave 4.7 s after the quake. Find the speed of P waves in the crust.",
  "(a) Te = (mwcwTw + mmcmTm)/(mwcw + mmcm), p = RTe/v; (b) u = K√(pV/m) with K a pure number; (c) about 5.8 km/s.",
  "Heat given by the magma equals heat taken by the water (no heat lost in an instant). Dimensional analysis: only one combination of p, V and m has the units of a speed.",
  ["(a) Energy balance: mwcw(Te − Tw) + mmcm(Te − Tm) = 0, so Te is the 'heat-capacity-weighted' average of the two temperatures.",
   "Ideal gas per mole: pv = RTe, so p = RTe/v.",
   "(b) Write u = K p^a V^b m^c. Units: m s⁻¹ = (kg m⁻¹ s⁻²)^a (m³)^b (kg)^c. Seconds: −2a = −1, so a = ½; kilograms: a + c = 0, so c = −½; metres: −a + 3b = 1, so b = ½.",
   "So u = K√(pV/m): pV/m is energy per unit mass, and its square root is a speed.",
   "(c) Straight-line distance from the source to the station: √(22.5² + 15²) = 27.0 km. Speed = 27.0/4.7 ≈ 5.8 km/s."],
  "u = √(pV/m) for air at 1 atm gives √(10⁵/1.2) ≈ 290 m/s, the size of the speed of sound ✓, so the formula is sensible.",
  "(c) Dividing the horizontal distance 22.5 km by the time. The wave starts 15 km underground, so the path is the slanted line from the source.")
