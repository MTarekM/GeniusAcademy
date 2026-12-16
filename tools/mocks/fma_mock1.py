"""Genius Academy F=ma Mock 1: 25 original mechanics multiple-choice problems, answers checked.
Take g = 10 m/s^2 throughout."""
import math
from fractions import Fraction as F
from common import mc, save

g = 10
P = []
def add(*a): P.append(mc(len(P) + 1, *a))
def opts(xs, unit=""):
    return [f"${x}$" + (f" {unit}" if unit else "") for x in xs], list(xs)

c, v = opts([25, 30, 50, 75, 100], "m")
add("Kinematics: constant acceleration",
 r"A car starts from rest and speeds up at a steady $2\ \text{m/s}^2$ for $5$ s. How far does it travel in that time?",
 c, v, F(1, 2) * 2 * 5 ** 2,
 r"From rest with steady acceleration, distance is $\tfrac12 a t^2$.",
 [r"$d = \tfrac12 a t^2 = \tfrac12 \cdot 2 \cdot 5^2 = 25$ m."],
 "25 m", r"Final speed $10$ m/s, average speed $5$ m/s, and $5 \times 5 = 25$ m. ✓", r"Using $d = at^2 = 50$ m, forgetting the $\tfrac12$.")

c, v = opts([10, 20, 30, 40, 80], "m")
add("Kinematics: vertical throw",
 r"A ball is thrown straight up at $20$ m/s. How high above the launch point does it rise?",
 c, v, F(20 ** 2, 2 * g),
 r"At the top the speed is zero; use $v^2 = u^2 - 2gh$.",
 [r"$0 = 20^2 - 2 \cdot 10 \cdot h$.", r"$h = 400 / 20 = 20$ m."],
 "20 m", r"Time to the top $= 20/10 = 2$ s, average speed $10$ m/s, height $20$ m. ✓", r"Dividing by $g$ only ($400/10 = 40$).")

c, v = opts([1, 2, 2.5, 4, 5], r"m/s$^2$")
c = [x.replace("$ m/s$^2$", r"\ \text{m/s}^2$") for x in c]
add("Newton's second law",
 r"A $4$ kg block on a frictionless floor is pushed with a horizontal force of $20$ N. What is its acceleration?",
 c, v, F(20, 4),
 r"$F = ma$, so $a = F/m$.",
 [r"$a = 20/4 = 5\ \text{m/s}^2$."],
 r"$5\ \text{m/s}^2$", r"Units: $\text{N}/\text{kg} = \text{m/s}^2$. ✓", r"Dividing the other way, $m/F$, or multiplying $F \cdot m$.")

c, v = opts([2.5, 5, 7.5, 8.7, 10])
c = [x + r" $\text{m/s}^2$" for x in c]
add("Inclines",
 r"A block slides down a frictionless ramp tilted at $30^\circ$ to the horizontal. What is its acceleration?",
 c, v, g * math.sin(math.radians(30)),
 r"Only the part of gravity along the ramp speeds the block up.",
 [r"Along the ramp: $a = g\sin\theta$.", r"$a = 10 \cdot \sin 30^\circ = 10 \cdot 0.5 = 5\ \text{m/s}^2$."],
 r"$5\ \text{m/s}^2$", r"Limits: at $0^\circ$ no acceleration, at $90^\circ$ free fall $g$; $30^\circ$ gives half. ✓", r"Using $\cos 30^\circ$, which gives $8.7$.")

c, v = opts([0.5, 1, 1.25, 2, 2.5])
c = [x + r" $\text{m/s}^2$" for x in c]
add("Connected masses: Atwood machine",
 r"Masses of $3$ kg and $5$ kg hang on either side of a light pulley with no friction. What is the size of their acceleration?",
 c, v, F(5 - 3, 5 + 3) * g,
 r"Treat both masses as one system: the net driving force is the difference of the weights.",
 [r"Net force: $(5 - 3) g = 20$ N.", r"Total mass moved: $5 + 3 = 8$ kg.", r"$a = 20 / 8 = 2.5\ \text{m/s}^2$."],
 r"$2.5\ \text{m/s}^2$", r"Equal masses would give $0$, one mass of zero would give $g$; $2.5$ lies between. ✓", r"Dividing by $5$ kg only (giving $4$), as if the 3 kg mass did not need accelerating.")

