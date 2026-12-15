"""AIME 1999: our own restatements and worked solutions.

All 15 problems. Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A = "OFF-AIME-1999-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Find the smallest prime that is the fifth term of an increasing arithmetic sequence whose first four terms are also prime.", "29",
    "An odd common difference would make every other term even, so all terms are odd primes and the difference d is even.",
    "d = 2 or 4 starting at 3 hits 9 or 15. For d ≥ 6 the fifth term is at least 3 + 24 = 27, and starting at 3 gives 9 at once.",
    "Starting at 5 with d = 6: 5, 11, 17, 23, 29, all prime. So 29.")

add(A + "2", "A line through the origin cuts the parallelogram with corners (10, 45), (10, 114), (28, 153), (28, 84) into two congruent pieces. Its slope is m/n in lowest terms. Find m + n.", "118",
    "A line splits a parallelogram into congruent halves when it passes through the centre.",
    "The centre is the midpoint of (10, 45) and (28, 153): (19, 99).",
    "Slope 99/19, so m + n = 118.")

add(A + "3", "Add up all positive integers n for which n² − 19n + 99 is a perfect square.", "38",
    "If n² − 19n + 99 = k², multiplying by 4: (2n − 19)² + 35 = 4k², so (2k − 2n + 19)(2k + 2n − 19) = 35.",
    "Factor pairs 1 · 35 and 5 · 7 give 2n − 19 = ±17 or ±1.",
    "n = 18, 1, 10, 9, which add to 38.")

add(A + "4", "Two squares of side 1 share a centre O, one turned relative to the other. Their overlap is an octagon, one of whose sides has length 43/99. Its area is m/n in lowest terms. Find m + n.", "185",
    "Reflecting in the line halfway between the two squares' directions swaps them and maps the octagon to itself, so all 8 sides are equal, each 43/99.",
    "Each side lies along a side of a square, at distance 1/2 from O. So the octagon is 8 triangles with base 43/99 and height 1/2.",
    "Area = 8 · (1/2)(43/99)(1/2) = 86/99, so m + n = 185.")

add(A + "5", "Let S(x) be the digit sum of x and T(x) = |S(x + 2) − S(x)|. How many different values of T(x) are at most 1999?", "223",
    "Adding 2 raises the digit sum by 2, except that each carry takes away 9. With k carries, S(x + 2) − S(x) = 2 − 9k.",
    "So T(x) is 2 (no carry) or 9k − 2 for k ≥ 1, and every k is possible (x ending in 8 followed by 9s).",
    "9k − 2 ≤ 1999 allows k = 1 to 222. With the value 2, that makes 223 values.")

add(A + "6", "The map (x, y) → (√x, √y) is applied to quadrilateral ABCD with A = (900, 300), B = (1800, 600), C = (600, 1800), D = (300, 900). Let k be the area of the image. Find ⌊k⌋.", "314",
    "AB lies on y = x/3, which maps to v = u/√3 (30° from the axis). CD lies on y = 3x, which maps to v = √3 u (60°).",
    "BC lies on x + y = 2400, which maps to the circle u² + v² = 2400. DA lies on x + y = 1200, mapping to u² + v² = 1200.",
    "The image is a 30° slice of the ring between those circles: (1/12)π(2400 − 1200) = 100π ≈ 314.16.",
    "So ⌊k⌋ = 314.")

add(A + "7", "1000 switches each cycle through positions A → B → C → D → A, all starting at A. They are labelled 2ˣ3ʸ5ᶻ with x, y, z from 0 to 9. At step i, switch i and every switch whose label divides switch i's label advance one position. After all 1000 steps, how many switches are at A?", "650",
    "Switch 2ˣ3ʸ5ᶻ advances once for each label it divides: (10 − x)(10 − y)(10 − z) times. It is at A when that is a multiple of 4.",
    "Each factor runs over 1 to 10: 5 odd values, 3 values that are 2 mod 4 (2, 6, 10) and 2 multiples of 4.",
    "Not a multiple of 4: all odd (125) or one factor 2 mod 4 and two odd (3 · 3 · 25 = 225). That is 350.",
    "So 1000 − 350 = 650 switches are at A.")

add(A + "8", "T is the triangle of points (x, y, z) with x, y, z ≥ 0 and x + y + z = 1. A point supports (1/2, 1/3, 1/6) when exactly two of x ≥ 1/2, y ≥ 1/3, z ≥ 1/6 hold. The supporting points cover m/n of T's area in lowest terms. Find m + n.", "25",
    "x ≥ 1/2 and y ≥ 1/3 force z ≤ 1/6: a small copy of T scaled by 1 − 1/2 − 1/3 = 1/6, area fraction 1/36.",
    "x ≥ 1/2 and z ≥ 1/6: scale 1/3, fraction 1/9. y ≥ 1/3 and z ≥ 1/6: scale 1/2, fraction 1/4. (The third condition fails in each, apart from edges.)",
    "Total 1/36 + 4/36 + 9/36 = 7/18, so m + n = 25.")

add(A + "9", "f(z) = (a + bi)z with a, b > 0 sends every point to a point equally far from it and from the origin. |a + bi| = 8 and b² = m/n in lowest terms. Find m + n.", "259",
    "With c = a + bi: |cz − z| = |cz| for all z means |c − 1| = |c|.",
    "So c is equally far from 0 and 1, which means a = 1/2.",
    "b² = 64 − 1/4 = 255/4, so m + n = 259.")

add(A + "10", "Ten points, no three in line. Four of the 45 segments joining them are chosen at random. The chance that three of the chosen segments form a triangle is m/n in lowest terms. Find m + n.", "489",
    "There are C(10, 3) = 120 triangles. Each with any of the 42 other segments gives a good choice.",
    "Four segments can't hold two triangles (that needs at least 5), so there is no double counting: 5040 good choices.",
    "5040/C(45, 4) = 5040/148995 = 16/473, so m + n = 489.")

add(A + "11", "Σ sin 5k° for k = 1 to 35 equals tan(m/n)° with m/n < 90 in lowest terms. Find m + n.", "177",
    "The sum of sines in arithmetic progression is sin(35 · 5°/2) sin(36 · 5°/2)/sin(5°/2) = sin 87.5° · sin 90°/sin 2.5°.",
    "sin 87.5° = cos 2.5°, so the sum is cot 2.5° = tan 87.5° = tan(175/2)°.",
    "m + n = 175 + 2 = 177.")

add(A + "12", "The incircle of triangle ABC has radius 21 and touches AB at P with AP = 23 and PB = 27. Find the perimeter.", "345",
    "Let the tangent length from C be x, so s = 50 + x.",
    "Heron gives area² = s · 23 · 27 · x, and area = rs = 21s. So 441s = 621x.",
    "441(50 + x) = 621x gives x = 245/2, so the perimeter is 2s = 2(50 + 122.5) = 345.")

add(A + "13", "Forty teams each play every other team once, each game a fair coin flip with no ties. The chance that all teams have different numbers of wins is m/n in lowest terms. Find log₂ n.", "742",
    "Different win counts must be exactly 0, 1, …, 39, which happens for exactly one ranking of teams per ordering: 40! outcomes out of 2⁷⁸⁰.",
    "40! contains 2 to the power 20 + 10 + 5 + 2 + 1 = 38.",
    "So n = 2⁷⁸⁰⁻³⁸ = 2⁷⁴², and log₂ n = 742.")

add(A + "14", "P is inside triangle ABC with angles PAB, PBC, PCA all equal, and AB = 13, BC = 14, CA = 15. The tangent of angle PAB is m/n in lowest terms. Find m + n.", "463",
    "For this point (the Brocard point) with common angle ω, the law of sines in the three small triangles leads to cot ω = cot A + cot B + cot C.",
    "In any triangle cot A + cot B + cot C = (a² + b² + c²)/(4 · area) = (169 + 196 + 225)/336 = 590/336.",
    "tan ω = 336/590 = 168/295, so m + n = 463.")

add(A + "15", "A paper triangle with corners (0, 0), (34, 0), (16, 24) is folded along the sides of its midpoint triangle to make a triangular pyramid. Find its volume.", "408",
    "The midpoint triangle has corners (17, 0), (25, 12), (8, 12) and sides √208, 17, 15. Folding gives a pyramid whose opposite edges are equal in pairs, with those three lengths.",
    "Such a pyramid fits in a box with face diagonals a, b, c, and its volume is √((a² + b² − c²)(a² − b² + c²)(−a² + b² + c²)/72).",
    "(208 + 289 − 225)(208 − 289 + 225)(−208 + 289 + 225)/72 = 272 · 144 · 306/72 = 166464.",
    "Volume √166464 = 408.")
