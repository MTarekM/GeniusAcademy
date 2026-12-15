"""AIME 1996: our own restatements and worked solutions.

14 of 15 problems (problem 1 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A = "OFF-AIME-1996-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "2", "For how many positive integers n < 1000 is ⌊log₂ n⌋ a positive even number?", "340",
    "⌊log₂ n⌋ = k means 2ᵏ ≤ n < 2ᵏ⁺¹, which is 2ᵏ numbers.",
    "k = 2, 4, 6, 8 all fit below 1000 (k = 8 covers 256 to 511).",
    "4 + 16 + 64 + 256 = 340.")

add(A + "3", "Find the smallest n for which (xy − 3x + 7y − 21)ⁿ, expanded and simplified, has at least 1996 terms.", "44",
    "The base factors as (x + 7)(y − 3).",
    "(x + 7)ⁿ(y − 3)ⁿ has (n + 1)² different terms xᵃyᵇ.",
    "(n + 1)² ≥ 1996 needs n + 1 ≥ 45, so n = 44.")

add(A + "4", "A unit cube sits on a table. A point light x cm directly above one of its top corners casts a shadow whose area, not counting the part under the cube, is 48. Find ⌊1000x⌋.", "166",
    "Including the part under the cube, the shadow is a square of area 49, side 7.",
    "The light is x + 1 above the table, and the top face (side 1, at height 1) is projected from it, scaled by (x + 1)/x.",
    "(x + 1)/x = 7 gives x = 1/6, so ⌊1000x⌋ = 166.")

add(A + "5", "x³ + 3x² + 4x − 11 = 0 has roots a, b, c, and x³ + rx² + sx + t = 0 has roots a + b, b + c, c + a. Find t.", "23",
    "a + b + c = −3, so a + b = −3 − c and so on.",
    "With p(x) = x³ + 3x² + 4x − 11 = (x − a)(x − b)(x − c): (a + b)(b + c)(c + a) = (−3 − a)(−3 − b)(−3 − c) = p(−3) = −23.",
    "t is minus the product of the roots: t = 23.")

add(A + "6", "Five teams each play every other team once, each game a fair coin flip with no ties. The chance there is neither an unbeaten nor a winless team is m/n in lowest terms. Find m + n.", "49",
    "At most one team can be unbeaten, so P(unbeaten team) = 5 · (1/2)⁴ = 5/16. Likewise P(winless team) = 5/16.",
    "Both: choose the unbeaten and the winless team (20 ways); 7 games are fixed, chance 20/128 = 5/32.",
    "P(neither) = 1 − 5/16 − 5/16 + 5/32 = 17/32, so m + n = 49.")

add(A + "7", "Two squares of a 7 × 7 board are painted yellow and the rest green. Schemes that differ by turning the board are the same. How many different schemes are there?", "300",
    "Count with Burnside: average the number of schemes each turn leaves unchanged.",
    "No turn: C(49, 2) = 1176. Half turn: the yellow pair must be a square and its mirror through the centre: 24. Quarter turns: none (a fixed pair would need 4 squares or the centre twice).",
    "(1176 + 24 + 0 + 0)/4 = 300.")

add(A + "8", "The harmonic mean of x and y is 2xy/(x + y). How many ordered pairs of positive integers x < y have harmonic mean 6²⁰?", "799",
    "With N = 6²⁰: 2xy = N(x + y) rearranges to (2x − N)(2y − N) = N² = 2⁴⁰3⁴⁰.",
    "Both factors are positive (if both were negative their product would be less than N²) and even, so write them 2d, 2e with de = 2³⁸3⁴⁰, which has 39 · 41 = 1599 divisors.",
    "Excluding d = e and halving for x < y: (1599 − 1)/2 = 799.")

add(A + "9", "Lockers 1 to 1024 are closed. A student opens locker 1, then alternately skips and opens closed lockers to the end, turns around and does the same on the closed lockers going back (opening the first closed one he meets), and keeps going until all are open. Which locker is opened last?", "342",
    "Each pass opens every other closed locker starting with the first one met, so the closed lockers halve each pass and stay in a single remainder class.",
    "Pass 1 leaves the even numbers; pass 2 (backward) leaves 2 mod 4; pass 3 leaves 6 mod 8; pass 4 leaves 6 mod 16; pass 5 leaves 22 mod 32; pass 6 leaves 22 mod 64; pass 7 leaves 86 mod 128; pass 8 leaves 86 mod 256: lockers 86, 342, 598, 854.",
    "Pass 9 opens 86 and 598; pass 10 (backward) opens 854; locker 342 is last.")

add(A + "10", "Find the smallest positive integer x with tan(19x°) = (cos 96° + sin 96°)/(cos 96° − sin 96°).", "159",
    "Dividing by cos 96°: the right side is (1 + tan 96°)/(1 − tan 96°) = tan(45° + 96°) = tan 141°.",
    "So 19x ≡ 141 (mod 180). Since 19 · 19 = 361 ≡ 1 (mod 180), x ≡ 141 · 19 = 2679 ≡ 159.",
    "x = 159.")

add(A + "11", "Let P be the product of the roots of z⁶ + z⁴ + z³ + z² + 1 = 0 with positive imaginary part, and P = r(cos θ° + i sin θ°) with 0 ≤ θ < 360. Find θ.", "276",
    "The polynomial factors as (z² − z + 1)(z⁴ + z³ + z² + z + 1).",
    "The roots are at angles ±60° and the fifth roots of unity other than 1: ±72°, ±144°, all on the unit circle.",
    "Those in the upper half: 60°, 72°, 144°. Multiplying adds angles: θ = 276.")

add(A + "12", "For each ordering a₁, …, a₁₀ of 1 to 10, form |a₁ − a₂| + |a₃ − a₄| + ⋯ + |a₉ − a₁₀|. The average of these sums is p/q in lowest terms. Find p + q.", "58",
    "Each of the 5 pairs is a random ordered pair of different numbers from 1 to 10.",
    "The average gap is (2 · Σ (j − i) over i < j)/90 = 2 · 165/90 = 11/3.",
    "Five pairs: 55/3, so p + q = 58.")

add(A + "13", "Triangle ABC has AB = √30, AC = √6, BC = √15. D is on the line from A through the midpoint of BC, with angle ADB a right angle. Area ADB over area ABC is m/n in lowest terms. Find m + n.", "65",
    "Let M be the midpoint of BC. AM² = (2 · 30 + 2 · 6 − 15)/4 = 57/4.",
    "D is the foot of the perpendicular from B to line AM, so AD = (AB² + AM² − BM²)/(2AM) = (30 + 57/4 − 15/4)/√57 = (81/2)/√57, and AD/AM = 81/57 = 27/19.",
    "Triangles ADB and AMB share the height from B, so area ADB = (27/19) · area AMB = (27/19)(1/2) area ABC.",
    "Ratio 27/38, so m + n = 65.")

add(A + "14", "A 150 × 324 × 375 block is built from unit cubes. A space diagonal of the block passes through the inside of how many cubes?", "768",
    "The diagonal enters a new cube each time it crosses a grid plane in x, y or z, but crossings at the same moment count once.",
    "Inclusion and exclusion: 150 + 324 + 375 − gcd(150, 324) − gcd(324, 375) − gcd(150, 375) + gcd(150, 324, 375).",
    "849 − 6 − 3 − 75 + 3 = 768.")

add(A + "15", "In parallelogram ABCD the diagonals meet at O. Angles CAB and DBC are each twice angle DBA, and angle ACB is r times angle AOB. Find ⌊1000r⌋.", "777",
    "Let angle DBA = θ. Then CAB = DBC = 2θ, ABC = 3θ, AOB = 180° − 3θ and ACB = 180° − 5θ.",
    "Law of sines with OA = OC: in triangle AOB, OA = OB sin θ/sin 2θ; in triangle BOC, OC = OB sin 2θ/sin 5θ. So sin θ sin 5θ = sin² 2θ.",
    "θ = 15° works: sin 15° sin 75° = (1/2) sin 30° = 1/4 = sin² 30°.",
    "r = (180 − 75)/(180 − 45) = 7/9, and 1000r = 777.7…, so the answer is 777.")
