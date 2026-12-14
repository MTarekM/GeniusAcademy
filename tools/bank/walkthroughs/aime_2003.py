"""AIME 2003 I and II: our own restatements and worked solutions.

28 of 30 problems (I1 and II15 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2003-Q", "OFF-AIMEII-2003-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "2", "Circles centred at one point have radii 1, 2, …, 100. The disc of radius 1 is red and the rings between consecutive circles alternate green, red, green, … outward. The green area over the area of the largest disc is m/n in lowest terms. Find m + n.", "301",
    "The ring between radii k − 1 and k has area π(2k − 1). It is green exactly when k is even.",
    "Green area: π Σ (2k − 1) over k = 2, 4, …, 100, which is π(2 · 2550 − 50) = 5050π.",
    "Ratio 5050/10000 = 101/200, so m + n = 301.")

add(A + "3", "For every two-element subset of {8, 5, 1, 13, 34, 3, 21, 2}, write down the larger element. Find the sum of everything written.", "484",
    "Sort: 1, 2, 3, 5, 8, 13, 21, 34. The k-th smallest is the larger element in k − 1 pairs.",
    "Sum = 2·1 + 3·2 + 5·3 + 8·4 + 13·5 + 21·6 + 34·7 = 2 + 6 + 15 + 32 + 65 + 126 + 238 = 484.")

add(A + "4", "log₁₀ sin x + log₁₀ cos x = −1 and log₁₀(sin x + cos x) = (log₁₀ n − 1)/2. Find n.", "12",
    "The first equation says sin x cos x = 1/10.",
    "(sin x + cos x)² = 1 + 2 sin x cos x = 12/10.",
    "So log₁₀(sin x + cos x) = (log₁₀ 12 − 1)/2, and n = 12.")

add(A + "5", "Take all points inside or within 1 unit of a 3 × 4 × 5 box. Its volume is (m + nπ)/p with n and p coprime. Find m + n + p.", "505",
    "The box itself: 60. Slabs of thickness 1 on the six faces: 2(12 + 15 + 20) = 94.",
    "Quarter cylinders of radius 1 along the 12 edges, total length 4(3 + 4 + 5) = 48: volume 48 · π/4 = 12π.",
    "Eighth balls at the 8 corners make one whole ball: 4π/3.",
    "Total 154 + 40π/3 = (462 + 40π)/3, so m + n + p = 505.")

add(A + "6", "Add up the areas of all triangles whose corners are corners of a unit cube. The total is m + √n + √p. Find m + n + p.", "348",
    "There are C(8, 3) = 56 triangles of three kinds.",
    "24 lie in a face, with legs 1 and 1: area 1/2 each, 12 in all.",
    "24 have sides 1, √2, √3 (a right angle between the 1 and the √2): area √2/2 each, 12√2 = √288 in all.",
    "8 are equilateral with side √2: area √3/2 each, 4√3 = √48 in all.",
    "12 + 288 + 48 = 348.")

add(A + "7", "B is on segment AC with AB = 9 and BC = 21. D is off the line with AD = CD, and AD and BD are whole numbers. Add up all possible perimeters of triangle ACD.", "380",
    "D lies on the perpendicular bisector of AC, which crosses AC at its midpoint, 15 from A and 6 from B. Let h be D's distance to AC.",
    "AD² = 225 + h² and BD² = 36 + h², so (AD − BD)(AD + BD) = 189.",
    "Factor pairs 1·189, 3·63, 7·27, 9·21 give AD = 95, 33, 17, 15. AD = 15 makes h = 0, so it's out.",
    "Perimeters 2AD + 30: 220 + 96 + 64 = 380.")

add(A + "8", "Four increasing positive integers: the first three are arithmetic, the last three geometric, and the last minus the first is 30. Find their sum.", "129",
    "Write them a, a + d, a + 2d, a + 30. Geometric: (a + 2d)² = (a + d)(a + 30), which simplifies to a(3d − 30) = 30d − 4d².",
    "So a = d(30 − 4d)/(3d − 30). This is positive only for 7.5 < d < 10, so d = 8 or 9.",
    "d = 8 gives a = 8/3. d = 9 gives a = 18: the terms 18, 27, 36, 48.",
    "Sum 129.")

add(A + "9", "A four-digit number is balanced if its first two digits add to the same as its last two. How many balanced numbers are there?", "615",
    "For each sum s, count first pairs (first digit 1 to 9) with sum s and last pairs (digits 0 to 9) with sum s, and multiply.",
    "For s = 1 to 9 there are s first pairs and s + 1 last pairs: Σ s(s + 1) = 330.",
    "For s = 10 to 18 there are 19 − s of each: Σ (19 − s)² = 81 + 64 + ⋯ + 1 = 285.",
    "Total 615.")

add(A + "10", "Triangle ABC has AC = BC and angle C = 106°. Point M inside has angle MAC = 7° and angle MCA = 23°. Find angle CMB in degrees.", "83",
    "Base angles are 37°, so angle MAB = 30° and angle MCB = 83°. Let angle CBM = x, so angle MBA = 37° − x.",
    "Trig Ceva: sin 7° · sin 83° · sin(37° − x) = sin 30° · sin 23° · sin x.",
    "Since sin 7° sin 83° = sin 7° cos 7° = (1/2) sin 14°, x = 14° makes both sides (1/2) sin 14° sin 23°, and the left side falls while the right rises, so x = 14°.",
    "Angle CMB = 180° − 83° − 14° = 83°.")

add(A + "11", "An angle x is chosen at random with 0° < x < 90°. Let p be the chance that sin²x, cos²x and sin x cos x are not the sides of a triangle. p = d/n where d is the number of degrees in arctan m, with m + n < 1000. Find m + n.", "92",
    "sin x cos x ≤ 1/2 < 1 = sin²x + cos²x, so the only ways to fail are cos²x ≥ sin²x + sin x cos x or the same with sin and cos swapped.",
    "The first is cos 2x ≥ (1/2) sin 2x, that is tan 2x ≤ 2, so x ≤ (1/2) arctan 2. The second is the mirror image near 90°.",
    "p = arctan 2 (in degrees)/90, so m = 2, n = 90 and m + n = 92.")

add(A + "12", "Convex quadrilateral ABCD has angle A = angle C, AB = CD = 180, AD ≠ BC and perimeter 640. Find ⌊1000 cos A⌋.", "777",
    "The law of cosines for BD in triangles ABD and CDB: 180² + AD² − 360·AD cos A = 180² + BC² − 360·BC cos A.",
    "AD² − BC² = 360 cos A (AD − BC), and AD ≠ BC, so AD + BC = 360 cos A.",
    "AD + BC = 640 − 360 = 280, so cos A = 7/9 and 1000 cos A = 777.7…, floor 777.")

add(A + "13", "Let N be the number of positive integers up to 2003 whose binary form has more 1s than 0s. Find N mod 1000.", "155",
    "Count up to 2047 = 11111111111₂ first. For an L-digit binary number the first digit is 1; choose which of the other L − 1 digits are 1 so that 1s outnumber 0s.",
    "Adding C(L − 1, k) over the allowed k for L = 1 to 11 gives 1199.",
    "2003 = 11111010011₂. Every number from 2004 to 2047 starts with five 1s and has more 1s than 0s: that's 44 numbers.",
    "N = 1199 − 44 = 1155, which leaves 155.")

add(A + "14", "A fraction m/n in lowest terms, with m < n, has the digits 2, 5, 1 in a row somewhere in its decimal. Find the smallest possible n.", "127",
    "If 251 appears, some remainder r/n of the long division satisfies 0.251 ≤ r/n < 0.252.",
    "That means 251n ≤ 1000r < 252n, so 4r − n ≥ 0.004n > 0. As a whole number, 4r − n ≥ 1, while 4r − n < 0.008n. Together n > 125.",
    "n = 126: 0.251n = 31.63 and 0.252n = 31.75, no whole r between.",
    "n = 127: r = 32 works, and 32/127 = 0.25196…. So n = 127.")

add(A + "15", "Triangle ABC has AB = 360, BC = 507, CA = 780. M is the midpoint of CA and D is on CA with BD bisecting angle B. F is on BC with DF ⊥ BD, and DF meets BM at E. DE : EF = m/n in lowest terms. Find m + n.", "289",
    "Extend FD to meet line BA at G. BD bisects angle GBF and is perpendicular to GF, so BG = BF and D is the midpoint of GF.",
    "With B as origin and vectors a = BA, c = BC: D = (507a + 360c)/867 by the angle bisector ratio, and D = (G + F)/2. Matching gives G = (1014/867)a and F = (720/867)c.",
    "A point (1 − s)G + sF lies on BM when its a and c parts are equal: 1014(1 − s) = 720s, so s = 1014/1734. D is s = 867/1734.",
    "DE : EF = (1014 − 867) : (1734 − 1014) = 147 : 720 = 49 : 240, so m + n = 289.")

add(B + "1", "Three positive integers have product 6 times their sum, and one is the sum of the other two. Add up all possible values of the product.", "336",
    "Say c = a + b. Then abc = 6 · 2c, so ab = 12.",
    "(a, b) = (1, 12), (2, 6), (3, 4) give c = 13, 8, 7 and products 156, 96, 84.",
    "Total 336.")

add(B + "2", "N is the largest multiple of 8 whose digits are all different. Find N mod 1000.", "120",
    "To be largest, N uses all ten digits with 9876543 in front and 0, 1, 2 in the last three places.",
    "8 divides N exactly when it divides the last three digits. Of 210, 201, 120, 102, 021, 012, the largest multiple of 8 is 120.",
    "So N = 9876543120 and the remainder is 120.")

add(B + "3", "A word uses only A, B, C, and A is never directly followed by B, B never by C, and C never by A. How many such 7-letter words are there?", "192",
    "The first letter can be anything: 3 ways.",
    "Each later letter can be anything except the one forbidden after the previous letter: 2 ways each.",
    "3 · 2⁶ = 192.")

add(B + "4", "The centres of the four faces of a regular tetrahedron form a smaller tetrahedron. Its volume over the original's is m/n in lowest terms. Find m + n.", "28",
    "Each face centre is the average of three vertices. The centre opposite vertex V is (S − V)/3, where S is the sum of all four vertices.",
    "So the small tetrahedron is the big one under the map V → S/3 − V/3, a scaling by −1/3.",
    "Volume ratio 1/27, so m + n = 28.")

add(B + "5", "A log is a cylinder of diameter 12. A wedge is cut with two flat cuts all the way through: one perpendicular to the axis, the other at 45° to it, with the two cut lines meeting the log at exactly one point. The wedge's volume is nπ. Find n.", "216",
    "The cut lines meet in a line tangent to the log. Above the flat cut, the slanted cut rises from 0 at that tangent point to 12 at the far side.",
    "Copying the wedge and turning it over fills a cylinder of radius 6 and height 12.",
    "So the wedge is half of 36π · 12 = 432π, which is 216π.")

add(B + "6", "Triangle ABC has sides 13, 14, 15 and centroid G. A′B′C′ is ABC turned 180° about G. Find the area of the union of the two triangles.", "112",
    "Area of ABC: 84. The turned copy cuts off a small triangle at each corner of ABC, similar with ratio 1/3, so area 84/9 each.",
    "The overlap is a hexagon of area 84 − 3 · 84/9 = 56.",
    "Union = 84 + 84 − 56 = 112.")

add(B + "7", "Rhombus ABCD has the circle through A, B, D of radius 12.5 and the circle through A, C, D of radius 25. Find the area of the rhombus.", "400",
    "Let the side be s. Triangle ABD is isosceles with apex A, and its height from A is AC/2. For such a triangle R = s²/(2 · height), so 12.5 = s²/AC. Likewise 25 = s²/BD.",
    "So AC = 2BD. Also s² = (AC/2)² + (BD/2)² = 5BD²/4.",
    "25 · BD = 5BD²/4 gives BD = 20 and AC = 40.",
    "Area = 20 · 40/2 = 400.")

add(B + "8", "A sequence 1440, 1716, 1848, … is formed by multiplying matching terms of two arithmetic sequences. Find its eighth term.", "348",
    "A product of two linear expressions in n is quadratic, so second differences are constant.",
    "Differences 276 and 132 give a second difference of −144. So term n = 1440 + 276(n − 1) − 72(n − 1)(n − 2).",
    "n = 8: 1440 + 1932 − 3024 = 348.")

add(B + "9", "P(x) = x⁶ − x⁵ − x³ − x² − x and Q(x) = x⁴ − x³ − x² − 1 has roots z₁, z₂, z₃, z₄. Find P(z₁) + P(z₂) + P(z₃) + P(z₄).", "6",
    "Dividing: P(x) = (x² + 1)Q(x) + x² − x + 1. So P(zᵢ) = zᵢ² − zᵢ + 1.",
    "From Q, Σzᵢ = 1 and Σzᵢzⱼ = −1, so Σzᵢ² = 1 + 2 = 3.",
    "Sum = 3 − 1 + 4 = 6.")

add(B + "10", "Two positive integers differ by 60, and the sum of their square roots is the square root of a whole number that is not a perfect square. Find the largest possible sum of the two integers.", "156",
    "With a and a + 60: (√a + √(a + 60))² = 2a + 60 + 2√(a(a + 60)), so a(a + 60) must be a square m².",
    "(a + 30)² − m² = 900, so a + 30 is the average of a factor pair of 900 with both factors even. The pairs (2, 450), (6, 150), (10, 90), (18, 50) give a + 30 = 226, 78, 50, 34.",
    "a + 30 = 226 gives 196 and 256, both squares, so the sum of roots is 30 = √900, a perfect square. Not allowed.",
    "a + 30 = 78 gives 48 and 108: √48 + √108 = 10√3 = √300. The sum is 156.")

add(B + "11", "Right triangle ABC has AC = 7, BC = 24 and the right angle at C. M is the midpoint of AB, and D is on C's side of AB with AD = BD = 15. The area of triangle CDM is m√n/p in lowest form. Find m + n + p.", "578",
    "AB = 25, so AM = 12.5 and MD ⊥ AB with MD = √(225 − 156.25) = 5√11/2.",
    "Since MD is perpendicular to AB, C's distance from line MD is how far C's foot on AB is from M. That foot is AC²/AB = 49/25 from A, so the distance is 12.5 − 1.96 = 527/50.",
    "Area = (1/2)(5√11/2)(527/50) = 527√11/40.",
    "m + n + p = 527 + 11 + 40 = 578.")

add(B + "12", "Each member of a committee votes for one of 27 candidates. For every candidate, the exact percentage of votes is at least 1 less than the number of votes. Find the smallest possible committee size.", "134",
    "With N voters, a candidate with v votes needs 100v/N ≤ v − 1, that is v ≥ N/(N − 100).",
    "If every candidate gets at least k votes, N ≥ 27k and also N/(N − 100) ≤ k (for the smallest count).",
    "k = 3 needs N ≥ 150; k = 4 needs N ≥ 134 (and 108); k = 5 needs N ≥ 135; bigger k needs more.",
    "N = 134 works with every candidate on 4 or 5 votes, so the answer is 134.")

add(B + "13", "A bug on a triangle's corner moves each turn to one of the other two corners at random. The chance it is back at the start after the 10th move is m/n in lowest terms. Find m + n.", "683",
    "Let pₖ be the chance of being at the start after k moves. It can only come back from elsewhere: pₖ₊₁ = (1 − pₖ)/2.",
    "This solves to pₖ = 1/3 + (2/3)(−1/2)^k.",
    "p₁₀ = 1/3 + 2/3072 = 1026/3072 = 171/512, so m + n = 683.")

add(B + "14", "A = (0, 0) and B = (b, 2). ABCDEF is a convex hexagon with equal sides, angle FAB = 120°, AB ∥ DE, BC ∥ EF and CD ∥ FA, and the y-coordinates of its corners are 0, 2, 4, 6, 8, 10 in some order. Its area is m√n. Find m + n.", "51",
    "Equal sides with opposite sides parallel make the hexagon symmetric about its centre, so the y-coordinates pair up to the same total: A, D are 0 and 10, B, E are 2 and 8, and C, F are 4 and 6 in some order.",
    "F is B turned 120° about A, so F's y-coordinate is (√3/2)b − 1. F at 6 makes the hexagon fold in, so F is at 4 and b = 10/√3.",
    "Then the corners are (0, 0), (10/√3, 2), (12/√3, 6), (4/√3, 10), (−6/√3, 8), (−8/√3, 4), and the shoelace formula gives area 48√3.",
    "m + n = 48 + 3 = 51.")
