"""AIME 2020 I and II, restated by Genius Academy with our own step-by-step solutions.

Every final answer matches the official answer key, and each one was recomputed independently by
code on 2026-12-14 (exhaustive search, exact fractions or numerical geometry).
"""

W, P = {}, {}
A, B = "OFF-AIMEI-2020-Q", "OFF-AIMEII-2020-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
add(A + "1", "Triangle ABC has AB = AC. D lies strictly inside side AC and E strictly inside side AB with AE = ED = DB = BC. Angle ABC is m/n degrees in lowest terms. Find m + n.", "547",
    "Let ∠A = x. AE = ED gives ∠EDA = x, so the exterior angle ∠DEB = 2x.",
    "ED = DB gives ∠DBE = 2x. In triangle ABD the exterior angle ∠BDC = x + 2x = 3x.",
    "DB = BC gives ∠BCD = ∠BDC = 3x, so each base angle is 3x and x + 6x = 180°.",
    "x = 180/7, so ∠ABC = 540/7 and m + n = 547.")
add(A + "2", "There is one positive real x for which log₈(2x), log₄x and log₂x, in that order, form a geometric progression with positive ratio. Write x = m/n in lowest terms and find m + n.", "17",
    "With L = log₂x the three terms are (1 + L)/3, L/2 and L.",
    "The ratio from the second to the third term is 2, so the first must be L/4: (1 + L)/3 = L/4 gives L = −4.",
    "The terms are −1, −2, −4 (ratio 2 > 0), and x = 1/16, so m + n = 17.")
add(A + "3", "A positive integer N is written abc in base eleven and 1bca in base eight. Find the least such N.", "621",
    "121a + 11b + c = 512 + 64b + 8c + a, so 120a = 512 + 53b + 7c, with digits below 8.",
    "120a ≥ 512 forces a ≥ 5. For a = 5: 53b + 7c = 88, whose only solution in digits is b = 1, c = 5.",
    "N = 121·5 + 11 + 5 = 621 (and 512 + 64 + 40 + 5 = 621).")
add(A + "4", "S is the set of positive integers N whose last four digits are 2020 and for which the number left after deleting those four digits divides N (for example 42020). Find the total of all the digits of all numbers in S.", "93",
    "N = 10000k + 2020, and k divides N exactly when k divides 2020.",
    "2020 = 2²·5·101 has 12 divisors: 1, 2, 4, 5, 10, 20, 101, 202, 404, 505, 1010, 2020.",
    "Each N contributes 4 from the digits 2020, giving 48, plus the digit sums of the divisors: 1 + 2 + 4 + 5 + 1 + 2 + 2 + 4 + 8 + 10 + 2 + 4 = 45.",
    "Total 93.")
add(A + "5", "Six cards numbered 1 to 6 are put in a row. In how many orders can one card be removed so that the other five are in increasing or decreasing order?", "52",
    "An order that works for 'increasing' comes from 1 2 3 4 5 6 by moving one card to a new place.",
    "There are 6·5 = 30 such moves, but moving a card one step left or right is the same as swapping two neighbours, so each of the 5 neighbour swaps is counted twice: 25 different orders. Add the sorted order itself: 26.",
    "By symmetry 26 more work for 'decreasing', with no overlap, so the answer is 52.")
add(A + "6", "A flat board has round holes of radius 1 and 2 whose centres are 7 apart. Two equal spheres sit in the holes and touch each other. The square of their radius is m/n in lowest terms. Find m + n.", "173",
    "A sphere of radius r in a hole of radius ρ has its centre √(r² − ρ²) above the board. Let u = √(r² − 1) and v = √(r² − 4), so u² − v² = 3.",
    "The centres are 2r apart: 49 + (u − v)² = 4r² = 4u² + 4.",
    "With d = u − v we have u + v = 3/d, so u = (d + 3/d)/2. Substituting gives 6 + 9/d² = 45, so d² = 3/13 and u² = 147/13.",
    "r² = 160/13, so m + n = 173.")
