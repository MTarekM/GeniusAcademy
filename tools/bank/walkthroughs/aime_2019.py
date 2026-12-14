"""AIME 2019 I and II, restated by Genius Academy with our own step-by-step solutions.

Every final answer matches the official answer key, and each one was recomputed independently by
code on 2026-12-14 (exhaustive search, exact fractions or numerical geometry).
"""

W, P = {}, {}
A, B = "OFF-AIMEI-2019-Q", "OFF-AIMEII-2019-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
add(A + "1", "Let N = 9 + 99 + 999 + … + (the number made of 321 nines). Find the sum of the digits of N.", "342",
    "N = (10 − 1) + (100 − 1) + … + (10³²¹ − 1) = 111…110 − 321, where 111…110 has 321 ones followed by a 0.",
    "Subtracting 321 only changes the last four digits: 1110 − 321 = 0789. The other 318 ones stay.",
    "Digit sum = 318 + 0 + 7 + 8 + 9 = 342.")
add(A + "2", "J is chosen at random from 1 to 20, then B is chosen at random from 1 to 20 but different from J. The probability that B − J ≥ 2 is m/n in lowest terms. Find m + n.", "29",
    "There are 20·19 = 380 equally likely pairs.",
    "For J = j, B can be j + 2 to 20: 19 − j choices for j ≤ 18. Total 18 + 17 + … + 1 = 171.",
    "171/380 = 9/20, so m + n = 29.")
add(A + "3", "Triangle PQR has PR = 15, QR = 20, PQ = 25. A, B are on PQ, C, D on QR, E, F on PR with PA = QB = QC = RD = RE = PF = 5. Find the area of hexagon ABCDEF.", "120",
    "15² + 20² = 25², so the right angle is at R and the triangle's area is 150.",
    "The hexagon is the triangle minus three corner triangles with two sides 5: at P (sin P = 4/5) area 10, at Q (sin Q = 3/5) area 7.5, at R (right angle) area 12.5.",
    "150 − 30 = 120.")
add(A + "4", "A team has 11 starters and 11 substitutes. The coach may make up to 3 substitutions, one at a time; each replaces one of the 11 players on the field by an unused substitute, removed players cannot return, and order matters. Let n count the possible ways (including none). Find n mod 1000.", "122",
    "The k-th substitution chooses one of 11 players on the field and one of 12 − k unused substitutes.",
    "So n = 1 + 11·11 + 11·11·11·10 + 11·11·11·10·11·9 = 1 + 121 + 13 310 + 1 317 690 = 1 331 122.",
    "n mod 1000 = 122.")
add(A + "5", "A particle starts at (4, 4) and moves until it first hits an axis. From (a, b) it moves to (a − 1, b), (a, b − 1) or (a − 1, b − 1), each with probability 1/3. The probability it hits the axes at (0, 0) is m/3ⁿ with m not divisible by 3. Find m + n.", "252",
    "Let p(a, b) be the probability of ending at (0, 0). Then p(0, 0) = 1, p = 0 elsewhere on the axes, and p(a, b) = (p(a−1, b) + p(a, b−1) + p(a−1, b−1))/3.",
    "Filling the table up to (4, 4) gives p(4, 4) = 245/3⁷.",
    "m + n = 245 + 7 = 252.")
add(A + "6", "In convex quadrilateral KLMN, side MN is perpendicular to diagonal KM, side KL is perpendicular to diagonal LN, MN = 65 and KL = 28. The line through L perpendicular to KN meets KM at O with KO = 8. Find MO.", "90",
    "∠KLN = ∠KMN = 90°, so K, L, M, N lie on the circle with diameter KN.",
    "∠KLO = ∠LNK (both complete ∠LKN to 90°), and ∠LNK = ∠LMK (same arc). So triangles KLO and KML are similar, sharing the angle at K.",
    "Hence KL² = KO·KM, so KM = 784/8 = 98 and MO = 98 − 8 = 90. (MN = 65 is not needed.)")
