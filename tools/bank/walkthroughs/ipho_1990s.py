"""IPhO theory problems from the 1990s: our own restatements and solutions.

Rewritten in our own words; results recomputed by code on 2026-12-17 and
checked against the official solutions. Where the official numbers could not
be recovered, the problem says "Our version" and uses our own numbers.
The original stays as the link.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)

q("OFF-IPHO-1991-T1",
  "A ball (mass m, radius R, moment of inertia I about its centre) is dropped from height h onto a rough horizontal floor while spinning about a horizontal axis at rate ω0. "
  "It has no sideways speed before the bounce. The bounce reverses the vertical velocity with restitution coefficient c (so it leaves with c times the arrival speed), "
  "and the floor's friction coefficient is μ. The contact time is very short.\n"
  "(a) Find the sideways speed and spin just after the bounce if the ball slides on the floor during the whole contact.\n"
  "(b) For a solid ball (I = 2mR²/5), find the smallest ω0 for which (a) holds, and what happens for smaller ω0.\n"
  "(c) In each case find the angle θ of the rebound above the floor and the distance to the next bounce.",
  "(a) v = μ(1 + c)√(2gh), ω = ω0 − (mR/I)μ(1 + c)√(2gh); (b) needs ω0 > 7μ(1 + c)√(2gh)/(2R); otherwise the ball starts rolling during the contact and leaves with v = 2ω0R/7, ω = 2ω0/7; "
  "(c) sliding: tan θ = c/(μ(1 + c)) and distance 4μc(1 + c)h, both independent of ω0; rolling: tan θ = 7c√(2gh)/(2ω0R) and distance (4/7)cω0R√(2h/g).",
  "During the short bounce the floor gives two impulses: a big upward one (which sets the rebound height) and a sideways friction impulse. While the ball slides, friction impulse = μ × upward impulse. "
  "Friction stops growing once the bottom of the ball stops slipping, i.e. once the ball rolls.",
  ["Arrival speed v0 = √(2gh); after the bounce the upward speed is c√(2gh). Upward impulse: Jy = m(1 + c)√(2gh).",
   "Sliding the whole time: sideways impulse Jx = μJy, so the sideways speed is v = μ(1 + c)√(2gh).",
   "The same friction acts at distance R below the centre and slows the spin: I(ω0 − ω) = R·Jx, so ω = ω0 − (mR/I)μ(1 + c)√(2gh).",
   "(b) Sliding lasts only while the bottom point still slips, i.e. while ωR > v at the end. With I = 2mR²/5 this gives ω0R > μ(1 + c)√(2gh)(1 + 5/2), i.e. ω0 > 7μ(1 + c)√(2gh)/(2R).",
   "Below that, the ball starts rolling (v = ωR) before it leaves. Angular momentum about the contact point is conserved during the bounce (friction acts there): Iω0 = Iω + mRv with v = ωR, so v = Iω0R/(I + mR²) = 2ω0R/7.",
   "(c) Rebound angle: tan θ = (upward speed)/(sideways speed). Time in the air: t = 2c√(2gh)/g = 2c√(2h/g). Distance = sideways speed × t.",
   "Sliding: tan θ = c/(μ(1 + c)), distance = μ(1 + c)√(2gh) × 2c√(2h/g) = 4μc(1 + c)h. Rolling: tan θ = c√(2gh)/(2ω0R/7), distance = (2ω0R/7) × 2c√(2h/g)."],
  "At the boundary ω0 = 7μ(1 + c)√(2gh)/(2R), the rolling result 2ω0R/7 equals the sliding result μ(1 + c)√(2gh) ✓, so the two cases join smoothly.",
  "Using friction = μ × weight. During a bounce the normal force is huge for a very short time, so friction must be worked out from impulses, not from mg.")

q("OFF-IPHO-1991-T2",
  "A square loop ABCD of side L is a 'model current': along each side, small positive balls of charge q move with speed u (going round the loop), "
  "and fixed negative balls of charge −q sit on the same sides. In the loop's own frame both kinds are spaced a apart, so every side is neutral there. "
  "The loop moves through the lab at speed v, parallel to sides AB and CD (on AB the balls move in the same direction as the loop, on CD in the opposite direction). A uniform electric field E is present in the lab.\n"
  "(a) Find the net charge on each side in the lab frame.\n"
  "(b) Find the torque on the loop when the direction from AB to CD makes angle θ with E.\n"
  "(c) Find the electrical potential energy of the loop in the field.",
  "(a) Q_AB = quvL/(ac²), Q_CD = −quvL/(ac²), Q_BC = Q_DA = 0; (b) torque = quvL²E sin θ/(ac²); (c) U = quvL²E cos θ/(ac²) (up to a constant). "
  "So a moving current loop behaves like an electric dipole p = vm/c², where m = (qu/a)L² is its magnetic moment.",
  "A current in a wire that moves along its own length looks charged in the lab, because 'at the same time' is different in the two frames. Charge density and current mix like time and space.",
  ["In the loop frame, a side parallel to v has line charge λ′ = 0 and current I′ = ±qu/a (+ on AB, − on CD).",
   "Charge density transforms like time: λ = γ(λ′ + vI′/c²) with γ = 1/√(1 − v²/c²). For AB: λ = γvqu/(ac²).",
   "The lab length of AB is L/γ (it is contracted), so Q_AB = λL/γ = quvL/(ac²). CD has the opposite current, so Q_CD = −Q_AB.",
   "Sides BC and DA are perpendicular to v, so their current has no part along v and they stay neutral.",
   "(b) The field pushes AB and CD with equal and opposite forces ±Q_AB E, a couple. Their separation is L (perpendicular to v, not contracted). Torque = Q_AB·E·L·sin θ.",
   "(c) Potential energy of the pair: U = Q_CD(−E·r_CD) + Q_AB(−E·r_AB) = Q_AB E·(r_CD − r_AB) = Q_AB E L cos θ."],
  "Treat the loop as a magnetic moment m = IA = (qu/a)L². Moving at v it carries an electric dipole moment p = vm/c² = quvL²/(ac²), and torque pE sin θ matches (b) ✓.",
  "Expecting a neutral loop to stay neutral in every frame. The total charge is still zero, but it is shared unequally between the sides.")

q("OFF-IPHO-1991-T3",
  "Our version (laser cooling). A beam of sodium atoms (mass m = 23 × 1.67 × 10⁻²⁷ kg) leaves an oven at T = 1000 K, with typical speed v0 = √(3kT/m). "
  "A laser beam of wavelength 589 nm shines straight against the atoms and is tuned to their resonance. Each atom absorbs a photon, then re-emits one in a random direction after about τ = 16 ns. "
  "(h = 6.63 × 10⁻³⁴ J s, k = 1.38 × 10⁻²³ J/K.)\n"
  "(a) Find v0, the light's frequency and photon energy, and the speed change from one absorbed photon.\n"
  "(b) Because the excited state lives only about τ, the atom absorbs over a frequency width of about 1/τ. What range of atom speeds is in resonance (Doppler effect)?\n"
  "(c) If a photon is instead absorbed from a beam at right angles, by what angle is the atom deflected?\n"
  "(d) How many absorptions stop an atom, how long does that take at one absorption every τ, and over what distance?",
  "(a) v0 ≈ 1040 m/s, f ≈ 5.09 × 10¹⁴ Hz, E ≈ 3.38 × 10⁻¹⁹ J, Δv ≈ 2.9 cm/s; (b) about λ/τ ≈ 37 m/s; (c) about 2.8 × 10⁻⁵ rad; (d) about 3.5 × 10⁴ absorptions, 0.57 ms, 0.29 m.",
  "Each absorbed photon gives the atom a kick h/λ against its motion. The re-emitted photons fly off in random directions, so on average their kicks cancel. Many tiny kicks add up to stopping the atom.",
  ["v0 = √(3 × 1.38e-23 × 1000/(23 × 1.67e-27)) ≈ 1038 m/s. f = c/λ = 5.09e14 Hz, E = hf = 3.38e-19 J.",
   "Photon momentum p = h/λ = 1.13e-27 kg m/s, so Δv = h/(mλ) = 2.93e-2 m/s per photon.",
   "(b) An atom moving at v sees the light Doppler-shifted by v/λ. It stays in resonance while this shift is within the width 1/τ, so the speed range is Δv ≈ λ/τ = 589e-9/16e-9 ≈ 37 m/s.",
   "(c) A sideways kick of 2.9 cm/s on an atom moving at 1040 m/s turns it by Δv/v0 ≈ 2.8e-5 rad.",
   "(d) Number of kicks N = v0/Δv ≈ 3.5e4. Time ≈ Nτ ≈ 5.7e-4 s. The deceleration is steady, so the distance is v0t/2 ≈ 0.29 m."],
  "Deceleration v0/t ≈ 1.8 × 10⁶ m/s², about 200 000 g, yet the stopping distance is under a metre ✓. (In practice the laser frequency must be swept, because the atom slows out of the 37 m/s resonance window.)",
  "Forgetting the re-emitted photons and counting them as a second kick backward. They go in random directions, so on average they add nothing.")

q("OFF-IPHO-1994-T1",
  "A 'yo-yo' model of a meson: two massless quarks on a line attract each other with a force of constant size f, so the potential energy is f|x1 − x2|. A massless particle always moves at speed c, and its energy is |p|c.\n"
  "(a) First, one massless particle moves in the potential f|x|, starting at x = 0 with momentum p0. Describe its motion: turning points and period.\n"
  "(b) A meson at rest has mass M and its two quarks start together at x = 0 moving apart. Find the largest separation and the time to reach it.\n"
  "(c) Now view the meson from a frame in which it moves at 0.6c. When do the quarks turn round, and what is their largest separation?\n"
  "(d) If Mc² = 140 MeV, what is the meson's energy in that frame?",
  "(a) It moves at c out to x = ±p0c/f and back, reaching the turning point after time p0/f; period 4p0/f; (b) maximum separation Mc²/f, reached after time Mc/(2f); "
  "(c) with τ = Mc/(2f): one quark turns at time 2τ, the other at τ/2; the largest separation is Mc²/(2f), held from τ/2 to 2τ; (d) 175 MeV.",
  "Energy |p|c + f|x| is conserved, and a massless particle always moves at c. So the motion is out at full speed, a sudden turn, and back: the force only changes the momentum, never the speed.",
  ["(a) p decreases at the rate f (dp/dt = −f), so p reaches 0 after time p0/f, while the particle travels at c a distance L = p0c/f. Then it comes back the same way: period 4p0/f.",
   "(b) Each quark carries half the energy: Mc² = 2p0c, so p0 = Mc/2. Each one goes out L = Mc²/(2f) in time τ = Mc/(2f); separation 2L = Mc²/f.",
   "(c) Use the Lorentz transformation with β = 0.6, γ = 1.25: t′ = γ(t + βx/c). The forward quark turns at (t, x) = (τ, L): t′ = 1.25 × 1.6τ = 2τ. The backward quark turns at (τ, −L): t′ = 1.25 × 0.4τ = τ/2.",
   "From τ/2 to 2τ both quarks move forward at c, so the gap stays fixed. At t′ = τ/2 the forward quark has gone cτ/2 ahead and the backward quark cτ/2 behind: gap cτ = Mc²/(2f).",
   "(d) E = γMc² = 1.25 × 140 MeV = 175 MeV."],
  "A computer plot of both world lines in the moving frame shows the gap rising to Mc²/(2f), staying flat, then falling ✓. Half the rest-frame maximum, as length contraction would suggest for a moving 'rod'.",
  "Thinking the quark slows down near the turning point. A massless particle moves at c always; only its direction flips.")

q("OFF-IPHO-1994-T2",
  "Our version (superconducting magnet). A superconducting magnet coil (inductance L = 10 H, no resistance) is connected in parallel with a superconducting switch. "
  "The switch can be made normal (resistance rn = 5.0 Ω) by heating it, or superconducting (r = 0). The pair is fed by a supply of emf E = 28.5 V through a resistor R = 5.7 Ω (so E/R = 5.0 A). "
  "Current I1 flows through the magnet and I2 through the switch.\n"
  "(a) With the switch superconducting, the supply is turned on. Find I1 and I2.\n"
  "(b) The switch is then made normal. Find the currents just after, and how they change with time.\n"
  "(c) In the normal state the switch must not carry more than 0.5 A. How fast may the magnet current be changed?",
  "(a) I1 = 0, I2 = 5.0 A; (b) just after: I1 = 0, I2 = I = E/(R + rn) ≈ 2.7 A; then I1 rises to 5.0 A and I2 falls to 0 with time constant L(R + rn)/(R rn) ≈ 3.75 s; (c) at most 0.25 A/s (15 A per minute).",
  "A superconducting coil has no resistance, so the voltage across it is L dI/dt. Whatever is in parallel with it sets that voltage, and therefore how fast its current may change.",
  ["(a) With r = 0 the voltage across the switch is zero, so the coil voltage L dI1/dt = 0: I1 stays at its starting value 0, and all the current E/R = 5.0 A goes through the switch.",
   "(b) An inductor's current cannot jump, so I1 = 0 just after. The supply current then flows through R and rn in series: I = 28.5/10.7 ≈ 2.66 A, all through the switch.",
   "The coil sees the rest of the circuit as a source with resistance R ∥ rn = 5.7 × 5/10.7 ≈ 2.66 Ω. Its current approaches E/R = 5.0 A with τ = L/(R ∥ rn) ≈ 3.75 s; finally I1 = 5.0 A, I2 = 0.",
   "(c) The switch voltage I2 rn equals the coil voltage L dI1/dt, so I2 = (L/rn) dI1/dt. Keeping I2 ≤ 0.5 A needs dI1/dt ≤ 0.5 × 5/10 = 0.25 A/s."],
  "Final state: no voltage across the coil, so the switch carries nothing and the supply current goes through the magnet ✓. To leave the magnet running on its own, make the switch superconducting again and then turn the supply down.",
  "Assuming the magnet current jumps when the switch opens. A coil's current is continuous; it is the switch's current that jumps.")

q("OFF-IPHO-1994-T3",
  "Two identical uniform discs (mass m) of radii RA and RB slide on smooth ice. Disc B is at rest; disc A moves at speed V without spinning, along a line that passes B's centre at distance b. "
  "In the collision, the push along the line of centres is elastic, and friction between the rims acts until their touching points stop slipping (assume it is strong enough). Let sin φ = b/(RA + RB).\n"
  "Find both discs' velocities and spins after the collision, and the energy lost.",
  "Along the line of centres: A stops and B moves on with V cos φ. Across it: A keeps (5/6)V sin φ and B gets (1/6)V sin φ. Spins: ωA = V sin φ/(3RA), ωB = V sin φ/(3RB), in the same sense. "
  "Energy lost: (1/12)mV² sin²φ (one sixth of the sideways kinetic energy).",
  "Split the motion along the line of centres (an elastic head-on collision of equal masses: they swap) and across it (friction impulse J). One condition fixes J: the rims stop slipping.",
  ["Along the line of centres: equal masses, elastic, so A's component V cos φ passes fully to B.",
   "Across the line: A has V sin φ, B has 0. A friction impulse J slows A and pushes B: vA = V sin φ − J/m, vB = J/m.",
   "The same impulse acts at the rims and spins both discs: (½mR²)ω = JR, so ωR = 2J/m for each disc, both turning the same way.",
   "No slip: A's rim point moves at vA − ωARA, B's at vB + ωBRB; set them equal: V sin φ − 3J/m = 3J/m, so J = mV sin φ/6.",
   "So vA = (5/6)V sin φ, vB = (1/6)V sin φ, ωA = V sin φ/(3RA), ωB = V sin φ/(3RB).",
   "Energy across the line: before ½mV²sin²φ; after ½mV²sin²φ(25/36 + 1/36 + 2 × ½ × 1/9) = (5/6) × ½mV²sin²φ. Lost: (1/12)mV²sin²φ."],
  "Momentum across the line: 5/6 + 1/6 = 1 ✓. Angular momentum about the contact point is also conserved, which gives the same J ✓.",
  "Assuming the discs spin in opposite senses like gears. The friction impulse turns both the same way, because it pushes them in opposite directions on opposite sides of their centres.")

q("OFF-IPHO-1995-T1",
  "Our version (gravitational red shift). Light from He⁺ ions (transition energy 40.8 eV) leaves the surface of a star and is received by a spacecraft at height d above the surface. "
  "Light climbing out of gravity loses frequency, so to absorb it the He⁺ ions on the spacecraft must move toward the star at speed v = βc (the Doppler effect makes up the loss). "
  "Measured pairs (d in 10⁸ m, β in 10⁻⁵): (0.4, 0.920), (0.6, 1.218), (1.0, 1.645), (1.6, 2.050), (3.0, 2.534). G = 6.67 × 10⁻¹¹ SI, c = 3.0 × 10⁸ m/s.\n"
  "(a) Show that 1/β is a straight line in 1/d.\n(b) Find the star's radius R and mass M.\n(c) Compare the shift from the ion's recoil (He⁺ rest energy 3.73 × 10⁹ eV) with the gravitational shift.",
  "(a) 1/β = (R²c²/GM)(1/d) + Rc²/GM; (b) R ≈ 1.1 × 10⁸ m, M ≈ 5.2 × 10³⁰ kg; (c) recoil shift ≈ 5.5 × 10⁻⁹, thousands of times smaller than the gravitational shift (≈ 3.5 × 10⁻⁵), so it can be ignored.",
  "A photon of energy hf behaves like a mass hf/c² in gravity. Climbing from the surface to height d costs it the fraction GM/c² × (1/R − 1/(R + d)) of its frequency.",
  ["Gravitational shift: Δf/f = −(GM/c²)(1/R − 1/(R + d)). Doppler shift for a source approaching at βc: +β. Resonance needs β = (GM/c²)(1/R − 1/(R + d)) = (GM/(Rc²)) × d/(R + d).",
   "(a) Turn it over: 1/β = (Rc²/GM)(R + d)/d = (R²c²/GM)(1/d) + Rc²/GM, a straight line in 1/d.",
   "(b) Fit the data: 1/β against 1/d gives slope ≈ 3.2 × 10¹² m and intercept ≈ 2.9 × 10⁴. Then R = slope/intercept ≈ 1.1 × 10⁸ m.",
   "M = Rc²/(G × intercept) = 1.1e8 × 9e16/(6.67e-11 × 2.9e4) ≈ 5.2 × 10³⁰ kg.",
   "(c) An emitting ion recoils and takes energy ≈ (ΔE)²/(2Mc²), so the relative shift is ΔE/(2Mc²) = 40.8/(7.46 × 10⁹) ≈ 5.5 × 10⁻⁹."],
  "The surface shift GM/(Rc²) ≈ 3.5 × 10⁻⁵, and β in the data approaches this for large d ✓. The star has about 2.6 solar masses inside 0.16 solar radii.",
  "Plotting β against d and trying to read off a curve. The trick is to choose axes (1/β against 1/d) that make the theory a straight line.")

q("OFF-IPHO-1995-T2",
  "Our version (sound channel in the sea). The speed of sound grows with distance from a horizontal axis: c = c0 + b|z|, with c0 = 1500 m/s and b = 0.02 s⁻¹. "
  "A source S and a receiver H both sit on the axis, X = 10 km apart. Rays from S are launched at angle θ0 from the vertical.\n"
  "(a) Show that each ray is made of circular arcs and find their radius.\n"
  "(b) Find the launch angles θ0 of the rays that reach H.\n"
  "(c) Compare the travel time of the ray with one arc to that of the ray along the axis.",
  "(a) radius c0/(b sin θ0); (b) tan θ0 = 2nc0/(bX), n = 1, 2, 3, …: 86.19°, 88.09°, 88.73°, 89.05°, …; (c) one arc: t = −(2/b) ln tan(θ0/2) ≈ 6.662 s, axis: X/c0 = 6.667 s, so the curved ray arrives first.",
  "Snell's law in layers: c/sin θ stays constant along a ray. When the speed changes linearly with height, that forces the ray to be a circle.",
  ["Snell: c/sin θ = c0/sin θ0 = K. With c = c0 + bz the ray's curvature works out to dθ/ds = b sin θ/c = b/K, a constant, so the ray is a circle of radius K/b = c0/(b sin θ0).",
   "The circle's centre lies where c would be zero, a distance c0/b from the axis; the ray leaves the axis, curves round and meets the axis again after a horizontal distance 2R cos θ0 = (2c0/b) cot θ0.",
   "(b) In the next half of the channel it does the same on the other side. Reaching H after n arcs needs n(2c0/b) cot θ0 = X, so tan θ0 = 2nc0/(bX) = 15n.",
   "n = 1: θ0 = 86.19°; n = 2: 88.09°; n = 3: 88.73°; n = 4: 89.05°.",
   "(c) Along the circle, dt = ds/c = dθ/(b sin θ). Integrating from θ0 to 90° and back gives t = (2/b) ln cot(θ0/2) = 100 × ln(1/tan 43.09°) ≈ 6.662 s; the axial ray takes 10000/1500 = 6.667 s."],
  "Numerically following the ray through thin layers gives the same arc length and time ✓. The curved ray is longer but spends its time in faster water, so it wins by about 5 ms.",
  "Assuming the straight axial ray is fastest because it is shortest. Here sound is slowest on the axis.")

q("OFF-IPHO-1996-T2",
  "An electron (charge −e, mass m) starts at rest on the surface of a long inner cylinder of radius a. A voltage V accelerates it toward a coaxial outer cylinder of radius b. "
  "A uniform magnetic field B points along the axis.\n"
  "(a) Find the electron's speed on reaching the outer cylinder (if it does), without and with relativity.\n"
  "(b) Show that C = L − (eB/2)r² is constant, where L is the electron's angular momentum about the axis.\n"
  "(c) Find the critical field B_c above which the electron cannot reach the outer cylinder (non-relativistic).",
  "(a) v = √(2eV/m); relativistic: v = c√(1 − (mc²/(mc² + eV))²); (b) the magnetic torque is d(eBr²/2)/dt; (c) B_c = (2b/(b² − a²))√(2mV/e).",
  "The magnetic force does no work, so the speed at the outer cylinder is fixed by V alone. Its sideways push turns radial motion into circling, measured by the conserved C.",
  ["(a) Energy: ½mv² = eV gives v = √(2eV/m). With relativity, (γ − 1)mc² = eV, so γ = 1 + eV/(mc²) and v = c√(1 − 1/γ²).",
   "(b) The radial electric force has no torque. The magnetic force on the radial motion is evr B, sideways, giving torque r·e B (dr/dt). So dL/dt = eBr dr/dt = d(eBr²/2)/dt, and C = L − eBr²/2 is constant.",
   "At the start L = 0 and r = a, so C = −eBa²/2. At radius r: m v_θ r = eB(r² − a²)/2.",
   "(c) At the critical field the electron just grazes the outer cylinder, moving sideways only: v_θ = v = √(2eV/m) at r = b.",
   "So m√(2eV/m) b = eB_c(b² − a²)/2, giving B_c = (2b/(b² − a²))√(2mV/e)."],
  "For a thin gap (b − a = d small) this becomes B_c ≈ √(2mV/e)/d, the same as for flat plates ✓. This is the 'cutoff' that a magnetron uses.",
  "Using the circle radius mv/(eB) at full speed from the start. The speed grows along the way, so one must use the conserved C, not a single circle.")

q("OFF-IPHO-1996-T3",
  "The Earth (mass M = 5.98 × 10²⁴ kg, radius R = 6.37 × 10⁶ m) and the Moon (mass Mm = 7.35 × 10²² kg) are L = 3.84 × 10⁸ m apart and turn around their common centre of mass C. "
  "Ignore the Earth's daily spin.\n"
  "(a) Where is C, and what is the angular speed ω and period of the rotation?\n"
  "(b) In the turning frame, write the potential energy of a small mass m at distance r from the Earth's centre, at angle φ from the Earth–Moon line.\n"
  "(c) Treat the ocean surface as a surface of constant potential and find the tide height h(φ) and the difference between high and low tide.",
  "(a) C is 4.66 × 10⁶ m from the Earth's centre (inside the Earth); ω = √(G(M + Mm)/L³) ≈ 2.67 × 10⁻⁶ s⁻¹, period ≈ 27.2 days; "
  "(b) V = −½mω²r1² − GMm/r − GMm m/rm (distances from C, the Earth and the Moon); (c) h = (MmR⁴/(2ML³))(3cos²φ − 1): +0.36 m toward and away from the Moon, −0.18 m at the sides, difference 0.54 m.",
  "In the turning frame, the Earth's centre is in balance. What is left over at the surface is the difference between the Moon's pull there and at the centre: the tidal force, which stretches the ocean toward and away from the Moon.",
  ["(a) M·l = Mm(L − l) gives l = MmL/(M + Mm) = 4.66 × 10⁶ m < R. The Moon's pull supplies the Earth's circular motion: ω² = G(M + Mm)/L³, ω = 2.67e-6 s⁻¹, period 2π/ω = 27.2 days.",
   "(b) Add the centrifugal energy −½mω²r1² (r1 = distance from C) to the two gravitational energies.",
   "Expand for r ≪ L: 1/rm ≈ (1/L)[1 + (r/L)cos φ + (r/L)²(3cos²φ − 1)/2]. The terms in r cos φ cancel against the centrifugal term (that is the balance of the Earth's centre).",
   "What remains (plus constants): V ≈ −GMm/r − (GMm m/(2L³)) r²(3cos²φ − 1). The −½mω²r² part depends only on r, not on φ, so it cannot make bulges and is dropped.",
   "(c) Put r = R + h and use −GMm/(R + h) ≈ −GMm/R + GMmh/R². Constant V on the surface needs h = (MmR⁴/(2ML³))(3cos²φ − 1).",
   "MmR⁴/(ML³) = 0.357 m, so h = +0.36 m at φ = 0, 180° and −0.18 m at φ = 90°; difference 0.54 m."],
  "Two bulges, so two high tides a day as the Earth turns ✓. The size, about half a metre, matches open-ocean tides; coasts amplify them.",
  "Thinking there is only one bulge, toward the Moon. The far side is pulled less than the Earth's centre, so it is 'left behind' and bulges too.")
