"""AIME 2021 I and II, restated by Genius Academy with our own step-by-step solutions.

Every final answer matches the official answer key, and each one was recomputed independently by
code on 2026-12-14 (exhaustive search, exact fractions, Markov chains or numerical geometry).
"""

W, P = {}, {}
A, B = "OFF-AIMEI-2021-Q", "OFF-AIMEII-2021-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
add(A + "1", "Two runners race 6 times. Zou wins the first race. After that, whoever won the previous race wins the next with probability 2/3 (so the previous loser wins with probability 1/3). The probability that Zou wins exactly 5 of the 6 races is m/n in lowest terms. Find m + n.", "97",
    "Zou must lose exactly one of races 2 to 6.",
    "Losing race 6: four wins after wins, then a loss after a win: (2/3)⁴·(1/3) = 16/243.",
    "Losing one of races 2 to 5: a loss after a win (1/3), a win after a loss (1/3), and three wins after wins (2/3)³. That is 8/243, for each of 4 positions: 32/243.",
    "Total 48/243 = 16/81, so m + n = 97.")
add(A + "2", "Rectangle ABCD has AB = 3 and BC = 11. Rectangle AECF shares the diagonal AC and has AF = 7 and FC = 9, with E below and F above as usual. The area of the region inside both rectangles is m/n in lowest terms. Find m + n.", "109",
    "The common region is a parallelogram A, X, C, Y, where X is where line AE crosses BC and Y is where line CF crosses AD.",
    "Triangles ABX and CEX are similar (right angles at B and E, equal angles at X), with ratio AB : CE = 3 : 7. With BX = x: AX = 3(11 − x)/7 and EX = 9 − AX = 7x/3.",
    "Solving: 7x = 27 − 9(11 − x)/7 gives 40x = 90, so x = 9/4 and XC = 35/4.",
    "The parallelogram has base XC = 35/4 and height 3, so its area is 105/4 and m + n = 109.")
add(A + "3", "How many positive integers below 1000 are a difference of two powers of 2 (with non-negative integer exponents)?", "50",
    "2ⁱ − 2ʲ = 2ʲ(2ᵏ − 1) with k = i − j ≥ 1. Its odd part is 2ᵏ − 1 and its power of 2 is 2ʲ, so different (j, k) give different numbers.",
    "Count j for each k with 2ʲ(2ᵏ − 1) < 1000: k = 1: 10; k = 2: 9; k = 3: 8; k = 4: 7; k = 5: 6; k = 6: 4; k = 7: 3; k = 8: 2; k = 9: 1.",
    "Total 50.")
add(A + "4", "In how many ways can 66 identical coins be split into three non-empty piles with the first pile smaller than the second and the second smaller than the third?", "331",
    "We count a < b < c with a + b + c = 66.",
    "For a fixed a, b runs from a + 1 up to just below (66 − a)/2. That gives 31, 29, 28, 26, 25, 23, … for a = 1, 2, 3, …, ending at 1 for a = 21.",
    "Adding these up (checked by a direct count) gives 331.")
add(A + "5", "A three-term increasing arithmetic sequence of integers is special if the sum of the squares of its terms equals the middle term times the square of the common difference. Find the sum of the third terms of all special sequences.", "31",
    "Write the terms m − d, m, m + d with d > 0. The condition is 3m² + 2d² = md², i.e. d²(m − 2) = 3m².",
    "So m > 2 and m − 2 divides 3m², which leaves remainder 12 on division by m − 2. Hence m − 2 is 1, 2, 3, 4, 6 or 12.",
    "d² = 3m²/(m − 2) is then 27, 24, 25, 27, 32, 49 for m = 3, 4, 5, 6, 8, 14. Only m = 5 (d = 5) and m = 14 (d = 7) give squares.",
    "The sequences are 0, 5, 10 and 7, 14, 21, so the answer is 10 + 21 = 31.")
