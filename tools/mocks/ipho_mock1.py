"""IPhO Mock 1, Theory: three original multi-part problems, 10 points each, marked by a point scheme."""
import math
from common import proof, save

g, h, uB, u = 9.8, 6.626e-34, 9.274e-24, 1.6605e-27
def sci(x, d=2):
    e = math.floor(math.log10(abs(x))); return f"{x / 10 ** e:.{d - 1}f} \\times 10^{{{e}}}"
def sci_txt(x, d=2):
    e = math.floor(math.log10(abs(x))); return f"{x / 10 ** e:.{d - 1}f} × 10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))

# ---------------- Problem 1: bead on a spinning hoop ----------------
R1, w1 = 0.20, 10.0
c0 = g / (w1 ** 2 * R1); th0 = math.degrees(math.acos(c0)); Om = w1 * math.sqrt(1 - c0 ** 2); T1 = 2 * math.pi / Om
wc = math.sqrt(g / R1)
# check the stability formula numerically: U(th)/m = -g R cos th - 0.5 w^2 R^2 sin^2 th
U = lambda t: -g * R1 * math.cos(t) - 0.5 * w1 ** 2 * R1 ** 2 * math.sin(t) ** 2
t0, d = math.acos(c0), 1e-4
Upp = (U(t0 + d) - 2 * U(t0) + U(t0 - d)) / d ** 2
assert abs(math.sqrt(Upp / R1 ** 2) - Om) < 1e-3
assert abs(th0 - 60.66) < 0.01 and abs(Om - 8.72) < 0.01 and abs(T1 - 0.721) < 0.001
w_slow = 5.0; Om_slow = math.sqrt(g / R1 - w_slow ** 2)
p1 = proof(1, "Mechanics: rotating frames and stability",
    "A small bead of mass $m$ slides without friction on a thin circular hoop of radius $R$. The hoop stands in a vertical plane and is turned by a motor about its vertical diameter at a constant angular speed $\\omega$. "
    "Describe the bead's position by the angle $\\theta$ between the downward vertical and the line from the hoop's centre to the bead, so $\\theta = 0$ is the lowest point. Take $g = 9.8\\ \\text{m/s}^2$.\n\n"
    "**Part A. Equilibrium (4 points)**\n\n"
    "**A.1** (2 points) Find every angle $\\theta$ at which the bead can stay at rest relative to the hoop. Say for which $\\omega$ each one exists.\n\n"
    "**A.2** (2 points) Which of these positions are stable? Give the critical speed $\\omega_c$ at which the behaviour changes.\n\n"
    "**Part B. Small oscillations (6 points)**\n\n"
    "**B.1** (3 points) For $\\omega > \\omega_c$, show that small oscillations about the off-axis equilibrium have angular frequency $\\Omega = \\omega \\sin\\theta_0$, where $\\theta_0$ is the equilibrium angle.\n\n"
    "**B.2** (1 point) For $\\omega < \\omega_c$, find the angular frequency of small oscillations about the lowest point.\n\n"
    f"**B.3** (2 points) Take $R = {R1}\\ \\text{{m}}$ and $\\omega = {w1:.0f}\\ \\text{{rad/s}}$. Find $\\theta_0$ in degrees and the period of small oscillations about it.",
    "Work in the frame that turns with the hoop. There the bead feels gravity and an outward centrifugal force $m\\omega^2 r$, where $r = R\\sin\\theta$ is its distance from the axis. Both come from one effective potential, so equilibria are where it is flat and stability is where it curves upward.",
    ["Effective potential in the rotating frame: the bead's height is $-R\\cos\\theta$ and its distance from the axis is $R\\sin\\theta$, so $U(\\theta) = -mgR\\cos\\theta - \\tfrac12 m\\omega^2R^2\\sin^2\\theta$. The kinetic energy along the hoop is $\\tfrac12 mR^2\\dot\\theta^2$.",
     "A.1: $U'(\\theta) = mR\\sin\\theta\\,(g - \\omega^2R\\cos\\theta)$. This is zero at $\\theta = 0$ and $\\theta = \\pi$ for every $\\omega$, and at $\\cos\\theta_0 = g/(\\omega^2R)$ (two mirror-image points) only when $\\omega^2 > g/R$.",
     "A.2: $U''(\\theta) = mgR\\cos\\theta - m\\omega^2R^2\\cos 2\\theta$. At the bottom $U''(0) = mR(g - \\omega^2R)$: stable when $\\omega^2 < g/R$. At the top $U''(\\pi) = -mR(g + \\omega^2R) < 0$: always unstable. So $\\omega_c = \\sqrt{g/R}$.",
     "B.1: at $\\theta_0$ use $g = \\omega^2R\\cos\\theta_0$: $U''(\\theta_0) = mR(\\omega^2R\\cos^2\\theta_0 - \\omega^2R(2\\cos^2\\theta_0 - 1)) = m\\omega^2R^2\\sin^2\\theta_0 > 0$. So the side positions are stable, and $\\Omega^2 = U''/(mR^2) = \\omega^2\\sin^2\\theta_0$.",
     "B.2: $\\Omega^2 = U''(0)/(mR^2) = g/R - \\omega^2$.",
     f"B.3: $\\cos\\theta_0 = 9.8/(100 \\times 0.20) = {c0:.2f}$, so $\\theta_0 = {th0:.1f}^\\circ$. Then $\\Omega = 10\\sin\\theta_0 = {Om:.2f}\\ \\text{{rad/s}}$ and the period is $2\\pi/\\Omega = {T1:.3f}\\ \\text{{s}}$."],
    [(1, "A.1: the bottom and the top are equilibria for every speed."),
     (1, "A.1: the side equilibria at cos θ0 = g/(ω²R), existing only for ω² > g/R."),
     (1, "A.2: the bottom is stable below ω_c and unstable above it; the top is always unstable."),
     (1, "A.2: ω_c = √(g/R), and the side positions are stable whenever they exist."),
     (1, "B.1: a correct effective potential (or an equivalent force balance along the hoop) in the rotating frame."),
     (2, "B.1: the second derivative worked out at θ0, giving Ω = ω sin θ0."),
     (1, f"B.2: Ω² = g/R − ω² (for example {Om_slow:.2f} rad/s at ω = 5 rad/s with R = 0.20 m)."),
     (1, f"B.3: θ0 ≈ {th0:.1f}°."),
     (1, f"B.3: period ≈ {T1:.2f} s (Ω ≈ {Om:.2f} rad/s).")],
    check=f"Limits: just above $\\omega_c$, $\\theta_0 \\to 0$ and $\\Omega \\to 0$, matching the bottom's $\\Omega^2 = g/R - \\omega^2 \\to 0$ from the other side, as a soft mode should. Very fast spin sends $\\theta_0 \\to 90^\\circ$ and $\\Omega \\to \\omega$. Here $\\omega_c = \\sqrt{{49}} = {wc:.0f}\\ \\text{{rad/s}}$, below 10 rad/s, so the side positions exist. A numerical second derivative of $U$ at $\\theta_0$ gives the same $\\Omega$.",
    trap="Writing the centrifugal term with $R$ instead of $R\\sin\\theta$, or forgetting the minus sign in front of it in the potential. Another is using $\\Omega^2 = U''/m$: the coordinate is an angle, so the inertia is $mR^2$.",
    max_points=10)