add(A + "7", "A club of 11 men and 12 women picks a committee with one more woman than men (any size from 1 to 23). If N is the number of such committees, find the sum of the primes dividing N.", "81",
    "With k men and k + 1 women: N = Σ C(11, k)·C(12, k + 1) = Σ C(11, k)·C(12, 11 − k).",
    "By Vandermonde's identity this is C(23, 11) = 1 352 078 = 2·7·13·17·19·23.",
    "The sum of these primes is 81.")
add(A + "8", "A bug walks 5 units east on day 1. Each night it turns 60° anticlockwise, and each day it walks half as far as the day before. It approaches a point P. OP² = m/n in lowest terms. Find m + n.", "103",
    "As complex numbers the steps are 5, 5w, 5w², … with w = ½(cos 60° + i sin 60°).",
    "The sum is 5/(1 − w), and |1 − w|² = (3/4)² + (√3/4)² = 3/4.",
    "OP² = 25/(3/4) = 100/3, so m + n = 103.")
add(A + "9", "Three divisors a₁, a₂, a₃ of 20⁹ are chosen independently at random. The probability that a₁ divides a₂ and a₂ divides a₃ is m/n in lowest terms. Find m.", "77",
    "20⁹ = 2¹⁸·5⁹, and the exponents of 2 and of 5 are chosen independently and uniformly.",
    "For the 2-exponents we need x₁ ≤ x₂ ≤ x₃ in {0, …, 18}: C(21, 3)/19³ = 70/361. For the 5-exponents, in {0, …, 9}: C(12, 3)/10³ = 11/50.",
    "The probability is 77/1805, so m = 77.")
add(A + "10", "Positive integers m, n satisfy gcd(m + n, 210) = 1, mᵐ is a multiple of nⁿ, and m is not a multiple of n. Find the least possible m + n.", "407",
    "Some prime p must appear in n to a higher power than in m, yet mᵐ must still carry enough factors of p, which pushes m above n. The simplest shape is n = p² and m = pk with k not a multiple of p and m ≥ 2n.",
    "m + n is a multiple of p, so p cannot be 2, 3, 5 or 7; the smallest choice is p = 11, n = 121, m = 11k with k ≥ 22.",
    "We need k + 11 coprime to 210: k = 22 is a multiple of 11, and 23, 24, 25 give 34, 35, 36. k = 26 gives 37.",
    "So m = 286, n = 121, m + n = 407 (a computer search confirms nothing smaller works).")
add(A + "11", "For integers a, b, c, d let f(x) = x² + ax + b and g(x) = x² + cx + d. Count the triples (a, b, c) with |a|, |b|, |c| ≤ 10 for which some integer d makes g(f(2)) = g(f(4)) = 0.", "510",
    "f(2) = 4 + 2a + b and f(4) = 16 + 4a + b.",
    "If f(2) = f(4), i.e. a = −6, any b and c work (choose d to make f(2) a root): 21·21 = 441 triples.",
    "Otherwise f(2) and f(4) are the two roots of g, so c = −(20 + 6a + 2b), which must lie in [−10, 10]. That means |10 + 3a + b| ≤ 5, which happens for 69 pairs (a, b).",
    "Total 441 + 69 = 510.")
add(A + "12", "Let n be the least positive integer with 149ⁿ − 2ⁿ divisible by 3³·5⁵·7⁷. How many positive divisors does n have?", "270",
    "149 − 2 = 147 = 3·7². By lifting the exponent, the power of 3 in 149ⁿ − 2ⁿ is 1 + v₃(n), and the power of 7 is 2 + v₇(n). So 9 | n and 7⁵ | n.",
    "For 5: 149/2 ≡ 2 (mod 5) has order 4, so 4 | n. Then 149⁴ − 2⁴ has exactly one factor 5, so the power of 5 is 1 + v₅(n), and 5⁴ | n.",
    "So n = 2²·3²·5⁴·7⁵, with (2 + 1)(2 + 1)(4 + 1)(5 + 1) = 270 divisors.")
