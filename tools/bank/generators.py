"""Procedurally generated Genius Academy originals.

Every answer here is computed by code, so the answer key is exact. The wording,
level and pedagogy still need a subject expert's review before an item is used
for assessment. All items are seeded, so a rebuild gives the same bank.
"""
import math
import random
from fractions import Fraction
from itertools import permutations, product

ORIGINAL_RIGHTS = {
    "status": "original_draft", "license": None, "redistribution_allowed": True,
    "attribution": "Genius Academy",
    "notes": "Genius Academy original, generated from a template; answer computed by code. Licence not yet chosen by the academy.",
}


def rec(rid, track, level, topics, statement, answer, solution, hints, fmt="short_answer", extra=None):
    r = {
        "id": rid, "track": track, "competition": None, "level": level, "topics": topics,
        "format": fmt, "full_text": True, "statement": statement, "hints": hints,
        "solution": solution, "answer": str(answer), "has_solution": True,
        "title": None,
        "source": {"type": "academy_generated", "competition": None, "year": None, "round": None,
                   "problem_number": None, "canonical_url": None, "source_id": "genius-academy"},
        "rights": dict(ORIGINAL_RIGHTS), "review": {"status": "pending_subject_review"},
    }
    if extra:
        r.update(extra)
    return r


_SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sig(x, n=3):
    """Round to n significant figures; plain digits for 0.001 to 999,999, otherwise a × 10ⁿ."""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    r = round(x, n - 1 - e)
    if 1e-3 <= abs(r) < 1e6:
        d = max(0, n - 1 - e)
        return f"{r:.{d}f}"
    m = r / 10 ** e
    if abs(round(m, n - 1)) >= 10:
        e += 1; m /= 10
    return f"{m:.{n - 1}f} × 10{str(e).translate(_SUP)}"