# ---------------- Problem 2: rod on rails driven by a capacitor ----------------
m2, L2, B2, C2, V0, R2 = 0.10, 0.50, 0.80, 0.50, 10.0, 0.20
k = B2 ** 2 * L2 ** 2 * C2
vf = B2 * L2 * C2 * V0 / (m2 + k)
KE = 0.5 * m2 * vf ** 2; E0 = 0.5 * C2 * V0 ** 2; Qf = C2 * B2 * L2 * vf; EC = Qf ** 2 / (2 * C2); Heat = E0 - KE - EC
tau = R2 / (1 / C2 + B2 ** 2 * L2 ** 2 / m2)
# simulate the circuit to confirm v_f, heat and tau
Q, v, t, dt, heat, v_tau = C2 * V0, 0.0, 0.0, 1e-6, 0.0, None
while t < 20 * tau:
    I = (Q / C2 - B2 * L2 * v) / R2
    Q -= I * dt; v += B2 * L2 * I / m2 * dt; heat += I * I * R2 * dt; t += dt
    if v_tau is None and t >= tau: v_tau = v
assert abs(v - vf) / vf < 1e-3 and abs(heat - Heat) / Heat < 1e-3 and abs(v_tau / vf - (1 - math.exp(-1))) < 1e-2
assert abs(KE / E0 - m2 * k / (m2 + k) ** 2) < 1e-12
p2 = proof(2, "Electromagnetism: induction and circuits",
    "Two long, smooth, horizontal metal rails lie a distance $L$ apart in a uniform vertical magnetic field $B$. A metal rod of mass $m$ rests across them, free to slide without friction. "
    "At one end the rails are joined through a resistor $R$ to a capacitor $C$ that starts charged to voltage $V_0$. At $t = 0$ the circuit is closed. Ignore the self-inductance of the circuit and the resistance of the rails and rod.\n\n"
    "**Part A. The final state (5 points)**\n\n"
    "**A.1** (3 points) The rod speeds up and the current eventually stops. Find the rod's final speed $v_f$.\n\n"
    "**A.2** (2 points) Find the fraction of the capacitor's initial energy that ends up as the rod's kinetic energy. For a given $B$, $L$ and $C$, which rod mass makes this fraction largest, and what is the largest value?\n\n"
    "**Part B. How it gets there (5 points)**\n\n"
    "**B.1** (3 points) Show that the rod's speed approaches $v_f$ as $v(t) = v_f(1 - e^{-t/\\tau})$, and find $\\tau$.\n\n"
    f"**B.2** (2 points) Take $m = {m2}\\ \\text{{kg}}$, $L = {L2}\\ \\text{{m}}$, $B = {B2}\\ \\text{{T}}$, $C = {C2}\\ \\text{{F}}$, $V_0 = {V0:.0f}\\ \\text{{V}}$ and $R = {R2}\\ \\Omega$. Find $v_f$, $\\tau$ and the heat produced in the resistor.",
    "The current that pushes the rod also drains the capacitor, so the impulse on the rod is tied to the charge that has flowed: $mv = BL(Q_0 - Q)$. The current stops when the rod's back-voltage $BLv$ equals the capacitor's voltage $Q/C$. These two facts give the final state without solving any differential equation.",
    ["A.1: the force on the rod is $BLI$ and the charge leaves the capacitor at rate $I$, so integrating gives $mv = BL(CV_0 - Q)$. At the end no current flows, so $Q/C = BLv_f$. Eliminate $Q$: $v_f = \\dfrac{BLCV_0}{m + B^2L^2C}$.",
     "A.2: $\\dfrac{\\tfrac12 mv_f^2}{\\tfrac12 CV_0^2} = \\dfrac{mB^2L^2C}{(m + B^2L^2C)^2}$. As a function of $m$ this peaks at $m = B^2L^2C$, where it equals $\\tfrac14$. The rest of the energy is shared between heat and the charge left on the capacitor.",
     "B.1: Kirchhoff: $I = (Q/C - BLv)/R$, with $\\dot Q = -I$ and $m\\dot v = BLI$. The driving voltage $\\mathcal{E} = Q/C - BLv$ obeys $\\dot{\\mathcal E} = -I/C - B^2L^2I/m = -\\mathcal E\\,(1/C + B^2L^2/m)/R$, so it decays as $e^{-t/\\tau}$ with $\\tau = \\dfrac{R}{1/C + B^2L^2/m} = \\dfrac{RCm}{m + B^2L^2C}$.",
     "Since $m\\dot v = BL\\mathcal E/R$ decays with the same exponential, $v(t) = v_f(1 - e^{-t/\\tau})$. The rod acts like a second capacitor $m/(B^2L^2)$ in series with $C$.",
     f"B.2: $B^2L^2C = {k:.2f}\\ \\text{{kg}}$, so $v_f = 2.0/0.18 = {vf:.2f}\\ \\text{{m/s}}$ and $\\tau = 0.2/(2 + 1.6) = {tau:.4f}\\ \\text{{s}}$. "
     f"Energies: start $\\tfrac12 CV_0^2 = {E0:.0f}\\ \\text{{J}}$, kinetic {KE:.2f} J, left on the capacitor $Q_f^2/2C = {EC:.2f}\\ \\text{{J}}$ with $Q_f = {Qf:.3f}\\ \\text{{C}}$, so the heat is {Heat:.2f} J."],
    [(2, "A.1: momentum linked to charge flow, mv = BL(Q0 − Q)."),
     (1, "A.1: v_f = BLCV0/(m + B²L²C) from Q/C = BLv at the end."),
     (1, "A.2: kinetic fraction mB²L²C/(m + B²L²C)²."),
     (1, "A.2: largest at m = B²L²C, with value 1/4."),
     (2, "B.1: correct circuit equations with the back-voltage BLv."),
     (1, "B.1: τ = RCm/(m + B²L²C) (or the equivalent series-capacitor form)."),
     (1, f"B.2: v_f ≈ {vf:.1f} m/s and τ ≈ {tau:.3f} s."),
     (1, f"B.2: heat ≈ {Heat:.1f} J (initial {E0:.0f} J minus {KE:.2f} J kinetic and {EC:.2f} J left in the capacitor).")],
    check=f"A step-by-step numerical run of the circuit equations with these values gives the same final speed, heat and time constant. Note that the heat does not depend on $R$: a smaller resistor only makes the same thing happen faster. With $R \\to 0$, $\\tau \\to 0$ but the {Heat:.1f} J is still lost, the same puzzle as two capacitors joined by a wire.",
    trap="Using energy conservation $\\tfrac12 CV_0^2 = \\tfrac12 mv^2$ for the final speed: it ignores both the heat and the charge left on the capacitor, and gives a speed that is far too high. Momentum and charge, not energy, fix the final state.",
    max_points=10)

