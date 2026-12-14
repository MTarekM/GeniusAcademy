"""AIME 2005 I and II: our own restatements and worked solutions.

29 of 30 problems (I13 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2005-Q", "OFF-AIMEII-2005-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Six equal circles form a ring, each touching its two neighbours, and all touch a circle C of radius 30 from inside. Let K be the area inside C but outside the six circles. Find ⌊K⌋.", "942",
    "The six centres form a regular hexagon of side 2r, so each centre is 2r from the centre of C.",
    "Touching C from inside: 2r + r = 30, so r = 10.",
    "K = 900π − 6 · 100π = 300π ≈ 942.48, so ⌊K⌋ = 942.")

add(A + "2", "S_k is the arithmetic sequence 1, 1 + k, 1 + 2k, … For how many positive integers k does S_k contain 2005?", "12",
    "2005 is in S_k exactly when k divides 2004.",
    "2004 = 2² · 3 · 167 has 3 · 2 · 2 = 12 divisors.",
    "So 12 values of k.")

add(A + "3", "How many positive integers have exactly three proper divisors (divisors other than the number itself), all less than 50?", "109",
    "Three proper divisors means four divisors in all, so the number is p³ or pq for primes p < q.",
    "p³ has proper divisors 1, p, p², so p² < 50: p = 2, 3, 5, 7. That gives 4.",
    "pq has proper divisors 1, p, q, so both primes are below 50. There are 15 such primes and C(15, 2) = 105 pairs.",
    "Total 4 + 105 = 109.")

add(A + "4", "A band in a square formation has 5 members left over. In a formation with 7 more rows than columns, nobody is left over. What is the largest possible size of the band?", "294",
    "n = k² + 5 = m(m + 7).",
    "Multiply by 4: (2m + 7)² − 49 = 4k² + 20, so (2m + 7)² − (2k)² = 69 and (2m + 7 − 2k)(2m + 7 + 2k) = 69.",
    "69 = 1 · 69 gives 2m + 7 = 35, m = 14. 69 = 3 · 23 gives 2m + 7 = 13, m = 3.",
    "The larger band is 14 · 21 = 294.")

add(A + "5", "Robert has 4 identical gold coins and 4 identical silver coins, each with a face engraved on one side only. He stacks all eight so that no two touching coins are face to face. How many different stacks are possible?", "630",
    "Choose which positions hold gold coins: C(8, 4) = 70.",
    "Two coins are face to face when the lower one has its face up and the upper one has its face down. So once a coin is face up, every coin above it must be face up too.",
    "The orientations are some face-down coins at the bottom and face-up coins above: 9 choices (0 to 8 face down).",
    "70 · 9 = 630.")

add(A + "6", "Let P be the product of the non-real roots of x⁴ − 4x³ + 6x² − 4x = 2005. Find ⌊P⌋.", "45",
    "Add 1 to both sides: (x − 1)⁴ = 2006.",
    "So x − 1 is ±2006^(1/4) or ±i · 2006^(1/4). The non-real roots are 1 ± i · 2006^(1/4).",
    "Their product is 1 + √2006 ≈ 1 + 44.79 = 45.79, so ⌊P⌋ = 45.")

add(A + "7", "Quadrilateral ABCD has BC = 8, CD = 12, AD = 10 and angles A and B both 60°. AB = p + √q with positive integers p, q. Find p + q.", "150",
    "Extend AD and BC to meet at E. Triangle ABE has two 60° angles, so it is equilateral with side s = AB.",
    "Then ED = s − 10, EC = s − 8 and angle E = 60°. The law of cosines in triangle ECD: 144 = (s − 10)² + (s − 8)² − (s − 10)(s − 8).",
    "This simplifies to s² − 18s − 60 = 0, so s = 9 + √141.",
    "p + q = 9 + 141 = 150.")

add(A + "8", "The equation 2^(333x − 2) + 2^(111x + 2) = 2^(222x + 1) + 1 has three real roots, which add to m/n in lowest terms. Find m + n.", "113",
    "Let t = 2^(111x). The equation becomes t³/4 + 4t = 2t² + 1, that is t³ − 8t² + 16t − 4 = 0.",
    "The three roots t₁, t₂, t₃ multiply to 4, and t₁t₂t₃ = 2^(111(x₁ + x₂ + x₃)).",
    "So 111(x₁ + x₂ + x₃) = 2 and the sum is 2/111, giving m + n = 113.")

add(A + "9", "Each of 27 unit cubes has four faces painted orange, and its two unpainted faces share an edge. The cubes are put together at random, in random orientations, into a 3 × 3 × 3 cube. The probability that the whole outside is orange is p^a/(q^b r^c) for distinct primes p, q, r. Find a + b + c + p + q + r.", "74",
    "A cube has 12 equally likely positions for its unpainted pair (one per edge). The centre cube can face any way.",
    "A face-centre cube needs its one visible face painted: 2 of its 6 faces are bare, so the chance is 2/3. There are 6 of these.",
    "An edge cube shows two adjacent faces. The bare pair must avoid both; 5 of the 12 adjacent pairs do, so 5/12. There are 12 of these.",
    "A corner cube shows three faces; the bare pair must be among the other three, which are pairwise adjacent: 3/12 = 1/4. There are 8 of these.",
    "(2/3)⁶(5/12)¹²(1/4)⁸ = 5¹²/(2³⁴ · 3¹⁸). Sum 12 + 34 + 18 + 5 + 2 + 3 = 74.")

add(A + "10", "Triangle ABC has area 70, B = (12, 19), C = (23, 20) and A = (p, q). The median from A has slope −5. Find the largest possible p + q.", "47",
    "The midpoint of BC is (17.5, 19.5), so q − 19.5 = −5(p − 17.5), that is q = −5p + 107.",
    "Area 70 means |11(q − 19) − (p − 12)| = 140, using C − B = (11, 1).",
    "Substituting q: |−56p + 980| = 140, so p = 15 (q = 32) or p = 20 (q = 7).",
    "The largest p + q is 47.")

add(A + "11", "A semicircle of diameter d fits inside a square of side 8. The largest d is m − √n. Find m + n.", "544",
    "The best position has the diameter cutting off a corner at 45°, its ends on two sides, and the arc touching the other two sides.",
    "Put the square at [0, 8]² with the arc touching x = 8 and y = 8. The centre is (c, c) and the radius r, so c + r = 8, and the diameter's ends (c ± r/√2, c ∓ r/√2) reach the axes when c = r/√2.",
    "r(1 + 1/√2) = 8 gives r = 16 − 8√2, so d = 32 − 16√2 = 32 − √512.",
    "m + n = 32 + 512 = 544.")

add(A + "12", "τ(n) is the number of divisors of n and S(n) = τ(1) + ⋯ + τ(n). Let a be how many n ≤ 2005 have S(n) odd and b how many have it even. Find |a − b|.", "25",
    "τ(n) is odd only for squares, so S(n) has the parity of the number of squares up to n, which is ⌊√n⌋.",
    "⌊√n⌋ = k for 2k + 1 values of n, except k = 44 covers only 1936 to 2005 (70 values).",
    "Odd k from 1 to 43 give 2(1 + 3 + ⋯ + 43) + 22 = 990. Even k from 2 to 42 give 2(2 + ⋯ + 42) + 21 = 945, plus 70 for k = 44: 1015.",
    "|990 − 1015| = 25.")

add(A + "14", "Points A(0, 12), B(10, 9), C(8, 0) and D(−4, 7) each lie on a different side of a square S, and there is only one such square. Let K be its area. Find 10K mod 1000.", "936",
    "Opposite sides of a square are equally far apart in both directions. If A and C are on opposite sides, then turning AC by 90° and adding it to B gives a point E on the side through D.",
    "AC = (8, −12). Turning it gives (−12, −8), so E = B + (−12, −8) = (−2, 1). Line DE has slope −3.",
    "So the sides are the lines 3x + y = constant through D and B (constants −5 and 39) and the lines x − 3y = constant through A and C (−36 and 8). Both pairs are 44/√10 apart.",
    "K = 44²/10 = 193.6, so 10K = 1936, which leaves 936.")

add(A + "15", "Triangle ABC has BC = 20. Its incircle cuts the median AD into three equal parts. The area is m√n with n squarefree. Find m + n.", "38",
    "Let AD = 3t. The power of A and of D with respect to the incircle are both t · 2t = 2t², so the tangent lengths from A and from D are equal.",
    "From A the tangent is s − a; from D it is |b − c|/2. With c < b: (b + c − 20)/2 = (b − c)/2, so c = 10.",
    "The median satisfies AD² = (2b² + 2c² − a²)/4 = (b² − 100)/2, and 2t² = (s − a)² = (b − 10)²/4.",
    "So 9(b − 10)²/8 = (b² − 100)/2, giving 9(b − 10) = 4(b + 10) and b = 26.",
    "Sides 10, 20, 26: s = 28, area √(28 · 18 · 8 · 2) = 24√14, so m + n = 38.")

add(B + "1", "A deck has n ≥ 6 different cards. The number of 6-card sets is 6 times the number of 3-card sets. Find n.", "13",
    "C(n, 6)/C(n, 3) = (n − 3)(n − 4)(n − 5)/120.",
    "Setting this to 6 gives (n − 3)(n − 4)(n − 5) = 720 = 10 · 9 · 8.",
    "So n = 13.")

add(B + "2", "Nine wrapped rolls (three nut, three cheese, three fruit, all looking the same) are put at random into three bags of three. The chance each bag has one of each kind is m/n in lowest terms. Find m + n.", "79",
    "First bag: 3 · 3 · 3 = 27 good choices out of C(9, 3) = 84, chance 9/28.",
    "Second bag, from two of each kind: 8 good out of C(6, 3) = 20, chance 2/5. The last bag is then right automatically.",
    "(9/28)(2/5) = 9/70, so m + n = 79.")

add(B + "3", "An infinite geometric series has sum 2005. Squaring every term gives a series whose sum is 10 times as large. The ratio is m/n in lowest terms. Find m + n.", "802",
    "a/(1 − r) = 2005 and a²/(1 − r²) = 20050.",
    "Dividing the second by the first: a/(1 + r) = 10.",
    "So 2005(1 − r) = 10(1 + r), giving r = 1995/2015 = 399/403.",
    "m + n = 802.")

add(B + "4", "How many positive integers divide at least one of 10¹⁰, 15⁷ and 18¹¹?", "435",
    "Divisor counts: 10¹⁰ = 2¹⁰5¹⁰ has 121, 15⁷ = 3⁷5⁷ has 64, 18¹¹ = 2¹¹3²² has 276.",
    "Shared divisors are divisors of the gcds: 5⁷ (8), 2¹⁰ (11) and 3⁷ (8). All three share only 1.",
    "121 + 64 + 276 − 8 − 11 − 8 + 1 = 435.")

add(B + "5", "How many integer pairs (a, b) with 2 ≤ a, b ≤ 2005 satisfy log_a b + 6 log_b a = 5?", "54",
    "With y = log_a b the equation is y + 6/y = 5, so y = 2 or 3.",
    "b = a² needs a ≤ 44: 43 pairs. b = a³ needs a ≤ 12: 11 pairs.",
    "Total 54.")

add(B + "6", "Cards 1 to 2n are stacked top to bottom. The top n form pile A and the rest pile B. A new stack is built from the bottom up taking alternately from the tops of B and A: card n + 1 at the bottom, then card 1, then n + 2, then 2, and so on. A stack is magical if at least one card from each pile ends up in its old position. Find the size of the magical stack in which card 131 keeps its place.", "392",
    "Counting from the top of the new stack: card n is first, 2n second, n − 1 third, and so on. Card k ≤ n lands at 2(n − k) + 1 and card n + j at 2(n − j) + 2.",
    "If card 131 is from A: 2(n − 131) + 1 = 131 gives n = 196. (From B the equation has no whole solution.)",
    "A card from B stays put when 2n − 2j + 2 = n + j, that is 3j = n + 2 = 198, j = 66, which works. So the stack is magical.",
    "It has 2n = 392 cards.")

add(B + "7", "x = 4/((√5 + 1)(⁴√5 + 1)(⁸√5 + 1)(¹⁶√5 + 1)). Find (x + 1)⁴⁸.", "125",
    "Multiply the denominator by ¹⁶√5 − 1. Each step (u − 1)(u + 1) = u² − 1 collapses the product to 5 − 1 = 4.",
    "So the denominator is 4/(¹⁶√5 − 1) and x = ¹⁶√5 − 1.",
    "(x + 1)⁴⁸ = 5³ = 125.")

add(B + "8", "Circles C₁ (radius 4) and C₂ (radius 10) touch each other from outside and both touch circle C₃ from inside, with all three centres in a line. A chord of C₃ is also a common outer tangent of C₁ and C₂. Its length is m√n/p with m, p coprime and n squarefree. Find m + n + p.", "405",
    "C₃ has radius 14. Put its centre at 0 on a line, with C₁'s centre at −10 and C₂'s at 4.",
    "The distance from a point on the line of centres to the tangent changes at a steady rate: 4 at −10 and 10 at 4, so 3/7 per unit and 58/7 at the centre of C₃.",
    "Half the chord is √(196 − (58/7)²) = √6240/7 = 4√390/7.",
    "Chord = 8√390/7, so m + n + p = 8 + 390 + 7 = 405.")

add(B + "9", "For how many positive integers n ≤ 1000 does (sin t + i cos t)ⁿ = sin nt + i cos nt hold for every real t?", "250",
    "sin t + i cos t = i(cos t − i sin t) = i e^(−it).",
    "The left side is iⁿe^(−int) and the right side is i e^(−int).",
    "So iⁿ = i, meaning n ≡ 1 (mod 4). From 1 to 1000 that is 250 values.")

add(B + "10", "O is a regular octahedron and C is the cube whose corners are the centres of O's faces. The volume of O over the volume of C is m/n in lowest terms. Find m + n.", "11",
    "Take O with corners (±1, 0, 0), (0, ±1, 0), (0, 0, ±1). Its volume is 4/3.",
    "Face centres are (±1/3, ±1/3, ±1/3), a cube of side 2/3 and volume 8/27.",
    "(4/3)/(8/27) = 9/2, so m + n = 11.")

add(B + "11", "a₀ = 37, a₁ = 72, a_m = 0 and a_(k+1) = a_(k−1) − 3/a_k for k = 1 to m − 1. Find m.", "889",
    "Multiply by a_k: a_k a_(k+1) = a_(k−1)a_k − 3. So the product of neighbours drops by 3 each step.",
    "It starts at 37 · 72 = 2664 and reaches a_(m−1)a_m = 0 after m − 1 steps.",
    "2664 = 3(m − 1), so m = 889.")

add(B + "12", "Square ABCD has centre O and side 900. E and F are on AB with E between A and F, AE < BF, angle EOF = 45° and EF = 400. BF = p + q√r with r squarefree. Find p + q + r.", "307",
    "Let G be the midpoint of AB, so OG = 450. Write GE = a and GF = b, with a + b = 400.",
    "tan(EOG) = a/450 and tan(FOG) = b/450 add up to a 45° angle: (a + b)/450 = 1 − ab/450², so ab = 202500 − 180000 = 22500.",
    "a and b are roots of t² − 400t + 22500 = 0: 200 ± 50√7. AE < BF means a > b, so b = 200 − 50√7.",
    "BF = 450 − b = 250 + 50√7, so p + q + r = 307.")

add(B + "13", "P(x) has integer coefficients, P(17) = 10 and P(24) = 17. The equation P(n) = n + 3 has two different integer solutions n₁, n₂. Find n₁n₂.", "418",
    "Let Q(n) = P(n) − n − 3. Then Q(17) = Q(24) = −10, so Q(n) = (n − 17)(n − 24)R(n) − 10 with R having integer coefficients.",
    "An integer root needs (n − 17)(n − 24)R(n) = 10, so (n − 17)(n − 24) divides 10. The two factors differ by 7.",
    "Only 2 · (−5) and 5 · (−2) work, giving n = 19 and n = 22.",
    "n₁n₂ = 418.")

add(B + "14", "Triangle ABC has AB = 13, BC = 15, CA = 14. D on BC has CD = 6, and E on BC makes angle BAE equal to angle CAD. BE = p/q in lowest terms. Find q.", "463",
    "AD and AE are mirror images in the angle bisector at A, so (BD/DC)(BE/EC) = (AB/AC)².",
    "BD/DC = 9/6, so BE/EC = (169/196)(6/9) = 169/294.",
    "BE = 15 · 169/463 = 2535/463, already in lowest terms, so q = 463.")

add(B + "15", "w₁ is x² + y² + 10x − 24y − 87 = 0 and w₂ is x² + y² − 10x − 24y + 153 = 0. Let m be the smallest positive a for which the line y = ax passes through the centre of a circle touching w₂ from outside and w₁ from inside. m² = p/q in lowest terms. Find p + q.", "169",
    "w₁ has centre (−5, 12) and radius 16; w₂ has centre (5, 12) and radius 4.",
    "A circle of radius r with centre X has |X − w₂ centre| = r + 4 and |X − w₁ centre| = 16 − r, so the distances add to 20. X lies on the ellipse x²/100 + (y − 12)²/75 = 1.",
    "The smallest slope through the origin is the tangent: 3x² + 4(ax − 12)² = 300 must have a double root, so 96²a² = 4 · 276(3 + 4a²), giving a² = 69/100.",
    "p + q = 69 + 100 = 169.")