# ---------------------------------------------------------------- mathematics
def maths(rng, per=30):
    out = []
    add = out.append
    for i in range(per):
        a, b = rng.randint(12, 999), rng.randint(12, 999)
        g = math.gcd(a, b); l = a * b // g
        add(rec(f"GA-X-MA-GCD-{i:03d}", "mathematics", 1, ["number theory", "gcd", "lcm"],
                f"Find gcd({a}, {b}) and lcm({a}, {b}). Give the answer as gcd, lcm.", f"{g}, {l}",
                f"By the Euclidean algorithm gcd({a}, {b}) = {g}. Then lcm = {a}·{b}/{g} = {l}.",
                ["Use the Euclidean algorithm: gcd(a, b) = gcd(b, a mod b).", "gcd × lcm = a × b."]))
    for i in range(per):
        a, e, m = rng.randint(2, 19), rng.randint(20, 500), rng.choice([7, 9, 10, 11, 13, 17, 100, 1000])
        if math.gcd(a, m) == 1:
            t = next(k for k in range(1, m + 1) if pow(a, k, m) == 1)
            why = (f"gcd({a}, {m}) = 1 and {a}^{t} ≡ 1 (mod {m}), so powers repeat every {t}. "
                   f"{e} = {t}·{e // t} + {e % t}, hence {a}^{e} ≡ {a}^{e % t} ≡ {pow(a, e, m)} (mod {m}).")
        else:
            why = f"Powers of {a} modulo {m} become periodic after a few terms; following the cycle gives {pow(a, e, m)}."
        add(rec(f"GA-X-MA-POWMOD-{i:03d}", "mathematics", 2, ["number theory", "modular arithmetic"],
                f"Find the remainder when {a}^{e} is divided by {m}.", pow(a, e, m), why,
                [f"List {a}^1, {a}^2, ... modulo {m} until the values repeat."]))
    for i in range(per):
        n = rng.randint(30, 5000)
        d = sum(1 for k in range(1, n + 1) if n % k == 0)
        fac, x, p = [], n, 2
        while p * p <= x:
            c = 0
            while x % p == 0:
                x //= p; c += 1
            if c: fac.append((p, c))
            p += 1
        if x > 1: fac.append((x, 1))
        fs = " · ".join(f"{p}^{c}" if c > 1 else str(p) for p, c in fac)
        add(rec(f"GA-X-MA-DIV-{i:03d}", "mathematics", 2, ["number theory", "divisors"],
                f"How many positive divisors does {n} have?", d,
                f"{n} = {fs}. The number of divisors is the product of (exponent + 1): {' × '.join(str(c + 1) for _, c in fac)} = {d}.",
                ["Write the prime factorisation first."]))
    for i in range(per):
        n = rng.randint(25, 1000)
        z, q = 0, 5
        while q <= n:
            z += n // q; q *= 5
        add(rec(f"GA-X-MA-ZEROS-{i:03d}", "mathematics", 2, ["number theory", "factorials", "Legendre's formula"],
                f"How many zeros does {n}! end with?", z,
                f"Each trailing zero needs a factor 10 = 2·5, and 5s are scarcer. By Legendre's formula the count is ⌊{n}/5⌋ + ⌊{n}/25⌋ + ⌊{n}/125⌋ + ... = {z}.",
                ["Count factors of 5, not of 10."]))
    for i in range(per):
        m, k = rng.randint(3, 9), rng.randint(3, 9)
        add(rec(f"GA-X-MA-PATHS-{i:03d}", "mathematics", 1, ["combinatorics", "binomial coefficients"],
                f"A path on a grid moves only right or up, one unit at a time. How many paths go from (0, 0) to ({m}, {k})?", math.comb(m + k, m),
                f"Every path is a word of {m} R's and {k} U's, so the count is C({m + k}, {m}) = {math.comb(m + k, m)}.",
                ["Write each path as a string of R and U moves."]))
    for i in range(per):
        N = rng.randint(200, 3000); a, b = rng.sample([2, 3, 5, 7, 11], 2)
        cnt = N // a + N // b - N // (a * b)
        add(rec(f"GA-X-MA-IE-{i:03d}", "mathematics", 1, ["combinatorics", "inclusion-exclusion"],
                f"How many integers from 1 to {N} are divisible by {a} or by {b}?", cnt,
                f"⌊{N}/{a}⌋ + ⌊{N}/{b}⌋ − ⌊{N}/{a * b}⌋ = {N // a} + {N // b} − {N // (a * b)} = {cnt}.",
                ["Numbers divisible by both were counted twice."]))
    for i in range(per // 2):
        n = rng.randint(4, 9)
        der = round(math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1)))
        add(rec(f"GA-X-MA-DER-{i:03d}", "mathematics", 3, ["combinatorics", "derangements", "inclusion-exclusion"],
                f"{n} students each hand in a test, and the tests are given back at random so that nobody gets their own. How many ways can this happen?", der,
                f"This is the derangement number D({n}) = {n}! Σ (−1)^k/k! = {der}. Equivalently D(n) = (n − 1)(D(n − 1) + D(n − 2)).",
                ["Use inclusion-exclusion on the set of students who get their own test."]))
    for i in range(per // 2):
        a, m = rng.randint(2, 40), rng.choice([17, 19, 23, 29, 31, 37, 41, 43])
        a %= m
        if a == 0: a = 3
        b = rng.randint(1, m - 1)
        x = (b * pow(a, -1, m)) % m
        add(rec(f"GA-X-MA-LINCON-{i:03d}", "mathematics", 3, ["number theory", "linear congruences", "modular inverse"],
                f"Find the smallest non-negative x with {a}x ≡ {b} (mod {m}).", x,
                f"{m} is prime, so {a} has an inverse mod {m}: {a}⁻¹ ≡ {pow(a, -1, m)}. Then x ≡ {b}·{pow(a, -1, m)} ≡ {x} (mod {m}).",
                ["Find the inverse of the coefficient with the extended Euclidean algorithm."]))
    for i in range(per // 2):
        a1, d, n = rng.randint(-20, 30), rng.randint(2, 9), rng.randint(10, 60)
        s = n * (2 * a1 + (n - 1) * d) // 2
        add(rec(f"GA-X-MA-AP-{i:03d}", "mathematics", 0, ["algebra", "arithmetic progressions"],
                f"Find the sum of the first {n} terms of the arithmetic progression {a1}, {a1 + d}, {a1 + 2 * d}, ...", s,
                f"The last term is {a1} + {n - 1}·{d} = {a1 + (n - 1) * d}. Sum = n(first + last)/2 = {n}·({a1} + {a1 + (n - 1) * d})/2 = {s}.",
                ["Pair the first term with the last."]))
    for i in range(per // 2):
        n = rng.randint(3, 12); k = rng.randint(2, 4)
        tot = Fraction(math.comb(n, k) * 1, 2 ** n)
        add(rec(f"GA-X-MA-PROB-{i:03d}", "mathematics", 2, ["probability", "binomial"],
                f"A fair coin is tossed {n} times. What is the probability of exactly {k} heads? Give a fraction in lowest terms.", tot,
                f"There are C({n}, {k}) = {math.comb(n, k)} favourable sequences out of 2^{n} = {2 ** n}, so the probability is {tot}.",
                ["Count sequences, all equally likely."]))
    return out


# -------------------------------------------------------------------- physics
def physics(rng, per=25):
    out, g = [], 9.81
    for i in range(per):
        h = rng.randint(5, 120)
        t = math.sqrt(2 * h / g); v = g * t
        out.append(rec(f"GA-X-PH-FALL-{i:03d}", "physics", 1, ["mechanics", "kinematics"],
                       f"A stone is dropped from rest from a height of {h} m. Ignoring air resistance (g = 9.81 m/s²), find the time to reach the ground and its speed on impact.",
                       f"t ≈ {sig(t)} s, v ≈ {sig(v)} m/s",
                       f"h = ½gt² gives t = √(2h/g) = √(2·{h}/9.81) ≈ {sig(t)} s. Then v = gt ≈ {sig(v)} m/s (or v = √(2gh)).",
                       ["Use h = ½gt² with zero initial speed."], fmt="numeric"))
    for i in range(per):
        v0, ang = rng.randint(8, 40), rng.choice([15, 20, 30, 37, 45, 53, 60, 70])
        R = v0 ** 2 * math.sin(math.radians(2 * ang)) / g; H = (v0 * math.sin(math.radians(ang))) ** 2 / (2 * g)
        out.append(rec(f"GA-X-PH-PROJ-{i:03d}", "physics", 2, ["mechanics", "projectile motion"],
                       f"A ball is launched from level ground at {v0} m/s, {ang}° above the horizontal. Ignoring air resistance (g = 9.81 m/s²), find its range and maximum height.",
                       f"R ≈ {sig(R)} m, H ≈ {sig(H)} m",
                       f"Split the velocity: vx = {v0}cos{ang}°, vy = {v0}sin{ang}°. Flight time 2vy/g, so R = v0² sin(2θ)/g ≈ {sig(R)} m. Maximum height H = vy²/(2g) ≈ {sig(H)} m.",
                       ["Treat horizontal and vertical motion separately."], fmt="numeric"))
    for i in range(per):
        rs = sorted(rng.sample([2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30], 3)); V = rng.choice([6, 9, 12, 24])
        r1, r2, r3 = rs
        rp = Fraction(r2 * r3, r2 + r3); Rt = r1 + rp; I = Fraction(V) / Rt
        out.append(rec(f"GA-X-PH-CIRC-{i:03d}", "physics", 1, ["electricity", "circuits", "Ohm's law"],
                       f"A {r1} Ω resistor is in series with a parallel pair of {r2} Ω and {r3} Ω resistors, connected to an ideal {V} V battery. Find the total resistance and the current from the battery.",
                       f"R = {sig(float(Rt))} Ω, I ≈ {sig(float(I))} A",
                       f"Parallel pair: {r2}·{r3}/({r2}+{r3}) = {sig(float(rp))} Ω. Total R = {r1} + {sig(float(rp))} = {sig(float(Rt))} Ω. I = V/R = {V}/{sig(float(Rt))} ≈ {sig(float(I))} A.",
                       ["Combine the parallel pair first."], fmt="numeric"))
    for i in range(per):
        f = rng.choice([5, 8, 10, 12, 15, 20, 25]); u = f + rng.randint(2, 40)
        v = 1 / (1 / f - 1 / u); m = v / u
        out.append(rec(f"GA-X-PH-LENS-{i:03d}", "physics", 2, ["optics", "thin lens"],
                       f"An object stands {u} cm in front of a thin converging lens of focal length {f} cm. Where is the image, and what is the magnification?",
                       f"v ≈ {sig(v)} cm behind the lens, magnification ≈ −{sig(m)} (real, inverted)",
                       f"1/v = 1/f − 1/u = 1/{f} − 1/{u}, so v ≈ {sig(v)} cm. Magnification = −v/u ≈ −{sig(m)}; the image is real and inverted.",
                       ["Use the thin lens equation 1/f = 1/u + 1/v with real-is-positive signs."], fmt="numeric"))
    for i in range(per):
        L = rng.choice([0.25, 0.5, 0.8, 1.0, 1.5, 2.0, 2.5]); k = rng.randint(20, 400); m = rng.choice([0.1, 0.2, 0.25, 0.5, 1.0, 2.0])
        Tp = 2 * math.pi * math.sqrt(L / g); Ts = 2 * math.pi * math.sqrt(m / k)
        out.append(rec(f"GA-X-PH-SHM-{i:03d}", "physics", 2, ["oscillations", "simple harmonic motion"],
                       f"Find the period of (a) a simple pendulum of length {L} m (g = 9.81 m/s²) and (b) a {m} kg mass on a spring of stiffness {k} N/m, for small oscillations.",
                       f"(a) {sig(Tp)} s, (b) {sig(Ts)} s",
                       f"(a) T = 2π√(L/g) = 2π√({L}/9.81) ≈ {sig(Tp)} s. (b) T = 2π√(m/k) = 2π√({m}/{k}) ≈ {sig(Ts)} s.",
                       ["Both are simple harmonic: write the restoring force as −(constant)×displacement."], fmt="numeric"))
    for i in range(per):
        m, h, mu, ang = rng.choice([1, 2, 5, 10]), rng.randint(2, 20), rng.choice([0.1, 0.2, 0.3]), rng.choice([20, 30, 37, 45])
        s = h / math.sin(math.radians(ang)); W = mu * m * g * math.cos(math.radians(ang)) * s
        v = math.sqrt(max(0.0, 2 * (m * g * h - W) / m))
        out.append(rec(f"GA-X-PH-INCL-{i:03d}", "physics", 3, ["mechanics", "energy", "friction"],
                       f"A {m} kg block starts from rest and slides down a {ang}° incline through a vertical drop of {h} m. The coefficient of kinetic friction is {mu} (g = 9.81 m/s²). Find its speed at the bottom.",
                       f"v ≈ {sig(v)} m/s",
                       f"Slope length s = h/sin θ ≈ {sig(s)} m. Friction work = μ m g cos θ · s ≈ {sig(W)} J. Energy: ½mv² = mgh − W, so v ≈ {sig(v)} m/s.",
                       ["Use energy: lost potential energy = kinetic energy + work against friction."], fmt="numeric"))
    return out


# ------------------------------------------------------------------ chemistry
AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Mg": 24.305, "Al": 26.982,
      "S": 32.06, "Cl": 35.45, "K": 39.098, "Ca": 40.078, "Fe": 55.845, "Cu": 63.546}
COMPOUNDS = [("water", "H2O", {"H": 2, "O": 1}), ("carbon dioxide", "CO2", {"C": 1, "O": 2}),
             ("sodium chloride", "NaCl", {"Na": 1, "Cl": 1}), ("glucose", "C6H12O6", {"C": 6, "H": 12, "O": 6}),
             ("sulfuric acid", "H2SO4", {"H": 2, "S": 1, "O": 4}), ("calcium carbonate", "CaCO3", {"Ca": 1, "C": 1, "O": 3}),
             ("ammonia", "NH3", {"N": 1, "H": 3}), ("ethanol", "C2H5OH", {"C": 2, "H": 6, "O": 1}),
             ("iron(III) oxide", "Fe2O3", {"Fe": 2, "O": 3}), ("copper(II) sulfate", "CuSO4", {"Cu": 1, "S": 1, "O": 4}),
             ("magnesium chloride", "MgCl2", {"Mg": 1, "Cl": 2}), ("aluminium oxide", "Al2O3", {"Al": 2, "O": 3}),
             ("potassium nitrate", "KNO3", {"K": 1, "N": 1, "O": 3}), ("sodium hydroxide", "NaOH", {"Na": 1, "O": 1, "H": 1})]


def chemistry(rng, per=25):
    out = []
    note = "Atomic masses: " + ", ".join(f"{k} {v}" for k, v in AW.items()) + " g/mol."
    for i in range(per):
        name, f, comp = rng.choice(COMPOUNDS); m = rng.choice([5, 10, 18, 25, 40, 50, 100, 250])
        M = sum(AW[e] * n for e, n in comp.items()); n = m / M
        out.append(rec(f"GA-X-CH-MOL-{i:03d}", "chemistry", 1, ["stoichiometry", "molar mass"],
                       f"How many moles are in {m} g of {name} ({f})? {note}", f"{sig(n)} mol",
                       f"M({f}) = {' + '.join(f'{n_}×{AW[e]}' for e, n_ in comp.items())} ≈ {M:.2f} g/mol. n = m/M = {m}/{M:.2f} ≈ {sig(n)} mol.",
                       ["Add up the atomic masses for one formula unit."], fmt="numeric"))
    for i in range(per):
        c1, v2, c2 = rng.choice([0.5, 1.0, 2.0, 6.0, 12.0]), rng.choice([100, 250, 500, 1000]), rng.choice([0.01, 0.05, 0.1, 0.2, 0.25])
        if c2 >= c1: c2 = c1 / 10
        v1 = c2 * v2 / c1
        out.append(rec(f"GA-X-CH-DIL-{i:03d}", "chemistry", 0, ["solutions", "dilution"],
                       f"What volume of {c1} mol/L stock solution is needed to make {v2} mL of {c2} mol/L solution?", f"{sig(v1)} mL",
                       f"Moles are conserved: c1V1 = c2V2, so V1 = {c2}×{v2}/{c1} = {sig(v1)} mL, then dilute to {v2} mL.",
                       ["The amount of solute does not change on dilution."], fmt="numeric"))
    for i in range(per):
        acid = rng.random() < 0.5; e = rng.randint(1, 4); mant = rng.choice([1, 2, 2.5, 4, 5, 8])
        c = mant * 10 ** (-e)
        pH = -math.log10(c) if acid else 14 + math.log10(c)
        what = "HCl (a strong acid)" if acid else "NaOH (a strong base)"
        sol = (f"HCl ionises fully, so [H⁺] = {sig(c)} M and pH = −log({sig(c)}) ≈ {pH:.2f}." if acid else
               f"NaOH dissociates fully, so [OH⁻] = {sig(c)} M, pOH = −log({sig(c)}) ≈ {14 - pH:.2f}, and pH = 14 − pOH ≈ {pH:.2f}.")
        out.append(rec(f"GA-X-CH-PH-{i:03d}", "chemistry", 1, ["acids and bases", "pH"],
                       f"Find the pH of {sig(c)} mol/L {what} at 25 °C.", f"{pH:.2f}", sol,
                       ["Strong electrolytes dissociate completely; at 25 °C, pH + pOH = 14."], fmt="numeric"))
    for i in range(per):
        P, V, T = rng.choice([50, 101.3, 150, 200, 300]), rng.choice([1, 2, 5, 10, 22.4, 25]), rng.choice([273, 298, 310, 350, 400])
        n = P * V / (8.314 * T)
        out.append(rec(f"GA-X-CH-GAS-{i:03d}", "chemistry", 1, ["gases", "ideal gas law"],
                       f"How many moles of an ideal gas occupy {V} L at {P} kPa and {T} K? (R = 8.314 J/(mol·K))", f"{sig(n)} mol",
                       f"kPa × L = J, so n = PV/(RT) = {P}×{V}/(8.314×{T}) ≈ {sig(n)} mol.",
                       ["Check units: 1 kPa·L = 1 J."], fmt="numeric"))
    for i in range(per):
        K = rng.choice([0.1, 0.5, 1.0, 2.0, 4.0, 10.0, 25.0]); A0 = rng.choice([0.5, 1.0, 2.0])
        # A + B <=> 2C, start A0 each of A and B. K = (2x)^2 / (A0-x)^2  => 2x/(A0-x) = sqrt K
        s = math.sqrt(K); x = s * A0 / (2 + s)
        out.append(rec(f"GA-X-CH-EQ-{i:03d}", "chemistry", 3, ["equilibrium", "ICE table"],
                       f"For A(g) + B(g) ⇌ 2C(g), Kc = {K}. A flask starts with [A] = [B] = {A0} mol/L and no C. Find [C] at equilibrium.",
                       f"[C] ≈ {sig(2 * x)} mol/L",
                       f"Let x react: [A] = [B] = {A0} − x, [C] = 2x. Kc = (2x)²/({A0} − x)², so 2x/({A0} − x) = √{K} ≈ {sig(s)}. Solving, x ≈ {sig(x)} and [C] = 2x ≈ {sig(2 * x)} mol/L.",
                       ["Because both sides are perfect squares, take the square root of Kc."], fmt="numeric"))
    return out


# -------------------------------------------------------------------- biology
def biology(rng, per=25):
    out = []
    for i in range(per):
        q2 = rng.choice([0.01, 0.04, 0.09, 0.16, 0.25, 0.0025, 0.0001, 0.36])
        q = math.sqrt(q2); p = 1 - q
        out.append(rec(f"GA-X-BI-HW-{i:03d}", "biology", 2, ["population genetics", "Hardy-Weinberg"],
                       f"In a population at Hardy–Weinberg equilibrium, {q2 * 100:g}% of individuals show a recessive phenotype. What fraction are heterozygous carriers?",
                       f"2pq ≈ {sig(2 * p * q)}",
                       f"q² = {q2}, so q = {sig(q)} and p = 1 − q = {sig(p)}. Carriers: 2pq ≈ {sig(2 * p * q)} ({sig(200 * p * q)}%).",
                       ["The recessive phenotype frequency is q²."], fmt="numeric"))
    genos = ["AA", "Aa", "aa"]
    for i in range(per):
        g1 = (rng.choice(genos), rng.choice(["BB", "Bb", "bb"])); g2 = (rng.choice(genos), rng.choice(["BB", "Bb", "bb"]))
        def p_dom(x, y):
            alle = [a + b for a in x for b in y]
            return Fraction(sum(1 for z in alle if any(c.isupper() for c in z)), 4)
        pa, pb = p_dom(g1[0], g2[0]), p_dom(g1[1], g2[1]); pr = pa * pb
        out.append(rec(f"GA-X-BI-CROSS-{i:03d}", "biology", 1, ["genetics", "Mendelian inheritance"],
                       f"Genes A and B assort independently, and A and B are fully dominant. In the cross {''.join(g1)} × {''.join(g2)}, what fraction of offspring show both dominant phenotypes?", pr,
                       f"Treat each gene separately. P(dominant A phenotype) = {pa}; P(dominant B phenotype) = {pb}. Independent assortment: {pa} × {pb} = {pr}.",
                       ["Split a dihybrid cross into two monohybrid crosses and multiply."]))
    for i in range(per):
        N0, td, t = rng.choice([100, 500, 1000, 2000]), rng.choice([20, 30, 45, 60]), rng.choice([2, 3, 4, 5, 6, 8])
        N = N0 * 2 ** (t * 60 / td)
        out.append(rec(f"GA-X-BI-GROW-{i:03d}", "biology", 1, ["microbiology", "exponential growth"],
                       f"A bacterial culture starts with {N0} cells and doubles every {td} minutes. Assuming unlimited exponential growth, how many cells are there after {t} hours?",
                       f"{sig(N, 4)} cells",
                       f"Number of doublings = {t}×60/{td} = {t * 60 / td:g}. N = {N0} × 2^{t * 60 / td:g} ≈ {sig(N, 4)}.",
                       ["Count the number of doubling times first."], fmt="numeric"))
    for i in range(per):
        colonies, dil, vol = rng.randint(30, 300), rng.choice([4, 5, 6, 7]), rng.choice([0.1, 0.2, 0.5, 1.0])
        cfu = colonies / vol * 10 ** dil
        out.append(rec(f"GA-X-BI-SERIAL-{i:03d}", "biology", 2, ["microbiology", "serial dilution"],
                       f"A sample is diluted 10^{dil}-fold, and {vol} mL of the dilution is spread on a plate, which grows {colonies} colonies. Estimate the concentration in the original sample in CFU/mL.",
                       f"{sig(cfu)} CFU/mL",
                       f"{colonies} colonies / {vol} mL = {sig(colonies / vol)} CFU/mL in the diluted sample. Multiply by the dilution factor 10^{dil}: ≈ {sig(cfu)} CFU/mL.",
                       ["Correct for both the plated volume and the dilution factor."], fmt="numeric"))
    for i in range(per):
        rf = rng.randint(2, 30); tot = rng.choice([200, 400, 500, 1000])
        rec_n = round(tot * rf / 100)
        out.append(rec(f"GA-X-BI-MAP-{i:03d}", "biology", 3, ["genetics", "linkage", "gene mapping"],
                       f"In a test cross of a dihybrid with linked genes, {rec_n} of {tot} offspring are recombinant. What is the map distance between the genes?",
                       f"{sig(100 * rec_n / tot)} cM",
                       f"Recombination frequency = {rec_n}/{tot} = {sig(rec_n / tot)}. 1% recombination ≈ 1 centimorgan, so the distance ≈ {sig(100 * rec_n / tot)} cM (a good estimate when the genes are close).",
                       ["Recombinants are the two least frequent classes in a test cross."], fmt="numeric"))
    return out


# ---------------------------------------------------------------- informatics
def _lis(a):
    import bisect
    t = []
    for x in a:
        i = bisect.bisect_left(t, x)
        t[i:i + 1] = [x]
    return len(t)


def _edit(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, d[0] = d[0], i
        for j, cb in enumerate(b, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (ca != cb))
    return d[-1]


def informatics(rng, per=25):
    out = []
    for i in range(per):
        a = [rng.randint(1, 50) for _ in range(rng.randint(7, 12))]
        inv = sum(1 for x in range(len(a)) for y in range(x + 1, len(a)) if a[x] > a[y])
        out.append(rec(f"GA-X-IN-INV-{i:03d}", "informatics", 2, ["sorting", "inversions", "merge sort"],
                       f"How many inversions (pairs i < j with a[i] > a[j]) does this array have? {a}", inv,
                       f"Counting pairs directly gives {inv}. For large arrays use merge sort: when an element from the right half is placed, add the number of elements still left in the left half. That gives O(n log n).",
                       ["Count, for each element, the smaller elements to its right."], fmt="numeric"))
    for i in range(per):
        a = [rng.randint(1, 40) for _ in range(rng.randint(8, 13))]
        out.append(rec(f"GA-X-IN-LIS-{i:03d}", "informatics", 3, ["dynamic programming", "longest increasing subsequence"],
                       f"Find the length of the longest strictly increasing subsequence of {a}.", _lis(a),
                       f"Keep, for each length L, the smallest possible last value of an increasing subsequence of length L (the 'tails' array), updated with binary search. Final length: {_lis(a)}. Time O(n log n).",
                       ["dp[i] = 1 + max dp[j] over j < i with a[j] < a[i] works in O(n²)."], fmt="numeric"))
    words = ["kitten", "sitting", "flaw", "lawn", "intention", "execution", "sunday", "saturday", "graph", "giraffe",
             "chess", "cheese", "olympiad", "olympic", "matrix", "metric", "proof", "roof", "genius", "genus"]
    for i in range(per):
        a, b = rng.sample(words, 2)
        out.append(rec(f"GA-X-IN-EDIT-{i:03d}", "informatics", 3, ["dynamic programming", "edit distance"],
                       f"What is the edit distance (minimum insertions, deletions and substitutions) between \"{a}\" and \"{b}\"?", _edit(a, b),
                       f"dp[i][j] = min(dp[i−1][j] + 1, dp[i][j−1] + 1, dp[i−1][j−1] + [a_i ≠ b_j]). Filling the {len(a) + 1}×{len(b) + 1} table gives {_edit(a, b)}.",
                       ["Define dp[i][j] as the distance between the first i letters of one word and the first j of the other."], fmt="numeric"))
    for i in range(per):
        coins = sorted(rng.sample([1, 2, 3, 5, 7, 10, 20, 25], 3)); amt = rng.randint(15, 60)
        ways = [1] + [0] * amt
        for c in coins:
            for v in range(c, amt + 1):
                ways[v] += ways[v - c]
        out.append(rec(f"GA-X-IN-COIN-{i:03d}", "informatics", 2, ["dynamic programming", "counting"],
                       f"With unlimited coins of values {coins}, how many ways (order does not matter) can you make {amt}?", ways[amt],
                       f"ways[0] = 1; for each coin c, for v from c to {amt}: ways[v] += ways[v − c]. Looping over coins in the outer loop counts each multiset once. Result: {ways[amt]}.",
                       ["Process one coin value at a time so different orders are not counted twice."], fmt="numeric"))
    for i in range(per):
        n = rng.randint(5, 7)
        edges = set()
        for v in range(1, n):
            edges.add((rng.randint(0, v - 1), v))
        while len(edges) < n + 3:
            u, v = rng.sample(range(n), 2)
            edges.add((min(u, v), max(u, v)))
        w = {e: rng.randint(1, 15) for e in sorted(edges)}
        INF = 10 ** 9; d = [INF] * n; d[0] = 0; done = [False] * n
        for _ in range(n):
            u = min((x for x in range(n) if not done[x]), key=lambda x: d[x]); done[u] = True
            for (a_, b_), c in w.items():
                for s, t in ((a_, b_), (b_, a_)):
                    if s == u and d[u] + c < d[t]:
                        d[t] = d[u] + c
        el = ", ".join(f"{a_}–{b_} ({c})" for (a_, b_), c in w.items())
        out.append(rec(f"GA-X-IN-DIJK-{i:03d}", "informatics", 3, ["graphs", "shortest paths", "Dijkstra"],
                       f"An undirected graph has vertices 0 to {n - 1} and weighted edges {el}. Find the shortest distance from vertex 0 to vertex {n - 1}.", d[n - 1],
                       f"Run Dijkstra from 0 (all weights are positive). Final distances: {d}. The distance to {n - 1} is {d[n - 1]}.",
                       ["Always settle the closest unsettled vertex next."], fmt="numeric"))
    for i in range(per):
        n = rng.choice([100, 1000, 10 ** 5, 10 ** 6, 10 ** 9])
        steps = math.ceil(math.log2(n + 1))
        out.append(rec(f"GA-X-IN-BS-{i:03d}", "informatics", 1, ["binary search", "complexity"],
                       f"A sorted array has {n} elements. In the worst case, how many comparisons with array elements does binary search need to decide whether a value is present?", steps,
                       f"Each comparison at least halves the range, and k comparisons can distinguish at most 2^k − 1 positions. The smallest k with 2^k − 1 ≥ {n} is {steps}.",
                       ["Think of the search as a binary decision tree."], fmt="numeric"))
    return out


# ------------------------------------------------------------------ reasoning
def _band(idx):
    for lv, hi in enumerate([25, 50, 75, 100, 125, 160, 201]):
        if idx < hi:
            return lv
    return 6


def reasoning(rng, per=40):
    out = []
    makers = []

    def arith():
        a, d = rng.randint(1, 30), rng.randint(2, 12); s = [a + d * k for k in range(6)]
        return 15 + rng.randint(0, 10), s[:5], s[5], f"Each term adds {d}.", "Look at the differences between terms."

    def geo():
        a, r = rng.randint(1, 6), rng.randint(2, 4); s = [a * r ** k for k in range(6)]
        return 30 + rng.randint(0, 15), s[:5], s[5], f"Each term is multiplied by {r}.", "Try ratios instead of differences."

    def second_diff():
        a, d, e = rng.randint(1, 10), rng.randint(1, 6), rng.randint(1, 4); s = [a]; inc = d
        for _ in range(5):
            s.append(s[-1] + inc); inc += e
        return 55 + rng.randint(0, 15), s[:5], s[5], f"The differences {[s[k + 1] - s[k] for k in range(4)]} grow by {e} each time.", "Write down the differences, then the differences of those."

    def alternating():
        a, b, d1, d2 = rng.randint(1, 20), rng.randint(30, 60), rng.randint(2, 7), rng.randint(2, 7)
        s = [a + d1 * (k // 2) if k % 2 == 0 else b - d2 * (k // 2) for k in range(7)]
        return 70 + rng.randint(0, 20), s[:6], s[6], f"Two interleaved sequences: odd positions add {d1}, even positions subtract {d2}.", "Split into odd and even positions."

    def fib_like():
        a, b = rng.randint(1, 9), rng.randint(1, 9); s = [a, b]
        for _ in range(5):
            s.append(s[-1] + s[-2])
        return 80 + rng.randint(0, 15), s[:6], s[6], "Each term is the sum of the two before it.", "Compare each term with the two terms before it."

    def mult_add():
        a, m, c = rng.randint(1, 5), rng.randint(2, 3), rng.randint(-3, 4); s = [a]
        for _ in range(5):
            s.append(s[-1] * m + c)
        return 105 + rng.randint(0, 15), s[:5], s[5], f"Each term is {m} × previous {'+' if c >= 0 else '−'} {abs(c)}.", "Try a rule of the form (multiply, then add)."

    def squares_plus():
        k0, c = rng.randint(1, 6), rng.randint(-2, 5); s = [(k0 + k) ** 2 + c for k in range(6)]
        return 90 + rng.randint(0, 20), s[:5], s[5], f"Terms are n² {'+' if c >= 0 else '−'} {abs(c)} for n = {k0}, {k0 + 1}, ...", "Compare the terms with perfect squares."

    def primes_gap():
        ps = [p for p in range(2, 200) if all(p % q for q in range(2, int(p ** .5) + 1))]
        st = rng.randint(0, 30); s = ps[st:st + 6]
        return 115 + rng.randint(0, 15), s[:5], s[5], "These are consecutive primes.", "None of the terms has a divisor other than 1 and itself."

    def interleave_mult():
        a, b, r1, d2 = rng.randint(1, 4), rng.randint(2, 9), rng.randint(2, 3), rng.randint(3, 9)
        s = [a * r1 ** (k // 2) if k % 2 == 0 else b + d2 * (k // 2) for k in range(8)]
        return 130 + rng.randint(0, 25), s[:7], s[7], f"Odd positions multiply by {r1}; even positions add {d2}.", "Two different rules are interleaved."

    def digit_rule():
        x = rng.randint(12, 60); s = [x]
        for _ in range(5):
            s.append(s[-1] + sum(map(int, str(s[-1]))))
        return 150 + rng.randint(0, 20), s[:5], s[5], "Each term is the previous term plus the sum of its digits.", "The differences depend on the digits of the previous term."

    def triangular_mix():
        k0 = rng.randint(1, 6); s = [k * (k + 1) // 2 * (1 if k % 2 else -1) for k in range(k0, k0 + 7)]
        return 165 + rng.randint(0, 25), s[:6], s[6], "Absolute values are triangular numbers n(n+1)/2, and the sign alternates with the parity of n.", "Ignore the signs first."

    makers = [arith, geo, second_diff, alternating, fib_like, mult_add, squares_plus, primes_gap, interleave_mult, digit_rule, triangular_mix]
    for name, mk in zip(["AR", "GE", "SD", "AL", "FI", "MA", "SQ", "PR", "IM", "DG", "TR"], makers):
        seen = set()
        for i in range(per):
            idx, shown, nxt, why, hint = mk()
            if tuple(shown) in seen:
                continue
            seen.add(tuple(shown))
            r = rec(f"GA-X-RE-SEQ{name}-{i:03d}", "reasoning", _band(idx), ["sequences", "pattern recognition"],
                    f"What number comes next? {', '.join(map(str, shown))}, ?", nxt, f"{why} The next term is {nxt}.", [hint])
            r["reasoning_index"] = idx
            out.append(r)
    # knights and knaves, brute-force checked for a unique answer
    names = ["Amr", "Bea", "Chen", "Dina"]
    kinds = [
        (lambda s, x, y: s[x] == s[y], "{x} says: \"{y} and I are the same type.\""),
        (lambda s, x, y: s[x] != s[y], "{x} says: \"{y} and I are different types.\""),
        (lambda s, x, y: not s[y], "{x} says: \"{y} is a knave.\""),
        (lambda s, x, y: s[y], "{x} says: \"{y} is a knight.\""),
        (lambda s, x, y: (not s[x]) or (not s[y]), "{x} says: \"At least one of {y} and me is a knave.\""),
        (lambda s, x, y: s[x] and s[y], "{x} says: \"{y} and I are both knights.\""),
    ]
    made, tries = 0, 0
    while made < per and tries < 5000:
        tries += 1
        n = rng.choice([3, 3, 4])
        stm = [(rng.randrange(len(kinds)), x, rng.choice([y for y in range(n) if y != x])) for x in range(n)]
        sols = [s for s in product([True, False], repeat=n) if all(kinds[k][0](s, x, y) == s[x] for k, x, y in stm)]
        if len(sols) != 1:
            continue
        s = sols[0]
        text = " ".join(kinds[k][1].format(x=names[x], y=names[y]) for k, x, y in stm)
        ans = ", ".join(f"{names[i]}: {'knight' if s[i] else 'knave'}" for i in range(n))
        idx = (95 if n == 3 else 135) + rng.randint(0, 20)
        r = rec(f"GA-X-RE-KK-{made:03d}", "reasoning", _band(idx), ["logic", "knights and knaves"],
                f"On an island, knights always tell the truth and knaves always lie. {text} Who is a knight and who is a knave?", ans,
                f"Test each assignment of types. Only one makes every knight's statement true and every knave's statement false: {ans}.",
                ["Assume the first speaker is a knight and follow the consequences; then try knave."])
        r["reasoning_index"] = idx
        out.append(r); made += 1
    return out


# ---------------------------------------------------------------------- chess
def chess_puzzles(rng, n1=120, n2=40):
    import chess
    out = []
    pieces_w = [chess.QUEEN, chess.ROOK, chess.ROOK, chess.BISHOP, chess.KNIGHT]

    def random_board():
        b = chess.Board(None)
        sq = rng.sample(range(64), 64)
        b.set_piece_at(sq[0], chess.Piece(chess.KING, chess.WHITE))
        b.set_piece_at(sq[1], chess.Piece(chess.KING, chess.BLACK))
        k = 2
        for p in rng.sample(pieces_w, rng.randint(1, 3)):
            b.set_piece_at(sq[k], chess.Piece(p, chess.WHITE)); k += 1
        for _ in range(rng.randint(0, 3)):
            s = sq[k]; k += 1
            if 8 <= s < 56:
                b.set_piece_at(s, chess.Piece(rng.choice([chess.PAWN, chess.PAWN, chess.KNIGHT, chess.BISHOP]), chess.BLACK))
        b.turn = chess.WHITE
        return b

    def mates_in_1(b):
        res = []
        for m in b.legal_moves:
            b.push(m)
            if b.is_checkmate(): res.append(m)
            b.pop()
        return res

    def forces_mate2(b, m):
        b.push(m)
        if b.is_game_over():
            b.pop(); return False
        ok = True
        for r in list(b.legal_moves):
            b.push(r)
            if not mates_in_1(b): ok = False
            b.pop()
            if not ok: break
        b.pop()
        return ok

    seen = set()
    m1 = m2 = 0
    tries = 0
    while (m1 < n1 or m2 < n2) and tries < 400000:
        tries += 1
        b = random_board()
        if not b.is_valid() or b.is_check() or b.is_game_over():
            continue
        fen = b.fen()
        if fen in seen: continue
        mates = mates_in_1(b)
        if len(mates) == 1 and m1 < n1:
            seen.add(fen); mv = mates[0]
            r = rec(f"GA-X-CS-M1-{m1:03d}", "chess", 1, ["checkmate", "mate in 1"],
                    f"White to move and mate in one. Position (FEN): {fen}", b.san(mv),
                    f"{b.san(mv)} is checkmate, and it is the only mating move in this position (checked by computer).",
                    ["List every check White has, then check each of Black's escapes."], fmt="chess_puzzle",
                    extra={"chess": {"fen": fen, "side_to_move": "white", "solution_uci": [mv.uci()], "mate_in": 1}})
            r["rights"]["notes"] = "Genius Academy original, generated by computer search; uniqueness of the solution checked with python-chess."
            out.append(r); m1 += 1
        elif not mates and m2 < n2 and len(b.piece_map()) <= 6:
            keys = [m for m in b.legal_moves if forces_mate2(b, m)]
            if len(keys) == 1:
                seen.add(fen); k = keys[0]
                b2 = b.copy(); san = b2.san(k); b2.push(k)
                line = []
                reply = next(iter(b2.legal_moves)); rs = b2.san(reply); b2.push(reply)
                fin = mates_in_1(b2)[0]; fs = b2.san(fin)
                r = rec(f"GA-X-CS-M2-{m2:03d}", "chess", 3, ["checkmate", "mate in 2", "quiet move"],
                        f"White to move and mate in two. Position (FEN): {fen}", san,
                        f"The key move is 1. {san}. Every Black reply allows mate next move; for example 1... {rs} 2. {fs}. No other first move forces mate in two (checked by computer).",
                        ["The first move need not be a check. Look for a move that takes away Black's last free squares."], fmt="chess_puzzle",
                        extra={"chess": {"fen": fen, "side_to_move": "white", "solution_uci": [k.uci()], "mate_in": 2}})
                r["rights"]["notes"] = "Genius Academy original, generated by computer search; uniqueness of the key move checked with python-chess."
                out.append(r); m2 += 1
    return out