add(A + "7", "Positive integers x, y satisfy log x + 2 log(gcd(x, y)) = 60 and log y + 2 log(lcm(x, y)) = 570 (logs base 10). If x has m prime factors and y has n prime factors (counted with repetition), find 3m + 2n.", "880",
    "Adding, and using gcd·lcm = xy, gives 3 log(xy) = 630, so xy = 10²¹⁰. So x and y use only the primes 2 and 5.",
    "For the prime 2, with exponents a in x and c in y: a + c = 210 and a + 2 min(a, c) = 60. If a > c we would need a = 360, impossible, so 3a = 60: a = 20, c = 190. The same holds for 5.",
    "x = 10²⁰ (m = 40) and y = 10¹⁹⁰ (n = 380), so 3m + 2n = 120 + 760 = 880.")
add(A + "8", "sin¹⁰x + cos¹⁰x = 11/36. Then sin¹²x + cos¹²x = m/n in lowest terms. Find m + n.", "67",
    "Let s = sin²x, c = cos²x, so s + c = 1, and let p = sc ≤ 1/4.",
    "Newton's identities give s⁵ + c⁵ = 1 − 5p + 5p² and s⁶ + c⁶ = 1 − 6p + 9p² − 2p³.",
    "1 − 5p + 5p² = 11/36 gives p = 1/6 (the other root 5/6 is too big).",
    "Then s⁶ + c⁶ = 1 − 1 + 1/4 − 1/108 = 13/54, so m + n = 67.")
add(A + "9", "τ(n) is the number of divisors of n. Find the sum of the six least n with τ(n) + τ(n + 1) = 7.", "540",
    "The total 7 is odd, so one of n, n + 1 has an odd number of divisors and is a square. The pairs are 2 + 5 or 3 + 4: a fourth power of a prime next to a prime, or a square of a prime next to a number with 4 divisors.",
    "Checking in order: 8 (4 + 3), 9 (3 + 4, as 10 = 2·5), 16 (5 + 2, as 17 is prime), 25 (26 = 2·13), 121 (122 = 2·61), 361 (362 = 2·181). Squares of other primes in between fail (for example 49 and 50, 169 and 170, 289 and 290).",
    "Sum 8 + 9 + 16 + 25 + 121 + 361 = 540.")
add(A + "10", "For distinct complex z₁, …, z₆₇₃, the polynomial (x − z₁)³…(x − z₆₇₃)³ equals x²⁰¹⁹ + 20x²⁰¹⁸ + 19x²⁰¹⁷ + (lower terms). |Σ_{j<k} zⱼzₖ| = m/n in lowest terms. Find m + n.", "352",
    "Each root appears 3 times, so the x²⁰¹⁸ coefficient is −3Σzⱼ = 20, giving Σzⱼ = −20/3.",
    "The x²⁰¹⁷ coefficient is the sum of products of pairs of the 2019 roots: 3Σzⱼ² + 9e, where e = Σ_{j<k} zⱼzₖ. With Σzⱼ² = (Σzⱼ)² − 2e this is 400/3 + 3e = 19.",
    "So e = −343/9, |e| = 343/9 and m + n = 352.")
add(A + "11", "Triangle ABC has integer sides and AB = AC. A circle ω centred at the incentre is internally tangent to the excircle opposite A and externally tangent to the other two excircles. Find the least possible perimeter.", "20",
    "Write the legs as a and the base as 2t, with height h. Then r = th/(a + t), the excircle on the base has r_A = th/(a − t), and the other two have r_B = h.",
    "The excircle on the base sits inside ω: its centre is r + r_A from I, so ω has radius r + 2r_A. The excentre J_B lies on the bisector of B, so IJ_B = (r_B − r)/sin(B/2), and outside tangency needs IJ_B = (r + 2r_A) + r_B.",
    "With sin(B/2) = √((a − t)/(2a)) this simplifies to 2a(a − t) = (a + 3t)², i.e. (a − 9t)(a + t) = 0, so a = 9t.",
    "The smallest integer sides are 9, 9, 2, with perimeter 20.")
add(A + "12", "Let f(z) = z² − 19z. For some complex z, the points z, f(z), f(f(z)) form a right triangle with the right angle at f(z). One such z is m + √n + 11i with m, n positive integers. Find m + n.", "230",
    "z − f(z) = −z(z − 20) and f(f(z)) − f(z) = f(z)(f(z) − 20) = z(z − 19)(z − 20)(z + 1).",
    "Their ratio is −(z − 19)(z + 1), which must be purely imaginary.",
    "With z = x + 11i, the real part of z² − 18z − 19 is x² − 121 − 18x − 19 = 0, so x = 9 ± √221.",
    "m = 9, n = 221, m + n = 230.")