c, v = opts([15, 20, 30, 45, 60], "m")
add("Projectiles",
 r"A stone is thrown horizontally at $15$ m/s from the top of a cliff $20$ m high. How far from the foot of the cliff does it land?",
 c, v, 15 * math.sqrt(2 * 20 / g),
 r"Horizontal and vertical motion are independent: the fall time is set by the height alone.",
 [r"Fall time: $20 = \tfrac12 \cdot 10 \cdot t^2$, so $t = 2$ s.", r"Horizontal distance: $15 \cdot 2 = 30$ m."],
 "30 m", r"A stone dropped from 20 m also takes 2 s. ✓", r"Using the height as a time or adding the vertical and horizontal speeds.")

c, v = opts([2, 3, 4, 6, 12], "m/s")
add("Momentum: sticking collision",
 r"A $2$ kg cart moving at $6$ m/s hits a $4$ kg cart at rest and they stick together. What is their speed afterwards?",
 c, v, F(2 * 6, 2 + 4),
 r"In any collision momentum is conserved.",
 [r"Momentum before: $2 \cdot 6 = 12\ \text{kg m/s}$.", r"After: $(2 + 4) v = 12$, so $v = 2$ m/s."],
 "2 m/s", r"The joined carts are 3 times as heavy as the moving cart, so a third of its speed. ✓", r"Conserving kinetic energy, which is not conserved when objects stick.")

c, v = opts([12, 18, 24, 30, 36], "J")
add("Energy lost in a collision",
 r"For the collision in the previous problem, how much kinetic energy is lost?",
 c, v, F(1, 2) * 2 * 6 ** 2 - F(1, 2) * 6 * 2 ** 2,
 r"Compute kinetic energy before and after and subtract.",
 [r"Before: $\tfrac12 \cdot 2 \cdot 6^2 = 36$ J.", r"After: $\tfrac12 \cdot 6 \cdot 2^2 = 12$ J.", r"Lost: $36 - 12 = 24$ J."],
 "24 J", r"For a sticking collision with the target at rest, the fraction lost is $\tfrac{M}{m+M} = \tfrac46 = \tfrac23$, and $\tfrac23 \cdot 36 = 24$. ✓", r"Answering the final energy, 12 J.")

c, v = opts([0.2, 0.4, 1, 1.4, 2], "m/s")
add("Springs and energy",
 r"A spring with constant $200$ N/m is squeezed by $0.1$ m and then launches a $0.5$ kg block across a frictionless floor. What is the block's speed?",
 c, v, math.sqrt(200 * 0.1 ** 2 / 0.5),
 r"The spring's stored energy $\tfrac12 kx^2$ becomes kinetic energy.",
 [r"Stored energy: $\tfrac12 \cdot 200 \cdot 0.1^2 = 1$ J.", r"$\tfrac12 \cdot 0.5 \cdot v^2 = 1$, so $v^2 = 4$ and $v = 2$ m/s."],
 "2 m/s", r"Units: $\sqrt{kx^2/m}$ has units $\sqrt{(\text{N/m})\,\text{m}^2/\text{kg}} = \text{m/s}$. ✓", r"Forgetting the $\tfrac12$ on one side only, which gives $\sqrt2 \approx 1.4$ m/s.")

c, v = opts([200, 500, 1000, 1500, 2000], "N")
add("Circular motion",
 r"A $1000$ kg car drives round a flat curve of radius $50$ m at $10$ m/s. How large a sideways friction force must the road supply?",
 c, v, 1000 * 10 ** 2 / 50,
 r"Moving in a circle needs a force towards the centre of size $mv^2/r$.",
 [r"$F = mv^2 / r = 1000 \cdot 100 / 50 = 2000$ N."],
 "2000 N", r"That is $0.2$ of the car's weight, so a friction coefficient of at least $0.2$ is needed, which is reasonable. ✓", r"Using $mv^2/r$ with the speed not squared, giving $mv/r = 200$ N.")

c = [r"$\dfrac{\pi}{2}$ s", r"$\pi$ s", r"$2$ s", r"$2\pi$ s", r"$4\pi$ s"]
v = [math.pi / 2, math.pi, 2, 2 * math.pi, 4 * math.pi]
add("Pendulums",
 r"What is the period of a simple pendulum of length $2.5$ m for small swings?",
 c, v, 2 * math.pi * math.sqrt(2.5 / g),
 r"For small swings $T = 2\pi\sqrt{L/g}$, whatever the mass.",
 [r"$L/g = 2.5/10 = 0.25$, and $\sqrt{0.25} = 0.5$.", r"$T = 2\pi \cdot 0.5 = \pi$ s."],
 r"$\pi$ s", r"A 1 m pendulum has period about 2 s; 2.5 m is longer, so about $3.1$ s fits. ✓", r"Forgetting the square root and getting $T = 2\pi \cdot 0.25 = \pi/2$.")

