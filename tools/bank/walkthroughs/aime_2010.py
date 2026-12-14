"""AIME 2010 I and II: our own restatements and worked solutions.

28 of 30 problems (II8 and II11 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2010-Q", "OFF-AIMEII-2010-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Two different divisors of 2010² are picked at random. The probability that exactly one of them is a perfect square is m/n in lowest terms. Find m + n.", "107",
    "2010² = 2² · 3² · 5² · 67², so it has 3⁴ = 81 divisors, of which 2⁴ = 16 are squares (all exponents even).",
    "Pairs with exactly one square: 16 · 65 = 1040, out of C(81, 2) = 3240 pairs.",
    "1040/3240 = 26/81, so m + n = 107.")

add(A + "2", "Find the remainder when 9 × 99 × 999 × … × (the number made of 999 nines) is divided by 1000.", "109",
    "Every factor from 999 onwards is 1 less than a multiple of 1000, so it is ≡ −1 (mod 1000). There are 997 such factors.",
    "The product is ≡ 9 · 99 · (−1)⁹⁹⁷ = −891 (mod 1000).",
    "−891 ≡ 109.")

add(A + "3", "Suppose y = (3/4)x and x^y = y^x with x, y positive. Then x + y = r/s in lowest terms. Find r + s.", "529",
    "Take logs: y ln x = x ln y, so (3/4) ln x = ln(3x/4).",
    "That gives −(1/4) ln x = ln(3/4), so x = (4/3)⁴ = 256/81 and y = 64/27 = 192/81.",
    "x + y = 448/81, so r + s = 529.")

add(A + "4", "Jackie and Phil each flip the same three coins: two fair coins and one that lands heads with probability 4/7. The probability that they get the same number of heads is m/n in lowest terms. Find m + n.", "515",
    "The number of heads follows (1 + x)²(3 + 4x)/28 = (3 + 10x + 11x² + 4x³)/28, so 0 to 3 heads have chances 3/28, 10/28, 11/28, 4/28.",
    "The chance of a match is the sum of the squares: (9 + 100 + 121 + 16)/784 = 246/784 = 123/392.",
    "m + n = 515.")

add(A + "5", "Positive integers a > b > c > d satisfy a + b + c + d = 2010 and a² − b² + c² − d² = 2010. How many values can a take?", "501",
    "a² − b² + c² − d² = (a − b)(a + b) + (c − d)(c + d), and both differences are at least 1. It equals a + b + c + d only if a − b = 1 and c − d = 1.",
    "Then (2a − 1) + (2c − 1) = 2010, so a + c = 1006.",
    "b > c means a − 1 > 1006 − a, so a ≥ 504. d ≥ 1 means c ≥ 2, so a ≤ 1004.",
    "a runs from 504 to 1004: 501 values.")

add(A + "6", "A quadratic P(x) satisfies x² − 2x + 2 ≤ P(x) ≤ 2x² − 4x + 3 for all real x, and P(11) = 181. Find P(16).", "406",
    "The bounds are (x − 1)² + 1 and 2(x − 1)² + 1. Both equal 1 at x = 1, so P(1) = 1.",
    "P(x) − 1 is a quadratic that is at least (x − 1)² ≥ 0 and zero at x = 1, so it has a double root at 1: P(x) = k(x − 1)² + 1 with 1 ≤ k ≤ 2.",
    "P(11) = 100k + 1 = 181 gives k = 9/5.",
    "P(16) = (9/5) · 225 + 1 = 406.")

add(A + "7", "Call a triple (A, B, C) of subsets of {1, …, 7} minimally overlapping if each two of the sets share exactly one element and no element is in all three. Find the number of such ordered triples modulo 1000.", "760",
    "Pick the element shared by A and B, the one shared by B and C, and the one shared by C and A. They must be different: 7 · 6 · 5 = 210 ways.",
    "Each of the other 4 elements is in A only, B only, C only or none: 4⁴ = 256 ways.",
    "210 · 256 = 53760, which leaves 760.")

add(A + "8", "The region of points (x, y) with ⌊x⌋² + ⌊y⌋² = 25 fits inside a disc of radius r. The smallest possible r is √m/n with m squarefree. Find m + n.", "132",
    "The integer pairs with a² + b² = 25 are (±5, 0), (0, ±5), (±3, ±4), (±4, ±3), giving 12 unit squares [a, a + 1] × [b, b + 1].",
    "The region is symmetric about the point (1/2, 1/2), so the best centre is there.",
    "The farthest corners are like (5, 4) on the square [4, 5] × [3, 4], at distance √(4.5² + 3.5²) = √32.5. The squares on the axes reach only √30.5.",
    "r = √32.5 = √130/2, so m + n = 132.")

add(A + "9", "Let (a, b, c) be a real solution of x³ − xyz = 2, y³ − xyz = 6, z³ − xyz = 20. The greatest possible value of a³ + b³ + c³ is m/n in lowest terms. Find m + n.", "158",
    "Let p = abc. Then a³ = p + 2, b³ = p + 6, c³ = p + 20.",
    "Multiplying: p³ = (p + 2)(p + 6)(p + 20) = p³ + 28p² + 172p + 240, so 7p² + 43p + 60 = 0 and p = −15/7 or −4.",
    "a³ + b³ + c³ = 3p + 28, largest at p = −15/7: 28 − 45/7 = 151/7.",
    "m + n = 158.")

add(A + "10", "In how many ways can 2010 be written as a₃·1000 + a₂·100 + a₁·10 + a₀ with integers 0 ≤ aᵢ ≤ 99?", "202",
    "Pick a₃ and a₁ first. The rest, 2010 − 1000a₃ − 10a₁, ends in 0 and must equal 100a₂ + a₀.",
    "That has exactly one solution: a₀ is its last two digits and a₂ the rest, which is at most 20.",
    "So count pairs with 10a₁ ≤ 2010 − 1000a₃: a₃ = 0 gives 100, a₃ = 1 gives 100, a₃ = 2 gives 2.",
    "N = 202.")

add(A + "11", "Region R is the set of points with |8 − x| + y ≤ 10 and 3y − x ≥ 15. Spinning R around the line 3y − x = 15 makes a solid of volume mπ/(n√p) with m, n coprime and p squarefree. Find m + n + p.", "365",
    "R is a triangle. The line 3y = x + 15 meets y = x + 2 at (9/2, 13/2) and y = 18 − x at (39/4, 33/4); the third corner is (8, 10).",
    "Two corners lie on the axis, so the solid is two cones sharing a base. The base radius is the distance from (8, 10) to the axis: |30 − 8 − 15|/√10 = 7/√10.",
    "The two heights add to the length of the segment on the axis: √((21/4)² + (7/4)²) = 7√10/4.",
    "Volume = (1/3)π · (49/10) · (7√10/4) = 343π/(12√10).",
    "m + n + p = 343 + 12 + 10 = 365.")

add(A + "12", "For m ≥ 3 let S = {3, 4, …, m}. Find the smallest m such that every split of S into two parts puts some a, b, c (not necessarily different) with ab = c into the same part.", "243",
    "Look at 3, 9, 27, 81, 243. Say 3 is in part A. Then 9 = 3·3 must be in B, so 81 = 9·9 is in A, so 27 is in B (else 3·27 = 81 in A).",
    "Now 243 = 9 · 27 cannot be in B and 243 = 3 · 81 cannot be in A. So m = 243 forces a product triple.",
    "For m = 242, take A = {3, …, 8} ∪ {81, …, 242} and B = {9, …, 80}.",
    "In A, products of small numbers are 9 to 64 (in B), and anything bigger is at least 243. In B, every product is at least 81 (in A). So m = 242 fails, and the answer is 243.")

add(A + "13", "Rectangle ABCD and a semicircle on diameter AB lie on opposite sides of AB, together bounding a region R. A line meets the semicircle at N, segment AB at U and segment CD at T, and splits R into two parts with areas in ratio 1 : 2. If AU = 84, AN = 126 and UB = 168, then DA = m√n with n squarefree. Find m + n.", "69",
    "AB = 252, so the radius is 126 = AN, which makes triangle AON equilateral. Put A = (0, 0), B = (252, 0), N = (63, 63√3), U = (84, 0) and the rectangle below, with height h.",
    "Above AB, the part on A's side is the 60° circular segment on AN plus triangle ANU: (2646π − 3969√3) + 2646√3 = 2646π − 1323√3.",
    "Line NU reaches y = −h at x = 84 + h/(3√3), so the rectangle part on A's side is a trapezoid of area 84h + h²/(6√3).",
    "The whole region has area 7938π + 252h, and a third of it is 2646π + 84h. Setting the A-side area equal to that gives h²/(6√3) = 1323√3, so h² = 23814.",
    "h = 63√6, so m + n = 69.")

add(A + "14", "For each positive integer n let f(n) be the sum of ⌊log₁₀(kn)⌋ over k = 1 to 100. Find the largest n with f(n) ≤ 300.", "109",
    "⌊log₁₀(kn)⌋ is one less than the number of digits of kn, so f grows with n.",
    "n = 109: k = 1 to 9 give at most 981 (value 2 each, 18 total); k = 10 to 91 give four-digit numbers (3 each, 246); k = 92 to 100 give five digits (4 each, 36). Total 300.",
    "n = 110: k = 1 to 9 still give 18, but now k = 91 to 100 reach five digits: 18 + 81 · 3 + 10 · 4 = 301.",
    "So the largest n is 109.")

add(A + "15", "Triangle ABC has AB = 12, BC = 13, AC = 15. Point M on AC makes the inscribed circles of triangles ABM and BCM equal in size. Then AM/CM = p/q in lowest terms. Find p + q.", "45",
    "Let AM = x and BM = d. The two triangles share the height from B, so their areas are in ratio x : (15 − x). Equal inradius means area/semi-perimeter is equal, giving x/(12 + d + x) = (15 − x)/(28 + d − x).",
    "This simplifies to x = 15(12 + d)/(25 + 2d).",
    "Stewart's theorem on cevian BM gives 15d² = 2160 − 200x + 15x².",
    "d = 10 and x = 22/3 satisfy both. As M moves from A to C one inradius grows and the other shrinks, so this is the only solution.",
    "AM/CM = (22/3)/(23/3) = 22/23, so p + q = 45.")

add(B + "1", "Let N be the largest multiple of 36 whose digits are all even and all different. Find N mod 1000.", "640",
    "Even digits are 0, 2, 4, 6, 8. N must be divisible by 9, so its digit sum is a multiple of 9.",
    "All five add to 20, which fails. Dropping 2 leaves 0, 4, 6, 8 with sum 18, the only choice that works with four digits.",
    "The largest arrangement ending in a multiple of 4 is 8640.",
    "8640 mod 1000 = 640.")

add(B + "2", "A point P is chosen at random inside a unit square. Let d(P) be its distance to the nearest side. The probability that 1/5 ≤ d(P) ≤ 1/3 is m/n in lowest terms. Find m + n.", "281",
    "d(P) ≥ 1/5 means P is in the central square of side 3/5, area 9/25.",
    "d(P) > 1/3 means P is in the central square of side 1/3, area 1/9.",
    "The probability is 9/25 − 1/9 = 56/225, so m + n = 281.")

add(B + "3", "Let K be the product of all differences b − a for integers 1 ≤ a < b ≤ 20. Find the largest n with 2ⁿ dividing K.", "150",
    "The difference d appears 20 − d times, so K = 1¹⁹ · 2¹⁸ · 3¹⁷ · … · 19¹.",
    "Add (20 − d) times the power of 2 in d over even d: 18·1 + 16·2 + 14·1 + 12·3 + 10·1 + 8·2 + 6·1 + 4·4 + 2·1.",
    "That is 18 + 32 + 14 + 36 + 10 + 16 + 6 + 16 + 2 = 150.")

add(B + "4", "An airport has 12 gates in a row, 100 feet apart. Dave's gate is chosen at random, then changed to a different random gate. The probability that he walks 400 feet or less is m/n in lowest terms. Find m + n.", "52",
    "There are 12 · 11 = 132 ordered pairs of different gates.",
    "Gates d apart form 2(12 − d) ordered pairs. For d = 1 to 4 that is 2(11 + 10 + 9 + 8) = 76.",
    "76/132 = 19/33, so m + n = 52.")

add(B + "5", "Positive numbers x, y, z have xyz = 10⁸¹ and (log x)(log yz) + (log y)(log z) = 468, with logs base 10. Find √((log x)² + (log y)² + (log z)²).", "75",
    "Let a, b, c be the three logs. Then a + b + c = 81 and ab + ac + bc = 468.",
    "a² + b² + c² = 81² − 2 · 468 = 6561 − 936 = 5625.",
    "The square root is 75.")

add(B + "6", "Find the smallest positive integer n such that x⁴ − nx + 63 factors into two nonconstant polynomials with integer coefficients.", "8",
    "A linear factor means an integer root r dividing 63, with n = (r⁴ + 63)/r; the smallest positive value this gives is 48 (at r = 3).",
    "A product of quadratics must look like (x² + ax + b)(x² − ax + c), with bc = 63, b + c = a² and n = a(b − c) up to sign.",
    "b + c must be a square: 1 + 63 = 64 or 7 + 9 = 16. The pair 7, 9 with a = 4 gives n = 4 · 2 = 8.",
    "So the smallest n is 8.")

add(B + "7", "P(z) = z³ + az² + bz + c has real coefficients, and for some complex w its roots are w + 3i, w + 9i and 2w − 4. Find |a + b + c|.", "136",
    "The roots add to 4w − 4 + 12i, which must be real, so w = x − 3i for real x.",
    "The roots are x, x + 6i and 2x − 4 − 6i. The two non-real ones must be conjugates, so 2x − 4 = x and x = 4.",
    "P(z) = (z − 4)((z − 4)² + 36), so P(1) = (−3)(45) = −135.",
    "a + b + c = P(1) − 1 = −136, so |a + b + c| = 136.")

add(B + "9", "In regular hexagon ABCDEF, G, H, I, J, K, L are the midpoints of AB, BC, CD, DE, EF, FA. The segments AH, BI, CJ, DK, EL, FG bound a smaller regular hexagon. Its area as a fraction of ABCDEF's is m/n in lowest terms. Find m + n.", "11",
    "Use side 2 with centre O = (0, 0), A = (2, 0), B = (1, √3), C = (−1, √3), so H = (0, √3).",
    "The small hexagon's sides lie on lines like AH, so its apothem is the distance from O to AH. Triangle OAH has area √3 and AH = √7, so that distance is 2√3/√7.",
    "The big hexagon's apothem is √3, so the ratio of sizes is 2/√7 and the ratio of areas is 4/7.",
    "m + n = 11.")

add(B + "10", "How many quadratics f(x) with integer coefficients and integer roots have f(0) = 2010?", "163",
    "Write f(x) = a(x − r)(x − s); then f(0) = a·r·s = 2010 = 2 · 3 · 5 · 67.",
    "Ordered triples of positive factors: each prime goes to one of 3 places, 3⁴ = 81. Signs with positive product: 4 patterns. So 324 ordered triples (a, r, s).",
    "Swapping r and s gives the same quadratic. r = s only when r = s = ±1, which happens in 2 triples.",
    "Distinct quadratics: (324 − 2)/2 + 2 = 163.")

add(B + "12", "Two different isosceles triangles with integer sides have the same perimeter and the same area, and their bases are in ratio 8 : 7. Find the smallest possible common perimeter.", "676",
    "Let the bases be 16k and 14k with legs a and c. Equal perimeters give c = a + k.",
    "Equal areas: 8k√(a² − 64k²) = 7k√((a + k)² − 49k²), which simplifies to 15a² − 98ak − 1744k² = 0.",
    "So a = (98 + 338)k/30 = 218k/15. For integers take k = 15: legs 218 and 233, bases 240 and 210.",
    "Perimeter 2 · 218 + 240 = 676.")

add(B + "13", "Cards numbered 1 to 52 are dealt one each to Alex, Blair, Corey and Dylan. The two lower cards form one team and the two higher cards the other. Let p(a) be the probability that Alex and Dylan are on the same team, given that they hold cards a and a + 9 between them. The smallest p(a) that is at least 1/2 is m/n in lowest terms. Find m + n.", "263",
    "Alex and Dylan team up when Blair's and Corey's cards are both below a or both above a + 9. So p(a) = [C(a − 1, 2) + C(43 − a, 2)]/C(50, 2).",
    "p(a) ≥ 1/2 means 2a² − 88a + 583 ≥ 0, which holds for a ≤ 8 or a ≥ 36.",
    "p(a) is smallest at the edges of these ranges, and p(8) = p(36) = (21 + 595)/1225 = 88/175.",
    "m + n = 263.")

add(B + "14", "Triangle ABC has a right angle at C, angle A less than 45° and AB = 4. Point P on AB has CP = 1 and ∠APC = 2∠ACP. Then AP/BP = p + q√r with r squarefree. Find p + q + r.", "7",
    "Let O be the midpoint of AB, the circumcentre, with radius 2. Extend CP to meet the circle again at D. Let ∠ACP = θ.",
    "The inscribed angle ACD = θ gives ∠AOD = 2θ, so ∠DOP = 180° − 2θ. Also ∠OPD = 180° − ∠APC = 180° − 2θ.",
    "So triangle OPD is isosceles and PD = OD = 2.",
    "Power of P: PA · PB = PC · PD = 2, and PA + PB = 4. So PA, PB = 2 ± √2.",
    "AP/BP = (2 + √2)/(2 − √2) = 3 + 2√2, so p + q + r = 7.")

add(B + "15", "Triangle ABC has AC = 13, BC = 14, AB = 15. On AC, M is the midpoint and D is where the bisector of angle B lands. On AB, N is the midpoint and E is where the bisector of angle C lands. The circles through A, M, N and through A, D, E meet again at P, and ray AP meets BC at Q. Then BQ/CQ = m/n in lowest terms. Find m − n.", "218",
    "P is the centre of the spiral similarity taking segment NE (on AB) to segment MD (on AC), so PN/PM = NE/MD.",
    "In circle AMN, chords PN and PM face the angles PAN and PAM, so sin∠BAP/sin∠CAP = PN/PM = NE/MD.",
    "AE = 15 · 13/27 = 65/9, so NE = 15/2 − 65/9 = 5/18. AD = 13 · 15/29 = 195/29, so MD = 195/29 − 13/2 = 13/58. Ratio 145/117.",
    "BQ/CQ = (AB · sin∠BAQ)/(AC · sin∠CAQ) = (15/13)(145/117) = 725/507.",
    "m − n = 725 − 507 = 218.")
