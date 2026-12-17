"""IPhO 1979 theory problems: our own restatements and solutions ("Our version" numbers).

Results recomputed by code on 2026-12-17 and checked against the official
solutions' method and results. The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1979-T1",
  "Our version. A lunar spacecraft of mass 4100 kg circles the Moon 100 km above its surface. Moon radius 1740 km, gravity at its surface 1.62 m/s². "
  "Its rocket engine throws out gas at 3.2 km/s relative to the craft. To land, the craft must get onto an orbit that just touches the Moon's surface. Each burn is short.\n"
  "(a) A burn straight against the direction of motion: what speed change and how much fuel?\n"
  "(b) A burn at right angles to the motion (toward or away from the Moon): what speed change and how much fuel?",
  "(a) Δv ≈ 23 m/s, about 29 kg of fuel; (b) Δv = v0h/R_M ≈ 94 m/s, about 117 kg of fuel — four times as much.",
  "Use the two conserved quantities of orbits, energy and angular momentum, between the burn point and the touching point; then the rocket equation (momentum) for the fuel.",
  ["Circular speed: v0 = √(GM/R) with GM = gR_M² and R = R_M + h: v0 = R_M√(g/R) ≈ 1633 m/s.",
   "(a) After braking, the burn point is the far point A (distance R) and the landing point B is the near point (distance R_M) of an ellipse.",
   "Angular momentum vA R = vB R_M and energy ½vA² − GM/R = ½vB² − GM/R_M give vA = v0√(2R_M/(R_M + R)) ≈ 1610 m/s, so Δv ≈ 23 m/s.",
   "Momentum of craft plus exhaust: (M − m)Δv = m u, so m = MΔv/(u + Δv) ≈ 29 kg.",
   "(b) A sideways burn keeps the forward speed v0, so angular momentum gives the speed at touchdown vC = v0R/R_M. Energy: ½(v0² + Δv²) − GM/R = ½vC² − GM/R_M.",
   "Solving gives Δv = v0(R − R_M)/R_M = v0h/R_M ≈ 94 m/s, and fuel m = MΔv/(u + Δv) ≈ 117 kg."],
  "We checked both energies in code: before and after the sideways burn they match exactly (−1.33 × 10⁶ J/kg) ✓. Braking along the motion is much cheaper, which is why real landers do it.",
  "In (b), adding the sideways Δv to the speed directly. It is at right angles, so the speeds add as v0² + Δv².")

q("OFF-IPHO-1979-T2",
  "Our version. An aluminium sample (density 2700 kg/m³) is balanced against brass weights (density 8500 kg/m³) on a sensitive balance that can detect 0.1 mg. "
  "We weigh it once in dry air and once in humid air at the same total pressure and 20 °C, where the water vapour's partial pressure is 2.0 kPa. "
  "Molar masses: air 29 g/mol, water 18 g/mol; R = 8.31 J/(mol·K).\n"
  "What is the smallest sample mass for which the balance can tell the two weighings apart?",
  "About 44 g.",
  "Both the sample and the weights are buoyed up by the air; only the difference in their volumes matters, and humid air is lighter than dry air.",
  ["Equal masses of aluminium and brass have different volumes: ΔV = m(1/ρAl − 1/ρbrass) = m(ρbrass − ρAl)/(ρAl ρbrass).",
   "Water molecules replace air molecules at the same total pressure, so humid air is lighter by Δρ = p_v(M_air − M_water)/(RT) = 2000 × 0.011/(8.31 × 293) ≈ 9.0 × 10⁻³ kg/m³.",
   "The buoyancy difference between the two weighings is ΔV × Δρ × g. It is visible when ΔV × Δρ ≥ 0.1 mg = 10⁻⁷ kg.",
   "So m ≥ 10⁻⁷ × ρAl ρbrass/((ρbrass − ρAl)Δρ) ≈ 0.044 kg."],
  "Order of magnitude: a 44 g aluminium sample takes 16 cm³, the brass only 5 cm³; the extra 11 cm³ of air changes weight by 11 × 10⁻⁶ × 0.009 kg ≈ 0.1 mg ✓.",
  "Thinking humid air is heavier because it 'contains water'. Water vapour (18 g/mol) is lighter than the air it replaces (29 g/mol).")

q("OFF-IPHO-1979-T3",
  "Our version. A ruby laser (wavelength 0.694 µm) sends a 1 J pulse to the Moon (380 000 km away) through a telescope of diameter 2.6 m, aimed at a corner reflector of diameter 20 cm left on the Moon. "
  "The same telescope collects the light that comes back. The eye's pupil is 5 mm wide and needs about 100 photons to notice a flash.\n"
  "(a) How wide is the beam's spread angle?\n(b) What fraction of the pulse comes back into the telescope?\n(c) Could you see the returning flash with the naked eye?\n"
  "(d) Without the reflector, the Moon's surface scatters 10 % of the light evenly into the half-space above it. By what factor does the reflector help?",
  "(a) about λ/D ≈ 2.7 × 10⁻⁷ rad; (b) about (dD/(2λL))⁴ ≈ 10⁻¹²; (c) no — only about 12 photons reach the pupil; (d) about 1.6 × 10⁶ times more light.",
  "Diffraction limits every beam: an aperture of size a spreads light into an angle of about λ/a. Both the outgoing beam (set by the telescope) and the returning beam (set by the small reflector) spread.",
  ["(a) δφ ≈ λ/D = 0.694 × 10⁻⁶/2.6 ≈ 2.7 × 10⁻⁷ rad.",
   "(b) On the Moon the spot has radius about Lλ/D ≈ 100 m; the reflector catches the fraction (d/2)²/(Lλ/D)² = (dD/(2λL))².",
   "The reflected beam spreads with angle λ/d, so back on Earth it has radius about Lλ/d ≈ 1.3 km; the telescope catches (D/2)²/(Lλ/d)², the same factor.",
   "Total fraction K0 = (dD/(2λL))⁴ = (9.9 × 10⁻⁴)⁴ ≈ 9 × 10⁻¹³.",
   "(c) The pupil gets K0 × (5 mm/2.6 m)² ≈ 3.5 × 10⁻¹⁸ of the pulse. One photon carries hc/λ ≈ 2.9 × 10⁻¹⁹ J, so 1 J gives 3.5 × 10⁻¹⁸/2.9 × 10⁻¹⁹ ≈ 12 photons, far below 100.",
   "(d) Without the reflector, 10 % of the light is spread over 2π steradians; the telescope sees πD²/(4L²) of solid angle, so it gets 0.1 × D²/(8L²) ≈ 5.9 × 10⁻¹⁹. Ratio K0/K ≈ 1.6 × 10⁶."],
  "The fraction depends on the fourth power of the apertures, which is why real lunar ranging uses big telescopes and reflector arrays ✓.",
  "Treating the reflected light as a sharp beam. The 20 cm reflector itself causes the returning light to spread over more than a kilometre.")
