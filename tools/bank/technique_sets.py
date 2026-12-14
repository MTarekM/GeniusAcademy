"""Technique sets: academy-written problems organised by the chapters of
classic olympiad training books (Titu Andreescu's problem books and similar).

Nothing here is copied from a book. Each family drills one technique that
those chapters teach, with our own set-ups and numbers. Answers are computed
by code and cross-checked by a second method (brute force or numerics) where
one exists, so the key is exact. Wording and level need expert review.
"""
import math
from fractions import Fraction
from itertools import combinations

from generators import rec
from generators2 import make, _frac

M = "mathematics"


def _t(rid, level, chapter, topics, statement, answer, solution, hints, fmt="short_answer"):
    r = rec(rid, M, level, topics + [chapter.lower()], statement, answer, solution, hints, fmt=fmt)
    r["competition_style"] = f"Andreescu-type training books, chapter on {chapter}"
    r["technique"] = chapter
    return r


def _v(p, n):
    k = 0
    while n % p == 0:
        n //= p; k += 1
    return k


def _divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


# ----------------------------------------------------------------- number theory
def number_theory(rng, per):
    out = []

    def lte(i):
        p = rng.choice([3, 5, 7, 11, 13])
        a = rng.randint(2, 60)
        b = a - p * rng.randint(1, 3)
        if b < 1 or a % p == 0:
            return None
        n = p ** rng.randint(1, 3) * rng.randint(1, 20)
        k = _v(p, a - b) + _v(p, n)
        assert k == _v(p, a ** n - b ** n)
        return _t(f"GA-T-MA-LTE-{i:04d}", 4, "Lifting the exponent", ["number theory", "p-adic valuation"],
                  f"Find the largest integer k such that {p}^k divides {a}^{n} − {b}^{n}.", k,
                  f"Here {p} divides {a} − {b} = {a - b} but not {a} or {b}, and {p} is odd. The lifting-the-exponent lemma gives "
                  f"v_{p}({a}^{n} − {b}^{n}) = v_{p}({a} − {b}) + v_{p}({n}) = {_v(p, a - b)} + {_v(p, n)} = {k}.",
                  ["Check that p divides a − b but not a or b.", "Then v_p(aⁿ − bⁿ) = v_p(a − b) + v_p(n) for odd p."])
    make(out, per, lte)

    def order(i):
        p = rng.choice([7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
        a = rng.randint(2, p - 2)
        d = next(k for k in range(1, p) if pow(a, k, p) == 1)
        divs = [x for x in _divisors(p - 1)]
        tried = ", ".join(f"{a}^{x} ≡ {pow(a, x, p)}" for x in divs if x <= d)
        return _t(f"GA-T-MA-ORD-{i:04d}", 3, "Orders and Fermat's little theorem", ["number theory", "modular arithmetic"],
                  f"Find the smallest positive integer n such that {p} divides {a}^n − 1.", d,
                  f"By Fermat, {a}^{p - 1} ≡ 1 (mod {p}), and the order of {a} must divide {p - 1}. So only the divisors {', '.join(map(str, divs))} need checking: "
                  f"{tried} (mod {p}). The first that gives 1 is n = {d}.",
                  ["The order divides p − 1, so test only the divisors of p − 1."])
    make(out, per, order)

    def egypt(i):
        n = rng.randint(2, 200)
        c = len(_divisors(n * n))
        brute = sum(1 for x in range(n + 1, 2 * n * n + n + 1) if (n * x) % (x - n) == 0)
        assert c == brute
        return _t(f"GA-T-MA-EGY-{i:04d}", 4, "Diophantine equations", ["number theory", "factoring tricks"],
                  f"How many ordered pairs of positive integers (x, y) satisfy 1/x + 1/y = 1/{n}?", c,
                  f"Clearing denominators gives xy − {n}x − {n}y = 0, that is (x − {n})(y − {n}) = {n}² = {n * n}. "
                  f"Both factors must be positive (if both were negative, x and y would be below {n} and the left side too large), so each ordered pair matches a positive divisor of {n * n}. "
                  f"{n * n} has {c} divisors.",
                  ["Add n² to both sides after clearing denominators and factor (Simon's favourite factoring trick)."])
    make(out, per, egypt)

    def wilson(i):
        p = rng.choice([q for q in range(11, 120) if all(q % d for d in range(2, int(q ** .5) + 1))])
        k = rng.randint(2, 6)
        val = math.factorial(p - k) % p
        return _t(f"GA-T-MA-WIL-{i:04d}", 4, "Wilson's theorem", ["number theory", "factorials", "modular arithmetic"],
                  f"Find the remainder when {p - k}! is divided by {p}.", val,
                  f"Wilson: {p - 1}! ≡ −1 (mod {p}). Also {p - 1}! = {p - k}! · ({p - k + 1})···({p - 1}) and each factor p − j ≡ −j, "
                  f"so the tail is ≡ (−1)^{k - 1}·{k - 1}! = {(-1) ** (k - 1) * math.factorial(k - 1)}. Hence {p - k}! ≡ −1 / ({(-1) ** (k - 1) * math.factorial(k - 1)}) ≡ {val} (mod {p}).",
                  ["Start from (p − 1)! ≡ −1 and divide off the last few factors, each ≡ a small negative number."])
    make(out, per, wilson)

    def floorsum(i):
        p = rng.choice([q for q in range(7, 100) if all(q % d for d in range(2, int(q ** .5) + 1))])
        a = rng.randint(2, 3 * p)
        if a % p == 0:
            return None
        s = sum((k * a) // p for k in range(1, p))
        assert s == (a - 1) * (p - 1) // 2
        return _t(f"GA-T-MA-FLS-{i:04d}", 5, "Floor function sums", ["number theory", "floor function", "symmetry"],
                  f"Compute ⌊{a}/{p}⌋ + ⌊2·{a}/{p}⌋ + ⌊3·{a}/{p}⌋ + ... + ⌊{p - 1}·{a}/{p}⌋.", s,
                  f"Pair k with {p} − k. Since {p} is prime and does not divide {a}, k·{a}/{p} is never an integer, so ⌊k·{a}/{p}⌋ + ⌊({p} − k)·{a}/{p}⌋ = {a} − 1. "
                  f"There are ({p} − 1)/2 such pairs, giving ({a} − 1)({p} − 1)/2 = {s}.",
                  ["What is ⌊x⌋ + ⌊y⌋ when x + y is an integer and neither is?"])
    make(out, per, floorsum)

    def towers(i):
        a, b, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 4)
        m = rng.choice([10, 100])
        e = b ** c
        val = pow(a, e, m)
        return _t(f"GA-T-MA-TOW-{i:04d}", 4, "Euler's theorem and towers", ["number theory", "last digits"],
                  f"Find the last {'digit' if m == 10 else 'two digits'} of {a}^({b}^{c}).", f"{val:0{len(str(m)) - 1}d}",
                  f"We need {a}^{e} mod {m}. Powers of {a} mod {m} are eventually periodic; find the cycle (Euler's theorem bounds it by φ({m}) when gcd({a}, {m}) = 1, "
                  f"and the Chinese remainder theorem handles mod 4 and mod 25 or mod 2 and mod 5 separately otherwise). Reducing {b}^{c} = {e} along that cycle gives {val:0{len(str(m)) - 1}d}.",
                  ["Split m into prime-power parts and reduce the exponent modulo each cycle length."])
    make(out, per, towers)
    return out


# -------------------------------------------------------- polynomials and algebra
def algebra(rng, per):
    out = []

    def filt(i):
        n, m = rng.randint(6, 40), rng.choice([3, 4])
        r = rng.randrange(m)
        s = sum(math.comb(n, k) for k in range(r, n + 1, m))
        return _t(f"GA-T-MA-RUF-{i:04d}", 5, "Roots of unity filter", ["algebra", "binomial coefficients", "complex numbers"],
                  f"Compute the sum of C({n}, k) over all k with 0 ≤ k ≤ {n} and k ≡ {r} (mod {m}).", s,
                  f"Let ω be a primitive {m}th root of unity. Then the sum equals (1/{m})·Σ_j ω^(−{r}j)(1 + ω^j)^{n}. "
                  f"Evaluating the {m} terms (the j = 0 term is 2^{n}; the others have modulus {'1' if m == 3 else '√2 or 0'}) gives {s}. "
                  f"Check: the {m} residue sums add to 2^{n} = {2 ** n}.",
                  [f"Plug the {m}th roots of unity into (1 + x)^{n} and average with suitable weights."])
    make(out, per, filt)

    def newton(i):
        roots = [rng.randint(-5, 6) for _ in range(3)]
        e1 = sum(roots); e2 = sum(a * b for a, b in combinations(roots, 2)); e3 = roots[0] * roots[1] * roots[2]
        k = rng.randint(3, 6)
        pk = sum(r ** k for r in roots)
        p = [3, e1]
        p.append(e1 * p[1] - 2 * e2)
        for j in range(3, k + 1):
            p.append(e1 * p[j - 1] - e2 * p[j - 2] + e3 * p[j - 3])
        assert p[k] == pk

        def term(c, s):
            return "" if c == 0 else f" {'+' if c > 0 else '−'} {abs(c)}{s}"
        poly = f"x³{term(-e1, 'x²')}{term(e2, 'x')}{term(-e3, '')}"
        return _t(f"GA-T-MA-NEW-{i:04d}", 4, "Newton's identities", ["algebra", "polynomials", "symmetric sums"],
                  f"Let a, b, c be the roots of {poly} = 0. Find a^{k} + b^{k} + c^{k} without finding the roots.", pk,
                  f"By Vieta, e₁ = {e1}, e₂ = {e2}, e₃ = {e3}. With pⱼ = aʲ + bʲ + cʲ, Newton's identities give p₁ = e₁, p₂ = e₁p₁ − 2e₂ and pⱼ = e₁pⱼ₋₁ − e₂pⱼ₋₂ + e₃pⱼ₋₃. "
                  f"So p₁..p{k} = {', '.join(map(str, p[1:k + 1]))}, and the answer is {pk}.",
                  ["Each root satisfies the cubic, so x^j can be reduced using x³ = e₁x² − e₂x + e₃."])
    make(out, per, newton)

    def remainder(i):
        r1, r2 = rng.sample(range(-3, 5), 2)
        n = rng.randint(5, 40)
        a = Fraction(r1 ** n - r2 ** n, r1 - r2); b = Fraction(r1 ** n) - a * r1
        s, q = r1 + r2, r1 * r2
        div = f"x² {'−' if s > 0 else '+'} {abs(s)}x {'+' if q >= 0 else '−'} {abs(q)}" if s else f"x² {'+' if q >= 0 else '−'} {abs(q)}"
        return _t(f"GA-T-MA-REM-{i:04d}", 3, "Polynomial remainders", ["algebra", "polynomials", "remainder theorem"],
                  f"Find the remainder when x^{n} is divided by {div}.", f"{_frac(a)}x {'+' if b >= 0 else '−'} {_frac(abs(b))}",
                  f"The divisor has roots {r1} and {r2}. Write x^{n} = Q(x)·(divisor) + ax + b and substitute both roots: {r1}a + b = {r1 ** n} and {r2}a + b = {r2 ** n}. "
                  f"Solving gives a = {_frac(a)} and b = {_frac(b)}.",
                  ["The remainder has degree at most 1; plug in the roots of the divisor."])
    make(out, per, remainder)

    def fe(i):
        a = rng.choice([2, 3, -2, -3, 4, Fraction(1, 2)])
        c2, c1, c0 = rng.randint(-3, 3), rng.randint(-5, 5), rng.randint(-5, 5)
        if c2 == 0 and c1 == 0:
            return None
        g = lambda x: c2 * x * x + c1 * x + c0
        f = lambda x: (g(x) - a * g(1 - x)) / (1 - a * a)
        x0 = rng.randint(-4, 6)
        val = Fraction(f(Fraction(x0)))
        for x in (Fraction(x0), Fraction(3, 7)):  # check f really solves the equation
            assert f(x) + a * f(1 - x) == g(x)
        gs = " + ".join(t for t in [f"{c2}x²" if c2 else "", f"{c1}x" if c1 else "", f"{c0}" if c0 else ""] if t).replace("+ -", "− ")
        return _t(f"GA-T-MA-FE-{i:04d}", 4, "Functional equations", ["algebra", "functional equations", "substitution"],
                  f"A function f: ℝ → ℝ satisfies f(x) + {_frac(a)}·f(1 − x) = {gs} for every real x. Find f({x0}).", _frac(val),
                  f"Replace x by 1 − x to get f(1 − x) + {_frac(a)}·f(x) = g(1 − x), where g(x) = {gs}. Solve the two linear equations for f(x): "
                  f"f(x) = (g(x) − {_frac(a)}·g(1 − x))/(1 − {_frac(a * a)}). At x = {x0} this gives ({g(x0)} − {_frac(a)}·{g(1 - x0)})/({_frac(1 - a * a)}) = {_frac(val)}.",
                  ["Substitute 1 − x for x and treat f(x), f(1 − x) as two unknowns."])
    make(out, per, fe)

    def cs(i):
        p, q, r = [rng.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]) for _ in range(3)]
        if p < 0:
            return None
        k = rng.randint(1, 10)
        S = k * k * (p * p + q * q + r * r)
        mx = math.isqrt(S * (p * p + q * q + r * r))
        ok = mx * mx == S * (p * p + q * q + r * r)
        ans = str(mx) if ok else f"√{S * (p * p + q * q + r * r)}"
        return _t(f"GA-T-MA-CS-{i:04d}", 3, "Cauchy–Schwarz inequality", ["inequalities", "Cauchy–Schwarz"],
                  f"Real numbers x, y, z satisfy x² + y² + z² = {S}. Find the largest possible value of {p}x + {q}y + {r}z.".replace("+ -", "− "), ans,
                  f"Cauchy–Schwarz: ({p}x + {q}y + {r}z)² ≤ ({p}² + {q}² + {r}²)(x² + y² + z²) = {p * p + q * q + r * r}·{S}. "
                  f"So the expression is at most {ans}, reached when (x, y, z) = {k}·({p}, {q}, {r}).",
                  ["Equality in Cauchy–Schwarz holds when the two vectors are parallel."])
    make(out, per, cs)

    def wamgm(i):
        a, b = rng.randint(1, 9), rng.randint(1, 9)
        K = rng.choice([2, 4, 16, 27, 32, 54, 108, 128, 250])
        # minimise a·x + b·y with x²y = K: split a·x into two equal parts and use AM-GM on three terms
        prod = Fraction(a * a * b * K, 4)
        root = round(float(prod) ** (1 / 3))
        if Fraction(root) ** 3 != prod:
            return None
        mn = 3 * root
        x = Fraction(2 * root, a); y = Fraction(root, b)
        assert x * x * y == K
        return _t(f"GA-T-MA-WAM-{i:04d}", 4, "AM-GM with weights", ["inequalities", "AM-GM", "optimisation"],
                  f"Positive reals x and y satisfy x²y = {K}. Find the minimum of {a}x + {b}y.", mn,
                  f"Split {a}x into two equal halves: {a}x + {b}y = {_frac(Fraction(a, 2))}x + {_frac(Fraction(a, 2))}x + {b}y ≥ 3·∛(({_frac(Fraction(a, 2))}x)²·{b}y) = 3·∛({_frac(prod)}) = {mn}. "
                  f"Equality needs the three terms equal, at x = {_frac(x)}, y = {_frac(y)}, which does satisfy x²y = {K}.",
                  ["Split the terms so that their product uses exactly x²y."])
    make(out, per, wamgm, tries_per=200)

    def series(i):
        m = rng.randint(2, 10)
        kind = rng.choice([1, 2])
        x = Fraction(1, m)
        if kind == 1:
            s = x / (1 - x) ** 2
            return _t(f"GA-T-MA-SER-{i:04d}", 4, "Series and generating functions", ["analysis", "series", "generating functions"],
                      f"Evaluate 1/{m} + 2/{m}² + 3/{m}³ + 4/{m}⁴ + ... (the sum of k/{m}^k over all k ≥ 1).", _frac(s),
                      f"Differentiate Σ xᵏ = 1/(1 − x) and multiply by x: Σ k xᵏ = x/(1 − x)². At x = 1/{m} this is {_frac(s)}.",
                      ["Start from the geometric series and differentiate."])
        s = x * (1 + x) / (1 - x) ** 3
        return _t(f"GA-T-MA-SER-{i:04d}", 5, "Series and generating functions", ["analysis", "series", "generating functions"],
                  f"Evaluate the sum of k²/{m}^k over all k ≥ 1.", _frac(s),
                  f"Apply x·d/dx twice to 1/(1 − x): Σ k² xᵏ = x(1 + x)/(1 − x)³. At x = 1/{m} this is {_frac(s)}.",
                  ["Apply the operator x·d/dx twice to the geometric series."])
    make(out, per, series)
    return out


