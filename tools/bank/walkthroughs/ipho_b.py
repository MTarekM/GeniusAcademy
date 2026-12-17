"""IPhO theory problems: our own restatements and student-friendly solutions (batch B).

Written in our own words; numbers recomputed by code on 2026-12-17 and checked
against the official solutions. Where only part of a problem is covered, the
restatement says so.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1974-T1",
  "Use the Bohr model of hydrogen: the energy levels are −Ei/n² with Ei = 13.6 eV (2.18 × 10⁻¹⁸ J). "
  "A hydrogen atom in its ground state moves at speed v and hits an identical atom at rest, also in its ground state. "
  "Hydrogen atom mass 1.67 × 10⁻²⁷ kg, c = 3.00 × 10⁸ m/s.\n"
  "(a) Find the speed v0 below which the collision must be elastic (no atom can be excited).\n"
  "(b) At v = v0 the collision can leave an atom excited, and it then gives out light. Estimate how much the frequency of light sent forward "
  "(along the original motion) differs from light sent backward, as a percentage of their average.",
  "(a) v0 = √(3Ei/m) ≈ 6.26 × 10⁴ m/s; (b) about 0.021 %.",
  "Only the energy of motion relative to the centre of mass can be turned into internal energy; the centre of mass must keep moving.",
  ["(a) The smallest excitation is from n = 1 to n = 2: ΔE = Ei(1 − 1/4) = ¾Ei = 10.2 eV.",
   "Momentum must be conserved, so the pair keeps moving together at v/2 at least. The kinetic energy that can be used is ½mv² − ½(2m)(v/2)² = ¼mv².",
   "Excitation is possible only if ¼mv² ≥ ¾Ei, so v0 = √(3Ei/m) = √(3 × 2.18 × 10⁻¹⁸ / 1.67 × 10⁻²⁷) ≈ 6.26 × 10⁴ m/s.",
   "(b) At exactly v0 all the usable energy goes into excitation, so after the collision both atoms move at u = v0/2.",
   "Light from a source moving at u is shifted by the Doppler effect: forward f(1 + u/c), backward f(1 − u/c). Their difference over the average is 2u/c = v0/c ≈ 2.1 × 10⁻⁴, that is 0.021 %."],
  "In the centre-of-mass frame each atom moves at v0/2 ≈ 31 km/s, and ¼mv0² = 1.63 × 10⁻¹⁸ J = 10.2 eV ✓.",
  "Setting the whole kinetic energy ½mv² equal to 10.2 eV, which ignores that momentum must be conserved and gives a speed √2 times too small.")

q("OFF-IPHO-1982-T3",
  "A hot-air balloon has a fixed volume VB = 1.1 m³ and an envelope of mass mH = 0.187 kg (its own volume is negligible). "
  "Outside, the air is at 20 °C and 1.013 × 10⁵ Pa, with density 1.2 kg/m³. Take g = 9.81 m/s².\n"
  "(a) How hot must the air inside be for the balloon to just float?\n"
  "(b) The balloon is tied to the ground by a rope and its air is kept at 110 °C. What is the tension in the rope?\n"
  "(c) Now the balloon is released with its air sealed at 110 °C (so the inside air keeps its density). The atmosphere is at 20 °C at every height "
  "(isothermal), with ground pressure 1.013 × 10⁵ Pa. How high does it rise?\n"
  "(d) At that height it is pulled 10 m away from its resting level and let go. Describe its motion.",
  "(a) about 68.4 °C; (b) about 1.21 N; (c) about 842 m; (d) a (damped) up-and-down oscillation about the resting height, close to simple harmonic.",
  "Floating means the air pushed aside weighs as much as the envelope plus the warm air inside; warm air at the same pressure is lighter in proportion to 1/T.",
  ["(a) Balance: VB ρ2 + mH = VB ρ1, so ρ2 = 1.2 − 0.187/1.1 = 1.03 kg/m³. At the same pressure ρ ∝ 1/T, so T2 = T1 ρ1/ρ2 = 293.15 × 1.2/1.03 ≈ 341.5 K = 68.4 °C.",
   "(b) Rope tension = buoyancy − weight = VB ρ1 g − (VB ρ3 + mH) g with ρ3 = ρ1 T1/T3. That is 1.1 × 1.2 × 9.81 × (1 − 293.15/383.15) − 0.187 × 9.81 ≈ 1.21 N.",
   "(c) The balloon's average density is ρeff = (VB ρ3 + mH)/VB ≈ 1.088 kg/m³. In an isothermal atmosphere density falls as ρ1 e^(−ρ1gh/p0). "
   "It stops where the outside density equals ρeff: h = (p0/(ρ1 g)) ln(ρ1/ρeff) ≈ 8605 m × 0.0979 ≈ 842 m.",
   "(d) For 10 m (small compared with the 8.6 km scale height) the outside density changes almost linearly with height, so the net force is proportional to the displacement "
   "and points back to the resting level. That gives simple harmonic motion, slowly damped by air resistance."],
  "At 68.4 °C the inside air weighs 1.1 × 1.03 ≈ 1.13 kg; plus 0.187 kg envelope = 1.32 kg = the 1.1 × 1.2 kg of air pushed aside ✓.",
  "Using the inside air at the ground pressure but forgetting that its density changes with temperature, or using the outside density for the inside air.")

q("OFF-IPHO-2004-T2",
  "Our version of the first two parts of this problem (a rising helium balloon). Treat all gases as ideal; the helium is always at the outside air temperature. "
  "R = 8.31 J/(mol·K), molar masses: helium 4.00 × 10⁻³ kg/mol, air M_A = 28.9 × 10⁻³ kg/mol, g = 9.8 m/s².\n"
  "(a) Outside air is at pressure P and temperature T. Because of the rubber's tension, the n moles of helium inside are at pressure P + ΔP. "
  "Find the buoyant force on the balloon in terms of P and ΔP.\n"
  "(b) On a summer day the air temperature at height z is T(z) = T0(1 − z/z0) for 0 < z < 15 km, with z0 = 49 km and T0 = 303 K. "
  "At sea level P0 = 1.01 × 10⁵ Pa and ρ0 = 1.16 kg/m³. In this range P(z) = P0(1 − z/z0)^η. Find η in terms of z0, ρ0, P0 and g, and its value.",
  "(a) F_B = M_A n g P/(P + ΔP); (b) η = ρ0 z0 g/P0 ≈ 5.5.",
  "Buoyancy is the weight of the air pushed aside; the balloon's volume comes from the helium's gas law. For (b), use dP/dz = −ρg with the gas law.",
  ["(a) The helium fills V = nRT/(P + ΔP). The air it pushes aside has density ρ = PM_A/(RT).",
   "So F_B = ρVg = (PM_A/(RT)) × nRT/(P + ΔP) × g = M_A n g P/(P + ΔP). The temperature cancels.",
   "(b) Pressure falls with height by the weight of the air: dP/dz = −ρg, and ρ = PM_A/(RT), so dP/P = −(M_A g/(RT)) dz.",
   "With T = T0(1 − z/z0), integrating gives P = P0(1 − z/z0)^η with η = M_A g z0/(RT0).",
   "At sea level M_A/(RT0) = ρ0/P0, so η = ρ0 z0 g/P0 = 1.16 × 49 000 × 9.8 / 1.01 × 10⁵ ≈ 5.5."],
  "Check (b) with the molar mass instead: 0.0289 × 9.8 × 49 000/(8.31 × 303) ≈ 5.5 ✓, so the given ρ0 and P0 are consistent.",
  "In (a), using the outside pressure P for the helium's volume; the helium is squeezed to P + ΔP, so the balloon is a little smaller.")

q("OFF-IPHO-2012-T3",
  "Our version of the first two parts of this problem (a forming star). A cloud of thin gas of mass m and radius r0, at rest and temperature T0, "
  "starts to collapse under its own gravity. Its gravitational pull is much stronger than its pressure (Gμm/r0 ≫ RT0, μ = molar mass).\n"
  "(a) At first the gas is so transparent that any heat made is radiated away at once, so the temperature stays T0. If the density stays uniform, "
  "by what factor does the pressure rise when the radius halves?\n"
  "(b) Estimate the time for the radius to shrink from r0 to 0.95 r0, treating the gravity at the surface as constant.",
  "(a) 8 times; (b) t ≈ √(2r0³(r0 − 0.95r0)/(Gm)) = √(0.1 r0³/(Gm)).",
  "Constant temperature means pressure is proportional to density. During the early collapse pressure is negligible, so the edge of the cloud is in free fall.",
  ["(a) At fixed temperature, p ∝ ρ, and ρ ∝ 1/r³. Halving r multiplies the density, and so the pressure, by 2³ = 8.",
   "(b) Pressure is too small to matter, so the outer layer falls freely. By symmetry, the pull on it is as if all mass m were at the centre: g ≈ Gm/r0², nearly constant over a 5 % fall.",
   "Constant acceleration: r0 − r2 = ½gt², so t = √(2(r0 − r2)/g) = √(2r0³ × 0.05r0/(Gm)) = √(0.1 r0³/(Gm))."],
  "Compare with the full free-fall time π/2 × √(r0³/(2Gm)) ≈ 1.11 √(r0³/(Gm)): shrinking 5 % takes about 0.32 √(r0³/(Gm)), a sensible early fraction because the fall starts slowly ✓.",
  "In (a), using an adiabatic law (p ∝ ρ^γ); the heat is radiated away, so it is isothermal.")