add(A + "6", "AB, AC, AD are edges of a cube and AG is the long diagonal from A. A point P has BP = 60√10, CP = 60√5, DP = 120√2 and GP = 36√7. Find AP.", "192",
    "Put A at the origin with edge s, so B, C, D are (s,0,0), (0,s,0), (0,0,s) and G = (s,s,s). Let P = (x, y, z).",
    "BP² + CP² + DP² = 3|P|² − 2s(x + y + z) + 3s², and GP² = |P|² − 2s(x + y + z) + 3s².",
    "Subtracting, AP² = (BP² + CP² + DP² − GP²)/2 = (36000 + 18000 + 28800 − 9072)/2 = 36864.",
    "AP = 192.")
add(A + "7", "How many pairs (m, n) of integers with 1 ≤ m < n ≤ 30 allow a real x with sin(mx) + sin(nx) = 2?", "63",
    "We need sin(mx) = sin(nx) = 1: mx = π/2 + 2πa and nx = π/2 + 2πb, so n(4a + 1) = m(4b + 1).",
    "So n/m must be a ratio of two numbers that are 1 more than a multiple of 4. In lowest terms n/m = n′/m′ this happens exactly when n′ and m′ are both odd and leave the same remainder on division by 4.",
    "Counting the pairs up to 30 with this property gives 63.")
add(A + "8", "For how many integers c does ||20|x| − x²| − c| = 21 have exactly 12 different real solutions?", "57",
    "Let g(x) = |20|x| − x²|. The equation says g(x) = c + 21 or g(x) = c − 21.",
    "From the graph (two W shapes peaking at 100): g(x) = v has 6 solutions for 0 < v < 100, 4 for v = 100, 3 for v = 0, 2 for v > 100 and none for v < 0.",
    "Twelve solutions need 6 from each value, so 0 < c − 21 and c + 21 < 100: 21 < c < 79.",
    "That is 57 integers.")
add(A + "9", "ABCD is an isosceles trapezoid with AD = BC and AB < CD. The distances from A to lines BC, CD and BD are 15, 18 and 10. If K is its area, find √2·K.", "567",
    "Compare areas with base AB (height 18): [ABD] = ½·BD·10 = ½·AB·18 gives BD = 1.8·AB, and [ABC] = ½·BC·15 = ½·AB·18 gives BC = 1.2·AB. Also AC = BD.",
    "So triangle ABC has sides in ratio AB : BC : CA = 10 : 12 : 18. In that scaled copy, Heron's formula gives area 40√2, so the height to AB is 8√2, and C sits 14 along AB's direction from A.",
    "By symmetry D sits at −4, so in the copy CD = 18 and the trapezoid's area is (10 + 18)/2·8√2 = 112√2.",
    "The real height is 18, so the scale is 18/(8√2) and K = 112√2·(81/32) = 283.5√2. Then √2·K = 567.")
add(A + "10", "Start with a₁ = 2020/2021. If aₖ = m/n in lowest terms, then aₖ₊₁ = (m + 18)/(n + 19). Find the sum of all j for which aⱼ has the form t/(t + 1) with t a positive integer.", "59",
    "Suppose aⱼ = t/(t + 1). The next terms are (t + 18i)/(t + 1 + 19i) until something cancels, with gcd(t + 18i, t + 1 + 19i) = gcd(t − 18, i + 1).",
    "So the first cancellation happens when i + 1 = p, the smallest prime factor of t − 18. The gcd is then p and the denominator minus numerator is i + 1 = p, so after cancelling the form t′/(t′ + 1) returns, at j + p − 1.",
    "From t = 2020: t − 18 = 2002, p = 2, j = 2, t = 1019. Then 1001: p = 7, j = 8, t = 161. Then 143: p = 11, j = 18, t = 31. Then 13: p = 13, j = 30, t = 19. Then t − 18 = 1, so it never happens again.",
    "Sum 1 + 2 + 8 + 18 + 30 = 59.")