c, v = opts([2, 4, 5, 6, 8])
c = [x + r" $\text{m/s}^2$" for x in c]
add("Friction",
 r"A $5$ kg box on a floor is pushed horizontally with $30$ N. The coefficient of kinetic friction is $0.2$. What is the box's acceleration once it is sliding?",
 c, v, F(30 - F(2, 10) * 5 * g, 5),
 r"Net force = push minus friction, with friction $= \mu N$.",
 [r"Normal force: $N = mg = 50$ N.", r"Friction: $0.2 \cdot 50 = 10$ N.", r"$a = (30 - 10)/5 = 4\ \text{m/s}^2$."],
 r"$4\ \text{m/s}^2$", r"Without friction it would be $6$; friction must reduce it. ✓", r"Forgetting friction (answer 6) or subtracting $\mu$ instead of $\mu N$.")

c, v = opts([1, 1.5, 2, 2.25, 3], "m")
add("Torque and balance",
 r"A $40$ kg child sits $1.5$ m from the pivot of a seesaw. How far from the pivot, on the other side, must a $60$ kg adult sit to balance?",
 c, v, F(40 * 15, 60 * 10),
 r"Balance means the turning effects (weight times distance) are equal.",
 [r"$40 \cdot 1.5 = 60 \cdot d$.", r"$d = 60 / 60 = 1$ m."],
 "1 m", r"The heavier person sits closer: $1 < 1.5$. ✓", r"Swapping the ratio to get $2.25$ m: the heavier person must sit closer, not farther.")

c, v = opts([10, 50, 100, 200, 1000], "J")
add("Work",
 r"A $2$ kg ball falls $5$ m. How much work does gravity do on it?",
 c, v, 2 * g * 5,
 r"Work = force × distance moved in the direction of the force.",
 [r"Weight: $2 \cdot 10 = 20$ N, downwards.", r"Work: $20 \cdot 5 = 100$ J."],
 "100 J", r"Its speed after 5 m is $10$ m/s and $\tfrac12 \cdot 2 \cdot 10^2 = 100$ J. ✓", r"Forgetting $g$ and using mass × distance.")

c, v = opts([200, 250, 400, 500, 1000], "W")
add("Power",
 r"A crane lifts a $50$ kg load straight up through $4$ m at steady speed in $2$ s. What is the crane's useful power?",
 c, v, F(50 * g * 4, 2),
 r"Power is work done per second.",
 [r"Work: $mgh = 50 \cdot 10 \cdot 4 = 2000$ J.", r"Power: $2000 / 2 = 1000$ W."],
 "1000 W", r"Also $P = Fv = 500\ \text{N} \cdot 2\ \text{m/s} = 1000$ W. ✓", r"Dividing the weight by the time ($500/2 = 250$) instead of the work.")

c = [r"$2T$", r"$4T$", r"$4\sqrt2\,T$", r"$8T$", r"$16T$"]; v = [2, 4, 4 * 2 ** 0.5, 8, 16]
add("Gravitation: orbits",
 r"A satellite in a circular orbit of radius $r$ has period $T$. What is the period of a circular orbit of radius $4r$ around the same planet?",
 c, v, 4 ** 1.5,
 r"Kepler's third law: $T^2 \propto r^3$.",
 [r"$T'^2 / T^2 = 4^3 = 64$.", r"$T' = 8T$."],
 r"$8T$", r"Derivation: $GMm/r^2 = m(2\pi/T)^2 r$ gives $T^2 = 4\pi^2 r^3 / GM$. ✓", r"Using $T \propto r$ or $T \propto r^2$.")