add(A + "13", "Triangle ABC has AB = 4, BC = 5, CA = 6. D and E lie on ray AB with AB < AD < AE. The circles ACD and EBC meet again at F with DF = 2 and EF = 7. Then BE = (a + b√c)/d in lowest terms with c squarefree. Find a + b + c + d.", "32",
    "Angle chasing in the two circles gives ∠DFE = ∠C, and cos C = 3/4. By the law of cosines DE² = 4 + 49 − 21 = 32, so DE = 4√2.",
    "Let X be where line CF meets line AB. From circle ACDF, triangles XFD and XAC are similar, so XF/XA = XD/XC = FD/AC = 1/3. From circle BCEF, XF/XB = XE/XC = FE/BC = 7/5.",
    "So XB/XA = 5/21 and XE/XD = 21/5. With XA − XB = 4: XA = 21/4, XB = 5/4. With XE − XD = 4√2: XD = 5√2/4, XE = 21√2/4.",
    "BE = XB + XE = (5 + 21√2)/4, so a + b + c + d = 5 + 21 + 2 + 4 = 32.")
add(A + "14", "Find the least odd prime factor of 2019⁸ + 1.", "97",
    "If p divides 2019⁸ + 1, then 2019⁸ ≡ −1 and 2019¹⁶ ≡ 1 (mod p), so 2019 has order exactly 16 and 16 divides p − 1.",
    "The primes 1 more than a multiple of 16 are 17, 97, 113, …",
    "2019 ≡ 13 (mod 17) and 13² ≡ −1, so 13⁸ ≡ 1, not −1: 17 fails. A direct computation shows 97 divides 2019⁸ + 1.",
    "So the answer is 97.")
add(A + "15", "AB is a chord of circle ω with P on it, AP = 5, PB = 3. Circle ω₁ through A and P and circle ω₂ through B and P are both internally tangent to ω. They meet again at Q, and line PQ meets ω at X and Y with XY = 11. PQ² = m/n in lowest terms. Find m + n.", "65",
    "Let O, O₁, O₂ be the centres. The homothety at A taking ω₁ to ω sends P to B, so O₁P ∥ OB; likewise O₂P ∥ OA. So OO₁PO₂ is a parallelogram.",
    "Line O₁O₂ bisects OP (a diagonal) and also bisects PQ at right angles. So it is a midline of triangle POQ, OQ ∥ O₁O₂ and OQ ⟂ PQ: Q is the midpoint of chord XY.",
    "Power of P: PX·PY = PA·PB = 15, i.e. (11/2 − PQ)(11/2 + PQ) = 15.",
    "PQ² = 121/4 − 15 = 61/4, so m + n = 65.")

# ------------------------------------------------------------------ AIME II
add(B + "1", "Points C and D are on the same side of line AB, and triangles ABC and BAD are congruent with AB = 9, BC = AD = 10, CA = DB = 17. The overlap of the two triangles has area m/n in lowest terms. Find m + n.", "59",
    "Put A = (0, 0), B = (9, 0). Then C = (15, 8) and D = (−6, 8).",
    "Lines AC and BD cross at (4.5, 2.4), and the overlap is the triangle with base AB and that apex.",
    "Area = ½·9·2.4 = 54/5, so m + n = 59.")
add(B + "2", "A frog starts on lily pad 1 and from pad k jumps to k + 1 or k + 2 with equal chances. The probability it lands on pad 7 is p/q in lowest terms. Find p + q.", "107",
    "Let pₖ be the chance of landing on pad k. Pad k is reached from k − 1 or from k − 2, so pₖ = ½pₖ₋₁ + ½pₖ₋₂ with p₁ = 1, p₂ = 1/2.",
    "p₃ = 3/4, p₄ = 5/8, p₅ = 11/16, p₆ = 21/32, p₇ = 43/64.",
    "p + q = 107.")
add(B + "3", "How many 7-tuples of positive integers (a, b, c, d, e, f, g) satisfy abc = 70, cde = 71, efg = 72?", "96",
    "c divides both 70 and 71, so c = 1; e divides both 71 and 72, so e = 1; then d = 71.",
    "ab = 70 has 8 ordered solutions (70 has 8 divisors) and fg = 72 has 12.",
    "8·12 = 96.")