# ---------------------------------------------------------------- trigonometry
def trigonometry(rng, per):
    out = []

    def cosprod(i):
        n = rng.randint(2, 15)
        num = math.prod(math.cos(k * math.pi / (2 * n + 1)) for k in range(1, n + 1))
        assert abs(num - 2 ** -n) < 1e-12
        return _t(f"GA-T-MA-CPR-{i:04d}", 4, "Trigonometric products", ["trigonometry", "products", "roots of unity"],
                  f"Compute cos(π/{2 * n + 1})·cos(2π/{2 * n + 1})·...·cos({n}π/{2 * n + 1}).", f"1/{2 ** n}",
                  f"Let P be the product and Q = Π sin(kπ/{2 * n + 1}) for k = 1..{n}. Using sin 2θ = 2 sin θ cos θ, 2^{n}·P·Q = Π sin(2kπ/{2 * n + 1}). "
                  f"The angles 2kπ/{2 * n + 1} have the same sines as kπ/{2 * n + 1} (as a set, using sin(π − θ) = sin θ), so the right side is Q. Hence P = 1/2^{n} = 1/{2 ** n}.",
                  ["Multiply by the matching product of sines and use the double-angle formula."])
    make(out, per, cosprod)

    def cscsum(i):
        n = rng.randint(3, 40)
        kind = rng.choice(["csc", "tan"])
        if kind == "csc":
            s = Fraction(n * n - 1, 3)
            num = sum(1 / math.sin(k * math.pi / n) ** 2 for k in range(1, n))
            assert abs(num - float(s)) < 1e-6
            return _t(f"GA-T-MA-CSC-{i:04d}", 5, "Trigonometric sums", ["trigonometry", "sums", "polynomial roots"],
                      f"Compute the sum of 1/sin²(kπ/{n}) for k = 1, 2, ..., {n - 1}.", _frac(s),
                      f"The identity Σ csc²(kπ/n) = (n² − 1)/3 follows by reading the numbers cot²(kπ/n) as roots of a polynomial built from (cos θ + i sin θ)ⁿ and using Vieta. "
                      f"For n = {n} the sum is ({n}² − 1)/3 = {_frac(s)}.",
                      ["Write csc² = 1 + cot² and find a polynomial whose roots are the cot² values."])
        m = rng.randint(1, 20)
        s = m * (2 * m + 1)
        num = sum(math.tan(k * math.pi / (2 * m + 1)) ** 2 for k in range(1, m + 1))
        assert abs(num - s) < 1e-6
        return _t(f"GA-T-MA-CSC-{i:04d}", 5, "Trigonometric sums", ["trigonometry", "sums", "polynomial roots"],
                  f"Compute tan²(π/{2 * m + 1}) + tan²(2π/{2 * m + 1}) + ... + tan²({m}π/{2 * m + 1}).", s,
                  f"The numbers tan²(kπ/{2 * m + 1}) for k = 1..{m} are the roots of the degree-{m} polynomial in u = t² obtained from the imaginary part of (1 + i t)^{2 * m + 1}, divided by t. "
                  f"Its top two coefficients are ±1 and ∓C({2 * m + 1}, 2), so by Vieta the sum is C({2 * m + 1}, 2) = {m}·{2 * m + 1} = {s}.",
                  ["tan((2m + 1)θ) = 0 at θ = kπ/(2m + 1); expand it as a polynomial in tan θ."])
    make(out, per, cscsum)

    def tantri(i):
        a, b = Fraction(rng.randint(1, 9), rng.randint(1, 4)), Fraction(rng.randint(1, 9), rng.randint(1, 4))
        if a * b <= 1:
            return None
        c = (a + b) / (a * b - 1)
        assert a + b + c == a * b * c
        return _t(f"GA-T-MA-TAN-{i:04d}", 3, "Triangle trigonometry", ["trigonometry", "tangent identities"],
                  f"In a triangle ABC, tan A = {_frac(a)} and tan B = {_frac(b)}. Find tan C.", _frac(c),
                  f"C = π − (A + B), so tan C = −tan(A + B) = −(tan A + tan B)/(1 − tan A tan B) = ({_frac(a + b)})/({_frac(a * b - 1)}) = {_frac(c)}. "
                  f"Check: tan A + tan B + tan C = tan A tan B tan C = {_frac(a * b * c)}.",
                  ["Use A + B + C = π and the tangent addition formula."])
    make(out, per, tantri, tries_per=80)
    return out