c, v = opts([3, 6, 7.7, 9, 54], "m/s")
add("Rolling",
 r"A solid disc (moment of inertia $\tfrac12 MR^2$) rolls without slipping from rest down a slope, dropping a height of $2.7$ m. What is its speed at the bottom?",
 c, v, math.sqrt(4 * g * 2.7 / 3),
 r"Energy is shared between moving forward and spinning; rolling without slipping links the two through $v = \omega R$.",
 [r"Kinetic energy: $\tfrac12 Mv^2 + \tfrac12 \cdot \tfrac12 MR^2 \cdot (v/R)^2 = \tfrac34 Mv^2$.", r"Set equal to $Mgh$: $v^2 = \tfrac43 gh = \tfrac43 \cdot 10 \cdot 2.7 = 36$.", r"$v = 6$ m/s."],
 "6 m/s", r"A sliding block would reach $\sqrt{2gh} \approx 7.3$ m/s; the disc is slower because part of the energy spins it. ✓", r"Ignoring rotation and using $\sqrt{2gh}$.")

c, v = opts([4, 5, 6, 8, 12], "m/s")
add("Elastic collisions",
 r"A $1$ kg ball moving at $6$ m/s hits a $2$ kg ball at rest head-on. The collision is perfectly elastic. How fast does the $2$ kg ball move afterwards?",
 c, v, F(2 * 1, 1 + 2) * 6,
 r"Use both conservation of momentum and the elastic-collision rule: the relative speed is reversed.",
 [r"Momentum: $1 \cdot 6 = 1 \cdot v_1 + 2 v_2$.", r"Elastic: $v_2 - v_1 = 6$.", r"Substitute $v_1 = v_2 - 6$: $6 = v_2 - 6 + 2v_2$, so $v_2 = 4$ m/s (and $v_1 = -2$ m/s)."],
 "4 m/s", r"Energy: before $18$ J; after $\tfrac12\cdot1\cdot 4 + \tfrac12 \cdot 2 \cdot 16 = 2 + 16 = 18$ J. ✓", r"Assuming the moving ball stops, as it would only for equal masses.")

c, v = opts([5, 6.7, 10, 15, 20])
c = [x + r" $\text{rad/s}^2$" for x in c]
add("Rotation: torque on a rod",
 r"A uniform rod of length $1.5$ m is pivoted at one end and held horizontal, then released. What is its angular acceleration just after release?",
 c, v, F(3, 2) * g / F(3, 2),
 r"Torque from the weight at the centre, divided by the moment of inertia about the end.",
 [r"Torque: $Mg \cdot \tfrac{L}{2}$.", r"Moment of inertia about the end: $\tfrac13 ML^2$.", r"$\alpha = \dfrac{MgL/2}{ML^2/3} = \dfrac{3g}{2L} = \dfrac{30}{3} = 10\ \text{rad/s}^2$."],
 r"$10\ \text{rad/s}^2$", r"Units: $g/L$ has units $1/\text{s}^2$. The far end starts with acceleration $\alpha L = 15\ \text{m/s}^2 > g$, a known surprise. ✓",
 r"Using $\tfrac{1}{12}ML^2$, the moment of inertia about the centre.")

c, v = opts([20, 40, 180, 200, 360], "N")
add("Impulse",
 r"A $0.2$ kg ball hits a wall at $10$ m/s and bounces straight back at $8$ m/s. The contact lasts $0.01$ s. What is the average force of the wall on the ball?",
 c, v, F(2, 10) * (10 + 8) / F(1, 100),
 r"Force × time = change in momentum, and direction matters.",
 [r"Change in velocity: from $+10$ to $-8$, a change of $18$ m/s.", r"Change in momentum: $0.2 \cdot 18 = 3.6\ \text{kg m/s}$.", r"Force: $3.6 / 0.01 = 360$ N."],
 "360 N", r"A ball that stuck (no bounce) would need $0.2 \cdot 10 / 0.01 = 200$ N; bouncing back needs more. ✓", r"Subtracting the speeds ($10 - 8 = 2$) and getting $40$ N.")

c, v = opts([2, 2.67, 4, 5, 6], "m")
add("Centre of mass",
 r"A $3$ kg mass sits at $x = 0$ and a $1$ kg mass at $x = 8$ m. Where is their centre of mass?",
 c, v, F(3 * 0 + 1 * 8, 4),
 r"Centre of mass = mass-weighted average position.",
 [r"$x = \dfrac{3 \cdot 0 + 1 \cdot 8}{3 + 1} = 2$ m."],
 "2 m", r"Balance: $3 \cdot 2 = 1 \cdot 6$ about $x = 2$. ✓", r"Taking the plain midpoint, 4 m.")