# ---------------- Problem 3: slowing atoms with light ----------------
mNa = 23 * u; lam = 589e-9; tau3 = 16e-9; v0 = 600.0
vr = h / (mNa * lam); N = v0 / vr; rate = 1 / (2 * tau3); amax = vr * rate
dstop = v0 ** 2 / (2 * amax); tstop = v0 / amax
df = v0 / lam; lw = 1 / (2 * math.pi * tau3); dB = h * df / uB
assert abs(vr - 0.0295) < 2e-4 and abs(amax / 9.2e5 - 1) < 0.01 and abs(dstop - 0.196) < 0.002 and abs(df / 1.02e9 - 1) < 0.01 and abs(dB - 0.0728) < 0.001
p3 = proof(3, "Modern physics: photon momentum and laser cooling",
    "A beam of sodium atoms (mass $23\\ \\text{u}$) leaves an oven at $v_0 = 600\\ \\text{m/s}$. A laser beam shines straight against the atoms, tuned to the sodium line at $\\lambda = 589\\ \\text{nm}$. "
    "An atom absorbs a photon, then re-emits one in a random direction after an average time $\\tau = 16\\ \\text{ns}$ (the lifetime of the excited state). "
    "Use $h = 6.626 \\times 10^{-34}\\ \\text{J s}$, $1\\ \\text{u} = 1.6605 \\times 10^{-27}\\ \\text{kg}$ and $\\mu_B = 9.274 \\times 10^{-24}\\ \\text{J/T}$.\n\n"
    "**Part A. Pushing with photons (5 points)**\n\n"
    "**A.1** (2 points) Find the change in the atom's speed from absorbing one photon. Explain why the random re-emission does not cancel it on average.\n\n"
    "**A.2** (1 point) About how many photons must an atom scatter to stop?\n\n"
    "**A.3** (2 points) With a very strong laser the atom spends at most half its time excited, so it scatters at most $1/(2\\tau)$ photons per second. Find the largest deceleration, the shortest stopping distance and the stopping time.\n\n"
    "**Part B. Staying in tune (5 points)**\n\n"
    "**B.1** (2 points) Because of the Doppler effect, the atom sees the laser at a shifted frequency. Find this shift at $600\\ \\text{m/s}$ and compare it with the natural line width $1/(2\\pi\\tau)$.\n\n"
    "**B.2** (1 point) A magnetic field shifts the atom's resonance by $\\mu_B B/h$ (take this simple rule). What field change keeps the atom in tune from $600\\ \\text{m/s}$ down to rest?\n\n"
    "**B.3** (2 points) If the atom slows at a constant deceleration $a$ over a length $d$, it must stay in tune all the way. Find how the field must vary along the slower, $B(z)$, measured from where the atom enters ($z = 0$) to where it stops ($z = d$), taking $B(d) = 0$.",
    "Each absorbed photon gives the atom a kick $h/\\lambda$ against its motion, while the re-emitted photons go in random directions and average to zero. Thousands of kicks stop the atom within centimetres. The catch is the Doppler shift: as the atom slows it drifts out of resonance, so a magnetic field that changes along the path keeps it in tune.",
    [f"A.1: momentum conservation gives $\\Delta v = h/(m\\lambda) = {vr * 100:.2f}\\ \\text{{cm/s}}$. Emission happens in all directions with equal chance, so over many cycles its kicks average to zero, while every absorption pushes the same way.",
     f"A.2: $N = v_0/\\Delta v \\approx {sci(N)}$ photons, about twenty thousand.",
     f"A.3: $a_{{\\max}} = \\Delta v/(2\\tau) = {sci(amax)}\\ \\text{{m/s}}^2$, about $10^5\\,g$. The stopping distance is $v_0^2/(2a) = {dstop * 100:.1f}\\ \\text{{cm}}$ and the time is $v_0/a = {tstop * 1000:.2f}\\ \\text{{ms}}$.",
     f"B.1: the atom moving towards the laser sees the frequency raised by $v/\\lambda = {df / 1e9:.2f}\\ \\text{{GHz}}$. The natural width is $1/(2\\pi\\tau) = {lw / 1e6:.1f}\\ \\text{{MHz}}$, about a hundred times smaller, so a laser tuned for fast atoms stops working long before they stop.",
     f"B.2: $\\Delta B = h\\,\\Delta f/\\mu_B = {dB * 1000:.0f}\\ \\text{{mT}}$, about 730 gauss.",
     "B.3: at constant deceleration, $v(z)^2 = v_0^2 - 2az = v_0^2(1 - z/d)$. The Doppler shift falls as $v(z)/\\lambda$, and the Zeeman shift must follow it, so $B(z) = B_0\\sqrt{1 - z/d}$ with $B_0 = hv_0/(\\lambda\\mu_B)$ (the 73 mT from B.2). The field falls fastest near the end, where the atom is slow."],
    [(1, f"A.1: Δv = h/(mλ) ≈ {vr * 100:.2f} cm/s."),
     (1, "A.1: re-emission is random in direction, so its average push is zero."),
     (1, "A.2: N ≈ 2 × 10⁴ photons (about twenty thousand)."),
     (1, f"A.3: a_max = Δv/(2τ) ≈ {sci_txt(amax)} m/s²."),
     (1, f"A.3: stopping distance ≈ {dstop * 100:.0f} cm and time ≈ {tstop * 1000:.2f} ms."),
     (1, f"B.1: Doppler shift ≈ {df / 1e9:.1f} GHz."),
     (1, f"B.1: line width ≈ {lw / 1e6:.0f} MHz, so the shift is about 100 line widths."),
     (1, f"B.2: ΔB ≈ {dB * 1000:.0f} mT."),
     (2, "B.3: B(z) = B0 √(1 − z/d) with B0 = h v0/(λ μB), from v² = v0² − 2az.")],
    check=f"Units: $h/(m\\lambda)$ is (J s)/(kg m) = m/s. Sizes: a 20 cm slower and about 70 mT of field are the size of real Zeeman slowers built in labs. The product $N \\times 2\\tau = {N * 2 * tau3 * 1000:.2f}\\ \\text{{ms}}$ matches the stopping time from A.3, as it must.",
    trap="Thinking the emitted photons cancel the push because emission and absorption carry the same momentum. Another is using the full lifetime $\\tau$ per cycle instead of $2\\tau$: a saturated atom is excited only half the time.",
    max_points=10)