add(A + "11", "Cyclic quadrilateral ABCD has AB = 4, BC = 5, CD = 6, DA = 7. A₁, C₁ are the feet of the perpendiculars from A, C to BD, and B₁, D₁ those from B, D to AC. The perimeter of A₁B₁C₁D₁ is m/n in lowest terms. Find m + n.", "301",
    "Let θ be the angle between the diagonals. A₁ and B₁ both see AB at a right angle, and a short angle chase shows A₁B₁ = AB·cos θ; the same holds for every side. So the perimeter is 22 cos θ.",
    "For any quadrilateral, AC·BD·cos θ = |AB² + CD² − BC² − DA²|/2 = |16 + 36 − 25 − 49|/2 = 11.",
    "By Ptolemy, AC·BD = 4·6 + 5·7 = 59, so cos θ = 11/59.",
    "Perimeter = 242/59, so m + n = 301.")
add(A + "12", "Three frogs sit at vertices 4, 8 and 12 of a regular 12-gon. Each minute every frog jumps to a random neighbouring vertex, independently. They all stop as soon as two frogs land on the same vertex. The expected number of minutes is m/n in lowest terms. Find m + n.", "19",
    "Describe a position by the three gaps between the frogs around the polygon. They start as (4, 4, 4), and the other possible positions before stopping are (2, 4, 6) and (2, 2, 8).",
    "Going through the 8 equally likely jump combinations: from (4,4,4) we stay with 1/4 and move to (2,4,6) with 3/4. From (2,4,6): stay 1/2, to (4,4,4) 1/8, to (2,2,8) 1/8, stop 1/4. From (2,2,8): stay 1/4, to (2,4,6) 1/4, stop 1/2.",
    "Expected times E, F, G satisfy E = 1 + E/4 + 3F/4, F = 1 + F/2 + E/8 + G/8 and G = 1 + G/4 + F/4.",
    "Solving: G = 8/3, F = 4, E = 16/3. So m + n = 19.")
add(A + "13", "Circles ω₁ and ω₂ with radii 961 and 625 meet at A and B. A circle ω touches both from outside, and line AB cuts ω in a chord whose minor arc is 120°. Find the distance between the centres of ω₁ and ω₂.", "672",
    "Let ω have centre O and radius r, and let d be the distance between the centres of ω₁ and ω₂. Line AB is the radical axis of ω₁ and ω₂.",
    "For any point, the difference of its powers with respect to ω₁ and ω₂ is 2d times its distance from the radical axis.",
    "For O: the powers are (r + 961)² − 961² and (r + 625)² − 625², which differ by 672r. A 120° arc means O is r/2 from line AB.",
    "So 672r = 2d·(r/2) = dr, and d = 672.")
add(A + "14", "σ(a) is the sum of the divisors of a. Let n be the least positive integer such that σ(aⁿ) − 1 is divisible by 2021 for every positive integer a. Find the sum of the distinct prime factors of n.", "125",
    "σ is multiplicative, so it is enough that σ(pⁿᵉ) ≡ 1, i.e. p + p² + … + pⁿᵉ ≡ 0, modulo q = 43 and q = 47 for every prime p and every e ≥ 1. The conditions found below only ask n to be a multiple of certain numbers, so ne then works too.",
    "Taking p ≡ 1 (mod q) gives n ≡ 0, so q divides n. Taking p of every other non-zero remainder needs pⁿ ≡ 1, so q − 1 divides n (some p is a primitive root).",
    "These conditions are also enough, so n = lcm(43, 42, 47, 46) = 2·3·7·23·43·47.",
    "The sum of the prime factors is 2 + 3 + 7 + 23 + 43 + 47 = 125.")
