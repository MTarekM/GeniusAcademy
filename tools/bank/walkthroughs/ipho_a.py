"""IPhO theory problems: our own restatements and student-friendly solutions (batch A).

Each restatement is written in our own words from the official problem; the
original stays as the reference link on the record. Every number below was
recomputed by code on 2026-12-17 and matches the official solutions.
Where only part of a long problem is covered, the restatement says so.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1987-T1",
  "Moist air flows over a mountain range without exchanging heat with its surroundings. "
  "Station M0 at the foot of the mountain and station M3 on the far side both read 100 kPa; "
  "the ridge station M2 reads 70 kPa. The air at M0 is at 20 °C. Clouds start to form "
  "(at point M1) when the rising air reaches 84.5 kPa. Each square metre of ground has "
  "2000 kg of air above it flowing up the slope, and that air takes 1500 s to reach the ridge. "
  "On the way from M1 to M2, 2.45 g of water per kg of air falls as rain.\n"
  "Use: air is an ideal gas with cp = 1005 J/(kg·K) and γ = cp/cv = 1.4; air density at M0 is "
  "1.189 kg/m³; latent heat of condensation 2500 kJ/kg; g = 9.81 m/s². Ignore the effect of "
  "the water vapour on the heat capacity and density of the air.\n"
  "(a) Find the temperature T1 at the cloud base M1.\n"
  "(b) Find the height h1 of the cloud base above M0, taking the air density to fall linearly with height.\n"
  "(c) Find the temperature T2 at the ridge.\n"
  "(d) How deep (in mm) is the rain that falls in 3 hours, if it falls evenly between M1 and M2?\n"
  "(e) Find the temperature T3 at M3 and compare the air there with the air at M0.",
  "(a) T1 ≈ 279 K; (b) h1 ≈ 1410 m; (c) T2 ≈ 271 K; (d) about 35 mm; "
  "(e) T3 ≈ 300 K: the air arrives on the far side warmer (by about 7 K) and drier than it started (a föhn wind).",
  "Rising air expands and cools without heat exchange (adiabatic), so use T ∝ p^((γ−1)/γ). "
  "Inside the cloud, condensing water releases heat, which we add on separately.",
  ["(a) Dry adiabatic rise: T1 = T0 (p1/p0)^((γ−1)/γ) = 293.15 × (0.845)^0.2857 ≈ 279.4 K.",
   "(b) The pressure drop equals the weight of the air column: p0 − p1 = ρ̄ g h1, where ρ̄ is the average of the densities at the bottom and top. "
   "From the gas law ρ1 = ρ0 (p1/p0)(T0/T1) ≈ 1.054 kg/m³, so ρ̄ ≈ 1.121 kg/m³ and h1 = 15 500 / (1.121 × 9.81) ≈ 1410 m.",
   "(c) Think of the rise from M1 to M2 in two pieces. First pretend it is dry: Tx = T1 (70/84.5)^0.2857 ≈ 264.7 K. "
   "Then add the heat from condensing 2.45 g of water per kg: 2.45 × 10⁻³ × 2.5 × 10⁶ = 6125 J/kg, which warms the air by 6125/1005 ≈ 6.1 K. So T2 ≈ 270.8 K ≈ 271 K.",
   "(d) Every 1500 s, 2000 kg of air per m² passes, dropping 2.45 g per kg: 4.9 kg of water per m². "
   "In 3 h = 10 800 s that is 4.9 × 7.2 ≈ 35.3 kg per m², which is a 35 mm layer of water (1 kg/m² = 1 mm).",
   "(e) Going down the far side the air is no longer making cloud, so it warms dry-adiabatically: T3 = T2 (100/70)^0.2857 ≈ 299.9 K ≈ 300 K. "
   "It started at 293 K: the latent heat left behind with the rain has made the air about 7 K warmer, and it has lost water, so it is warm and dry."],
  "Without the rain, the air would come back down to exactly 293 K (dry up and down cancel). The extra 6.1 K from condensation, "
  "amplified by the dry descent (6.1 × (100/70)^0.2857 ≈ 6.8 K), explains the 7 K rise ✓.",
  "Using the dry formula all the way to the ridge and forgetting the heat released when the cloud rains out.")

q("OFF-IPHO-2011-T2",
  "A soap bubble of radius R = 1.00 cm floats in air. The soap film has surface tension γ = 0.0250 N/m, "
  "thickness t = 100 nm and density ρs = 1000 kg/m³; the outside air has pressure Pa = 1.013 × 10⁵ Pa, "
  "density ρa = 1.30 kg/m³ and temperature Ta = 300 K. Air inside has density ρi and temperature Ti. "
  "Take g = 9.80 m/s², air viscosity η = 1.8 × 10⁻⁵ kg/(m·s), ε0 = 8.85 × 10⁻¹² F/m. "
  "Remember the film has two surfaces, and R is much larger than t.\n"
  "(a) Find ρiTi/(ρaTa) in terms of γ, Pa and R, and the value of ρiTi/(ρaTa) − 1.\n"
  "(b) The bubble is blown with warm air. What is the lowest Ti for which it can float in still air?\n"
  "(c) Once the inside air has cooled to 300 K, what upward wind speed u keeps it from falling? (Stokes drag F = 6πηRu.)\n"
  "(d) Instead, the bubble is given a charge q spread evenly over its surface. Ignoring surface tension now, "
  "find an equation for the new radius R1, and the small increase ΔR when the charge is small.\n"
  "(e) What charge makes the bubble float motionless in still air at 300 K?",
  "(a) ρiTi/(ρaTa) = 1 + 4γ/(R·Pa), so the ratio minus 1 ≈ 1.0 × 10⁻⁴; (b) Ti ≈ 307.1 K; (c) u ≈ 0.36 m/s; "
  "(d) Pa(R/R1)³ + q²/(32π²ε0R1⁴) = Pa, giving ΔR ≈ q²/(96π²ε0R³Pa); (e) q ≈ 2.6 × 10⁻⁷ C (about 256 nC).",
  "Every part is a force balance. Surface tension and electric repulsion change the inside pressure; "
  "warm air or a bigger volume give extra buoyancy that must lift the film's weight.",
  ["(a) Cut the bubble in half. Inside pressure pushes on the area πR²; outside pressure plus surface tension along two circles of length 2πR hold it in: "
   "Pi πR² = Pa πR² + 2 × 2πRγ, so Pi = Pa + 4γ/R. For an ideal gas p ∝ ρT, so ρiTi/(ρaTa) = Pi/Pa = 1 + 4γ/(R Pa) = 1 + 0.000099.",
   "(b) It floats when the air it pushes aside weighs at least as much as the film plus the air inside: "
   "(4/3)πR³ρa ≥ 4πR²ρs t + (4/3)πR³ρa (Ta/Ti)(1 + 4γ/(RPa)). Solving, Ti ≥ (R/3)ρa Ta (1 + 4γ/(RPa)) / ((R/3)ρa − ρs t) ≈ 307.1 K, about 7 K warmer than the room.",
   "(c) At 300 K inside, the air inside is only very slightly denser than outside, so the net weight is the film plus that tiny extra. "
   "Set drag equal to it: 6πηRu = 4πR²ρs t g + (4/3)πR³ρa g × 4γ/(RPa). This gives u ≈ 0.36 m/s.",
   "(d) The trapped air keeps its amount and temperature, so its pressure becomes Pa(R/R1)³. Charges on the surface repel and push outward with pressure σ²/(2ε0), "
   "where σ = q/(4πR1²). Balance: Pa(R/R1)³ + q²/(32π²ε0R1⁴) = Pa. For small ΔR, (R/R1)³ ≈ 1 − 3ΔR/R, which gives ΔR ≈ q²/(96π²ε0R³Pa).",
   "(e) The bigger bubble pushes aside extra air 4πR²ΔR ρa, which must weigh as much as the film 4πR²ρs t. So ΔR = ρs t/ρa ≈ 7.7 × 10⁻⁵ m, "
   "and q² = 96π²ε0R³Pa ΔR, giving q ≈ 2.56 × 10⁻⁷ C."],
  "Size checks: 4γ/R = 10 Pa is tiny next to 10⁵ Pa ✓; the film weighs about 1.26 × 10⁻⁶ N, and 6πηRu at 0.36 m/s gives about 1.2 × 10⁻⁶ N ✓.",
  "Using only one surface of the film (2γ/R instead of 4γ/R), or forgetting that the air inside has weight too.")

q("OFF-IPHO-2014-T2",
  "Our version of Part A of this problem (one mole of water vapour treated as a non-ideal gas).\n"
  "(a) If molecules have a size, the gas law becomes P(V − b) = RT. Estimate b for molecules of diameter d.\n"
  "(b) Adding attraction between molecules gives the van der Waals law (P + a/V²)(V − b) = RT. At the critical point "
  "(Tc, Pc) the three possible volumes for a given pressure merge into one. Express a and b in terms of Tc and Pc.\n"
  "(c) For water Tc = 647 K and Pc = 2.2 × 10⁷ Pa. Find a and b.\n"
  "(d) Estimate the diameter of a water molecule. (R = 8.31 J/(mol·K), NA = 6.02 × 10²³ per mol.)",
  "(a) b ≈ NA d³; (b) a = 27R²Tc²/(64Pc), b = RTc/(8Pc); (c) a ≈ 0.56 Pa·m⁶/mol², b ≈ 3.1 × 10⁻⁵ m³/mol; (d) d ≈ 3.7 × 10⁻¹⁰ m, about 0.4 nm.",
  "b is the volume you can't squeeze into: the molecules themselves. At the critical point the cubic equation for V has one triple root, so match coefficients.",
  ["(a) As V approaches b the pressure blows up, which happens when the molecules are packed tight. So b is roughly the volume of NA molecules, each taking a cube of side d: b ≈ NA d³.",
   "(b) Multiply out the van der Waals law at P = Pc, T = Tc: Pc V³ − (RTc + bPc)V² + aV − ab = 0.",
   "At the critical point this must be Pc(V − Vc)³ = Pc V³ − 3PcVc V² + 3PcVc² V − PcVc³. Matching: 3PcVc = RTc + bPc, 3PcVc² = a, PcVc³ = ab.",
   "Dividing the last two gives Vc = 3b. Then the first gives b = RTc/(8Pc), and a = 3PcVc² = 27R²Tc²/(64Pc).",
   "(c) a = 27 × 8.31² × 647² / (64 × 2.2 × 10⁷) ≈ 0.56 and b = 8.31 × 647/(8 × 2.2 × 10⁷) ≈ 3.1 × 10⁻⁵ m³/mol.",
   "(d) d = (b/NA)^(1/3) = (3.06 × 10⁻⁵ / 6.02 × 10²³)^(1/3) ≈ 3.7 × 10⁻¹⁰ m."],
  "Put Vc = 3b back into the van der Waals law with T = Tc: it returns P = 2.2 × 10⁷ Pa exactly ✓. And 0.4 nm is the right size for a small molecule.",
  "Taking b as the volume of the spheres (πd³/6 each); at this level of estimate the cube d³ is what the problem intends, and the factor doesn't change the size much.")

q("OFF-IPHO-2016-T3",
  "Our version of Part A (protons in the Large Hadron Collider). The LHC ring has circumference L = 26 659 m; "
  "each of the two beams holds 2808 bunches of 1.15 × 10¹¹ protons. Proton mass 1.673 × 10⁻²⁷ kg, electron mass 9.109 × 10⁻³¹ kg, "
  "e = 1.602 × 10⁻¹⁹ C, c = 2.998 × 10⁸ m/s, ε0 = 8.854 × 10⁻¹² F/m.\n"
  "(a) A proton starts at rest and is accelerated through a voltage V. Find its exact final speed v.\n"
  "(b) For a light, very fast particle, Δ = (c − v)/c is tiny. Find a first-order formula for Δ and its value for electrons of energy 60.0 GeV.\n"
  "(c) Find the magnetic field B that keeps protons of energy E on the ring, in terms of E, L and constants, and its value for E = 7.00 TeV.\n"
  "(d) Use dimensions to find how the power P radiated by an accelerating charge depends on its acceleration a, charge q, c and ε0.\n"
  "(e) The exact formula is P = (1/(6πε0)) a²q²γ⁴/c³. Find the total power radiated by the LHC at 7.00 TeV.",
  "(a) v = c √(1 − (mc²/(mc² + eV))²); (b) Δ ≈ ½ (mc²/(mc² + eV))² ≈ 3.63 × 10⁻¹¹; (c) B = 2πE/(ecL) ≈ 5.50 T; "
  "(d) P ∝ a²q²/(ε0c³); (e) about 5.1 kW for the whole machine.",
  "Use relativistic energy γmc² = mc² + eV for speed, the magnetic force as the centripetal force for B, and units alone for the radiation formula.",
  ["(a) Energy gained eV adds to the rest energy: γmc² = mc² + eV, with γ = 1/√(1 − v²/c²). Solve: v = c √(1 − (mc²/(mc² + eV))²).",
   "(b) Write v/c = √(1 − x²) with x = mc²/(mc² + eV) tiny. Then √(1 − x²) ≈ 1 − x²/2, so Δ ≈ x²/2. "
   "For electrons mc² = 0.511 MeV and eV = 60 GeV: x ≈ 8.5 × 10⁻⁶ and Δ ≈ 3.63 × 10⁻¹¹.",
   "(c) Magnetic force gives the circular motion: γmv²/r = evB, so B = γmv/(er). With v ≈ c and E ≈ γmc², γmv ≈ E/c. "
   "With r = L/(2π): B = 2πE/(ecL) = 2π × 7 × 10¹² eV × e / (e × c × 26 659) ≈ 5.50 T.",
   "(d) Try P = aᵅ qᵝ cᵞ ε0ᵟ and match kg, m, s, A. Only α = 2, β = 2, γ = −3, δ = −1 works, so P ∝ a²q²/(ε0c³).",
   "(e) One proton: γ = E/(mc²) ≈ 7460, a = c²/r with r = L/(2π). P = e²cγ⁴/(6πε0r²) ≈ 7.9 × 10⁻¹² W. "
   "Total: 2 beams × 2808 × 1.15 × 10¹¹ protons × 7.9 × 10⁻¹² W ≈ 5.1 kW."],
  "Code check of the numbers: Δ = 3.63 × 10⁻¹¹, B = 5.50 T, total power 5.12 kW ✓. A field of about 5.5 T needs superconducting magnets, as the LHC uses.",
  "Forgetting the factor γ⁴: without it the proton radiation would look negligible by a factor of about 10¹⁵.")

q("OFF-IPHO-2018-T1",
  "Our version of Part A (the gravitational waves of GW150914). Two masses M1 and M2 orbit their centre of mass at "
  "positions r⃗1 and r⃗2 (M1r⃗1 + M2r⃗2 = 0), with M = M1 + M2, μ = M1M2/M and separation L = r1 + r2, each turning at angular speed Ω.\n"
  "(a) Show the acceleration of M1 is −α r⃗1/r1ⁿ and find n and α.\n"
  "(b) The total energy is E = A − GMμ/L. Find A in terms of μ, Ω, L.\n"
  "(c) Using Kepler's law for circular orbits, write E = β GMμ/L and find β.\n"
  "(d) The quadrupole moments Qij = Σ M(xixj − δij r²/3) of the orbit vary as Qii = (μL²/2)(ai + bi cos kt) and "
  "Qij = cij (μL²/2) sin kt. Find k, ai, bi, cij.\n"
  "(e) The emitted power is P = (G/(5c⁵)) Σij (d³Qij/dt³)². Show P = ξ (G/c⁵) μ²L⁴Ω⁶ and find ξ.\n"
  "(f) As energy leaks away the orbit shrinks and speeds up. Show dΩ/dt = (96/5)(GMc)^(5/3) Ω^(11/3)/c⁵ and find the chirp mass Mc.\n"
  "(g) The wave frequency is twice the orbital frequency. Show that f_GW^(−8/3) is proportional to (t0 − t).",
  "(a) n = 3, α = GM2³/M²; (b) A = ½ μL²Ω²; (c) β = −½; (d) k = 2Ω, a1 = a2 = 1/3, a3 = −2/3, b1 = 1, b2 = −1, b3 = 0, c12 = c21 = 1, other cij = 0; "
  "(e) ξ = 32/5; (f) Mc = (μ³M²)^(1/5); (g) f_GW^(−8/3) = (5/(8π)^(8/3)) (c⁵/(GMc)^(5/3)) (t0 − t), a straight line in time.",
  "Reduce the two-body problem to one body of mass μ orbiting a fixed mass M. Then energy loss to waves, plus Kepler's law, ties the speed-up rate to one combination of masses.",
  ["(a) Gravity on M1 points to M2: r⃗2 − r⃗1. From the centre-of-mass condition r⃗2 = −(M1/M2)r⃗1, so the separation is (M/M2) r1. "
   "Then d²r⃗1/dt² = −GM2 r⃗1 / ((M/M2)³ r1³) = −(GM2³/M²) r⃗1/r1³. So n = 3 and α = GM2³/M².",
   "(b) Kinetic energy ½M1(r1Ω)² + ½M2(r2Ω)². Since M1r1 = M2r2, M1r1² + M2r2² = μL². So A = ½μL²Ω².",
   "(c) Kepler for circular orbits: GM/L² = Ω²L, so ½μL²Ω² = ½GMμ/L and E = −½ GMμ/L: β = −½.",
   "(d) Positions (r1cos Ωt, r1 sin Ωt) and the opposite point for M2. Using cos² − sin² = cos 2Ωt and 2 sin cos = sin 2Ωt, "
   "Q11 = (μL²/2)(1/3 + cos 2Ωt), Q22 = (μL²/2)(1/3 − cos 2Ωt), Q33 = (μL²/2)(−2/3), Q12 = (μL²/2) sin 2Ωt. So k = 2Ω.",
   "(e) Each third derivative brings a factor 2Ω: the oscillating parts have amplitude (μL²/2)(2Ω)³ = 4μL²Ω³. Summing squares over Q11, Q22, Q12, Q21 gives 2(sin² + cos²) = 2 lots, "
   "so P = (G/(5c⁵)) × 2 × 16 μ²L⁴Ω⁶ = (32/5)(G/c⁵)μ²L⁴Ω⁶.",
   "(f) dE/dt = (GMμ/(2L²)) dL/dt must equal −P. Kepler gives L³ = GM/Ω², so dL/dt = −(2/3)(L/Ω) dΩ/dt. "
   "Substituting and simplifying: dΩ/dt = (96/5)(G^(5/3)/c⁵) μ M^(2/3) Ω^(11/3). Writing μM^(2/3) = Mc^(5/3) gives Mc = (μ³M²)^(1/5).",
   "(g) With dΩ/dt = χΩ^(11/3), the hint gives Ω^(−8/3) = (8/3)χ(t0 − t). Put Ω = πf_GW (orbit frequency is half the wave frequency) to get "
   "f_GW^(−8/3) = (5/(8π)^(8/3)) c⁵/(GMc)^(5/3) × (t0 − t). The frequency rises faster and faster: the 'chirp'."],
  "A code check with masses of 36 and 29 Suns at Ω = 2π × 50 /s gives the same dΩ/dt from steps (e)–(f) and from the chirp-mass formula ✓. For two equal masses m, Mc = m/2^(1/5) ≈ 0.87m, a sensible size.",
  "Forgetting that the gravitational waves have twice the orbital frequency, which changes the final numbers by a factor of 2^(8/3).")