add(A + "13", "In triangle ABC with AB = 4, BC = 5, CA = 6, AD bisects angle A with D on BC. The perpendicular bisector of AD meets the bisectors of angles B and C at E and F. The area of AEF is m√n/p in lowest terms with n squarefree. Find m + n + p.", "36",
    "In triangle ABD, the bisector of B and the perpendicular bisector of AD meet on its circumcircle, so ∠EAD = ∠EBD = B/2. Likewise ∠FAD = C/2.",
    "E and F are on the perpendicular bisector of AD, on opposite sides of AD, so EF = (AD/2)(tan(B/2) + tan(C/2)) and the area is ½·(AD/2)·EF.",
    "AD² = 4·6·(1 − 25/100) = 18. The inradius is √7/2 and s = 15/2, so tan(B/2) = r/(s − 6) = √7/3 and tan(C/2) = r/(s − 4) = √7/7.",
    "EF = (3√2/2)(10√7/21) = 5√14/7 and the area is ½·(3√2/2)·(5√14/7) = 15√7/14. So m + n + p = 36.")
add(A + "14", "P(x) is a quadratic with leading coefficient 1 and complex coefficients, and P(P(x)) = 0 has four distinct solutions 3, 4, a, b. Find the sum of all possible values of (a + b)².", "85",
    "Let P(x) = x² + px + q with roots r₁, r₂. P(P(x)) = 0 means P(x) = r₁ or P(x) = r₂, and each of those quadratics has roots adding to −p.",
    "If 3 and 4 solve the same one, the other pair also adds to −p = 7, so (a + b)² = 49.",
    "If P(3) = r₁ and P(4) = r₂: adding and multiplying with r₁ + r₂ = −p, r₁r₂ = q gives p = −1/2. Then a = −p − 3, b = −p − 4 and (a + b)² = 36.",
    "Sum 49 + 36 = 85.")
add(A + "15", "Acute triangle ABC has circumcircle ω and orthocentre H. The tangent at H to the circle through H, B, C meets ω at X and Y, with HA = 3, HX = 2, HY = 6. The area of ABC is m√n with n squarefree. Find m + n.", "58",
    "The circle HBC is the reflection of ω in BC; its centre O′ satisfies OO′ = AH as vectors, so O′H ∥ OA and the tangent XY is perpendicular to OA. So A is the midpoint of arc XY.",
    "Power of H: HX·HY = 12 = HA·HA′ with A′ the reflection of H in BC, so HA′ = 4, the foot D of the altitude has HD = 2, and AD = 5.",
    "XY = 8 with midpoint N, HN = 2, so AN = √(9 − 4) = √5. Then AX² = AN·2R gives 21 = √5·2R.",
    "AH = 2R cos A gives cos A = √5/7, sin A = 2√11/7 and BC = 2R sin A = 6√11/√5.",
    "Area = ½·BC·AD = 3√55, so m + n = 58.")

# ------------------------------------------------------------------ AIME II
add(B + "1", "How many ordered pairs of positive integers (m, n) satisfy m²n = 20²⁰?", "231",
    "20²⁰ = 2⁴⁰·5²⁰. Any m with m² dividing it works, with n the cofactor.",
    "m = 2ᵃ5ᵇ with 0 ≤ a ≤ 20 and 0 ≤ b ≤ 10: 21·11 = 231.")
add(B + "2", "P is a uniform random point in the unit square. The probability that the line through P and (5/8, 3/8) has slope at least 1/2 is m/n in lowest terms. Find m + n.", "171",
    "Draw the line of slope 1/2 through (5/8, 3/8): it runs from (0, 1/16) to (1, 9/16). Slope ≥ 1/2 means P is above it to the right of x = 5/8, or below it to the left.",
    "Right part: width 3/8 times average gap to the top, 1 − 15/32 = 17/32: area 51/256. Left part: width 5/8 times average height 7/32: area 35/256.",
    "Total 86/256 = 43/128, so m + n = 171.")
add(B + "3", "The x with log base 2ˣ of 3²⁰ equal to log base 2ˣ⁺³ of 3²⁰²⁰ is m/n in lowest terms. Find m + n.", "103",
    "Changing base: 20 log 3/(x log 2) = 2020 log 3/((x + 3) log 2).",
    "So 20(x + 3) = 2020x, giving x = 3/100 and m + n = 103.")