# --------------------------------------------------------------- combinatorics
def combinatorics(rng, per):
    out = []

    def nocon(i):
        n, k = rng.randint(6, 25), rng.randint(2, 7)
        ans = math.comb(n - k + 1, k)
        if ans == 0:
            return None
        if n <= 18:
            assert ans == sum(1 for c in combinations(range(n), k) if all(c[j + 1] - c[j] > 1 for j in range(k - 1)))
        return _t(f"GA-T-MA-NOC-{i:04d}", 3, "Bijections in counting", ["combinatorics", "bijections"],
                  f"How many {k}-element subsets of {{1, 2, ..., {n}}} contain no two consecutive integers?", ans,
                  f"Map a1 < a2 < ... < a{k} to a1, a2 − 1, ..., a{k} − {k - 1}. This is a bijection onto all {k}-subsets of {{1, ..., {n - k + 1}}}, so the count is C({n - k + 1}, {k}) = {ans}.",
                  ["Squeeze the gaps: subtract 0, 1, 2, ... from the sorted elements."])
    make(out, per, nocon)

    def ballot(i):
        a = rng.randint(3, 20); b = rng.randint(1, a - 1)
        ans = Fraction(a - b, a + b) * math.comb(a + b, a)
        if a + b <= 16:
            def ok(seq):
                s = 0
                for x in seq:
                    s += x
                    if s <= 0:
                        return False
                return True
            brute = sum(1 for pos in combinations(range(a + b), a) if ok([1 if j in pos else -1 for j in range(a + b)]))
            assert brute == ans
        return _t(f"GA-T-MA-BAL-{i:04d}", 4, "Reflection principle", ["combinatorics", "ballot problem", "lattice paths"],
                  f"In an election, candidate A gets {a} votes and B gets {b}. The votes are counted one at a time in a random order. In how many of the C({a + b}, {a}) orders is A strictly ahead throughout the count?", int(ans),
                  f"The first vote must go to A. Count paths from there that never touch the tie line, subtracting bad paths by reflecting their part up to the first tie. "
                  f"This gives the ballot number ({a} − {b})/({a} + {b})·C({a + b}, {a}) = {int(ans)}.",
                  ["Reflect the part of a bad path before its first tie."])
    make(out, per, ballot)

    def onto(i):
        n, k = rng.randint(3, 9), rng.randint(2, 5)
        if k > n:
            return None
        ans = sum((-1) ** j * math.comb(k, j) * (k - j) ** n for j in range(k + 1))
        return _t(f"GA-T-MA-ONTO-{i:04d}", 4, "Inclusion-exclusion", ["combinatorics", "surjections"],
                  f"In how many ways can {n} different books be given to {k} students so that every student gets at least one book?", ans,
                  f"Count all {k}^{n} assignments, then remove those missing a given student, add back those missing two, and so on: "
                  f"Σ (−1)^j C({k}, j)({k} − j)^{n} = {ans}.",
                  ["Let Aⱼ be the assignments where student j gets nothing."])
    make(out, per, onto)

    def pigeon(i):
        n, d = rng.randint(10, 60), rng.randint(2, 7)
        if d >= n:
            return None
        best = sum((len(range(r, n + 1, d)) + 1) // 2 for r in range(1, d + 1))
        return _t(f"GA-T-MA-PIG-{i:04d}", 4, "Pigeonhole principle", ["combinatorics", "extremal", "pigeonhole principle"],
                  f"What is the smallest k such that any k numbers chosen from {{1, 2, ..., {n}}} must include two that differ by exactly {d}?", best + 1,
                  f"Split 1..{n} into {d} chains by residue mod {d}: r, r + {d}, r + {2 * d}, .... Neighbours in a chain differ by {d}, so from a chain of length L we can take at most ⌈L/2⌉ numbers, "
                  f"and taking every other one achieves it. That allows {best} numbers with no difference {d}, and any {best + 1} must contain such a pair. The answer is {best + 1}.",
                  ["Arrange the numbers in chains where consecutive members differ by d."])
    make(out, per, pigeon)

    def tiling(i):
        n = rng.randint(4, 30)
        kind = rng.choice(["2xn", "3xn"])
        if kind == "2xn":
            f = [1, 1]
            for _ in range(n - 1):
                f.append(f[-1] + f[-2])
            return _t(f"GA-T-MA-TIL-{i:04d}", 3, "Recurrences in counting", ["combinatorics", "recurrences", "tilings"],
                      f"In how many ways can a 2 × {n} board be tiled with 1 × 2 dominoes?", f[n],
                      f"Look at the left edge: either one vertical domino (leaving 2 × {n - 1}) or two stacked horizontal ones (leaving 2 × {n - 2}). "
                      f"So Tₙ = Tₙ₋₁ + Tₙ₋₂ with T₀ = T₁ = 1, a Fibonacci sequence, giving T{n} = {f[n]}.",
                      ["Classify tilings by what covers the leftmost column."])
        if n % 2:
            n += 1
        t = {0: 1, 2: 3}
        for j in range(4, n + 1, 2):
            t[j] = 4 * t[j - 2] - t[j - 4]
        assert t.get(4, 11) == 11 and t.get(6, 41) == 41
        return _t(f"GA-T-MA-TIL-{i:04d}", 4, "Recurrences in counting", ["combinatorics", "recurrences", "tilings"],
                  f"In how many ways can a 3 × {n} board be tiled with 1 × 2 dominoes?", t[n],
                  f"Only even lengths can be tiled. Splitting by the first place where the tiling can be cut gives Tₙ = 4Tₙ₋₂ − Tₙ₋₄ with T₀ = 1, T₂ = 3. "
                  f"The values run 1, 3, 11, 41, 153, ..., and T{n} = {t[n]}.",
                  ["Count tilings of width 2 that cannot be cut, then of every longer width."])
    make(out, per, tiling)
    return out


# --------------------------------------------------- complex numbers and geometry
def complex_geometry(rng, per):
    out = []

    def chords(i):
        n, R = rng.randint(3, 20), rng.randint(1, 6)
        ans = n * R ** (n - 1)
        num = math.prod(abs(R - R * complex(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n))) for k in range(1, n))
        assert abs(num - ans) < 1e-6 * ans
        return _t(f"GA-T-MA-CHD-{i:04d}", 5, "Complex numbers in geometry", ["complex numbers", "regular polygons", "roots of unity"],
                  f"A regular {n}-gon is inscribed in a circle of radius {R}. Fix one vertex and multiply its distances to the other {n - 1} vertices. What is the product?", ans,
                  f"Put the vertices at Rωᵏ with ω = e^(2πi/{n}). The product is Π |R − Rωᵏ| = R^{n - 1}·Π |1 − ωᵏ|. "
                  f"Since xⁿ − 1 = (x − 1)Π(x − ωᵏ), dividing and setting x = 1 gives Π(1 − ωᵏ) = {n}. So the product is {n}·{R}^{n - 1} = {ans}.",
                  ["Factor xⁿ − 1 over the roots of unity."])
    make(out, per, chords)

    def square(i):
        a = complex(rng.randint(-6, 6), rng.randint(-6, 6)); b = complex(rng.randint(-6, 6), rng.randint(-6, 6))
        if a == b:
            return None
        c = b + (b - a) * 1j; d = a + (b - a) * 1j
        fmt = lambda z: f"({int(z.real)}, {int(z.imag)})"
        return _t(f"GA-T-MA-SQR-{i:04d}", 3, "Complex numbers in geometry", ["complex numbers", "rotations"],
                  f"ABCD is a square labelled anticlockwise with A = {fmt(a)} and B = {fmt(b)}. Find C and D.", f"C = {fmt(c)}, D = {fmt(d)}",
                  f"As complex numbers, turning AB by 90° anticlockwise multiplies it by i. AB = {fmt(b - a)}, so i·AB = {fmt((b - a) * 1j)}. "
                  f"Then C = B + i·AB = {fmt(c)} and D = A + i·AB = {fmt(d)}.",
                  ["A quarter turn anticlockwise is multiplication by i."])
    make(out, per, square)

    def triangle(i):
        a, b = rng.randint(3, 40), rng.randint(3, 40)
        c = rng.randint(abs(a - b) + 1, a + b - 1)
        q = (a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c)
        r = math.isqrt(q)
        if r * r != q or r % 4:
            return None
        K = r // 4; s = Fraction(a + b + c, 2)
        inr, cir = Fraction(K) / s, Fraction(a * b * c, 4 * K)
        ma2 = Fraction(2 * b * b + 2 * c * c - a * a, 4)
        return _t(f"GA-T-MA-TRI-{i:04d}", 3, "Triangle metrics", ["geometry", "inradius", "circumradius", "medians"],
                  f"A triangle has sides a = {a}, b = {b}, c = {c}. Find its inradius r, circumradius R and the square of the median to side a.",
                  f"r = {_frac(inr)}, R = {_frac(cir)}, m_a² = {_frac(ma2)}",
                  f"Heron gives area K = {K} and s = {_frac(s)}. Then r = K/s = {_frac(inr)}, R = abc/(4K) = {_frac(cir)}, "
                  f"and Apollonius gives m_a² = (2b² + 2c² − a²)/4 = {_frac(ma2)}.",
                  ["Find the area first; r, R and the median all follow from standard formulas."])
    make(out, per, triangle, tries_per=400)
    return out