add(A + "15", "S is the set of positive integers k for which the parabolas y = x² − k and x = 2(y − 20)² − k meet in four distinct points that lie on a circle of radius at most 21. Find the least plus the greatest element of S.", "285",
    "Twice the first equation plus the second gives 2x² + 2y² − x − 82y + 800 − 3k = 0, a circle through all the common points, centred at (1/4, 41/2) with r² = 325/16 + 3k/2.",
    "r ≤ 21 gives 3k/2 ≤ 441 − 325/16, so k ≤ 280.",
    "Four points need the vertex (−k, 20) of the sideways parabola to lie on or outside the upright one, i.e. k² − k ≥ 20, so k ≥ 5. At k = 5 the vertex itself is one of four crossing points; for smaller k there are only two (checked by solving for every k).",
    "S runs from 5 to 280, so the answer is 285.")

# ------------------------------------------------------------------ AIME II
add(B + "1", "Find the average of all three-digit palindromes.", "550",
    "A three-digit palindrome is 101a + 10b with a from 1 to 9 and b from 0 to 9, all combinations equally often.",
    "The average of a is 5 and of b is 4.5, so the average palindrome is 505 + 45 = 550.")
add(B + "2", "Equilateral triangle ABC has side 840. D is on the same side of BC as A with BD ⟂ BC. The line through D parallel to BC meets AB at E and AC at F. G lies on that line beyond F so that triangle AFG is isosceles, and [AFG] : [BED] = 8 : 9. Find AF.", "336",
    "Let h = BD, the height of the line above BC. Then BE = 2h/√3 and DE = h/√3, so [BED] = h²/(2√3).",
    "Angle AFG is 120°, so the isosceles triangle has FA = FG = x and [AFG] = (√3/4)x².",
    "The ratio gives 3x²/(2h²) = 8/9, so x = 4h/(3√3). Also triangle AEF is equilateral with side x = 840 − 2h/√3.",
    "Then 10h/(3√3) = 840, h = 252√3 and AF = 4·252/3 = 336.")
add(B + "3", "How many orderings x₁, …, x₅ of 1, 2, 3, 4, 5 make x₁x₂x₃ + x₂x₃x₄ + x₃x₄x₅ + x₄x₅x₁ + x₅x₁x₂ divisible by 3?", "80",
    "Think of the five places in a circle. Every product containing 3 is 0 modulo 3, so only the two triples avoiding 3 count.",
    "If 3 is in place 1, those triples give x₃x₄(x₂ + x₅), and x₃x₄ is not a multiple of 3. So we need x₂ + x₅ ≡ 0 (mod 3): the two neighbours of 3 are one of {1, 4} and one of {2, 5}.",
    "That is 4·2 ordered choices for the neighbours and 2 for the rest: 16 orderings for each of the 5 places of 3.",
    "Total 80.")
add(B + "4", "−20 is a root of x³ + ax + b and −21 is a root of x³ + cx² + d (a, b, c, d real). The two cubics share a complex root m + i√n with m, n positive integers. Find m + n.", "330",
    "The first cubic has roots −20 and m ± i√n. It has no x² term, so the roots add to 0: m = 10.",
    "The second has roots −21 and m ± i√n and no x term, so the sum of products of pairs is 0: (m² + n) − 42m = 0.",
    "So 100 + n = 420, n = 320 and m + n = 330.")
add(B + "5", "For s > 0, τ(s) is the set of obtuse triangles with area s and two sides 4 and 10. The values of s for which τ(s) is non-empty and all its triangles are congruent form an interval [a, b). Find a² + b².", "736",
    "Area s = 20 sin θ, where θ is the angle between the sides 4 and 10. For s < 20 there are two choices: an obtuse θ (always an obtuse triangle) and the acute one.",
    "With θ acute, the triangle is obtuse only at the angle facing 10, which needs the third side c² = 116 − 80 cos θ below 84, i.e. cos θ > 2/5, i.e. s < 20√(21/25) = √336.",
    "So all triangles are congruent exactly when √336 ≤ s < 20 (at s = 20 the triangle is right).",
    "a² + b² = 336 + 400 = 736.")