c = [r"$\tfrac12$ as large", "the same", r"$\sqrt2$ times as large", "twice as large", "four times as large"]
v = [0.5, 1, math.sqrt(2), 2, 4]
add("Gravitation: escape speed",
 r"Planet X has the same average density as Earth but twice Earth's radius. Its escape speed is",
 c, v, 2,
 r"Escape speed is $\sqrt{2GM/R}$; with fixed density, $M$ grows like $R^3$.",
 [r"$M = \rho \cdot \tfrac43\pi R^3$.", r"$v_{\text{esc}}^2 = 2GM/R \propto R^3/R = R^2$, so $v_{\text{esc}} \propto R$.", r"Twice the radius gives twice the escape speed."],
 "twice as large", r"Surface gravity $GM/R^2 \propto R$ also doubles, consistent with $v^2 \sim 2gR$ growing as $R^2$. ✓", r"Keeping $M$ fixed and concluding the speed falls by $\sqrt2$.")

c, v = opts([0.6, 0.67, 0.75, 0.8, 1.33])
add("Static friction on a slope",
 r"A block rests on a rough slope tilted so that $\sin\theta = 0.6$ and $\cos\theta = 0.8$. What is the smallest coefficient of static friction that stops it sliding?",
 c, v, F(6, 8),
 r"At the point of slipping, friction along the slope just equals the pull of gravity down it.",
 [r"Down-slope pull: $mg\sin\theta$. Maximum friction: $\mu mg\cos\theta$.", r"Need $\mu \ge \tan\theta = 0.6/0.8 = 0.75$."],
 "0.75", r"The mass cancels, as it must: a heavy and a light block slip at the same angle. ✓", r"Using $\sin\theta$ or $\cos\theta$ alone.")

c, v = opts([0.2, 0.4, 0.5, 1, 5], "m/s")
add("Simple harmonic motion",
 r"A $2$ kg mass on a spring of constant $50$ N/m oscillates with amplitude $0.2$ m. What is its greatest speed?",
 c, v, 0.2 * math.sqrt(50 / 2),
 r"In simple harmonic motion the greatest speed is amplitude × angular frequency.",
 [r"$\omega = \sqrt{k/m} = \sqrt{25} = 5$ rad/s.", r"$v_{\max} = A\omega = 0.2 \cdot 5 = 1$ m/s."],
 "1 m/s", r"Energy: $\tfrac12 \cdot 50 \cdot 0.04 = 1$ J $= \tfrac12 \cdot 2 \cdot v^2$ gives $v = 1$. ✓", r"Using $\omega = k/m$ without the square root.")

c = [r"$5$ m/s", r"$5\sqrt2$ m/s", r"$10$ m/s", r"$5\sqrt5$ m/s", r"$15$ m/s"]
v = [5, 5 * math.sqrt(2), 10, 5 * math.sqrt(5), 15]
add("Vertical circles",
 r"A small cart runs without friction round the inside of a vertical loop of radius $2.5$ m. What is the least speed it needs at the bottom of the loop to stay on the track all the way round?",
 c, v, math.sqrt(5 * g * 2.5),
 r"At the top the track force can drop to zero but no lower, so gravity alone supplies the centripetal force there.",
 [r"At the top: $mg = mv_{\text{top}}^2/R$, so $v_{\text{top}}^2 = gR = 25$.", r"Energy from bottom to top (height $2R = 5$ m): $v_{\text{bot}}^2 = v_{\text{top}}^2 + 2g(2R) = 25 + 100 = 125$.", r"$v_{\text{bot}} = \sqrt{125} = 5\sqrt5 \approx 11.2$ m/s."],
 r"$5\sqrt5$ m/s", r"General result: $v_{\text{bot}} = \sqrt{5gR}$. ✓", r"Requiring only zero speed at the top, which gives $\sqrt{4gR} = 10$ m/s: the cart would fall off before it got there.")

assert len(P) == 25
paper = {
 "id": "fma-mock-1", "competition": "fma", "title": "F=ma Mock 1",
 "description": "25 original mechanics questions in 75 minutes, easiest first: kinematics, forces, energy, momentum, rotation, gravitation and oscillations.",
 "minutes": 75,
 "instructions": ["25 questions, 75 minutes. Each has five choices and exactly one is correct.", "1 point for each correct answer, no penalty for a wrong one.",
                  r"Take $g = 10\ \text{m/s}^2$ throughout. Every question here can be done without a calculator."],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
save("content/mocks/physics/fma-mock-1.json", paper)
print("FMA letters", "".join(p["answer"] for p in P))