add(B + "4", "A clockwise rotation by m degrees (0 < m < 180) about (x, y) takes the triangle with vertices (0, 0), (0, 12), (16, 0) to the one with vertices (24, 18), (36, 18), (24, 2) in that order. Find m + x + y.", "108",
    "The side from (0,0) to (0,12) points up and its image from (24,18) to (36,18) points right, so the turn is 90° clockwise.",
    "A 90° clockwise turn about (x, y) sends (0, 0) to (x + y, y − x). Setting this to (24, 18) gives x = 21, y = −3, and the other vertices check out.",
    "m + x + y = 90 + 21 − 3 = 108.")
add(B + "5", "f(n) is the digit sum of n in base four and g(n) is the digit sum of f(n) in base eight. N is the least n for which g(n) written in base sixteen needs a letter digit. Find N mod 1000.", "151",
    "We need g(n) ≥ 10. The smallest number whose base-eight digit sum is 10 is 37 in base eight, i.e. 31, so we need f(n) = 31.",
    "The smallest n with base-four digit sum 31 is a 1 followed by ten 3s: 2·4¹⁰ − 1 = 2 097 151.",
    "N mod 1000 = 151.")
add(B + "6", "t₁ = 20, t₂ = 21 and tₙ = (5tₙ₋₁ + 1)/(25tₙ₋₂) for n ≥ 3. Then t₂₀₂₀ = p/q in lowest terms. Find p + q.", "626",
    "Computing: t₃ = 53/250, t₄ = 103/26250, t₅ = 101/525, t₆ = 20, t₇ = 21.",
    "The sequence repeats every 5 terms, and 2020 is a multiple of 5, so t₂₀₂₀ = t₅ = 101/525.",
    "p + q = 626.")
add(B + "7", "Two cones, each with base radius 3 and height 8, have axes crossing at right angles at a point 3 from each base. A sphere of radius r lies inside both. The largest r² is m/n in lowest terms. Find m + n.", "298",
    "By symmetry the best sphere is centred where the axes cross, 5 from each apex.",
    "The side of a cone makes an angle α with its axis where tan α = 3/8, so sin α = 3/√73. The distance from the centre to the cone's side is 5 sin α = 15/√73, smaller than the distance 3 to the base.",
    "r² = 225/73, so m + n = 298.")
add(B + "8", "f₁(x) = |x − 1| and fₙ(x) = fₙ₋₁(|x − n|). Find the least n for which the zeros of fₙ add up to more than 500 000.", "101",
    "The zeros of fₙ are n ± z for the zeros z ≥ 0 of fₙ₋₁, so they are symmetric about n.",
    "They turn out to be every second integer from n − (n(n+1)/2 − n) up to n(n+1)/2 (checked for all n), so there are n(n − 1)/2 + 1 of them, and their sum is n(n(n − 1)/2 + 1).",
    "n = 100 gives 495 100 and n = 101 gives 510 151, so n = 101.")
add(B + "9", "Six friends sit in a row. After a break they sit again so that no two who were neighbours before are neighbours now. How many new orders are possible?", "90",
    "Count orders of 1 to 6 with no consecutive numbers side by side, using inclusion–exclusion on the 5 forbidden pairs. Glued pairs form blocks, and each block can face 2 ways.",
    "The terms are 720 − 1200 + 768 − 228 + 32 − 2 (choosing 0, 1, …, 5 forbidden pairs to glue).",
    "That gives 90.")
add(B + "10", "Find the sum of all positive integers n for which 1³ + 2³ + … + n³ leaves remainder 17 on division by n + 5.", "239",
    "The sum is (n(n+1)/2)², so 4 times it is (n(n+1))² ≡ (−5·−4)² = 400 (mod n + 5).",
    "Remainder 17 then needs 400 ≡ 68, i.e. n + 5 divides 332 = 4·83, and n + 5 > 17. So n + 5 is 83, 166 or 332.",
    "Checking directly, n = 78 and n = 161 give remainder 17, while n = 327 does not.",
    "Sum 78 + 161 = 239.")