add(B + "6", "How many ordered pairs (A, B) of subsets of {1, 2, 3, 4, 5} satisfy |A|·|B| = |A ∩ B|·|A ∪ B|?", "454",
    "Always |A| + |B| = |A ∩ B| + |A ∪ B|. Equal sums and equal products mean {|A|, |B|} = {|A ∩ B|, |A ∪ B|}, so one set contains the other.",
    "Pairs with A ⊆ B: each element is in neither, B only, or both: 3⁵ = 243. Same for B ⊆ A. Pairs counted twice are A = B: 2⁵ = 32.",
    "Total 243 + 243 − 32 = 454.")
add(B + "7", "Reals a, b, c, d satisfy a + b = −3, ab + bc + ca = −4, abc + bcd + cda + dab = 14 and abcd = 30. Then a² + b² + c² + d² = m/n in lowest terms. Find m + n.", "145",
    "Let x = ab. The second equation is x + c(a + b) = −4, so c = (x + 4)/3. From abcd = 30, d = 90/(x(x + 4)).",
    "The third equation is ab(c + d) + cd(a + b) = 14. Substituting and clearing denominators gives w² − 42w − 1080 = 0 with w = x(x + 4), so w = 60 or −18.",
    "w = −18 has no real x. w = 60 gives x = 6 (then a, b are not real) or x = −10, giving {a, b} = {2, −5}, c = −2, d = 3/2.",
    "Sum of squares 4 + 25 + 4 + 9/4 = 141/4, so m + n = 145.")
add(B + "8", "An ant walks on the edges of a cube, starting at a bottom vertex. Its first move goes to one of the three neighbours at random; after that it never goes straight back, choosing between the other two neighbours at random. The probability it is on the top face after exactly 8 moves is m/n in lowest terms. Find m + n.", "49",
    "Only vertical moves change the face, so we need an odd number of vertical moves in 8.",
    "Right after a vertical move both allowed moves are horizontal. After a horizontal move, the next is vertical or horizontal with probability 1/2 each. The first move is vertical with probability 1/3.",
    "Tracking (type of last move, parity of vertical moves) for 8 moves, the chance of being on top goes 1/3, 2/3, 2/3, 1/2, 5/12, 11/24, 25/48, 17/32.",
    "So m + n = 17 + 32 = 49.")
add(B + "9", "How many ordered pairs (m, n) with m, n in {1, …, 30} have gcd(2ᵐ + 1, 2ⁿ − 1) > 1?", "295",
    "Write v(k) for the power of 2 in k. The gcd is more than 1 exactly when v(n) > v(m).",
    "Why: a prime dividing both has order d with d | 2m, d ∤ m and d | n, forcing v(n) ≥ v(d) = v(m) + 1. Conversely if v(n) > v(m) = s, then 2^(2^s) + 1 ≥ 3 divides both numbers.",
    "Among 1 to 30, v = 0, 1, 2, 3, 4 for 15, 8, 4, 2, 1 numbers.",
    "Count: 8·15 + 4·23 + 2·27 + 1·29 = 120 + 92 + 54 + 29 = 295.")
add(B + "10", "Two spheres of radius 36 and one of radius 13 each touch the other two from outside, and all three touch two planes 𝒫 and 𝒬 meeting in line ℓ. Find the distance from ℓ to the point where the small sphere touches 𝒫, as m/n in lowest terms, and give m + n.", "335",
    "Let 2φ be the angle between the planes. Each centre lies in the bisecting plane, at distance r/sin φ from ℓ.",
    "The two big spheres touch, so their centres are 72 apart along ℓ, and the small centre is midway along ℓ, 36 from each. Tangency to a big sphere gives (36 − 13)²/sin²φ + 36² = 49², so 23/sin φ = √1105.",
    "Then cot φ = √(1105 − 529)/23 = 24/23.",
    "The small sphere touches 𝒫 at distance 13 cot φ = 312/23 from ℓ, so m + n = 335.")