problems = [p1, p2, p3]
for q, lab in zip(problems, ["Hoop", "Rails", "Cooling"]): q["label"] = lab
save("content/mocks/ipho/ipho-mock-1-theory.json", {
    "id": "ipho-mock-1-theory", "competition": "ipho", "title": "IPhO Mock 1, Theory",
    "description": "Three original long problems in the IPhO theory format: a bead on a spinning hoop, a rod pushed along rails by a capacitor, and slowing atoms with laser light. 5 hours, 30 points, each problem marked part by part.",
    "minutes": 300,
    "instructions": [
        "3 problems, 5 hours, 10 points each (30 in all), as in the IPhO theory exam. Each problem has parts; later parts often use earlier results, so carry on even if you are stuck.",
        "Write your working on paper or in the notes box. At the IPhO, graders give points for each correct step and result, not only for final answers.",
        "After the time is up, each problem shows a full solution and an official-style point scheme. Tick the items your work really contains to mark yourself.",
        "A non-programmable calculator is allowed. Give numbers to 2 or 3 significant figures, with units.",
        "The experimental exam is a separate 5-hour day at the real IPhO and is not part of this mock.",
    ],
    "scoring": {"mode": "rubric", "max_per_problem": 10,
                "rubric_hint": "Tick each item your written working really contains: the right method or equation, or a final result within a few percent with the correct units. Be strict.",
                "notes_label": "Your working (only you see this; mark it after the time is up)"},
    "problems": problems})
