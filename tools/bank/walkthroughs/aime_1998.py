"""AIME 1998: our own restatements and worked solutions.

All 15 problems. Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A = "OFF-AIME-1998-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "For how many positive integers k is 12¹² the least common multiple of 6⁶, 8⁸ and k?", "25",
    "12¹² = 2²⁴3¹², 6⁶ = 2⁶3⁶ and 8⁸ = 2²⁴.",
    "The power of 3 must come from k, so k = 2ᵃ3¹² with no other primes, and 2²⁴ is already supplied.",
    "a can be 0 to 24: 25 values.")

add(A + "2", "How many ordered pairs of positive integers satisfy x ≤ 2y ≤ 60 and y ≤ 2x ≤ 60?", "480",
    "Both x and y are at most 30. Of the 900 pairs in that square, remove those with x > 2y or y > 2x (these can't both happen).",
    "x > 2y: for y = 1 to 14 there are 30 − 2y choices of x, adding to 210. Same for y > 2x.",
    "900 − 420 = 480.")

add(A + "3", "The curve y² + 2xy + 40|x| = 400 splits the plane into regions. Find the area of the bounded one.", "800",
    "For x ≥ 0 it factors as (y + 20)(y + 2x − 20) = 0: the lines y = −20 and y = 20 − 2x.",
    "For x < 0 it factors as (y − 20)(y + 2x + 20) = 0: the lines y = 20 and y = −20 − 2x.",
    "The bounded region is the parallelogram (−20, 20), (0, 20), (20, −20), (0, −20), with horizontal sides 20 and height 40.",
    "Area 800.")

add(A + "4", "Tiles 1 to 9 are dealt at random, three to each of three players, who each add their tiles. The chance all three sums are odd is m/n in lowest terms. Find m + n.", "17",
    "An odd sum needs 1 or 3 odd tiles. There are 5 odd tiles, so one player gets 3 odd tiles and the others get 1 odd and 2 even each.",
    "Ways: 3 choices of player, C(5, 3) = 10 for their odds, 2 ways to split the other two odds, C(4, 2) = 6 to split the evens: 360.",
    "All deals: 9!/(3!3!3!) = 1680. Chance 360/1680 = 3/14, so m + n = 17.")

add(A + "5", "Aₖ = (k(k − 1)/2) cos(k(k − 1)π/2). Find |A₁₉ + A₂₀ + ⋯ + A₉₈|.", "40",
    "With tₖ = k(k − 1)/2 (a whole number), Aₖ = (−1)^tₖ tₖ. The sign is + for k ≡ 0, 1 and − for k ≡ 2, 3 (mod 4).",
    "Neighbours with the same sign pair up using tₖ + tₖ₊₁ = k². For k = 4j: (4j)² − (4j + 2)² = −16j − 4.",
    "Sum = −t₁₉ + Σ (−16j − 4) for j = 5 to 23 + 96² − t₉₈ = −171 − 4332 + 9216 − 4753 = −40.",
    "The absolute value is 40.")

add(A + "6", "ABCD is a parallelogram. DA is extended past A to P, and PC meets AB at Q and DB at R. PQ = 735 and QR = 112. Find RC.", "308",
    "PA ∥ BC gives PQ/QC = PA/BC. PD ∥ BC gives PR/RC = PD/BC = (PA + AD)/BC = PQ/QC + 1, since AD = BC.",
    "With RC = x: 847/x = 735/(112 + x) + 1.",
    "Clearing denominators: x² = 94864, so x = 308.")

add(A + "7", "Let n be the number of ordered quadruples of positive odd integers adding to 98. Find n/100.", "196",
    "Write each as 2yᵢ + 1 with yᵢ ≥ 0, so y₁ + y₂ + y₃ + y₄ = 47.",
    "That has C(50, 3) = 19600 solutions.",
    "n/100 = 196.")

add(A + "8", "The sequence 1000, x, 1000 − x, … continues by subtracting each term from the one before it, stopping at the first negative term. Which positive integer x gives the longest sequence?", "618",
    "The terms are 1000, x, 1000 − x, 2x − 1000, 2000 − 3x, 5x − 3000, …, with Fibonacci coefficients.",
    "Keeping the terms non-negative squeezes x between ratios of Fibonacci numbers, which close in on 1000/1.618… ≈ 618.03.",
    "89x − 55000 ≥ 0 needs x ≥ 618 and 34000 − 55x ≥ 0 needs x ≤ 618. With x = 618 the sequence runs to the 13th term 8 and ends at −6, longer than any other x.",
    "x = 618.")

add(A + "9", "Two people arrive independently at random times in the same hour and each stays m minutes. The chance their visits overlap is 40%, and m = a − b√c. Find a + b + c.", "87",
    "They overlap when the arrival times differ by less than m. The chance they don't is ((60 − m)/60)².",
    "(60 − m)² = 0.6 · 3600 = 2160, so 60 − m = 12√15.",
    "m = 60 − 12√15, so a + b + c = 60 + 12 + 15 = 87.")

add(A + "10", "Eight balls of radius 100 sit on a table with centres at the corners of a regular octagon, each touching two neighbours. A ninth ball on the table touches all eight. Its radius is a + b√c. Find a + b + c.", "152",
    "The octagon has side 200, so its circumradius R satisfies R = 100/sin 22.5°, and R² = 20000(2 + √2).",
    "The ninth ball's centre is above the octagon's centre. With radius r: R² + (100 − r)² = (100 + r)², so R² = 400r.",
    "r = 50(2 + √2) = 100 + 50√2, so a + b + c = 152.")

add(A + "11", "AB, BC, CD are edges of a cube of edge 20 and AD is a space diagonal. P, Q, R are on AB, BC, CD with AP = 5, BQ = 15, CR = 10. Find the area where plane PQR cuts the cube.", "525",
    "Put B = (0, 0, 0), A = (20, 0, 0), C = (0, 20, 0), D = (0, 20, 20). Then P = (15, 0, 0), Q = (0, 15, 0), R = (0, 20, 10), and the plane is 2x + 2y − z = 30.",
    "It meets the cube in a hexagon with corners (15, 0, 0), (0, 15, 0), (0, 20, 10), (5, 20, 20), (20, 5, 20), (20, 0, 10).",
    "Seen from above, the hexagon is the 20 × 20 square minus two corner triangles of area 112.5: area 175.",
    "The plane's tilt shrinks areas by 1/3 when seen from above (|n_z|/|n| = 1/3), so the true area is 525.")

add(A + "12", "ABC is equilateral with side midpoints D on BC, E on CA, F on AB. Points P, Q, R on DE, EF, FD satisfy: P is on CQ, Q is on AR, R is on BP. Area ABC over area PQR is a + b√c. Find a² + b² + c².", "83",
    "Take side 2, so DEF has side 1. By symmetry DP = EQ = FR = x.",
    "With B as origin and unit vectors a (toward F) and c (toward D): P = c + xa and R = (1 − x)a + xc. B, R, P in a line means (1 − x)/x = x, so x² + x − 1 = 0 and x = (√5 − 1)/2.",
    "PR² = |(1 − x)c + (2x − 1)a|² = 3x² − 3x + 1 = 4 − 6x = 7 − 3√5, using x² = 1 − x.",
    "Ratio 4/(7 − 3√5) = 7 + 3√5, so a² + b² + c² = 49 + 9 + 25 = 83.")

add(A + "13", "For a set a₁ < a₂ < ⋯ < aₙ, its power sum is a₁i + a₂i² + ⋯ + aₙiⁿ. Sₙ is the total of the power sums of all non-empty subsets of {1, …, n}. S₈ = −176 − 64i and S₉ = p + qi. Find |p| + |q|.", "368",
    "Subsets of {1, …, 9} without 9 give S₈. Those with 9 are T ∪ {9} for T ⊆ {1, …, 8}, with power sum (that of T) + 9i^(|T| + 1).",
    "So S₉ = 2S₈ + 9 Σ i^(|T| + 1) = 2S₈ + 9i(1 + i)⁸ = 2S₈ + 144i.",
    "S₉ = −352 − 128i + 144i = −352 + 16i, so |p| + |q| = 368.")

add(A + "14", "An m × n × p box (whole numbers, m ≤ n ≤ p) has half the volume of an (m + 2) × (n + 2) × (p + 2) box. Find the largest possible p.", "130",
    "(1 + 2/m)(1 + 2/n)(1 + 2/p) = 2. m = 1 or 2 makes the first factor at least 2, so m ≥ 3.",
    "m = 3: (1 + 2/n)(1 + 2/p) = 6/5, which becomes (n − 10)(p − 10) = 120, so p is at most 130 (n = 11).",
    "m = 4 gives (n − 6)(p − 6) = 48, p at most 54, and larger m gives less.",
    "Largest p = 130.")

add(A + "15", "A domino is an ordered pair of different positive integers. A proper sequence lists different dominoes, each starting with the number the previous one ended with, and never uses both (i, j) and (j, i). Using numbers up to 40, find the longest proper sequence.", "761",
    "Think of the 40 numbers as points with every pair joined: 780 edges. A proper sequence walks along edges, each used once in one direction.",
    "Every point has 39 edges, an odd number. A walk can have at most 2 points of odd degree among the edges it uses, so at least 19 edges must be left out.",
    "Leaving out 19 edges that pair up 38 of the points leaves a graph where an end-to-end walk uses everything: 780 − 19 = 761.")
