"""AIME 1995: our own restatements and worked solutions.

14 of 15 problems (problem 7 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A = "OFF-AIME-1995-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Square S₁ has side 1, and each next square has half the side of the one before. Two adjacent sides of Sᵢ are the perpendicular bisectors of two adjacent sides of Sᵢ₊₁, and the other two sides of Sᵢ₊₁ do the same for Sᵢ₊₂, so the squares form a chain. The area covered by S₁ to S₅ together is m/n in lowest terms. Find m − n.", "255",
    "Because Sᵢ's sides bisect two sides of Sᵢ₊₁, the centre of Sᵢ₊₁ sits on a corner of Sᵢ, so exactly a quarter of Sᵢ₊₁ lies inside Sᵢ.",
    "Sᵢ₊₂ hangs off the far corner of Sᵢ₊₁, so it never reaches back into Sᵢ. Each new square adds three quarters of its own area.",
    "Total: 1 + (3/4)(1/4 + 1/16 + 1/64 + 1/256) = 1 + (3/4)(85/256) = 1279/1024.",
    "m − n = 1279 − 1024 = 255.")

add(A + "2", "Find the last three digits of the product of the positive roots of √1995 · x^(log₁₉₉₅ x) = x².", "25",
    "Take log base 1995 and write y = log₁₉₉₅ x: 1/2 + y² = 2y, so y² − 2y + 1/2 = 0.",
    "The discriminant 4 − 2 is positive, so there are two real y, whose sum is 2.",
    "The product of the x values is 1995^(y₁ + y₂) = 1995² = 3,980,025, which ends in 025.")

add(A + "3", "A walker starts at (0, 0) and takes unit steps left, right, up or down, each with chance 1/4. The chance it reaches (2, 2) within six steps is m/n in lowest terms. Find m + n.", "67",
    "Each step changes x + y by ±1, so (2, 2) can only be reached on step 4 or step 6.",
    "Step 4: the steps are R, R, U, U in some order, 6 of the 4⁴ = 256 walks, chance 6/256.",
    "Step 6 for the first time: the moves are R, R, U, U plus a cancelling pair. With an extra R and L there are 6!/(3!·2!) = 60 orders, and 60 more with an extra U and D. Those that were already at (2, 2) after step 4 number 6 · 4 = 24 (then any back-and-forth pair). That leaves 96 out of 4⁶ = 4096.",
    "p = 96/4096 + 96/4096 = 3/64, so m + n = 67.")

add(A + "4", "Circles of radius 3 and 6 touch each other on the outside and both touch the inside of a circle of radius 9. A chord of the big circle is a common outer tangent of the two small circles. Find the square of the chord's length.", "224",
    "The small centres lie on one diameter: the radius 3 centre is 6 from the big centre O, the radius 6 centre is 3 from O on the other side, 9 apart.",
    "The distances from the two small centres to the tangent line are 3 and 6. O divides the segment between them in the ratio 6 : 3, so its distance to the line is the weighted average (3 · 3 + 6 · 6)/9 = 5.",
    "Half the chord is √(9² − 5²) = √56, so the chord squared is 4 · 56 = 224.")

add(A + "5", "x⁴ + ax³ + bx² + cx + d = 0 has real coefficients and four non-real roots. Two of the roots multiply to 13 + i, and the other two add to 3 + 4i. Find b.", "51",
    "Non-real roots of a real polynomial come in conjugate pairs. The pair with product 13 + i is not a conjugate pair (that product would be real), so call them z, w; the others are z̄, w̄.",
    "So z̄ + w̄ = 3 + 4i, giving z + w = 3 − 4i, and z̄w̄ = 13 − i.",
    "b is the sum of products of pairs: zw + z̄w̄ + (z + w)(z̄ + w̄) = 26 + |3 − 4i|² = 26 + 25 = 51.")

add(A + "6", "Let n = 2³¹ · 3¹⁹. How many positive divisors of n² are smaller than n but do not divide n?", "589",
    "n² = 2⁶²3³⁸ has 63 · 39 = 2457 divisors. They pair up as d and n²/d, with n paired with itself, so (2457 − 1)/2 = 1228 are below n.",
    "Every divisor of n other than n itself is below n: 32 · 20 − 1 = 639 of them.",
    "1228 − 639 = 589.")

add(A + "8", "For how many ordered pairs of positive integers (x, y) with y < x ≤ 100 are both x/y and (x + 1)/(y + 1) integers?", "85",
    "Write x = ky. Then x + 1 = k(y + 1) − (k − 1), so y + 1 must divide k − 1: k = 1 + m(y + 1) with m ≥ 1 (since x > y).",
    "Then x = y + m·y(y + 1) ≤ 100, so m can be 1 up to ⌊(100 − y)/(y(y + 1))⌋.",
    "For y = 1, 2, …, 9 this gives 49, 16, 8, 4, 3, 2, 1, 1, 1; for y ≥ 10 it gives 0.",
    "Total 85.")

add(A + "9", "Triangle ABC has AB = AC and altitude AM = 11. A point D on AM has AD = 10 and angle BDC three times angle BAC. The perimeter is a + √b with integers a, b. Find a + b.", "616",
    "Let BM = x and angle BAM = α. Then angle BDM = 3α, with tan α = x/11 and tan 3α = x/1 (DM = 1).",
    "So tan 3α = 11 tan α. With t = tan α: (3t − t³)/(1 − 3t²) = 11t, giving 3 − t² = 11 − 33t², so t² = 1/4 and t = 1/2.",
    "Then x = 11/2, BC = 11 and AB = √(121 + 121/4) = (11/2)√5.",
    "Perimeter 11 + 11√5 = 11 + √605, so a + b = 616.")

add(A + "10", "What is the largest positive integer that cannot be written as a positive multiple of 42 plus a positive composite number?", "215",
    "If n cannot be written that way, every number n − 42, n − 84, … that is still positive must be 1 or prime.",
    "42 leaves remainder 2 on division by 5, so among n − 42j for j = 1 to 5 one is a multiple of 5. Being prime, it must be 5 itself, so n ≤ 5 + 42 · 5 = 215.",
    "215 works: 173, 131, 89, 47 and 5 are all prime.")

add(A + "11", "A box has integer sides a ≤ b ≤ c with b = 1995. A plane parallel to one face cuts it into two boxes of nonzero volume, one similar to the original. How many triples (a, b, c) allow this?", "40",
    "The cut must shorten the longest side c to some c′. The small box (c′, a, b) is similar to (a, b, c), so c′/a = a/b = b/c, which needs a < b and ac = b².",
    "So a is a divisor of 1995² = 3²5²7²19² below 1995, and c = 1995²/a.",
    "1995² has 81 divisors; excluding 1995 and halving: 40.")

add(A + "12", "Pyramid OABCD has a square base ABCD and equal edges OA, OB, OC, OD, with angle AOB = 45°. The dihedral angle θ between faces OAB and OBC has cos θ = m + √n with integers m, n. Find m + n.", "5",
    "Take OA = 1, so AB² = 2 − √2 and AC² = 2AB² = 4 − 2√2.",
    "Drop perpendiculars from A and from C to the edge OB. By symmetry they meet OB at the same point E, each of length sin 45° = √2/2.",
    "θ is angle AEC: cos θ = (1/2 + 1/2 − (4 − 2√2))/(2 · 1/2) = −3 + 2√2 = −3 + √8.",
    "m + n = −3 + 8 = 5.")

add(A + "13", "Let f(n) be the integer nearest the fourth root of n. Find the sum of 1/f(k) for k = 1 to 1995.", "400",
    "f(k) = m exactly when (m − 1/2)⁴ < k < (m + 1/2)⁴.",
    "The cut-offs 1.5⁴, 2.5⁴, …, 6.5⁴ are just above 5, 39, 150, 410, 915, 1785, so the counts are 5, 34, 111, 260, 505, 870 for m = 1 to 6, and 210 for m = 7 up to 1995.",
    "Sum: 5 + 17 + 37 + 65 + 101 + 145 + 30 = 400.")

add(A + "14", "Two chords of length 78 in a circle of radius 42 cross at a point 18 from the centre. Of the four regions, two are bordered by chord pieces of unequal length, and each has area mπ − n√d with d squarefree. Find m + n + d.", "378",
    "Each chord is √(42² − 39²) = 9√3 from the centre O. The crossing point P is √(18² − 243) = 9 from each chord's midpoint, so it cuts each chord into pieces 48 and 30.",
    "The angle between OP and each chord has sine 9√3/18, so it is 60°, and the chords meet at 60° and 120°.",
    "In the region with pieces PA = 30 and PB = 48 meeting at 60°: AB² = 900 + 2304 − 1440 = 1764, so AB = 42 and arc AB spans 60°.",
    "Area = triangle PAB + segment over AB = 360√3 + (294π − 441√3) = 294π − 81√3.",
    "m + n + d = 294 + 81 + 3 = 378.")

add(A + "15", "A fair coin is flipped again and again. The chance of seeing 5 heads in a row before 2 tails in a row is m/n in lowest terms. Find m + n.", "37",
    "Let h be the chance of winning just after a head starts a run, and t the chance just after a single tail.",
    "After a tail the next flip must be heads: t = h/2.",
    "After the first head, either the next 4 flips are heads (chance 1/16) or a tail comes first: h = 1/16 + (15/16)t = 1/16 + (15/32)h, so h = 2/17 and t = 1/17.",
    "From the start: p = h/2 + t/2 = 1/17 + 1/34 = 3/34, so m + n = 37.")
