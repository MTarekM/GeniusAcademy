"""Second batch of procedurally generated Genius Academy originals.

Same rules as generators.py: every answer is computed by code, statements are
de-duplicated within each template, and the build is seeded. Wording, level
and pedagogy still need a subject expert's review.
"""
import datetime
import math
from fractions import Fraction
from itertools import combinations, permutations

from generators import AW, COMPOUNDS, _SUP, rec, sig, _band

G = 9.81


def make(out, per, gen, tries_per=40):
    """Call gen(i) until `per` records with distinct statements exist (or the template runs dry)."""
    seen, i, tries = set(), 0, 0
    while i < per and tries < per * tries_per:
        tries += 1
        r = gen(i)
        if r is None or r["statement"] in seen:
            continue
        seen.add(r["statement"])
        out.append(r)
        i += 1


def _frac(f):
    f = Fraction(f)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _to_base(n, b):
    d = []
    while n:
        d.append(str(n % b)); n //= b
    return "".join(reversed(d)) or "0"


def _factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# ---------------------------------------------------------------- mathematics
def maths2(rng, per):
    out = []
    M = "mathematics"

    def base(i):
        n, b = rng.randint(50, 5000), rng.randint(2, 9)
        s = _to_base(n, b)
        return rec(f"GA-X-MA-BASE-{i:04d}", M, 1, ["number theory", "number bases"],
                   f"Write the decimal number {n} in base {b}.", s,
                   f"Divide by {b} repeatedly and read the remainders from last to first: {n} in base {b} is {s}. "
                   f"Check: expanding {s} in powers of {b} gives back {n}.",
                   [f"Find the largest power of {b} that fits into {n}, or divide repeatedly by {b}."])
    make(out, per, base)

    def quad(i):
        r1, r2 = rng.sample([k for k in range(-12, 13) if k], 2)
        s, p = r1 + r2, r1 * r2
        sb = f"{'-' if s > 0 else '+'} {abs(s)}x " if s else ""
        pc = f"{'+' if p >= 0 else '-'} {abs(p)}"
        lo, hi = sorted((r1, r2))
        return rec(f"GA-X-MA-QUAD-{i:04d}", M, 1, ["algebra", "quadratics", "factorising"],
                   f"Solve x² {sb}{pc} = 0.", f"x = {lo} or x = {hi}",
                   f"We need two numbers with sum {s} and product {p}: they are {r1} and {r2}. "
                   f"So the equation factorises as (x {'-' if r1 >= 0 else '+'} {abs(r1)})(x {'-' if r2 >= 0 else '+'} {abs(r2)}) = 0, giving x = {lo} or x = {hi}.",
                   ["Look for two numbers whose sum and product match the coefficients."])
    make(out, per, quad)

    def heron(i):
        a, b = rng.randint(3, 40), rng.randint(3, 40)
        c = rng.randint(abs(a - b) + 1, a + b - 1)
        s2 = (a + b + c)
        q = s2 * (-a + b + c) * (a - b + c) * (a + b - c)  # = 16·Area²
        r = math.isqrt(q)
        if r * r != q or r % 4:
            return None
        area = r // 4
        return rec(f"GA-X-MA-HERON-{i:04d}", M, 2, ["geometry", "Heron's formula"],
                   f"A triangle has sides {a}, {b} and {c}. Find its area.", area,
                   f"The semiperimeter is s = {Fraction(s2, 2)}. Heron's formula gives Area = √(s(s−a)(s−b)(s−c)) = "
                   f"√({Fraction(q, 16)}) = {area}.",
                   ["Heron's formula: Area = √(s(s−a)(s−b)(s−c)), where s is half the perimeter."])
    make(out, per, heron, tries_per=400)

    def crt(i):
        m1, m2 = rng.sample([3, 4, 5, 7, 8, 9, 11, 13], 2)
        if math.gcd(m1, m2) != 1:
            return None
        a, b = rng.randrange(m1), rng.randrange(m2)
        x = next(x for x in range(1, m1 * m2 + 1) if x % m1 == a and x % m2 == b)
        return rec(f"GA-X-MA-CRT-{i:04d}", M, 3, ["number theory", "Chinese remainder theorem"],
                   f"Find the smallest positive integer that leaves remainder {a} when divided by {m1} and remainder {b} when divided by {m2}.", x,
                   f"Write x = {m1}k + {a} and test k = 0, 1, 2, ... until x ≡ {b} (mod {m2}). Since {m1} and {m2} are coprime, "
                   f"the Chinese remainder theorem says exactly one solution exists below {m1 * m2}; it is {x}.",
                   [f"List numbers of the form {m1}k + {a} and check them modulo {m2}."])
    make(out, per, crt)

    def stars(i):
        n, k = rng.randint(5, 30), rng.randint(2, 6)
        pos = rng.random() < 0.5
        if pos:
            if n < k:
                return None
            ans = math.comb(n - 1, k - 1)
            return rec(f"GA-X-MA-STARS-{i:04d}", M, 2, ["combinatorics", "stars and bars"],
                       f"In how many ways can {n} identical sweets be shared among {k} children so that every child gets at least one?", ans,
                       f"Line up the {n} sweets and place {k - 1} dividers in the {n - 1} gaps between them: C({n - 1}, {k - 1}) = {ans}.",
                       ["Give every child one sweet first, or place dividers between sweets."])
        ans = math.comb(n + k - 1, k - 1)
        return rec(f"GA-X-MA-STARS-{i:04d}", M, 2, ["combinatorics", "stars and bars"],
                   f"How many solutions in non-negative integers does x₁ + x₂ + ... + x{k} = {n} have? (x{k} is the {k}th unknown.)", ans,
                   f"Arrange {n} stars and {k - 1} bars in a row; each arrangement is one solution. There are C({n + k - 1}, {k - 1}) = {ans}.",
                   ["Represent a solution as a row of stars and bars."])
    make(out, per, stars)

    def tele(i):
        a = rng.randint(1, 20); b = a + rng.randint(3, 80)
        s = Fraction(1, a) - Fraction(1, b + 1)
        return rec(f"GA-X-MA-TELE-{i:04d}", M, 3, ["algebra", "series", "telescoping sums"],
                   f"Evaluate 1/({a}·{a + 1}) + 1/({a + 1}·{a + 2}) + ... + 1/({b}·{b + 1}) as a fraction in lowest terms.", _frac(s),
                   f"Since 1/(k(k+1)) = 1/k − 1/(k+1), the sum telescopes to 1/{a} − 1/{b + 1} = {_frac(s)}.",
                   ["Split each term into partial fractions."])
    make(out, per, tele)

    def phi(i):
        n = rng.randint(20, 3000)
        f = _factor(n)
        ph = n
        for p in f:
            ph = ph // p * (p - 1)
        fs = " · ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in f.items())
        return rec(f"GA-X-MA-PHI-{i:04d}", M, 3, ["number theory", "Euler's totient"],
                   f"How many integers from 1 to {n} share no common factor with {n} (other than 1)?", ph,
                   f"{n} = {fs}. Euler's totient is φ(n) = n·Π(1 − 1/p) over the primes p dividing n, which gives {ph}.",
                   ["Remove the multiples of each prime factor; inclusion-exclusion gives the product formula."])
    make(out, per, phi)

    def dice(i):
        s = rng.randint(2, 12)
        c = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
        return rec(f"GA-X-MA-DICE-{i:04d}", M, 1, ["probability"],
                   f"Two fair six-sided dice are rolled. What is the probability that the total is {s}?", _frac(Fraction(c, 36)),
                   f"There are 36 equally likely ordered outcomes, and {c} of them total {s}, so the probability is {c}/36 = {_frac(Fraction(c, 36))}.",
                   ["List the ordered pairs (first die, second die)."])
    make(out, 11, dice)

    def poly(i):
        n = rng.randint(5, 40)
        if rng.random() < 0.5:
            return rec(f"GA-X-MA-DIAG-{i:04d}", M, 0, ["geometry", "polygons", "counting"],
                       f"How many diagonals does a convex polygon with {n} sides have?", n * (n - 3) // 2,
                       f"Each vertex joins to n − 3 others by a diagonal, and each diagonal is counted from both ends: {n}·{n - 3}/2 = {n * (n - 3) // 2}.",
                       ["From one vertex, which other vertices can you not join with a diagonal?"])
        return rec(f"GA-X-MA-ANGS-{i:04d}", M, 0, ["geometry", "polygons", "angles"],
                   f"What is the sum of the interior angles of a convex polygon with {n} sides, in degrees?", 180 * (n - 2),
                   f"Diagonals from one vertex cut the polygon into {n - 2} triangles, so the sum is 180·{n - 2} = {180 * (n - 2)}°.",
                   ["Split the polygon into triangles from one vertex."])
    make(out, per, poly)

    def recur(i):
        p, q = rng.randint(1, 4), rng.randint(-3, 4)
        a0, a1 = rng.randint(0, 5), rng.randint(1, 6)
        k = rng.randint(6, 10)
        seq = [a0, a1]
        while len(seq) <= k:
            seq.append(p * seq[-1] + q * seq[-2])
        return rec(f"GA-X-MA-REC-{i:04d}", M, 2, ["algebra", "recurrences"],
                   f"A sequence has a₀ = {a0}, a₁ = {a1} and aₙ = {p}·aₙ₋₁ {'+' if q >= 0 else '−'} {abs(q)}·aₙ₋₂ for n ≥ 2. Find a{k} (the term with index {k}).", seq[k],
                   f"Compute term by term: {', '.join(map(str, seq))}. So the term with index {k} is {seq[k]}.",
                   ["Write the terms out in order; keep a table."])
    make(out, per, recur)

    def vieta(i):
        s, p = rng.randint(-9, 12), rng.randint(-15, 20)
        if rng.random() < 0.5:
            ask, val, how = "r² + s²", s * s - 2 * p, f"(r + s)² − 2rs = {s}² − 2·({p}) = {s * s - 2 * p}"
        else:
            ask, val, how = "r³ + s³", s ** 3 - 3 * p * s, f"(r + s)³ − 3rs(r + s) = {s}³ − 3·({p})·({s}) = {s ** 3 - 3 * p * s}"
        sb = f"{'-' if s > 0 else '+'} {abs(s)}x " if s else ""
        return rec(f"GA-X-MA-VIETA-{i:04d}", M, 3, ["algebra", "Vieta's formulas", "symmetric functions"],
                   f"Let r and s be the roots of x² {sb}{'+' if p >= 0 else '-'} {abs(p)} = 0. Find {ask} without solving the equation.", val,
                   f"By Vieta, r + s = {s} and rs = {p}. Then {ask} = {how}.",
                   ["Express the target using only r + s and rs."])
    make(out, per, vieta)

    def amgm(i):
        a, k = rng.randint(1, 12), rng.randint(1, 12)
        b = a * k * k  # so ab is a perfect square
        m = 2 * a * k
        return rec(f"GA-X-MA-AMGM-{i:04d}", M, 3, ["inequalities", "AM-GM"],
                   f"Find the minimum value of {a}x + {b}/x for x > 0, and the x where it occurs.", f"{m}, at x = {k}",
                   f"By AM-GM, {a}x + {b}/x ≥ 2√({a}x·{b}/x) = 2√{a * b} = {m}, with equality when {a}x = {b}/x, that is x = {k}.",
                   ["The product of the two terms does not depend on x."])
    make(out, per, amgm)

    def pal(i):
        k = rng.randint(2, 12)
        ans = 9 * 10 ** ((k + 1) // 2 - 1)
        return rec(f"GA-X-MA-PAL-{i:04d}", M, 1, ["combinatorics", "counting", "palindromes"],
                   f"How many {k}-digit positive integers are palindromes?", ans,
                   f"A palindrome is fixed by its first ⌈{k}/2⌉ = {(k + 1) // 2} digits. The first can't be 0 (9 ways); the rest have 10 ways each: 9·10^{(k + 1) // 2 - 1} = {ans}.",
                   ["Which digits can you choose freely?"])
    make(out, 11, pal)

    def lattice(i):
        r = rng.randint(1, 120)
        cnt = sum(1 for x in range(-r, r + 1) if math.isqrt(r * r - x * x) ** 2 == r * r - x * x
                  for _ in ((1,) if x * x == r * r else (1, 1)))
        n = r * r
        d1 = sum(1 for d in range(1, n + 1) if n % d == 0 and d % 4 == 1)
        d3 = sum(1 for d in range(1, n + 1) if n % d == 0 and d % 4 == 3)
        assert cnt == 4 * (d1 - d3)
        return rec(f"GA-X-MA-LAT-{i:04d}", M, 4, ["number theory", "sums of two squares", "lattice points"],
                   f"How many points with integer coordinates lie on the circle x² + y² = {n}?", cnt,
                   f"The count equals 4(d₁ − d₃), where d₁ and d₃ count the divisors of {n} that are 1 and 3 mod 4. "
                   f"Here d₁ = {d1} and d₃ = {d3}, so there are 4·{d1 - d3} = {cnt} points.",
                   ["Primes of the form 4k + 3 must appear to an even power; think about Gaussian integers."])
    make(out, per, lattice)

    def floorsum(i):
        n = rng.randint(10, 200)
        s = sum(n // k for k in range(1, n + 1))
        return rec(f"GA-X-MA-FLOOR-{i:04d}", M, 4, ["number theory", "floor function", "divisor sums"],
                   f"Compute ⌊{n}/1⌋ + ⌊{n}/2⌋ + ⌊{n}/3⌋ + ... + ⌊{n}/{n}⌋.", s,
                   f"⌊{n}/k⌋ counts the multiples of k up to {n}, so the sum counts pairs (k, m) with km ≤ {n}, which equals d(1) + d(2) + ... + d({n}) = {s}. "
                   f"Grouping k by the value of ⌊{n}/k⌋ (or using the symmetry around √{n}) makes the count quick by hand.",
                   ["Read ⌊n/k⌋ as the number of multiples of k that are at most n."])
    make(out, per, floorsum)
    return out


# -------------------------------------------------------------------- physics
def physics2(rng, per):
    out = []
    P = "physics"

    def mom(i):
        m1, m2 = rng.randint(1, 20), rng.randint(1, 20)
        u1, u2 = rng.randint(2, 15), rng.randint(-10, 5)
        v = (m1 * u1 + m2 * u2) / (m1 + m2)
        ke = 0.5 * m1 * u1 ** 2 + 0.5 * m2 * u2 ** 2 - 0.5 * (m1 + m2) * v ** 2
        return rec(f"GA-X-PH-MOM-{i:04d}", P, 1, ["mechanics", "momentum", "collisions"],
                   f"A {m1} kg cart moving at {u1} m/s collides with a {m2} kg cart moving at {u2} m/s along the same line, and they stick together. "
                   f"Find their common velocity and the kinetic energy lost.", f"v ≈ {sig(v)} m/s, ΔKE ≈ {sig(ke)} J",
                   f"Momentum is conserved: v = ({m1}·{u1} + {m2}·({u2}))/({m1} + {m2}) ≈ {sig(v)} m/s. "
                   f"Kinetic energy before minus after ≈ {sig(ke)} J, turned into heat and sound.",
                   ["Momentum is conserved in the collision; kinetic energy is not."], fmt="numeric")
    make(out, per, mom)

    def curve(i):
        mu, r = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), rng.randint(20, 200)
        v = math.sqrt(mu * G * r)
        return rec(f"GA-X-PH-CURVE-{i:04d}", P, 2, ["mechanics", "circular motion", "friction"],
                   f"A car rounds a flat bend of radius {r} m. The coefficient of static friction is {mu} (g = 9.81 m/s²). What is the greatest speed without skidding?",
                   f"v ≈ {sig(v)} m/s",
                   f"Friction supplies the centripetal force: μmg ≥ mv²/r, so v_max = √(μgr) = √({mu}·9.81·{r}) ≈ {sig(v)} m/s. The mass cancels.",
                   ["Which force points toward the centre of the bend?"], fmt="numeric")
    make(out, per, curve)

    def coul(i):
        q1, q2 = rng.randint(1, 9), rng.randint(1, 9)
        sgn = rng.choice([1, -1]); r = rng.choice([0.05, 0.1, 0.2, 0.3, 0.5, 1.0])
        F = 8.99e9 * q1 * 1e-6 * q2 * 1e-6 / r ** 2
        kind = "attract" if sgn < 0 else "repel"
        return rec(f"GA-X-PH-COUL-{i:04d}", P, 1, ["electricity", "Coulomb's law"],
                   f"Charges of +{q1} μC and {'−' if sgn < 0 else '+'}{q2} μC are {r} m apart. Find the size of the force between them and say whether they attract or repel (k = 8.99 × 10⁹ N·m²/C²).",
                   f"F ≈ {sig(F)} N, they {kind}",
                   f"F = kq₁q₂/r² = 8.99×10⁹·({q1}×10⁻⁶)(${q2}×10⁻⁶)/{r}² ≈ {sig(F)} N. Unlike charges attract, like charges repel, so they {kind}.".replace("$", ""),
                   ["Convert microcoulombs to coulombs first."], fmt="numeric")
    make(out, per, coul)

    def cap(i):
        c1, c2, V = rng.randint(1, 50), rng.randint(1, 50), rng.randint(3, 24)
        ser = rng.random() < 0.5
        C = c1 * c2 / (c1 + c2) if ser else c1 + c2
        E = 0.5 * C * V * V
        how = f"1/C = 1/{c1} + 1/{c2}, so C = {c1}·{c2}/({c1}+{c2}) ≈ {sig(C)} μF" if ser else f"C = {c1} + {c2} = {c2 + c1} μF"
        return rec(f"GA-X-PH-CAP-{i:04d}", P, 2, ["electricity", "capacitors", "energy"],
                   f"Capacitors of {c1} μF and {c2} μF are connected in {'series' if ser else 'parallel'} across a {V} V supply. Find the equivalent capacitance and the total energy stored.",
                   f"C ≈ {sig(C)} μF, E ≈ {sig(E)} μJ",
                   f"In {'series' if ser else 'parallel'}, {how}. Energy E = ½CV² = ½·{sig(C)}·{V}² ≈ {sig(E)} μJ.",
                   ["Capacitors combine the opposite way to resistors."], fmt="numeric")
    make(out, per, cap)

    def string(i):
        L, T, mu = rng.choice([0.5, 0.6, 0.65, 0.8, 1.0, 1.2]), rng.randint(20, 200), rng.choice([0.001, 0.002, 0.005, 0.01])
        v = math.sqrt(T / mu); f = v / (2 * L)
        return rec(f"GA-X-PH-STRING-{i:04d}", P, 2, ["waves", "standing waves", "strings"],
                   f"A string {L} m long with linear density {mu} kg/m is held at tension {T} N. Find the wave speed and the fundamental frequency.",
                   f"v ≈ {sig(v)} m/s, f₁ ≈ {sig(f)} Hz",
                   f"v = √(T/μ) = √({T}/{mu}) ≈ {sig(v)} m/s. The fundamental has λ = 2L = {2 * L} m, so f₁ = v/2L ≈ {sig(f)} Hz.",
                   ["The fixed ends are nodes, so half a wavelength fits on the string."], fmt="numeric")
    make(out, per, string)

    def photo(i):
        lam = rng.randint(150, 450)
        metals = [("caesium", 2.1), ("potassium", 2.3), ("sodium", 2.36), ("calcium", 2.9), ("zinc", 4.3)]
        name, phi = rng.choice(metals)
        E = 1240 / lam
        if E <= phi:
            return None
        return rec(f"GA-X-PH-PHOTO-{i:04d}", P, 2, ["modern physics", "photoelectric effect"],
                   f"Light of wavelength {lam} nm falls on {name} (work function {phi} eV). Find the photon energy and the maximum kinetic energy of the emitted electrons, in eV (use hc = 1240 eV·nm).",
                   f"E ≈ {sig(E)} eV, KE_max ≈ {sig(E - phi)} eV",
                   f"E = hc/λ = 1240/{lam} ≈ {sig(E)} eV. Einstein's equation gives KE_max = E − φ ≈ {sig(E)} − {phi} ≈ {sig(E - phi)} eV.",
                   ["One photon gives its energy to one electron; the work function is the cost of escaping."], fmt="numeric")
    make(out, per, photo)

    def decay(i):
        T = rng.choice([2, 5, 8, 12, 15, 20, 30, 64]); n = rng.randint(1, 6)
        t = T * n + rng.choice([0, 0, T // 2])
        N0 = rng.choice([800, 1000, 1600, 2000, 6400])
        N = N0 * 0.5 ** (t / T)
        return rec(f"GA-X-PH-DECAY-{i:04d}", P, 2, ["modern physics", "radioactive decay", "half-life"],
                   f"A sample contains {N0} mg of an isotope with half-life {T} days. How much is left after {t} days?", f"≈ {sig(N)} mg",
                   f"N = N₀·(1/2)^(t/T) = {N0}·(1/2)^({t}/{T}) ≈ {sig(N)} mg.",
                   ["Count how many half-lives have passed."], fmt="numeric")
    make(out, per, decay)

    def resist(i):
        r1, r2, r3, V = rng.randint(1, 30), rng.randint(2, 60), rng.randint(2, 60), rng.randint(3, 24)
        rp = r2 * r3 / (r2 + r3); R = r1 + rp; I = V / R
        return rec(f"GA-X-PH-RES-{i:04d}", P, 1, ["electricity", "circuits", "resistors"],
                   f"A {r1} Ω resistor is in series with a parallel pair of {r2} Ω and {r3} Ω, across a {V} V battery. Find the total resistance and the current from the battery.",
                   f"R ≈ {sig(R)} Ω, I ≈ {sig(I)} A",
                   f"The parallel pair is {r2}·{r3}/({r2}+{r3}) ≈ {sig(rp)} Ω, so R = {r1} + {sig(rp)} ≈ {sig(R)} Ω and I = V/R ≈ {sig(I)} A.",
                   ["Combine the parallel pair first."], fmt="numeric")
    make(out, per, resist)

    def orbit(i):
        h = rng.choice([300, 400, 500, 800, 1000, 2000, 5000, 10000, 20200, 35786])
        r = 6.371e6 + h * 1e3
        T = 2 * math.pi * math.sqrt(r ** 3 / 3.986e14)
        return rec(f"GA-X-PH-ORBIT-{i:04d}", P, 3, ["mechanics", "gravitation", "orbits"],
                   f"A satellite is in a circular orbit {h} km above Earth's surface. Find its orbital period in minutes (Earth's radius 6371 km, GM = 3.986 × 10¹⁴ m³/s²).",
                   f"T ≈ {sig(T / 60)} min",
                   f"Gravity provides the centripetal force: GMm/r² = m(2π/T)²r, so T = 2π√(r³/GM) with r = {sig(r / 1e3, 5)} km, giving T ≈ {sig(T)} s ≈ {sig(T / 60)} min.",
                   ["Measure r from Earth's centre, not from the surface."], fmt="numeric")
    make(out, 10, orbit)

    def roll(i):
        shapes = [("solid sphere", Fraction(2, 5)), ("solid cylinder", Fraction(1, 2)), ("thin hoop", Fraction(1, 1)), ("hollow sphere", Fraction(2, 3))]
        name, c = rng.choice(shapes); h = rng.choice([0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0])
        v = math.sqrt(2 * G * h / (1 + float(c)))
        return rec(f"GA-X-PH-ROLL-{i:04d}", P, 3, ["mechanics", "rotation", "energy"],
                   f"A {name} rolls without slipping from rest down a slope, dropping a height of {h} m. Find its speed at the bottom (g = 9.81 m/s²).",
                   f"v ≈ {sig(v)} m/s",
                   f"For a {name}, I = {_frac(c)}·mr². Energy: mgh = ½mv² + ½Iω² = ½mv²(1 + {_frac(c)}), so v = √(2gh/(1 + {_frac(c)})) ≈ {sig(v)} m/s.",
                   ["Rolling without slipping means v = ωr; share the energy between the two kinds of kinetic energy."], fmt="numeric")
    make(out, per, roll)
    return out


# ------------------------------------------------------------------ chemistry
def _mass(f):
    return sum(AW[e] * n for e, n in f.items())


def _formula(f):
    order = [e for e in ("C", "H") if e in f] + sorted(e for e in f if e not in ("C", "H"))
    return "".join(e + (str(f[e]) if f[e] > 1 else "") for e in order)


def chemistry2(rng, per):
    out = []
    C = "chemistry"

    def pct(i):
        name, form, f = rng.choice(COMPOUNDS)
        e = rng.choice(list(f))
        M = _mass(f); p = 100 * AW[e] * f[e] / M
        return rec(f"GA-X-CH-PCT-{i:04d}", C, 1, ["stoichiometry", "percent composition"],
                   f"What is the percentage by mass of {e} in {name} ({form})?", f"≈ {p:.1f}%",
                   f"M({form}) ≈ {M:.2f} g/mol. The {e} contributes {f[e]}·{AW[e]} = {AW[e] * f[e]:.2f} g/mol, so %{e} = {AW[e] * f[e]:.2f}/{M:.2f}·100 ≈ {p:.1f}%.",
                   ["Find the molar mass first."], fmt="numeric")
    make(out, 60, pct)

    def emp(i):
        a, b, c = rng.randint(1, 6), rng.randint(1, 12), rng.randint(0, 4)
        if math.gcd(math.gcd(a, b), c) != 1 or b % 2 or b > 2 * a + 2:  # keep to formulas real molecules can have
            return None
        f = {"C": a, "H": b}
        if c:
            f["O"] = c
        M = _mass(f)
        pcs = {e: round(100 * AW[e] * n / M, 1) for e, n in f.items()}
        mol = {e: pcs[e] / AW[e] for e in f}
        lo = min(mol.values())
        ratio = {e: mol[e] / lo for e in f}
        mult = next((m for m in range(1, 7) if all(abs(ratio[e] * m - round(ratio[e] * m)) < 0.08 for e in f)), None)
        if mult is None:
            return None
        got = {e: round(ratio[e] * mult) for e in f}
        if got != f:
            return None
        given = ", ".join(f"{e} {pcs[e]}%" for e in f)
        return rec(f"GA-X-CH-EMP-{i:04d}", C, 2, ["stoichiometry", "empirical formula"],
                   f"A compound contains only {', '.join(f)} with mass percentages {given}. Find its empirical formula.", _formula(f),
                   f"Take 100 g: moles are " + ", ".join(f"{e}: {pcs[e]}/{AW[e]} ≈ {mol[e]:.3f}" for e in f)
                   + f". Divide by the smallest ({lo:.3f}): " + ", ".join(f"{e} {ratio[e]:.2f}" for e in f)
                   + (f". Multiply by {mult} to clear the fractions" if mult > 1 else "") + f". The empirical formula is {_formula(f)}.",
                   ["Assume a 100 g sample so percentages become grams."])
    make(out, per, emp, tries_per=200)

    reactions = [
        ("2 H₂ + O₂ → 2 H₂O", ("hydrogen", {"H": 2}, 2), ("oxygen", {"O": 2}, 1), ("water", {"H": 2, "O": 1}, 2)),
        ("N₂ + 3 H₂ → 2 NH₃", ("nitrogen", {"N": 2}, 1), ("hydrogen", {"H": 2}, 3), ("ammonia", {"N": 1, "H": 3}, 2)),
        ("CH₄ + 2 O₂ → CO₂ + 2 H₂O", ("methane", {"C": 1, "H": 4}, 1), ("oxygen", {"O": 2}, 2), ("carbon dioxide", {"C": 1, "O": 2}, 1)),
        ("4 Fe + 3 O₂ → 2 Fe₂O₃", ("iron", {"Fe": 1}, 4), ("oxygen", {"O": 2}, 3), ("iron(III) oxide", {"Fe": 2, "O": 3}, 2)),
        ("2 Al + 3 Cl₂ → 2 AlCl₃", ("aluminium", {"Al": 1}, 2), ("chlorine", {"Cl": 2}, 3), ("aluminium chloride", {"Al": 1, "Cl": 3}, 2)),
        ("2 Na + Cl₂ → 2 NaCl", ("sodium", {"Na": 1}, 2), ("chlorine", {"Cl": 2}, 1), ("sodium chloride", {"Na": 1, "Cl": 1}, 2)),
    ]

    def limit(i):
        eq, A, B, P = rng.choice(reactions)
        ga, gb = rng.randint(2, 120), rng.randint(2, 120)
        na, nb = ga / _mass(A[1]), gb / _mass(B[1])
        ea, eb = na / A[2], nb / B[2]
        lim, ext = (A, ea) if ea <= eb else (B, eb)
        if abs(ea - eb) / max(ea, eb) < 0.03:
            return None
        gp = ext * P[2] * _mass(P[1])
        return rec(f"GA-X-CH-LIM-{i:04d}", C, 2, ["stoichiometry", "limiting reagent"],
                   f"For the reaction {eq}, {ga} g of {A[0]} reacts with {gb} g of {B[0]}. Which reactant is limiting, and what mass of {P[0]} can form?",
                   f"{lim[0]} is limiting; ≈ {sig(gp)} g of {P[0]}",
                   f"Moles: {A[0]} {na:.3f}, {B[0]} {nb:.3f}. Dividing by the coefficients ({A[2]} and {B[2]}) gives {ea:.3f} and {eb:.3f}; the smaller belongs to {lim[0]}, so it runs out first. "
                   f"Product: {ext:.3f}·{P[2]} mol × {_mass(P[1]):.2f} g/mol ≈ {sig(gp)} g.",
                   ["Convert both masses to moles and divide by each stoichiometric coefficient."], fmt="numeric")
    make(out, per, limit)

    def ksp(i):
        mant, ex = rng.choice([1.1, 1.8, 2.5, 3.2, 4.0, 5.6, 7.7, 8.3]), rng.randint(5, 16)
        K = mant * 10 ** -ex
        sup = str(-ex).translate(_SUP)
        if rng.random() < 0.5:
            s = math.sqrt(K)
            return rec(f"GA-X-CH-KSP-{i:04d}", C, 3, ["equilibrium", "solubility product"],
                       f"A salt MX dissolves as MX ⇌ M⁺ + X⁻ with Ksp = {mant} × 10{sup}. Find its molar solubility in pure water.", f"s ≈ {sig(s)} mol/L",
                       f"[M⁺] = [X⁻] = s, so Ksp = s² and s = √({mant} × 10{sup}) ≈ {sig(s)} mol/L.",
                       ["Write each ion concentration in terms of s."], fmt="numeric")
        s = (K / 4) ** (1 / 3)
        return rec(f"GA-X-CH-KSP-{i:04d}", C, 3, ["equilibrium", "solubility product"],
                   f"A salt MX₂ dissolves as MX₂ ⇌ M²⁺ + 2X⁻ with Ksp = {mant} × 10{sup}. Find its molar solubility in pure water.", f"s ≈ {sig(s)} mol/L",
                   f"[M²⁺] = s and [X⁻] = 2s, so Ksp = s(2s)² = 4s³ and s = (Ksp/4)^(1/3) ≈ {sig(s)} mol/L.",
                   ["Two X⁻ ions form per formula unit, and the concentration is squared in Ksp."], fmt="numeric")
    make(out, per, ksp)

    def nernst(i):
        cells = [("Zn | Zn²⁺ || Cu²⁺ | Cu", 1.10, 2, "[Zn²⁺]/[Cu²⁺]", lambda a, b: a / b, "Zn²⁺", "Cu²⁺"),
                 ("Cu | Cu²⁺ || Ag⁺ | Ag", 0.46, 2, "[Cu²⁺]/[Ag⁺]²", lambda a, b: a / b ** 2, "Cu²⁺", "Ag⁺"),
                 ("Ni | Ni²⁺ || Cu²⁺ | Cu", 0.59, 2, "[Ni²⁺]/[Cu²⁺]", lambda a, b: a / b, "Ni²⁺", "Cu²⁺")]
        name, E0, n, qs, qf, ia, ib = rng.choice(cells)
        a, b = rng.choice([0.001, 0.01, 0.05, 0.1, 0.5, 1.0, 2.0]), rng.choice([0.001, 0.01, 0.05, 0.1, 0.5, 1.0, 2.0])
        Q = qf(a, b); E = E0 - 0.0592 / n * math.log10(Q)
        return rec(f"GA-X-CH-NERNST-{i:04d}", C, 4, ["electrochemistry", "Nernst equation"],
                   f"For the cell {name} (E° = {E0} V) at 25 °C, [{ia}] = {a} M and [{ib}] = {b} M. Find the cell potential.", f"E ≈ {E:.3f} V",
                   f"Q = {qs} = {sig(Q)}. Nernst: E = E° − (0.0592/{n})·log Q = {E0} − {0.0592 / n:.4f}·({math.log10(Q):.3f}) ≈ {E:.3f} V.",
                   ["Write Q with products over reactants, using the cell reaction."], fmt="numeric")
    make(out, per, nernst)

    def gibbs(i):
        dH, dS, T = rng.randint(-200, 200), rng.randint(-250, 250), rng.choice([200, 250, 298, 350, 400, 500, 800, 1000])
        if dS == 0 or dH == 0:
            return None
        dG = dH - T * dS / 1000
        spont = "spontaneous" if dG < 0 else "not spontaneous"
        return rec(f"GA-X-CH-GIBBS-{i:04d}", C, 3, ["thermodynamics", "Gibbs free energy"],
                   f"A reaction has ΔH = {dH} kJ/mol and ΔS = {dS} J/(mol·K). Find ΔG at {T} K and say whether the reaction is spontaneous there.",
                   f"ΔG ≈ {dG:.1f} kJ/mol, {spont}",
                   f"ΔG = ΔH − TΔS = {dH} − {T}·({dS}/1000) ≈ {dG:.1f} kJ/mol, which is {'negative' if dG < 0 else 'positive or zero'}, so the reaction is {spont} under standard conditions at {T} K."
                   + (f" The sign changes at T = ΔH/ΔS ≈ {sig(dH * 1000 / dS)} K." if dH * dS > 0 else ""),
                   ["Convert ΔS to kJ before combining with ΔH."], fmt="numeric")
    make(out, per, gibbs)

    def kin(i):
        th, c0 = rng.choice([5, 10, 12, 20, 25, 30, 45, 60]), rng.choice([0.2, 0.5, 0.8, 1.0, 1.5, 2.0])
        t = rng.randint(5, 200)
        k = math.log(2) / th; c = c0 * math.exp(-k * t)
        return rec(f"GA-X-CH-KIN-{i:04d}", C, 3, ["kinetics", "first-order reactions"],
                   f"A first-order reaction has a half-life of {th} min. The starting concentration is {c0} M. Find the rate constant and the concentration after {t} min.",
                   f"k ≈ {sig(k)} min⁻¹, c ≈ {sig(c)} M",
                   f"k = ln 2/t½ = 0.693/{th} ≈ {sig(k)} min⁻¹. Then c = c₀e^(−kt) = {c0}·e^(−{sig(k)}·{t}) ≈ {sig(c)} M.",
                   ["For first order, the half-life does not depend on concentration."], fmt="numeric")
    make(out, per, kin)

    def buffer(i):
        acids = [("acetic acid", "acetate", 4.76), ("formic acid", "formate", 3.75), ("ammonium", "ammonia", 9.25),
                 ("dihydrogen phosphate", "hydrogen phosphate", 7.21), ("benzoic acid", "benzoate", 4.20)]
        ha, a, pka = rng.choice(acids)
        ca, cb = rng.choice([0.05, 0.1, 0.2, 0.25, 0.5]), rng.choice([0.05, 0.1, 0.15, 0.2, 0.3, 0.5])
        pH = pka + math.log10(cb / ca)
        return rec(f"GA-X-CH-BUF-{i:04d}", C, 3, ["acids and bases", "buffers"],
                   f"A buffer contains {ca} M {ha} and {cb} M {a} (pKa = {pka}). Find its pH.", f"pH ≈ {pH:.2f}",
                   f"Henderson–Hasselbalch: pH = pKa + log([base]/[acid]) = {pka} + log({cb}/{ca}) ≈ {pH:.2f}.",
                   ["When base and acid are equal, pH = pKa."], fmt="numeric")
    make(out, per, buffer)
    return out


# -------------------------------------------------------------------- biology
CODON_AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
THREE = {"A": "Ala", "R": "Arg", "N": "Asn", "D": "Asp", "C": "Cys", "Q": "Gln", "E": "Glu", "G": "Gly", "H": "His", "I": "Ile",
         "L": "Leu", "K": "Lys", "M": "Met", "F": "Phe", "P": "Pro", "S": "Ser", "T": "Thr", "W": "Trp", "Y": "Tyr", "V": "Val"}
CODONS = {}
for _i, _a in enumerate(CODON_AA):
    CODONS.setdefault(_a, []).append("UCAG"[_i // 16] + "UCAG"[(_i // 4) % 4] + "UCAG"[_i % 4])


def biology2(rng, per):
    out = []
    B = "biology"

    def trans(i):
        aas = ["M"] + [rng.choice([a for a in THREE if a != "M"]) for _ in range(rng.randint(3, 6))]
        mrna = "".join(rng.choice(CODONS[a]) for a in aas) + rng.choice(CODONS["*"])
        comp = {"A": "T", "U": "A", "G": "C", "C": "G"}
        templ = "".join(comp[x] for x in mrna)
        prot = "-".join(THREE[a] for a in aas)
        cods = " ".join(mrna[k:k + 3] for k in range(0, len(mrna), 3))
        return rec(f"GA-X-BI-TRANS-{i:04d}", B, 2, ["molecular biology", "transcription", "translation", "genetic code"],
                   f"The template strand of a short gene, written 3′→5′, is {templ}. Give the mRNA (5′→3′) and the amino-acid sequence it encodes.",
                   f"mRNA 5′-{mrna}-3′; {prot}",
                   f"The mRNA is complementary to the template, with U in place of T: 5′-{mrna}-3′. Read codons from the start codon: {cods}. "
                   f"Using the genetic code this gives {prot}, and the last codon is a stop.",
                   ["Pair each template base: A→U, T→A, G→C, C→G.", "Translation starts at AUG and ends at the first stop codon."])
    make(out, per, trans)

    def chargaff(i):
        a = rng.randint(10, 40)
        g = 50 - a
        base = rng.choice(["A", "T", "G", "C"])
        vals = {"A": a, "T": a, "G": g, "C": g}
        ask = rng.choice([b for b in "ATGC" if b != base])
        return rec(f"GA-X-BI-CHARG-{i:04d}", B, 1, ["molecular biology", "DNA structure", "Chargaff's rules"],
                   f"In a sample of double-stranded DNA, {vals[base]}% of the bases are {base}. What percentage are {ask}?", f"{vals[ask]}%",
                   f"Base pairing makes A = T and G = C. So A = T = {a}% and G = C = (100 − {2 * a})/2 = {g}%. Hence {ask} is {vals[ask]}%.",
                   ["A pairs with T, and G pairs with C."])
    make(out, per, chargaff)

    def mark(i):
        M, C = rng.randint(20, 200), rng.randint(20, 200)
        R = rng.randint(2, min(M, C) - 1)
        N = M * C / R
        return rec(f"GA-X-BI-MARK-{i:04d}", B, 1, ["ecology", "population estimation", "mark-recapture"],
                   f"Ecologists catch and mark {M} beetles and release them. Later they catch {C} beetles, of which {R} are marked. Estimate the population.", f"≈ {round(N)}",
                   f"Lincoln–Petersen: the marked fraction in the second sample estimates the marked fraction overall, so N ≈ M·C/R = {M}·{C}/{R} ≈ {round(N)}.",
                   ["Assume marked animals mix evenly and are as easy to catch as unmarked ones."], fmt="numeric")
    make(out, per, mark)

    def simpson(i):
        k = rng.randint(3, 6)
        ns = [rng.randint(1, 40) for _ in range(k)]
        N = sum(ns)
        D = 1 - sum(n * (n - 1) for n in ns) / (N * (N - 1))
        return rec(f"GA-X-BI-SIMP-{i:04d}", B, 3, ["ecology", "biodiversity", "Simpson's index"],
                   f"A quadrat survey finds {k} species with counts {', '.join(map(str, ns))}. Compute Simpson's diversity index D = 1 − Σn(n−1)/(N(N−1)).", f"D ≈ {D:.3f}",
                   f"N = {N}. Σn(n−1) = {sum(n * (n - 1) for n in ns)}, N(N−1) = {N * (N - 1)}, so D = 1 − {sum(n * (n - 1) for n in ns)}/{N * (N - 1)} ≈ {D:.3f}. Values near 1 mean high diversity.",
                   ["Compute n(n−1) for each species first."], fmt="numeric")
    make(out, per, simpson)

    def q10(i):
        r1, T1 = rng.randint(5, 60), rng.choice([10, 15, 20, 25])
        T2 = T1 + rng.choice([5, 10, 15, 20]); Q = rng.choice([1.5, 2.0, 2.5, 3.0])
        r2 = r1 * Q ** ((T2 - T1) / 10)
        return rec(f"GA-X-BI-Q10-{i:04d}", B, 3, ["physiology", "enzymes", "temperature coefficient"],
                   f"A reaction runs at {r1} units/min at {T1} °C, and its Q₁₀ is {Q}. Estimate the rate at {T2} °C.", f"≈ {sig(r2)} units/min",
                   f"R₂ = R₁·Q₁₀^((T₂−T₁)/10) = {r1}·{Q}^({T2 - T1}/10) ≈ {sig(r2)} units/min.",
                   ["Q₁₀ is the factor by which the rate grows per 10 °C rise."], fmt="numeric")
    make(out, per, q10)

    def chi(i):
        N = rng.randint(80, 600)
        e1, e2 = 0.75 * N, 0.25 * N
        o1 = round(e1 + rng.gauss(0, math.sqrt(N) * 0.8)); o2 = N - o1
        if o2 <= 0:
            return None
        x2 = (o1 - e1) ** 2 / e1 + (o2 - e2) ** 2 / e2
        ok = x2 < 3.84
        return rec(f"GA-X-BI-CHI-{i:04d}", B, 4, ["genetics", "statistics", "chi-square test"],
                   f"A monohybrid cross gives {o1} dominant and {o2} recessive phenotypes. Test the 3:1 hypothesis with χ² at the 5% level (critical value 3.84 for 1 degree of freedom).",
                   f"χ² ≈ {x2:.2f}; {'consistent with' if ok else 'reject'} 3:1",
                   f"Expected: {e1:g} and {e2:g}. χ² = ({o1}−{e1:g})²/{e1:g} + ({o2}−{e2:g})²/{e2:g} ≈ {x2:.2f}. "
                   + ("This is below 3.84, so the data are consistent with 3:1." if ok else "This exceeds 3.84, so we reject the 3:1 ratio at the 5% level."),
                   ["Expected counts come from the hypothesis, not from the data."], fmt="numeric")
    make(out, per, chi)

    def logistic(i):
        r, K = rng.choice([0.1, 0.2, 0.3, 0.5, 0.8]), rng.choice([500, 1000, 2000, 5000])
        N = rng.randint(K // 10, K - 10)
        g = r * N * (1 - N / K)
        return rec(f"GA-X-BI-LOG-{i:04d}", B, 3, ["ecology", "population growth", "logistic model"],
                   f"A population follows dN/dt = rN(1 − N/K) with r = {r} per year and K = {K}. Find the growth rate when N = {N}, and the N where growth is fastest.",
                   f"≈ {sig(g)} per year; fastest at N = {K // 2}",
                   f"dN/dt = {r}·{N}·(1 − {N}/{K}) ≈ {sig(g)} individuals per year. rN(1 − N/K) is a downward parabola in N with its peak at N = K/2 = {K // 2}.",
                   ["Growth slows as N approaches the carrying capacity."], fmt="numeric")
    make(out, per, logistic)

    def micro(i):
        eye, obj = rng.choice([5, 10, 15, 20]), rng.choice([4, 10, 40, 60, 100])
        size = rng.choice([0.5, 1, 2, 5, 8, 10, 20, 50])
        img = size * eye * obj / 1000
        return rec(f"GA-X-BI-MICRO-{i:04d}", B, 0, ["cells", "microscopy", "magnification"],
                   f"A microscope has a {eye}× eyepiece and a {obj}× objective. A cell is {size} μm across. What is the total magnification, and how big does the image appear in mm?",
                   f"{eye * obj}×, ≈ {sig(img)} mm",
                   f"Total magnification = {eye} × {obj} = {eye * obj}×. Image size = {size} μm × {eye * obj} = {size * eye * obj:g} μm ≈ {sig(img)} mm.",
                   ["Multiply the two lens magnifications."], fmt="numeric")
    make(out, 60, micro)
    return out


# ---------------------------------------------------------------- informatics
def informatics2(rng, per):
    out = []
    I = "informatics"

    def knap(i):
        n = rng.randint(4, 6)
        w = [rng.randint(1, 10) for _ in range(n)]; v = [rng.randint(1, 30) for _ in range(n)]
        W = rng.randint(8, 20)
        best, pick = -1, None
        for mask in range(1 << n):
            sw = sum(w[k] for k in range(n) if mask >> k & 1)
            if sw <= W:
                sv = sum(v[k] for k in range(n) if mask >> k & 1)
                if sv > best:
                    best, pick = sv, mask
        items = "; ".join(f"item {k + 1}: weight {w[k]}, value {v[k]}" for k in range(n))
        chosen = ", ".join(str(k + 1) for k in range(n) if pick >> k & 1) or "none"
        return rec(f"GA-X-IN-KNAP-{i:04d}", I, 3, ["dynamic programming", "knapsack"],
                   f"A knapsack holds weight {W}. Items ({items}). Each item can be taken at most once. What is the largest total value?", best,
                   f"Let dp[c] be the best value with capacity c, and process items one at a time with c going downwards: dp[c] = max(dp[c], dp[c − w] + v). "
                   f"The answer is {best}, for example by taking items {chosen}.",
                   ["Greedy by value/weight ratio can fail; build the table instead."])
    make(out, per, knap)

    def bfs(i):
        R, Cc = rng.randint(4, 6), rng.randint(5, 7)
        g = [["#" if rng.random() < 0.28 else "." for _ in range(Cc)] for _ in range(R)]
        g[0][0], g[R - 1][Cc - 1] = "S", "T"
        dist = {(0, 0): 0}; q = [(0, 0)]
        for (r, c) in q:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < Cc and g[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1; q.append((nr, nc))
        if (R - 1, Cc - 1) not in dist:
            return None
        d = dist[(R - 1, Cc - 1)]
        rows = " / ".join("".join(row) for row in g)
        return rec(f"GA-X-IN-BFS-{i:04d}", I, 3, ["graphs", "breadth-first search", "grids"],
                   f"A grid is given row by row (top to bottom): {rows}. '#' is a wall. Moving one square up, down, left or right per step, what is the fewest steps from S to T?", d,
                   f"Run breadth-first search from S, labelling each open square with its distance. BFS visits squares in order of distance, so the first time T is reached gives the shortest path: {d} steps.",
                   ["Explore all squares at distance 1, then 2, and so on."])
    make(out, per, bfs)

    def mst(i):
        n = rng.randint(4, 6)
        edges = set()
        for v in range(1, n):
            edges.add((rng.randrange(v), v))
        for _ in range(rng.randint(2, 5)):
            a, b = sorted(rng.sample(range(n), 2)); edges.add((a, b))
        E = sorted((rng.randint(1, 20), a, b) for a, b in edges)
        par = list(range(n))

        def f(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        tot, used = 0, []
        for w, a, b in E:
            if f(a) != f(b):
                par[f(a)] = f(b); tot += w; used.append(f"{chr(65 + a)}{chr(65 + b)}({w})")
        es = ", ".join(f"{chr(65 + a)}–{chr(65 + b)}: {w}" for w, a, b in sorted(E, key=lambda e: (e[1], e[2])))
        return rec(f"GA-X-IN-MST-{i:04d}", I, 4, ["graphs", "minimum spanning tree", "Kruskal's algorithm"],
                   f"A weighted graph on vertices {', '.join(chr(65 + k) for k in range(n))} has edges {es}. What is the total weight of a minimum spanning tree?", tot,
                   f"Kruskal: sort edges by weight and add each one that joins two different components. Chosen: {', '.join(used)}. Total = {tot}.",
                   ["A spanning tree on n vertices has n − 1 edges."])
    make(out, per, mst)

    def comps(i):
        n = rng.randint(7, 12)
        m = rng.randint(3, n)
        E = {tuple(sorted(rng.sample(range(1, n + 1), 2))) for _ in range(m)}
        par = {v: v for v in range(1, n + 1)}

        def f(x):
            while par[x] != x:
                x = par[x]
            return x
        for a, b in E:
            par[f(a)] = f(b)
        k = len({f(v) for v in par})
        es = ", ".join(f"{a}–{b}" for a, b in sorted(E))
        return rec(f"GA-X-IN-COMP-{i:04d}", I, 2, ["graphs", "connected components", "union-find"],
                   f"A graph has vertices 1 to {n} and edges {es}. How many connected components does it have?", k,
                   f"Merge the endpoints of each edge with union-find (or run DFS from each unvisited vertex). Counting the distinct roots gives {k} components; isolated vertices count as components too.",
                   ["Don't forget vertices with no edges."])
    make(out, per, comps)

    def popc(i):
        n = rng.randint(100, 10 ** 6)
        return rec(f"GA-X-IN-POP-{i:04d}", I, 1, ["bits", "binary"],
                   f"Write {n} in binary and count its 1 bits.", f"{bin(n)[2:]}, {bin(n).count('1')} ones",
                   f"Repeatedly divide by 2 (or subtract powers of two): {n} = {bin(n)[2:]} in binary, which has {bin(n).count('1')} ones.",
                   ["n & (n − 1) clears the lowest set bit."])
    make(out, per, popc)

    def loops(i):
        n = rng.randint(5, 200)
        if rng.random() < 0.5:
            c, code, why = n * (n + 1) // 2, f"for i in 1..{n}: for j in i..{n}: count += 1", f"For each i the inner loop runs {n} − i + 1 times, so the total is 1 + 2 + ... + {n} = {n}·{n + 1}/2 = {n * (n + 1) // 2}."
        else:
            c, code, why = n * (n + 1) * (n + 2) // 6, f"for i in 1..{n}: for j in 1..i: for k in 1..j: count += 1", f"The count is the number of triples 1 ≤ k ≤ j ≤ i ≤ {n}, which is C({n + 2}, 3) = {n * (n + 1) * (n + 2) // 6}."
        return rec(f"GA-X-IN-LOOP-{i:04d}", I, 1, ["complexity", "counting loops"],
                   f"How many times does `count += 1` run in this pseudocode? {code}", c, why,
                   ["Count the inner loop for a fixed outer index, then add up."])
    make(out, per, loops)

    def catalan(i):
        n = rng.randint(2, 15)
        c = math.comb(2 * n, n) // (n + 1)
        return rec(f"GA-X-IN-CAT-{i:04d}", I, 3, ["combinatorics", "Catalan numbers", "brackets"],
                   f"How many strings of {n} '(' and {n} ')' are correctly balanced bracket sequences?", c,
                   f"These are counted by the Catalan number C_{n} = C({2 * n}, {n})/({n} + 1) = {c}. A DP over (position, open brackets) gives the same value.",
                   ["The prefix never has more ')' than '('."])
    make(out, 14, catalan)

    def subsum(i):
        a = sorted(rng.sample(range(1, 25), rng.randint(6, 9)))
        t = rng.randint(10, sum(a) // 2)
        cnt = sum(1 for k in range(len(a) + 1) for c in combinations(a, k) if sum(c) == t)
        if cnt == 0:
            return None
        return rec(f"GA-X-IN-SUBSUM-{i:04d}", I, 3, ["dynamic programming", "subset sum", "counting"],
                   f"How many subsets of {{{', '.join(map(str, a))}}} have sum exactly {t}?", cnt,
                   f"Let ways[s] count subsets with sum s; for each number x, update s from high to low: ways[s] += ways[s − x]. Starting from ways[0] = 1 gives ways[{t}] = {cnt}.",
                   ["Process numbers one at a time so each is used at most once."])
    make(out, per, subsum)

    def kadane(i):
        a = [rng.randint(-20, 20) for _ in range(rng.randint(8, 12))]
        best, bi, bj = max((sum(a[x:y + 1]), x, y) for x in range(len(a)) for y in range(x, len(a)))
        return rec(f"GA-X-IN-KAD-{i:04d}", I, 2, ["arrays", "maximum subarray", "Kadane's algorithm"],
                   f"Find the largest sum of a non-empty contiguous subarray of [{', '.join(map(str, a))}].", best,
                   f"Kadane's algorithm keeps the best sum ending at each position: cur = max(x, cur + x). The maximum is {best}, from the subarray [{', '.join(map(str, a[bi:bj + 1]))}].",
                   ["A negative running sum is never worth keeping."])
    make(out, per, kadane)

    def topo(i):
        n = rng.randint(4, 6)
        E = {(a, b) for a, b in (sorted(rng.sample(range(n), 2)) for _ in range(rng.randint(2, 6)))}
        lab = [chr(65 + k) for k in range(n)]
        cnt = sum(1 for p in permutations(range(n)) if all(p.index(a) < p.index(b) for a, b in E))
        es = ", ".join(f"{lab[a]} before {lab[b]}" for a, b in sorted(E))
        return rec(f"GA-X-IN-TOPO-{i:04d}", I, 4, ["graphs", "topological sort", "counting"],
                   f"Tasks {', '.join(lab)} must be done one at a time with these rules: {es}. How many valid orders are there?", cnt,
                   f"Each valid order is a topological ordering of the DAG. Counting them (by DP over subsets of finished tasks, or by checking all {math.factorial(n)} orders) gives {cnt}.",
                   ["dp[S] = number of ways to finish exactly the set S; add a task whose prerequisites are all in S."])
    make(out, per, topo)
    return out


# ------------------------------------------------------------------ reasoning
def reasoning2(rng, per):
    out = []
    R = "reasoning"
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def tag(r, idx):
        r["reasoning_index"] = idx
        r["level"] = _band(idx)
        return r

    def letters(i):
        s = rng.randrange(26)
        if rng.random() < 0.5:
            k = rng.randint(2, 6); seq = [A[(s + k * j) % 26] for j in range(6)]; why, idx = f"Each letter moves {k} places forward (wrapping from Z to A).", 55 + rng.randint(0, 20)
        else:
            k0 = rng.randint(1, 2); seq, p = [], s
            for j in range(6):
                seq.append(A[p % 26]); p += k0 + j
            why, idx = f"The steps grow by one each time, starting with {k0}.", 85 + rng.randint(0, 20)
        return tag(rec(f"GA-X-RE-LET-{i:04d}", R, 0, ["sequences", "letters"],
                       f"What letter comes next? {', '.join(seq[:5])}, ?", seq[5], f"{why} The next letter is {seq[5]}.",
                       ["Turn letters into positions: A = 1, B = 2, ..."]), idx)
    make(out, per, letters)

    def clock(i):
        h, m = rng.randint(1, 12), rng.randrange(0, 60)
        x = abs(30 * (h % 12) - 5.5 * m); a = min(x, 360 - x)
        return tag(rec(f"GA-X-RE-CLOCK-{i:04d}", R, 0, ["clocks", "angles"],
                       f"What is the smaller angle between the hour and minute hands at {h}:{m:02d}?", f"{a:g}°",
                       f"The minute hand is at 6·{m} = {6 * m}°. The hour hand is at 30·{h % 12} + 0.5·{m} = {30 * (h % 12) + 0.5 * m:g}°. The difference is {x:g}°, so the smaller angle is {a:g}°.",
                       ["The hour hand also moves: half a degree per minute."]), 95 + rng.randint(0, 20))
    make(out, per, clock)

    def cal(i):
        d0 = datetime.date(2025, 1, 1) + datetime.timedelta(days=rng.randrange(365))
        n = rng.randint(20, 1500)
        d1 = d0 + datetime.timedelta(days=n)
        return tag(rec(f"GA-X-RE-CAL-{i:04d}", R, 0, ["calendars", "modular arithmetic"],
                       f"{d0.strftime('%-d %B %Y')} is a {d0.strftime('%A')}. What day of the week is it {n} days later?", d1.strftime("%A"),
                       f"Days of the week repeat every 7 days. {n} = 7·{n // 7} + {n % 7}, so move {n % 7} days on from {d0.strftime('%A')}: {d1.strftime('%A')} ({d1.strftime('%-d %B %Y')}).",
                       ["Only the remainder when dividing by 7 matters."]), 75 + rng.randint(0, 20))
    make(out, per, cal)

    def work(i):
        a, b = rng.randint(2, 12), rng.randint(2, 15)
        t = Fraction(a * b, a + b)
        return tag(rec(f"GA-X-RE-WORK-{i:04d}", R, 0, ["rates", "work problems"],
                       f"Sami can paint a fence in {a} hours, and Lina can paint it in {b} hours. How long do they take working together?",
                       f"{_frac(t)} hours (≈ {float(t) * 60:.0f} min)",
                       f"Per hour they paint 1/{a} + 1/{b} = {_frac(Fraction(1, a) + Fraction(1, b))} of the fence, so together they need {_frac(t)} hours ≈ {float(t) * 60:.0f} minutes.",
                       ["Add rates, not times."]), 100 + rng.randint(0, 20))
    make(out, per, work)

    def ages(i):
        B, k = rng.randint(3, 20), rng.randint(3, 6)
        j = rng.randint(2, k - 1)
        num = B * (k - j)
        if num % (j - 1):
            return None
        t = num // (j - 1)
        if k * B > 60 or t > 40:  # keep ages realistic
            return None
        return tag(rec(f"GA-X-RE-AGE-{i:04d}", R, 0, ["algebra in words", "ages"],
                       f"A mother is {k} times as old as her son. In {t} years she will be {j} times as old as him. How old are they now?",
                       f"son {B}, mother {k * B}",
                       f"Let the son be x. Then {k}x + {t} = {j}(x + {t}), so {k - j}x = {t * (j - 1)} and x = {B}. The mother is {k * B}.",
                       ["Write both ages in terms of one unknown."]), 110 + rng.randint(0, 25))
    make(out, per, ages, tries_per=100)
    return out


# ---------------------------------------------------------------------- chess
def black_to_move(records):
    """Turn White-to-move puzzles into fresh Black-to-move ones by mirroring the board (colours swapped, ranks flipped)."""
    import chess
    out = []
    for r in records:
        b = chess.Board(r["chess"]["fen"]).mirror()
        mv = chess.Move.from_uci(r["chess"]["solution_uci"][0])
        m2 = chess.Move(chess.square_mirror(mv.from_square), chess.square_mirror(mv.to_square), mv.promotion)
        assert m2 in b.legal_moves
        san = b.san(m2); fen = b.fen()
        n = r["chess"]["mate_in"]
        if n == 1:
            b.push(m2); assert b.is_checkmate(); b.pop()
            sol = f"{san} is checkmate, and it is the only mating move in this position (checked by computer)."
        else:
            b2 = b.copy(); b2.push(m2)
            reply = next(iter(b2.legal_moves)); rs = b2.san(reply); b2.push(reply)
            fin = None
            for m in list(b2.legal_moves):
                b2.push(m); mate = b2.is_checkmate(); b2.pop()
                if mate:
                    fin = m
                    break
            fs = b2.san(fin)
            sol = f"The key move is 1... {san}. Every White reply allows mate next move; for example 2. {rs} {fs}. No other first move forces mate in two (checked by computer)."
        nr = dict(r)
        nr["id"] = r["id"].replace("-CS-M", "-CS-BM")
        nr["statement"] = f"Black to move and mate in {'one' if n == 1 else 'two'}. Position (FEN): {fen}"
        nr["answer"] = san
        nr["solution"] = sol
        nr["topics"] = r["topics"] + ["black to move"]
        nr["chess"] = {"fen": fen, "side_to_move": "black", "solution_uci": [m2.uci()], "mate_in": n}
        nr["rights"] = dict(r["rights"])
        out.append(nr)
    return out
