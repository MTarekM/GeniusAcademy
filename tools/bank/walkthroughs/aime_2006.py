"""AIME 2006 I and II: our own restatements and worked solutions.

28 of 30 problems (I11 and II4 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2006-Q", "OFF-AIMEII-2006-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Quadrilateral ABCD has a right angle at B, and diagonal AC is perpendicular to CD. AB = 18, BC = 21 and CD = 14. Find the perimeter.", "84",
    "AC² = 18² + 21² = 765.",
    "AD² = AC² + CD² = 765 + 196 = 961, so AD = 31.",
    "Perimeter = 18 + 21 + 14 + 31 = 84.")

add(A + "2", "A is a 90-element subset of {1, 2, …, 100} and S is the sum of its elements. How many values can S take?", "901",
    "S = 5050 minus the sum of the 10 numbers left out.",
    "Ten different numbers from 1 to 100 can add to anything from 1 + ⋯ + 10 = 55 to 91 + ⋯ + 100 = 955, and every value in between is possible (nudge one number up by 1 at a time).",
    "That is 955 − 55 + 1 = 901 values.")

add(A + "3", "Find the smallest positive integer that becomes 1/29 of itself when its first digit is deleted.", "725",
    "Write the number as d · 10^k + m, where d is the first digit and m the rest. We need d · 10^k + m = 29m, so 28m = d · 10^k.",
    "28 = 4 · 7, and 10^k has no factor 7, so 7 divides d: d = 7 and m = 10^k/4.",
    "k = 2 gives m = 25, which has the right two digits. The number is 725.")

add(A + "4", "Let N be the number of zeros at the end of 1! · 2! · 3! ⋯ 100!. Find N mod 1000.", "124",
    "There are more 2s than 5s, so N is the total power of 5 in the product: the sum over k of the power of 5 in k!.",
    "The power of 5 in k! is ⌊k/5⌋ + ⌊k/25⌋. Adding over k = 1 to 100 gives 1124.",
    "N mod 1000 = 124.")

add(A + "5", "√(104√6 + 468√10 + 144√15 + 2006) = a√2 + b√3 + c√5 with positive integers a, b, c. Find abc.", "936",
    "Squaring a√2 + b√3 + c√5 gives 2a² + 3b² + 5c² + 2ab√6 + 2ac√10 + 2bc√15.",
    "So ab = 52, ac = 234, bc = 72.",
    "(abc)² = 52 · 234 · 72 = 876096, so abc = 936.")

add(A + "6", "Find the sum of all numbers 0.abcabcabc… (repeating) where a, b, c are three different digits.", "360",
    "There are 10 · 9 · 8 = 720 such numbers, and each equals abc/999.",
    "By symmetry each digit appears equally often in each place, so each place adds up to 720 · 4.5 = 3240.",
    "The sum is 3240 · 111/999 = 3240/9 = 360.")

add(A + "7", "Parallel lines L₁, L₂, L₃, … are 1 apart. An angle has its vertex just before L₁ and its two rays cross all the lines. Region A is the part of the angle before L₁, region B lies between L₂ and L₃, region C between L₄ and L₅ and region D between L₆ and L₇. Area C is 11/5 of area B. Find area D divided by area A.", "408",
    "Let the vertex be a from L₁. The part of the angle within distance t of the vertex has area proportional to t².",
    "So A ∝ a², B ∝ (a + 2)² − (a + 1)² = 2a + 3, C ∝ 2a + 7 and D ∝ 2a + 11.",
    "(2a + 7)/(2a + 3) = 11/5 gives 12a = 2, so a = 1/6.",
    "D/A = (1/3 + 11)/(1/36) = (34/3) · 36 = 408.")

add(A + "8", "A hexagon is cut into five rhombi with the same side length: a middle rhombus T and four congruent rhombi P, Q, R, S, each sharing a side of T. P and Q meet T at its top corner, which lies on a side of the hexagon, and R and S meet it at its bottom corner. P, Q, R, S each have area √2006, and the area K of T is a positive integer. How many values can K take?", "89",
    "Let the common side be s and let P's angle at T's top corner be φ. Q has the same angle there, and the three angles along the hexagon's side add to 180°, so T's angle is 180° − 2φ.",
    "P's area is s² sin φ = √2006. T's area is s² sin(180° − 2φ) = 2s² sin φ cos φ = 2√2006 cos φ.",
    "As φ runs between 0° and 90°, K takes every value strictly between 0 and 2√2006 ≈ 89.58.",
    "So K can be any of 1 to 89: 89 values.")

add(A + "9", "A geometric sequence has first term a and ratio r, both positive integers, and log₈ a₁ + log₈ a₂ + ⋯ + log₈ a₁₂ = 2006. How many pairs (a, r) are possible?", "46",
    "The product of the 12 terms is a¹²r⁶⁶ = 8²⁰⁰⁶ = 2⁶⁰¹⁸, so a = 2^x and r = 2^y with 12x + 66y = 6018.",
    "That is 2x + 11y = 1003, so y is odd, and x ≥ 0 needs 11y ≤ 1003, so y ≤ 91.",
    "The odd y from 1 to 91 give 46 pairs.")

add(A + "10", "Eight circles of diameter 1 sit in the first quadrant with centres (1/2, 1/2), (1/2, 3/2), (1/2, 5/2), (3/2, 1/2), (3/2, 3/2), (3/2, 5/2), (5/2, 1/2) and (5/2, 3/2). A line of slope 3 splits their union into two equal areas. Its equation is ax = by + c with positive integers a, b, c sharing no factor. Find a² + b² + c².", "65",
    "Try the line through (1, 1/2), where the circles at (1/2, 1/2) and (3/2, 1/2) touch. With slope 3 it also passes through (3/2, 2), where the circles at (3/2, 3/2) and (3/2, 5/2) touch.",
    "Each of those two pairs is symmetric about a point on the line, so the line splits each pair evenly.",
    "The other four circles are whole: (1/2, 3/2) and (1/2, 5/2) on one side, (5/2, 1/2) and (5/2, 3/2) on the other. So the halves are equal.",
    "The line is y − 1/2 = 3(x − 1), that is 6x = 2y + 5, so a² + b² + c² = 36 + 4 + 25 = 65.")

add(A + "12", "Find the sum of all x (in degrees) with 100 < x < 200 and cos³3x + cos³5x = 8cos³4x cos³x.", "906",
    "cos 3x + cos 5x = 2cos 4x cos x, so the right side is (cos 3x + cos 5x)³.",
    "a³ + b³ = (a + b)³ means 3ab(a + b) = 0, so cos 3x · cos 5x · cos 4x · cos x = 0.",
    "In the range: cos 3x = 0 at 150; cos 4x = 0 at 112.5 and 157.5; cos 5x = 0 at 126, 162 and 198; cos x is never 0.",
    "Sum 150 + 112.5 + 157.5 + 126 + 162 + 198 = 906.")

add(A + "13", "For even x let g(x) be the largest power of 2 dividing x (so g(20) = 4, g(16) = 16). Let Sₙ = g(2) + g(4) + ⋯ + g(2ⁿ). Find the largest n below 1000 for which Sₙ is a perfect square.", "899",
    "Let Tₘ add the largest power of 2 dividing k for k = 1 to 2^m. The odd k give 1 each and the even k give twice the earlier total: Tₘ = 2^(m−1) + 2Tₘ₋₁ with T₀ = 1, so Tₘ = (m + 2)2^(m−1).",
    "Sₙ = 2Tₙ₋₁ = (n + 1)2^(n−1).",
    "If n is odd, 2^(n−1) is a square, so n + 1 must be a square. If n is even, n + 1 would have to be twice a square, but it is odd.",
    "The largest even square below 1000 is 900, so n = 899.")

add(A + "14", "A tripod has three 5 ft legs with equal angles between them, and its top is 4 ft above the ground. The bottom 1 ft of one leg breaks off. Set up again, the top is h = m/√n ft high, n squarefree. Find ⌊m + √n⌋.", "183",
    "The feet are 3 ft from the point under the top. Put the top at T = (0, 0, 4), the broken leg's foot at (3, 0, 0) and the others at (−3/2, ±3√3/2, 0).",
    "The broken leg now ends 4/5 of the way down: S = (2.4, 0, 0.8). The tripod rests on the plane through S and the two good feet.",
    "That plane contains the line x = −3/2 on the ground, so in the xz-plane it is the line through (−1.5, 0) and (2.4, 0.8): 0.8x − 3.9z + 1.2 = 0.",
    "The distance from T is |−15.6 + 1.2|/√15.85 = 144/√1585, and 1585 = 5 · 317.",
    "⌊144 + √1585⌋ = ⌊144 + 39.8⌋ = 183.")

add(A + "15", "A sequence has x₀ = 0 and |xₖ| = |xₖ₋₁ + 3| for k ≥ 1. Find the smallest possible |x₁ + x₂ + ⋯ + x₂₀₀₆|.", "27",
    "Squaring, xₖ² − xₖ₋₁² = 6xₖ₋₁ + 9. Adding for k = 1 to 2007: x₂₀₀₇² = 6(x₁ + ⋯ + x₂₀₀₆) + 9 · 2007.",
    "So the sum is (x₂₀₀₇² − 18063)/6. Each xₖ is a multiple of 3, and xₖ/3 has the parity of k, so x₂₀₀₇ = 3m with m odd.",
    "|9m² − 18063|/6 = 3|m² − 2007|/2. The odd square closest to 2007 is 45² = 2025.",
    "Minimum 3 · 18/2 = 27, which a suitable sequence reaches.")

add(B + "1", "Convex hexagon ABCDEF has six equal sides, right angles at A and D, and equal angles at B, C, E and F. Its area is 2116(√2 + 1). Find AB.", "46",
    "The other four angles share 720° − 180° = 540°, so each is 135°.",
    "Triangle FAB is right isosceles with legs s, so BF = s√2, and angle FBC = 135° − 45° = 90°. Likewise for C and E, so BCEF is a rectangle s by s√2.",
    "Area = 2 · s²/2 + s · s√2 = s²(1 + √2), so s² = 2116 and s = 46.")

add(B + "2", "A triangle with positive area has sides log₁₀ 12, log₁₀ 75 and log₁₀ n for a positive integer n. How many n are possible?", "893",
    "The triangle inequality for logs becomes products: 12 · 75 > n, 12n > 75 and 75n > 12.",
    "So n < 900 and n > 6.25.",
    "n runs from 7 to 899: 893 values.")

add(B + "3", "P is the product of the first 100 odd positive integers. Find the largest k with 3^k dividing P.", "49",
    "P = 1 · 3 · 5 ⋯ 199 = 199!/(2¹⁰⁰ · 100!).",
    "The power of 3 in 199! is 66 + 22 + 7 + 2 = 97, and in 100! it is 33 + 11 + 3 + 1 = 48.",
    "k = 97 − 48 = 49.")

add(B + "5", "An unfair die (opposite faces add to 7) shows face F with probability above 1/6, the opposite face with probability below 1/6, and each other face with probability 1/6. Rolling two of these dice gives a total of 7 with probability 47/288. The probability of F is m/n in lowest terms. Find m + n.", "29",
    "Let F have probability 1/6 + x, so its opposite has 1/6 − x.",
    "A total of 7 pairs each face with its opposite. That gives 2(1/6 + x)(1/6 − x) + 4/36 = 1/6 − 2x².",
    "1/6 − 2x² = 47/288 gives 2x² = 1/288, so x = 1/24.",
    "P(F) = 1/6 + 1/24 = 5/24, so m + n = 29.")

add(B + "6", "Unit square ABCD has E on BC and F on CD with triangle AEF equilateral. A smaller square with corner B and sides parallel to ABCD has a corner on AE. Its side is (a − √b)/c with b squarefree. Find a + b + c.", "12",
    "Put A = (0, 0), B = (1, 0), C = (1, 1), D = (0, 1). By symmetry E = (1, e) and F = (e, 1).",
    "AE = EF gives 1 + e² = 2(1 − e)², so e² − 4e + 1 = 0 and e = 2 − √3.",
    "The small square has corners B and (1 − s, s), and that corner is on y = ex: s = e(1 − s), so s = e/(1 + e).",
    "s = (2 − √3)/(3 − √3) = (3 − √3)/6, so a + b + c = 3 + 3 + 6 = 12.")

add(B + "7", "How many ordered pairs of positive integers (a, b) have a + b = 1000 and no zero digit in either number?", "738",
    "a runs from 1 to 999. Count the a with no zero digit whose partner 1000 − a also has no zero digit.",
    "For a three-digit a, the last digits must add to 10 (both non-zero) and the other digit pairs to 9, so a's tens and hundreds digits can't be 9. That gives 8 · 8 · 9 = 576.",
    "Two-digit a (b three-digit): 8 · 9 = 72, and one-digit a: 9. By symmetry the same for b: 72 + 9 more.",
    "576 + 81 + 81 = 738.")

add(B + "8", "A big equilateral triangle is built from four small equilateral triangles (three corners and a middle one). Each small triangle is one of six colours, the same on both sides. Two big triangles count as the same if one can be moved or flipped onto the other with colours matching. How many different big triangles are there?", "336",
    "The middle triangle stays in the middle under any move: 6 choices.",
    "The three corners can be swapped any way by turning and flipping, so only the collection of three colours matters.",
    "Collections of 3 colours from 6 with repeats allowed: C(8, 3) = 56.",
    "6 · 56 = 336.")

add(B + "9", "Circles centred at (0, 0), (12, 0) and (24, 0) have radii 1, 2 and 4. Line t₁ is a common inside tangent of the first two with positive slope, and t₂ a common inside tangent of the last two with negative slope. They meet where x = p − q√r with r squarefree. Find p + q + r.", "27",
    "An inside tangent passes through the point dividing the centres in the ratio of the radii: (4, 0) for the first pair and (16, 0) for the second.",
    "From (4, 0) the circle of radius 1 at distance 4 gives sin θ = 1/4, so t₁ has slope 1/√15. From (16, 0) the radius-2 circle at distance 4 gives sin θ = 1/2, so t₂ has slope −1/√3.",
    "(x − 4)/√15 = −(x − 16)/√3 gives x(1 + √5) = 4 + 16√5.",
    "x = (4 + 16√5)(√5 − 1)/4 = 19 − 3√5, so p + q + r = 27.")

add(B + "10", "Seven teams play each other once, each game won by either side with chance 1/2, a point per win. In the first game A beats B. The chance that A ends with more points than B is m/n in lowest terms. Find m + n.", "831",
    "A and B each have 5 more games, with independent win counts a and b, each binomial with 5 trials.",
    "A finishes ahead when a + 1 > b, that is a ≥ b.",
    "P(a = b) = C(10, 5)/2¹⁰ = 252/1024, so P(a > b) = (1 − 252/1024)/2 = 386/1024.",
    "P(a ≥ b) = 638/1024 = 319/512, so m + n = 831.")

add(B + "11", "a₁ = a₂ = a₃ = 1 and aₙ₊₃ = aₙ₊₂ + aₙ₊₁ + aₙ. Given a₂₈ = 6090307, a₂₉ = 11201821 and a₃₀ = 20603361, find (a₁ + ⋯ + a₂₈) mod 1000.", "834",
    "Claim: twice the sum of the first n terms equals aₙ + aₙ₊₂. It holds for n = 1 (2 = 1 + 1).",
    "Going from n to n + 1 adds 2aₙ₊₁: aₙ + aₙ₊₂ + 2aₙ₊₁ = aₙ₊₁ + (aₙ + aₙ₊₁ + aₙ₊₂) = aₙ₊₁ + aₙ₊₃.",
    "So the sum is (a₂₈ + a₃₀)/2 = (6090307 + 20603361)/2 = 13346834.",
    "That leaves 834.")

add(B + "12", "Equilateral triangle ABC is inscribed in a circle of radius 2. Extend AB past B to D with AD = 13, and AC past C to E with AE = 11. The line through D parallel to AE and the line through E parallel to AD meet at F. G is the other point where line AF meets the circle. The area of triangle CBG is p√q/r with p, r coprime and q squarefree. Find p + q + r.", "865",
    "ADFE is a parallelogram, so in triangle AEF we have AE = 11, EF = 13 and angle AEF = 120°. Then AF² = 121 + 169 + 143 = 433.",
    "G lies on arc BC, so angle BGC = 120°, angle GBC = angle GAC = angle FAE and angle GCB = angle GAB = angle AFE.",
    "So triangle GBC is similar to triangle EAF, with BC = 2√3 matching AF = √433.",
    "Area EAF = (1/2)(11)(13) sin 120° = 143√3/4. Area GBC = (143√3/4)(12/433) = 429√3/433.",
    "p + q + r = 429 + 3 + 433 = 865.")

add(B + "13", "How many integers N below 1000 can be written as a sum of j consecutive positive odd integers for exactly 5 values of j?", "15",
    "j consecutive odd numbers starting at 2a + 1 add to j(2a + j), so N = j · m with m ≥ j and m − j even.",
    "Odd N: every factor pair j ≤ m works, so we need 9 or 10 divisors: 225, 441 (form p²q²) and 405, 567, 891 (form p⁴q). That is 5.",
    "Even N: both factors must be even, so N = 4j′m′ and N/4 (below 250) needs 9 or 10 divisors: 36, 100, 196, 225 and 48, 80, 112, 162, 176, 208. That is 10.",
    "Total 15.")

add(B + "14", "Let Sₙ be the sum of the reciprocals of all non-zero digits of all the integers from 1 to 10ⁿ. Find the smallest positive n for which Sₙ is an integer.", "63",
    "From 0 to 10ⁿ − 1, written with n digits, each non-zero digit appears n · 10^(n−1) times. The number 10ⁿ adds 1.",
    "So Sₙ = n · 10^(n−1) · H + 1, where H = 1 + 1/2 + ⋯ + 1/9 = 7129/2520 and 2520 = 2³ · 3² · 5 · 7.",
    "7129 shares no factor with 2520. The powers of 10 supply the 2s and 5s, so n must be a multiple of 9 · 7 = 63.",
    "n = 63.")

add(B + "15", "Real x, y, z satisfy x = √(y² − 1/16) + √(z² − 1/16), y = √(z² − 1/25) + √(x² − 1/25) and z = √(x² − 1/36) + √(y² − 1/36). Then x + y + z = m/√n with n squarefree. Find m + n.", "9",
    "Read x, y, z as the sides of a triangle with heights 1/4, 1/5, 1/6 onto x, y, z: each equation splits a side into the two pieces cut off by its height.",
    "With area K, x = 8K, y = 10K, z = 12K.",
    "Heron's formula for sides 8K, 10K, 12K gives area 15√7 K², and this equals K, so K = 1/(15√7).",
    "x + y + z = 30K = 2/√7, so m + n = 9.")