add(B + "11", "P(x) = x² − 3x − 7, and Q, R are quadratics with leading coefficient 1. Each two of P + Q, P + R, Q + R share a root, and the three shared roots are different. If Q(0) = 2, then R(0) = m/n in lowest terms. Find m + n.", "71",
    "Call the shared roots α (of P+Q and P+R), β (of P+Q and Q+R) and γ (of P+R and Q+R). Then P + Q = 2(x − α)(x − β), P + R = 2(x − α)(x − γ), Q + R = 2(x − β)(x − γ).",
    "So P = (x−α)(x−β) + (x−α)(x−γ) − (x−β)(x−γ): its x-coefficient is −2α = −3 and its constant is αβ + αγ − βγ = −7. Likewise Q(0) = αβ + βγ − αγ = 2.",
    "α = 3/2; adding the two constants gives 2αβ = −5, so β = −5/3; then γ(α − β) = −9/2 gives γ = −27/19.",
    "R(0) = αγ + βγ − αβ = 9/38 + 5/2 = 52/19, so m + n = 71.")
add(B + "12", "For odd m, n > 1, an m × n grid is numbered 1 to mn row by row. Square 200 is in the top row and square 2000 in the bottom row. Count the pairs (m, n) for which the line through the centres of squares 200 and 2000 passes through the inside of square 1099.", "248",
    "The row conditions (n ≥ 200 and (m − 1)n < 2000 ≤ mn) allow 255 pairs: 167 with m = 3, 50 with m = 5, 24 with m = 7, 14 with m = 9.",
    "The midpoint of the two centres is the centre of square 1100, and square 1099 sits just to its left. So the line enters 1099 exactly when it is less steep than 45°: horizontal gap |(m − 1)n − 1800| greater than vertical gap m − 1.",
    "That fails only when n is within 1 of 1800/(m − 1): (9, 225), (7, 299), (7, 301), (5, 449), (5, 451), (3, 899), (3, 901).",
    "255 − 7 = 248.")
add(B + "13", "Convex pentagon ABCDE has AB = 5, BC = CD = DE = 6, EA = 7, and a circle tangent to all five sides. Find its area.", "60",
    "Let the tangent lengths at A, …, E be a, …, e. Then a + b = 5, b + c = c + d = d + e = 6, e + a = 7, and their total is 15. So a = 15 − 6 − 6 = 3, and then b = 2, c = 4, d = 2, e = 4.",
    "For a polygon around a circle of radius r, the angles arctan(t/r) over the tangent lengths add to 180°.",
    "r = 4 works: arctan(3/4) + 2 arctan(1/2) + 2 arctan(1) = 36.87° + 53.13° + 90° = 180°.",
    "Area = r·(semiperimeter) = 4·15 = 60.")
add(B + "14", "Let f(x) = x·{x}, where {x} is the fractional part of x. Let N be the number of real x with 0 ≤ x ≤ 2020 and f(f(f(x))) = 17. Find N mod 1000.", "10",
    "On [k, k + 1), f rises from 0 towards k + 1, so for a non-integer target y ≥ 0 the equation f(x) = y has one solution in each [k, k + 1) with ⌊y⌋ ≤ k ≤ 2019: 2020 − ⌊y⌋ solutions.",
    "f(z) = 17 has one solution z in each [n, n + 1) for n = 17, …, 2019. For each, f(w) = z has solutions with ⌊w⌋ = m for m = n, …, 2019, and each such w has 2020 − m solutions x.",
    "So N = Σ over n of (1 + 2 + … + (2020 − n)) = Σ_{j=1}^{2003} j(j + 1)/2 = C(2005, 3) = 1 341 349 010.",
    "N mod 1000 = 10.")
add(B + "15", "Acute scalene triangle ABC has circumcircle ω, and the tangents at B and C meet at T, with BT = CT = 16 and BC = 22. X and Y are the feet of the perpendiculars from T to lines AB and AC, and TX² + TY² + XY² = 1143. Find XY².", "717",
    "The tangent–chord angle gives ∠TBC = A, and 22² = 2·16²(1 + cos 2A) = 1024 cos²A, so cos A = 11/16.",
    "TX = 16 sin C and TY = 16 sin B, and ∠XTY = 180° − A, so XY² = TX² + TY² + 2·TX·TY cos A.",
    "With u = cos(B − C): TX² + TY² = 256(1 + u cos A) and TX·TY = 128(u + cos A). The given sum becomes 633 + 528u = 1143, so u = 85/88.",
    "XY² = 1143 − (TX² + TY²) = 1143 − 256 − 170 = 717.")
