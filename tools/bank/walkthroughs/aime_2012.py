"""AIME 2012 I and II: our own restatements and worked solutions.

26 of 30 problems (I7, I8, I15 and II5 need figures our source lacks; they stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2012-Q", "OFF-AIMEII-2012-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "How many three-digit numbers abc (digits may repeat) with a ≠ 0 and c ≠ 0 have both abc and its reverse cba divisible by 4?", "40",
    "A number is divisible by 4 exactly when its last two digits are. So 10b + c and 10b + a must both be multiples of 4.",
    "That forces a and c to be even. If b is even, the last digit must be 0, 4 or 8, and since a, c ≠ 0 they come from {4, 8}.",
    "If b is odd, the last digit must be 2 or 6, so a, c come from {2, 6}.",
    "Count: 5 even b × 2 × 2 plus 5 odd b × 2 × 2 = 20 + 20 = 40.")

add(A + "2", "An arithmetic sequence has terms adding to 715. Add 1 to the first term, 3 to the second, 5 to the third, and in general the k-th odd number to the k-th term. The new terms add to 836. Find the sum of the first, middle and last terms of the original sequence.", "195",
    "The added amounts are the first n odd numbers, which add to n². So n² = 836 − 715 = 121 and n = 11.",
    "With 11 terms the middle term is the average: 715/11 = 65.",
    "First plus last is twice the average, 130. So the requested sum is 130 + 65 = 195.")

add(A + "3", "Nine diners order meals: three beef, three chicken, three fish. The waiter hands out the nine meals at random. In how many ways can the meal types be handed out so that exactly one diner gets the type they ordered?", "216",
    "Pick the one lucky diner: 9 ways. Say they ordered beef. Now 2 beef, 3 chicken and 3 fish diners remain, with 2 beef, 3 chicken and 3 fish meals, and nobody may get their own type.",
    "Let k beef meals go to chicken diners and 2 − k to fish diners. Then the chicken diners also get 3 − k fish, the fish diners get 1 + k chicken, and the beef diners get the 2 − k chicken and k fish left.",
    "k = 0: 1 · 3 · 1 = 3 ways. k = 1: 3 · 3 · 2 = 18 ways. k = 2: 3 · 1 · 1 = 3 ways. That is 24.",
    "Total 9 × 24 = 216.")

add(A + "4", "Two friends share one horse to escape a town, using hitching posts at every mile. Friend S rides first to post 1, ties the horse and walks on; friend B walks to the horse, rides until passing S, leaves the horse at the next post and walks; and they keep swapping like this. The horse goes 6 mph, B walks 4 mph and S walks 2.5 mph. The first time they meet exactly at a milepost they are n miles out and have travelled t minutes. Find n + t.", "279",
    "Say they meet at post n after B has walked a miles and S has walked c miles. The horse was ridden over every stretch exactly once, so the ridden parts add to n: (n − a) + (n − c) = n, so a + c = n.",
    "Both took the same time: a/4 + (n − a)/6 = c/2.5 + (n − c)/6, which gives a/12 = 7c/30, so a = 14c/5.",
    "With a + c = n this gives c = 5n/19 and a = 14n/19. Following the swaps exactly (checked step by step with exact fractions), the first meeting at a post is at n = 19, with a = 14 and c = 5.",
    "Time: 14/4 + 5/6 = 13/3 hours = 260 minutes. So n + t = 19 + 260 = 279.")

add(A + "5", "Let B be the set of 13-digit binary strings (leading zeros allowed) with exactly 5 zeros and 8 ones, read as numbers. Over all ordered pairs from B, how many times does subtracting one from the other give exactly 1?", "330",
    "If x − y = 1, then x ends in 1 followed by k zeros and y is the same except it ends in 0 followed by k ones.",
    "x and y have the same number of ones only when k = 1, so x ends in 10 and y ends in 01, with the first 11 digits shared.",
    "Those 11 digits hold 4 zeros and 7 ones: C(11, 4) = 330 choices.")

add(A + "6", "Complex numbers z and w satisfy z¹³ = w and w¹¹ = z, and the imaginary part of z is sin(mπ/n) for coprime positive integers m < n. Find n.", "71",
    "Then z¹⁴³ = z. The imaginary part sin(mπ/n) is not 0, so z ≠ 0 and z¹⁴² = 1.",
    "So z = e^(2πik/142) = e^(πik/71), with imaginary part sin(kπ/71).",
    "71 is prime, so any valid k < 71 is coprime to it, and n = 71.")

add(A + "9", "Positive reals x, y, z satisfy 2 log_x(2y) = 2 log_{2x}(4z) = log_{2x⁴}(8yz), and this common value k is not 0. Then xy⁵z = 1/2^(p/q) in lowest terms. Find p + q.", "49",
    "Rewrite: 2y = x^(k/2), 4z = (2x)^(k/2) and 8yz = (2x⁴)^k.",
    "Multiplying the first two: 8yz = 2^(k/2) x^k. Comparing with the third: 2^(k/2) x^k = 2^k x^(4k), so x^(3k) = 2^(−k/2). Since k ≠ 0, x = 2^(−1/6).",
    "Then xy⁵z = x · x^(5k/2)/32 · (2x)^(k/2)/4 = 2^(k/2) x^(1+3k)/128 = x/128, because x^(3k) = 2^(−k/2).",
    "So xy⁵z = 2^(−1/6 − 7) = 1/2^(43/6), and p + q = 49.")

add(A + "10", "Take every perfect square whose last three digits are 256 and delete those three digits, getting the set T (for example 256 gives 0). Find the tenth smallest element of T, modulo 1000.", "170",
    "We need x² ≡ 256 (mod 1000), that is modulo 8 and modulo 125.",
    "Modulo 125, x ≡ ±16. Modulo 8, x² ≡ 0 means x ≡ 0 (mod 4). Combining, x ≡ 16 or 484 (mod 500).",
    "In order the values of x are 16, 484, 516, 984, 1016, 1484, 1516, 1984, 2016, 2484. Larger x gives a larger element of T.",
    "The tenth is (2484² − 256)/1000 = 6170, which leaves 170.")

add(A + "11", "A frog at (0, 0) may jump by (7, 2), (2, 7), (−5, −10) or (−10, −5), any number of times. How many points (x, y) with |x| + |y| ≤ 100 can it reach? Give the answer modulo 1000.", "373",
    "Every jump keeps x + y a multiple of 3 and x − y a multiple of 5. These jumps point in all directions, and a search confirms every point meeting both conditions in the region is reachable.",
    "Write u = x + y and v = x − y. Then |x| + |y| = max(|u|, |v|), and u, v must have the same parity.",
    "Multiples of 3 in [−100, 100]: 33 even and 34 odd. Multiples of 5: 21 even and 20 odd.",
    "Count 33 · 21 + 34 · 20 = 693 + 680 = 1373, which leaves 373.")

add(A + "12", "Triangle ABC has a right angle at C. Points D and E on AB, with D between A and E, are such that CD and CE split angle C into three equal parts. If DE/BE = 8/15, then tan B = m√p/n with m, n coprime and p squarefree. Find m + n + p.", "18",
    "CE bisects angle DCB (two 30° parts), so DE/EB = CD/CB = 8/15. Scale so that CD = 8 and CB = 15.",
    "Angle DCB is 60°, so DB² = 64 + 225 − 8 · 15 = 169 and DB = 13.",
    "cos B = (15² + 13² − 8²)/(2 · 15 · 13) = 330/390 = 11/13, so sin B = 4√3/13.",
    "tan B = 4√3/11, and m + n + p = 4 + 11 + 3 = 18.")

add(A + "13", "Three circles share a centre and have radii 3, 4 and 5. An equilateral triangle has one corner on each circle. Its largest possible area is a + (b/c)√d with b, c coprime and d squarefree. Find a + b + c + d.", "41",
    "Call the corners P, Q, R on the circles of radius 3, 4, 5 and the centre O. A 60° turn about P takes Q to R; let it take O to O′.",
    "Then POO′ is equilateral with side 3, O′R = OQ = 4, and OR = 5. So triangle OO′R has sides 3, 4, 5 with a right angle at O′.",
    "The angle PO′R is 60° + 90° = 150° in the larger case, so s² = PR² = 3² + 4² − 2·3·4·cos 150° = 25 + 12√3.",
    "Area = (√3/4)s² = 9 + (25/4)√3, so a + b + c + d = 9 + 25 + 4 + 3 = 41.")

add(A + "14", "Complex numbers a, b, c are the roots of z³ + qz + r, and |a|² + |b|² + |c|² = 250. In the plane they form a right triangle with hypotenuse h. Find h².", "375",
    "There is no z² term, so a + b + c = 0 and the triangle's centroid is at 0.",
    "For any triangle, the squared distances from the centroid add to one third of the sum of the squared sides.",
    "In a right triangle the squared sides add to h² + h² = 2h², so 250 = 2h²/3.",
    "h² = 375.")

add(B + "1", "How many ordered pairs of positive integers (m, n) satisfy 20m + 12n = 2012?", "34",
    "Divide by 4: 5m + 3n = 503.",
    "Modulo 3: 2m ≡ 2, so m ≡ 1 (mod 3).",
    "n > 0 needs 5m < 503, so m ≤ 100. The values m = 1, 4, …, 100 give 34 pairs.")

add(B + "2", "Two geometric sequences share the same ratio, with a₁ = 27 and b₁ = 99, and a₁₅ = b₁₁. Find a₉.", "363",
    "27r¹⁴ = 99r¹⁰, so r⁴ = 11/3.",
    "a₉ = 27r⁸ = 27 · (11/3)² = 27 · 121/9 = 363.")

add(B + "3", "A division has three departments, each with two male and two female professors. A committee of six must have three men and three women, and two professors from each department. How many committees are possible?", "88",
    "Each department sends two men, two women, or one of each (that last in 2 · 2 = 4 ways).",
    "If every department sends one of each, there are 4³ = 64 committees.",
    "Otherwise one department sends two men, another two women and the third one of each: 3! = 6 arrangements, each with 4 choices, so 24.",
    "Total 64 + 24 = 88.")

add(B + "4", "Three cyclists start at the north-east corner of a rectangular field whose longer side runs east–west. Ana (8.6 m/s) rides along the edge heading west first, Bob (6.2 m/s) rides along the edge heading south first, and Cao (5 m/s) rides straight across to a point D on the south edge. All three reach D at the same moment, Ana and Bob for the first time. The field's length, its width and D's distance from the south-east corner are in the ratio p : q : r, with p and q coprime. Find p + q + r.", "61",
    "Let the length be L, the width W and D be x from the south-east corner.",
    "Bob rides W + x, Cao rides √(W² + x²) and Ana rides L + W + (L − x).",
    "(W + x)/6.2 = √(W² + x²)/5 is met by W : x = 7 : 24, since then W + x = 31 and √(W² + x²) = 25, both taking time 5 in those units.",
    "Ana then needs 2L + 7 − 24 = 8.6 · 5 = 43, so L = 30.",
    "The ratio is 30 : 7 : 24, and p + q + r = 61.")

add(B + "6", "Let z = a + bi with |z| = 5 and b > 0 be the number that makes the distance between (1 + 2i)z³ and z⁵ as large as possible, and let z⁴ = c + di. Find c + d.", "125",
    "The distance is |z³| · |(1 + 2i) − z²| = 125 · |z² − (1 + 2i)|.",
    "z² ranges over the circle of radius 25 about 0, so the distance is largest when z² points opposite to 1 + 2i: z² = −25(1 + 2i)/√5.",
    "Then z⁴ = 625(1 + 2i)²/5 = 125(−3 + 4i) = −375 + 500i.",
    "c + d = −375 + 500 = 125.")

add(B + "7", "List in increasing order the positive integers whose binary form has exactly 8 ones. Let N be the 1000th. Find N modulo 1000.", "32",
    "There are C(k, 8) such numbers below 2^k. C(12, 8) = 495 and C(13, 8) = 1287, so N has 13 binary digits and is the 505th of those.",
    "Fix digits from the top, comparing ranks with counts of the remaining choices: C(11,7) = 330 < 505 gives a 1; then C(10,6) = 210 ≥ 175 gives a 0; C(9,6) = 84 < 175 gives a 1; C(8,5) = 56 < 91 gives a 1; C(7,4) = 35 ≥ 35 gives a 0.",
    "The rank is now the largest 7-digit string with four 1s, 1111000. So N = 1101101111000 in binary = 7032.",
    "N modulo 1000 is 32.")

add(B + "8", "Complex numbers z and w satisfy z + 20i/w = 5 + i and w + 12i/z = −4 + 10i. Find the smallest possible value of |zw|².", "40",
    "Let u = zw. The equations become zw + 20i = (5 + i)w and zw + 12i = (−4 + 10i)z.",
    "Multiplying: (u + 20i)(u + 12i) = (5 + i)(−4 + 10i)u = (−30 + 46i)u, so u² + (30 − 14i)u − 240 = 0.",
    "The discriminant is 1664 − 840i = (42 − 10i)², so u = 6 + 2i or u = −36 + 12i.",
    "|u|² is 40 or 1440, and the smallest is 40.")

add(B + "9", "Real numbers x and y satisfy sin x/sin y = 3 and cos x/cos y = 1/2. Then sin 2x/sin 2y + cos 2x/cos 2y = p/q in lowest terms. Find p + q.", "107",
    "sin x = 3 sin y and cos x = cos y/2, so 9 sin²y + cos²y/4 = 1. With s = sin²y: 36s + 1 − s = 4, so s = 3/35.",
    "sin 2x/sin 2y = 3 · (1/2) = 3/2.",
    "cos 2x/cos 2y = (1 − 18s)/(1 − 2s) = (−19/35)/(29/35) = −19/29.",
    "The sum is 3/2 − 19/29 = 49/58, so p + q = 107.")

add(B + "10", "How many positive integers n < 1000 can be written as n = x⌊x⌋ for some positive real x?", "496",
    "If ⌊x⌋ = k, then x runs over [k, k + 1) and x⌊x⌋ runs over [k², k² + k), which holds the k integers k², …, k² + k − 1.",
    "For k = 31 these are 961 to 991, all below 1000. For k = 32 they start at 1024.",
    "So the count is 1 + 2 + … + 31 = 496.")

add(B + "11", "Let f₁(x) = 2/3 − 3/(3x + 1) and fₙ(x) = f₁(fₙ₋₁(x)). The x with f₁₀₀₁(x) = x − 3 is m/n in lowest terms. Find m + n.", "8",
    "f₁(x) = (6x − 7)/(9x + 3). Its coefficient matrix has trace 9 and determinant 81, so trace² = determinant, which makes applying it three times the identity: f₃(x) = x.",
    "1001 = 3 · 333 + 2, so f₁₀₀₁ = f₂, the inverse of f₁: f₂(x) = (3x + 7)/(6 − 9x).",
    "(3x + 7)/(6 − 9x) = x − 3 gives 9x² − 30x + 25 = 0, that is (3x − 5)² = 0.",
    "x = 5/3, so m + n = 8.")

add(B + "12", "Call n p-safe if n is more than 2 away from every multiple of p. How many positive integers up to 10000 are 7-safe, 11-safe and 13-safe?", "958",
    "n is p-safe when its remainder mod p is between 3 and p − 3: 2 choices mod 7, 6 mod 11 and 8 mod 13.",
    "In each block of 1001 = 7 · 11 · 13 numbers there are 2 · 6 · 8 = 96 such n.",
    "10000 = 9 · 1001 + 991. The 9 full blocks give 864. Of a full block, the 10 numbers past 991 contain 2 safe ones (997 and 998), so the first 991 contain 94.",
    "Total 864 + 94 = 958.")

add(B + "13", "Equilateral triangle ABC has side √111. There are four different triangles AD₁E₁, AD₁E₂, AD₂E₃, AD₂E₄, each congruent to ABC, with BD₁ = BD₂ = √11. Find the sum of the four values CEₖ².", "677",
    "D₁ and D₂ lie on the circle of radius √111 about A, at angle ±φ from AB, where cos φ = (111 + 111 − 11)/222 = 211/222.",
    "Each E is its D turned ±60° about A, so E sits at angle ±φ ± 60°, while C sits at 60°.",
    "CE² = 222(1 − cos θ), where θ is the angle between AE and AC. The four values of θ are φ, −φ, φ − 120°, −φ − 120°, whose cosines add to 2 cos φ − cos φ = cos φ.",
    "Sum = 222 · 4 − 222 cos φ = 888 − 211 = 677.")

add(B + "14", "Nine people each shake hands with exactly two others in the group. Two arrangements differ if some pair shakes hands in one but not the other. Find the number of arrangements modulo 1000.", "16",
    "Each arrangement splits the nine people into separate rings of at least 3 people.",
    "A ring of k people can be formed in (k − 1)!/2 ways. Ring sizes: 9; 6 + 3; 5 + 4; 3 + 3 + 3.",
    "9: 8!/2 = 20160. 6 + 3: C(9,6) · 60 = 5040. 5 + 4: C(9,5) · 12 · 3 = 4536. 3 + 3 + 3: 9!/(3!³ · 3!) = 280.",
    "Total 30016, which leaves 16.")

add(B + "15", "Triangle ABC has AB = 5, BC = 7, AC = 3 and circumcircle ω. The bisector of angle A meets BC at D and ω again at E. The circle γ on diameter DE meets ω again at F. Then AF² = m/n in lowest terms. Find m + n.", "919",
    "cos A = (25 + 9 − 49)/30 = −1/2, so angle A is 120°. The bisector gives AD = bc/(b + c) = 15/8, and BD · DC = (35/8)(21/8) = 735/64, so DE = 49/8.",
    "Let E′ be the point of ω opposite E. Since ∠DFE = 90° = ∠E′FE, the points F, D, E′ are on one line. E is the midpoint of arc BC, so AE′ is the outer bisector and ∠DAE′ = 90°.",
    "R = 7/√3, so AE′² = (2R)² − AE² = 196/3 − 64 = 4/3, and DE′² = AD² + AE′² = 931/192. Power of D gives FD = (735/64)/DE′, so FD² = 33075/1216.",
    "In triangle ADF, cos∠ADF = −AD/DE′, so AF² = AD² + FD² + 2 · AD² · FD/DE′ = 225/64 + 33075/1216 + 20250/1216 = 900/19.",
    "m + n = 900 + 19 = 919.")