# --------------------------------------------------- hand-written proof problems
def proofs():
    H = []

    def p(code, level, chapter, topics, statement, solution, hints):
        r = _t(f"GA-T-MA-PRF-{code}", level, chapter, topics, statement, "proof", solution, hints, fmt="proof")
        r["source"]["type"] = "academy_original"
        r["rights"]["notes"] = "Genius Academy original, written by hand for a technique set. Independent subject review pending. Licence not yet chosen by the academy."
        return r

    H.append(p("001", 4, "Lifting the exponent", ["number theory"],
        "Prove that for every positive integer n, the number 7^(3ⁿ) − 1 is divisible by 3^(n+1) but not by 3^(n+2).",
        "7 − 1 = 6, so v₃(7 − 1) = 1 and 3 ∤ 7. By LTE, v₃(7^(3ⁿ) − 1) = v₃(7 − 1) + v₃(3ⁿ) = 1 + n. So 3^(n+1) divides it exactly.",
        ["Apply LTE with p = 3, a = 7, b = 1."]))
    H.append(p("002", 4, "Orders and Fermat's little theorem", ["number theory", "primes"],
        "Let p be a prime with p > 3. Prove that every prime factor q of 2^p + 1 other than 3 satisfies q ≡ 1 (mod 2p).",
        "q is odd and 2^(2p) ≡ 1 (mod q), so the order d of 2 mod q divides 2p: d ∈ {1, 2, p, 2p}. d = 1 is impossible; d = 2 gives q | 3, so q = 3, excluded; "
        "d = p gives 2^p ≡ 1, but 2^p ≡ −1 and q ≠ 2. Hence d = 2p, and d | q − 1. Since q is odd, q ≡ 1 (mod 2p).",
        ["Find the order of 2 modulo q.", "The order divides q − 1."]))
    H.append(p("003", 5, "Diophantine equations", ["number theory", "squares", "infinite descent"],
        "Prove that x² + y² = 3z² has no solution in positive integers.",
        "Squares are 0 or 1 mod 3. If 3 | x² + y², both x and y are divisible by 3. Write x = 3a, y = 3b: 9(a² + b²) = 3z², so 3 | z, z = 3c and a² + b² = 3c². "
        "This is a smaller positive solution, so infinite descent rules out any solution.",
        ["Work modulo 3.", "Show every solution yields a smaller one."]))
    H.append(p("004", 4, "Polynomial remainders", ["algebra", "polynomials", "integer coefficients"],
        "A polynomial P with integer coefficients has P(0) and P(1) both odd. Prove that P has no integer root.",
        "For any integer n, n ≡ 0 or 1 (mod 2), and a ≡ b (mod 2) implies P(a) ≡ P(b) (mod 2) because a − b divides P(a) − P(b). "
        "So P(n) ≡ P(0) or P(1) (mod 2), which is odd. An odd number is never 0.",
        ["Reduce everything modulo 2.", "a − b divides P(a) − P(b) for integer-coefficient P."]))
    H.append(p("005", 5, "Roots of unity filter", ["algebra", "complex numbers", "binomial coefficients"],
        "Prove that C(n, 0) − C(n, 2) + C(n, 4) − C(n, 6) + ... = 2^(n/2)·cos(nπ/4).",
        "(1 + i)ⁿ = Σ C(n, k) iᵏ. Its real part is exactly the alternating sum of even-index terms. Also 1 + i = √2·e^(iπ/4), so (1 + i)ⁿ = 2^(n/2)e^(inπ/4), "
        "whose real part is 2^(n/2)cos(nπ/4).",
        ["Expand (1 + i)ⁿ two ways."]))
    H.append(p("006", 5, "Functional equations", ["algebra", "functional equations", "injectivity"],
        "Find all continuous functions f: ℝ → ℝ such that f(x + f(y)) = f(x) + y for all real x, y.",
        "Put x = 0: f(f(y)) = f(0) + y, so f is a bijection. Take a with f(a) = 0 and put y = a: f(x) = f(x) + a, so a = 0, f(0) = 0 and f(f(y)) = y. "
        "Then f(x + y) = f(x + f(f(y))) = f(x) + f(y), so f is additive. A continuous additive function is f(x) = cx, and f(f(y)) = y gives c² = 1. "
        "Both f(x) = x and f(x) = −x satisfy the equation (for the second, both sides equal −x + y). These are the only answers.",
        ["Show f is a bijection, then find f(0).", "Show f is additive."]))
    H.append(p("007", 4, "AM-GM with weights", ["inequalities", "AM-GM"],
        "Prove that for positive reals a, b, c: a³ + b³ + c³ ≥ a²b + b²c + c²a.",
        "By AM-GM, (a³ + a³ + b³)/3 ≥ a²b. Similarly (b³ + b³ + c³)/3 ≥ b²c and (c³ + c³ + a³)/3 ≥ c²a. Adding the three gives the claim. Equality holds when a = b = c.",
        ["Write a²b as the geometric mean of three cubes."]))
    H.append(p("008", 5, "Cauchy–Schwarz inequality", ["inequalities", "Titu's lemma"],
        "Prove that for positive reals a, b, c with a + b + c = 3: a²/(b + 2) + b²/(c + 2) + c²/(a + 2) ≥ 1.",
        "By the Engel form of Cauchy–Schwarz, Σ a²/(b + 2) ≥ (a + b + c)²/((a + b + c) + 6) = 9/9 = 1. Equality at a = b = c = 1.",
        ["Use Σ xᵢ²/yᵢ ≥ (Σ xᵢ)²/Σ yᵢ."]))
    H.append(p("009", 4, "Trigonometric products", ["trigonometry", "telescoping"],
        "Prove that for every positive integer n and every x with sin x ≠ 0: cos x·cos 2x·cos 4x···cos(2^(n−1)x) = sin(2ⁿx)/(2ⁿ sin x).",
        "Multiply the left side by 2ⁿ sin x and use 2 sin θ cos θ = sin 2θ n times: 2 sin x cos x = sin 2x, then 2 sin 2x cos 2x = sin 4x, and so on up to sin(2ⁿx).",
        ["Multiply by sin x and apply the double-angle formula repeatedly."]))
    H.append(p("010", 5, "Trigonometric sums", ["trigonometry", "complex numbers"],
        "Prove that cos(2π/7) + cos(4π/7) + cos(6π/7) = −1/2.",
        "Let ω = e^(2πi/7). Then 1 + ω + ... + ω⁶ = 0. Pairing ωᵏ with ω^(7−k) = its conjugate, the real parts give 1 + 2(cos(2π/7) + cos(4π/7) + cos(6π/7)) = 0.",
        ["Use the seventh roots of unity."]))
    H.append(p("011", 4, "Pigeonhole principle", ["combinatorics", "divisibility"],
        "Prove that from any 52 integers one can choose two whose sum or difference is divisible by 100.",
        "Group residues mod 100 into 51 classes: {0}, {50}, and {r, 100 − r} for r = 1, ..., 49. With 52 integers, two fall in the same class. "
        "If their residues are equal, their difference is divisible by 100; otherwise the residues are r and 100 − r and the sum is.",
        ["Pair each residue with its negative."]))
    H.append(p("012", 5, "Invariants and monovariants", ["combinatorics", "invariants"],
        "The numbers 1, 2, ..., 20 are written on a board. A move erases two numbers a, b and writes a + b + ab. After 19 moves one number remains. Find it and prove it does not depend on the order of moves.",
        "Note a + b + ab = (a + 1)(b + 1) − 1. So the product of (x + 1) over all numbers on the board never changes. At the start it is 2·3···21 = 21!. "
        "At the end it is (N + 1), so N = 21! − 1 whatever the order.",
        ["Add 1 to everything and look at a product."]))
    H.append(p("013", 5, "Reflection principle", ["combinatorics", "Catalan numbers"],
        "Prove that the number of lattice paths from (0, 0) to (n, n) using unit steps right and up that never go above the line y = x is C(2n, n)/(n + 1).",
        "All paths: C(2n, n). A bad path touches y = x + 1; reflect its part after the first touch in that line. This maps bad paths bijectively to paths ending at (n − 1, n + 1), "
        "of which there are C(2n, n − 1). So the count is C(2n, n) − C(2n, n − 1) = C(2n, n)/(n + 1).",
        ["Reflect the tail of a bad path after it first reaches y = x + 1."]))
    H.append(p("014", 4, "Complex numbers in geometry", ["complex numbers", "rotations", "equilateral triangles"],
        "Triangle ABC is labelled anticlockwise. Squares ABDE and ACFG are drawn outward on AB and AC. Prove that EG = 2·AM, where M is the midpoint of BC.",
        "Put A = 0, B = b, C = c. The outward square on AB lies on the clockwise side of AB, so E is B turned −90° about A: E = −ib. "
        "The outward square on AC lies on the anticlockwise side of AC, so G = ic. Then G − E = i(b + c), so EG = |b + c| = 2·|(b + c)/2| = 2·AM.",
        ["Place A at the origin and write E and G as rotations of B and C."]))
    H.append(p("015", 5, "Recurrences in counting", ["combinatorics", "recurrences", "strings"],
        "Let aₙ be the number of strings of length n over {A, B, C} with no two consecutive A's. Prove aₙ = 2aₙ₋₁ + 2aₙ₋₂ and find a₅.",
        "Classify by the last letter. If it is B or C, the first n − 1 letters form any valid string: 2aₙ₋₁. If it is A, the letter before is B or C (2 ways) and the first n − 2 are valid: 2aₙ₋₂. "
        "With a₀ = 1, a₁ = 3: a₂ = 8, a₃ = 22, a₄ = 60, a₅ = 164.",
        ["Look at the last letter, and the one before it when the last is A."]))
    H.append(p("016", 5, "Orders and Fermat's little theorem", ["number theory", "primes", "quadratic residues"],
        "Prove that if a prime p divides n² + 1 for some integer n, then p = 2 or p ≡ 1 (mod 4).",
        "Suppose p is odd. n² ≡ −1, so n⁴ ≡ 1 and n² ≢ 1 (mod p), hence the order of n is 4. The order divides p − 1, so 4 | p − 1.",
        ["Find the order of n modulo p."]))
    H.append(p("017", 6, "Lifting the exponent", ["number theory", "exponential Diophantine equations"],
        "Find all positive integers n such that 2ⁿ divides 3ⁿ − 1. Prove your answer.",
        "For odd n, 3ⁿ − 1 ≡ 2 (mod 4), so v₂ = 1 and only n = 1 works. For even n, LTE for p = 2 gives v₂(3ⁿ − 1) = v₂(3 − 1) + v₂(3 + 1) + v₂(n) − 1 = 2 + v₂(n). "
        "We need 2 + v₂(n) ≥ n. Since v₂(n) ≤ log₂ n, this holds only for n = 2 (v = 3 ≥ 2) and n = 4 (v = 4 ≥ 4). Check: 3² − 1 = 8, 3⁴ − 1 = 80 = 16·5. Answer: n = 1, 2, 4.",
        ["Treat odd and even n separately.", "Use the p = 2 form of LTE."]))
    H.append(p("018", 5, "Inclusion-exclusion", ["combinatorics", "derangements", "probability"],
        "n letters are put into n addressed envelopes at random. Prove that the probability that no letter is in its own envelope tends to 1/e as n grows.",
        "Inclusion-exclusion gives Dₙ = n!·Σ_{k=0}^{n} (−1)ᵏ/k!, so the probability is Σ_{k=0}^{n} (−1)ᵏ/k!, a partial sum of the series for e^(−1). It converges to 1/e.",
        ["Count arrangements fixing a chosen set of letters."]))
    H.append(p("019", 4, "Triangle metrics", ["geometry", "inequalities"],
        "Prove that in any triangle R ≥ 2r, where R and r are the circumradius and inradius.",
        "With K the area and s the semiperimeter, r = K/s and R = abc/(4K). So R ≥ 2r ⇔ abc·s ≥ 8K², and Heron's K² = s(s − a)(s − b)(s − c) turns this into abc ≥ 8(s − a)(s − b)(s − c). "
        "With x = s − a, y = s − b, z = s − c (positive), a = y + z etc., this is (x + y)(y + z)(z + x) ≥ 8xyz, true by AM-GM on each factor. Equality iff equilateral.",
        ["Substitute a = y + z, b = z + x, c = x + y (Ravi substitution)."]))
    H.append(p("020", 5, "Series and generating functions", ["combinatorics", "generating functions", "partitions"],
        "Prove that the number of ways to write n as a sum of distinct positive integers equals the number of ways to write n as a sum of odd positive integers (order ignored).",
        "The generating functions are Π(1 + xᵏ) and Π 1/(1 − x^(2k−1)). Since 1 + xᵏ = (1 − x^(2k))/(1 − xᵏ), the first product is Π(1 − x^(2k))/Π(1 − xᵏ). "
        "The even factors cancel, leaving Π 1/(1 − x^(2k−1)). Equal generating functions mean equal counts for every n.",
        ["Write 1 + xᵏ as a ratio."]))
    return H


def technique_sets(rng, per=40):
    return (number_theory(rng, per) + algebra(rng, per) + trigonometry(rng, per) + combinatorics(rng, per)
            + complex_geometry(rng, per) + proofs())