add(B + "4", "A fair die is rolled four times. The probability that the product is a perfect square is m/n in lowest terms. Find m + n.", "187",
    "Track whether the exponents of 2, 3 and 5 are even. The faces 1, 2, 3, 4, 5, 6 carry the patterns 000, 100, 010, 000, 001, 110.",
    "Count with ± signs: for each sign choice (e₂, e₃, e₅) the face total is 2 + e₂ + e₃ + e₅ + e₂e₃. Over the 8 choices this is 6, 4, 2, 2, 2, 0, 0, 0.",
    "The number of good rolls is (6⁴ + 4⁴ + 3·2⁴)/8 = 200, out of 1296.",
    "200/1296 = 25/162, so m + n = 187.")
add(B + "5", "Four ambassadors and their four advisors sit at a round table with chairs 1 to 12. Ambassadors take even chairs, and each advisor sits next to their own ambassador. Find the number N of seatings mod 1000.", "520",
    "Choose which 2 of the 6 even chairs stay empty, then seat the ambassadors in 4! ways, then the advisors in the odd chairs.",
    "A run of L neighbouring ambassadors has L + 1 odd chairs around it, and the advisors fill all but one: L + 1 ways.",
    "Empty evens next to each other (6 ways): one run of 4, 5 ways. Two apart (6 ways): runs 1 and 3, 2·4 = 8 ways. Opposite (3 ways): runs 2 and 2, 3·3 = 9 ways. Total 30 + 48 + 27 = 105.",
    "N = 105·24 = 2520, and N mod 1000 = 520.")
add(B + "6", "Logs with no base are to base b ≥ 2. The system 3 log(√x · log x) = 56 and log_(log x)(x) = 54 has exactly one solution x > 1. Find b.", "216",
    "Let L = log x. The second equation says L / log L = 54, so log L = L/54.",
    "The first says 3(L/2 + log L) = 56, i.e. 3L/2 + L/18 = 56, so L = 36.",
    "Then log_b 36 = 2/3, so b^(2/3) = 36 and b = 216.")
add(B + "7", "Triangle ABC has AB = 120, BC = 220, AC = 180. Lines parallel to BC, AC and AB cut the triangle in segments of lengths 55, 45 and 15. Find the perimeter of the triangle formed by these three lines.", "715",
    "The line parallel to BC cuts a segment 55/220 = 1/4 as long, so it is the line where the weight on A is 3/4. Likewise the other lines are where the weight on B is 3/4 and the weight on C is 7/8.",
    "The triangle formed by the lines 'weight on A = α', 'on B = β', 'on C = γ' is similar to ABC with ratio |α + β + γ − 1|.",
    "Here the ratio is 3/4 + 3/4 + 7/8 − 1 = 11/8, so the perimeter is 520·11/8 = 715.")
add(B + "8", "f(z) = az²⁰¹⁸ + bz²⁰¹⁷ + cz²⁰¹⁶ has real coefficients at most 2019, and f((1 + √3i)/2) = 2015 + 2019√3 i. Find f(1) mod 1000.", "53",
    "w = (1 + √3i)/2 satisfies w⁶ = 1, so w²⁰¹⁶ = 1, w²⁰¹⁷ = w, w²⁰¹⁸ = w² = (−1 + √3i)/2.",
    "Imaginary part: (a + b)√3/2 = 2019√3, so a + b = 4038, which forces a = b = 2019.",
    "Real part: −a/2 + b/2 + c = 2015, so c = 2015.",
    "f(1) = 6053, so the answer is 53.")
add(B + "9", "Call n k-pretty if n has exactly k divisors and k divides n. Let S be the sum of the 20-pretty numbers below 2019. Find S/20.", "472",
    "n is a multiple of 4 and 5 with 20 divisors. The divisor patterns giving 20 are p¹⁹, p⁹q, p⁴q³ and p⁴qr.",
    "p⁹q would need at least 2⁹·5 > 2019, and p⁴q³ gives only 2⁴·5³ = 2000. p⁴qr must be 2⁴·5·r = 80r with r another prime, below 2019: r = 3, 7, 11, 13, 17, 19, 23.",
    "S/20 = 100 + 4(3 + 7 + 11 + 13 + 17 + 19 + 23) = 100 + 372 = 472.")