add(B + "11", "A teacher gives four perfectly logical students one number each from a set S of four consecutive two-digit integers, and says one number in S is a multiple of 6 and a different one a multiple of 7. Asked whether they know S, all four say no at once; after hearing that, each one knows S. Find the sum of all possible values of the largest element of S.", "258",
    "List all sets {s, …, s + 3} that fit the clue. Their smallest elements are 11, 12, 18, 21, 27, 28, 33, 34, 35, 46, 47, 48, 53, 54, 60, 63, 69, 70, 75, 76, 77, 88, 89, 90, 95, 96.",
    "A student knows S at once if their number lies in only one candidate set. All four said no, so every number in S lies in at least two candidates. That rules out every set except the middle of each run of three: 34, 47, 76, 89.",
    "These four sets share no numbers, so after the 'no' each student can tell, as stated.",
    "Largest elements 37 + 50 + 79 + 92 = 258.")
add(B + "12", "A convex quadrilateral has area 30 and sides 5, 6, 9, 7 in order. If θ is the acute angle between its diagonals, tan θ = m/n in lowest terms. Find m + n.", "47",
    "With diagonals p and q: area = ½pq sin θ, so pq sin θ = 60.",
    "For any quadrilateral, 2pq cos θ = |a² + c² − b² − d²| = |25 + 81 − 36 − 49| = 21, so pq cos θ = 21/2.",
    "tan θ = 60/(21/2) = 40/7, so m + n = 47.")
add(B + "13", "Find the least positive integer n for which 2ⁿ + 5ⁿ − n is a multiple of 1000.", "797",
    "Small n fail directly, so take n ≥ 3. Mod 8: 2ⁿ ≡ 0, so 5ⁿ ≡ n. Since 5ⁿ is 5 or 1 mod 8 as n is odd or even, n is odd with n ≡ 5 (mod 8).",
    "Mod 125: 5ⁿ ≡ 0, so we need 2ⁿ ≡ n (mod 125). Powers of 2 repeat every 100 mod 125.",
    "Checking n ≡ 5 (mod 8) in increasing order, the first with 2ⁿ ≡ n (mod 125) is n = 797 (both sides are 47).",
    "So n = 797.")
add(B + "14", "Acute triangle ABC has circumcentre O and centroid G. X is where the tangent to the circumcircle at A meets the line through G perpendicular to GO, and Y is where line XG meets BC. Angles ABC, BCA and XOY are in the ratio 13 : 2 : 17. Angle BAC is m/n degrees in lowest terms. Find m + n.", "592",
    "∠XAO = ∠XGO = 90°, so A and G lie on the circle with diameter OX. With M the midpoint of BC, ∠OMY = ∠OGY = 90°, so M and G lie on the circle with diameter OY.",
    "Hence ∠XOG = ∠XAM and ∠GOY = ∠GMY. These are two angles of the triangle made by the tangent at A, the median AM and line BC. The tangent meets BC at angle B − C, so ∠XOY = 180° − (B − C).",
    "With B = 13k, C = 2k: 17k = 180 − 11k, so k = 45/7.",
    "∠BAC = 180 − 15k = 585/7, so m + n = 592.")
add(B + "15", "f(n) = √n if n is a square and 1 + f(n + 1) otherwise; g(n) = √n if n is a square and 2 + g(n + 2) otherwise. Find the least positive integer n with f(n)/g(n) = 4/7.", "258",
    "If k² is the least square ≥ n, then f(n) = k² − n + k. If m² is the least square ≥ n with m² of the same parity as n, then g(n) = m² − n + m, with m = k or k + 1.",
    "The ratio is not 1, so m = k + 1. Then 7(k² + k − n) = 4((k + 1)² + k + 1 − n) gives n = k² − (5k + 8)/3.",
    "n must have the opposite parity to k and satisfy (k − 1)² < n. The parity rule forces k odd with k ≡ 2 (mod 3): k = 5 gives 14 and k = 11 gives 100, both too small; k = 17 gives 258.",
    "Check: f(258) = 31 + 17 = 48 and g(258) = 66 + 18 = 84, ratio 4/7. So n = 258.")