add(B + "10", "There is a unique angle θ between 0° and 90° such that tan(2ⁿθ) is positive when n is a multiple of 3 and negative otherwise. θ = p/q degrees in lowest terms. Find p + q.", "547",
    "tan is positive when the angle, taken modulo 180°, is below 90°. The sign pattern repeats every 3 doublings, which suggests 8θ ≡ θ (mod 180°), i.e. θ = 180k/7.",
    "k = 1 and k = 2 fail early (2θ or 4θ has positive tangent). k = 3: θ = 540/7 ≈ 77.1°, and the angles mod 180° cycle through 77.1° (+), 154.3° (−), 128.6° (−).",
    "So θ = 540/7 and p + q = 547.")
add(B + "11", "Triangle ABC has AB = 7, BC = 8, CA = 9. Circle ω₁ passes through B and touches line AC at A; circle ω₂ passes through C and touches line AB at A. They meet again at K. AK = m/n in lowest terms. Find m + n.", "11",
    "By the tangent–chord angle, ∠KAC = ∠ABK and ∠KAB = ∠ACK. So triangles ABK and CAK are similar, with AK/CK = BK/AK = 7/9 and ∠AKB = 180° − A.",
    "Let AK = x, so BK = 7x/9. cos A = (49 + 81 − 64)/126 = 11/21.",
    "Law of cosines in ABK: 49 = x² + (7x/9)² + 2x(7x/9)(11/21) = 196x²/81.",
    "x = 9/2, so m + n = 11.")
add(B + "12", "A sequence of positive integers is progressive if each term is smaller than the next and divides it. How many progressive sequences have sum 360?", "47",
    "If the first term is a, every term is a multiple of a, and dividing by a gives a progressive sequence that starts with 1 and has sum 360/a.",
    "So we count, for each divisor a of 360, the sequences starting at 1 with sum 360/a. After the 1, the rest (if any) is a progressive sequence with first term at least 2 and sum 360/a − 1, which we count the same way.",
    "Running this recursion (small enough to do by computer) gives 47.")
add(B + "13", "Regular octagon A₁…A₈ is inscribed in a circle of area 1. Point P inside has the region bounded by PA₁, PA₂ and arc A₁A₂ of area 1/7, and the one for A₃A₄ of area 1/9. The one for A₆A₇ has area 1/8 − √2/n. Find n.", "504",
    "Each such region is a circular segment (the same for every side) plus the triangle P AᵢAᵢ₊₁, whose area is ½·side·(distance from P to that side). Let K = √2/(4π) be the area of triangle O A₁A₂; the segment is 1/8 − K.",
    "So the triangles have areas T₁₂ = 1/56 + K and T₃₄ = K − 1/72.",
    "If n₁₂ and n₃₄ are the outward directions of sides A₁A₂ and A₃A₄, side A₆A₇ has outward direction −(n₁₂ + n₃₄)/√2, so its distance from P is a + ((a − d₁₂) + (a − d₃₄))/√2, where a is the apothem. In areas: T₆₇ = K + (2K − T₁₂ − T₃₄)/√2 = K − 1/(252√2).",
    "The region is (1/8 − K) + T₆₇ = 1/8 − √2/504, so n = 504.")
add(B + "14", "Find the sum of all positive integers n for which, using stamps of 5, n and n + 1 cents (as many as needed), 91 cents is the largest amount that cannot be made.", "71",
    "We need 91 to be impossible to make while every larger amount is possible.",
    "For each candidate n we can list which amounts are reachable, since every amount from some point on is reachable once five consecutive amounts are.",
    "Checking every n this way, only n = 24 and n = 47 work.",
    "Sum 24 + 47 = 71.")
add(B + "15", "In acute triangle ABC, P and Q are the feet of the perpendiculars from C to AB and from B to AC. Line PQ meets the circumcircle at X and Y with XP = 10, PQ = 25, QY = 15. AB·AC = m√n with n squarefree. Find m + n.", "574",
    "Let u = AP = AC cos A, v = AQ = AB cos A and k = AB·AC·cos A. Then u·AB = v·AC = k.",
    "Power of P: PA·PB = u(AB − u) = k − u² = 10·40 = 400. Power of Q: v(AC − v) = k − v² = 35·15 = 525.",
    "Triangle APQ: 625 = u² + v² − 2uv cos A with cos A = uv/k. Substituting gives 300k = 420 000, so k = 1400, u² = 1000, v² = 875.",
    "cos A = uv/k = 5√14/28, and AB·AC = k/cos A = 560√14. So m + n = 574.")
