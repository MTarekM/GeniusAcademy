"""AIME 2011 I and II: our own restatements and worked solutions.

29 of 30 problems (I8 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2011-Q", "OFF-AIMEII-2011-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Jar A holds 4 litres of 45% acid, jar B holds 5 litres of 48% acid, and jar C holds 1 litre of k% acid. Pour m/n litres from C into A and the rest of C into B. Both A and B end up 50% acid. With m, n coprime, find k + m + n.", "85",
    "Let x litres go to A. Acid in A: 1.8 + xk/100 = 0.5(4 + x), so xk/100 = 0.2 + 0.5x.",
    "Acid in B: 2.4 + (1 − x)k/100 = 0.5(6 − x), so (1 − x)k/100 = 0.6 − 0.5x.",
    "Adding the two: k/100 = 0.8, so k = 80. Then 0.8x = 0.2 + 0.5x gives x = 2/3.",
    "k + m + n = 80 + 2 + 3 = 85.")

add(A + "2", "Rectangle ABCD has AB = 12 and BC = 10. Points E and F inside it have BE = 9, DF = 8, BE parallel to DF, EF parallel to AB, and line BE crosses side AD. Then EF = m√n − p with n squarefree. Find m + n + p.", "36",
    "Put A = (0, 0), B = (12, 0), C = (12, 10), D = (0, 10). Let BE point up and to the left at angle θ above the horizontal, so E = (12 − 9 cos θ, 9 sin θ).",
    "DF is parallel to BE and points the opposite way from D, so F = (8 cos θ, 10 − 8 sin θ).",
    "EF parallel to AB means equal heights: 9 sin θ = 10 − 8 sin θ, so sin θ = 10/17 and cos θ = √189/17 = 3√21/17.",
    "EF = |12 − 17 cos θ| = 3√21 − 12, so m + n + p = 3 + 21 + 12 = 36.")

add(A + "3", "Line L has slope 5/12 and passes through A = (24, −1). Line M is perpendicular to L and passes through B = (5, 6). Make L the new x-axis and M the new y-axis, with A on the positive x-axis and B on the positive y-axis. The point (−14, 27) has new coordinates (α, β). Find α + β.", "31",
    "The new x-direction is u = (12, 5)/13 and the new y-direction is v = (−5, 12)/13. A lies on the positive x-axis and B on the positive y-axis with this choice.",
    "β is the signed distance from P = (−14, 27) to L: v · (P − A) = (−5)(−38)/13 + 12(28)/13 = 526/13.",
    "α is the signed distance from P to M: u · (P − B) = (12(−19) + 5(21))/13 = −123/13.",
    "α + β = 403/13 = 31.")

add(A + "4", "Triangle ABC has AB = 125, AC = 117 and BC = 120. The bisector of angle A meets BC at L and the bisector of angle B meets AC at K. M and N are the feet of the perpendiculars from C to BK and to AL. Find MN.", "56",
    "Extend CM to meet line AB at P. BK bisects angle B and is perpendicular to CP, so triangle BCP is isosceles: BP = BC = 120 and M is the midpoint of CP.",
    "Likewise extend CN to meet AB at Q: AQ = AC = 117 and N is the midpoint of CQ.",
    "So MN is half of PQ (midline of triangle CPQ). On AB, PQ = AQ + BP − AB = 117 + 120 − 125 = 112.",
    "MN = 56.")

add(A + "5", "Label the corners of a regular 9-gon with the digits 1 to 9 so that every three neighbouring corners have a sum divisible by 3. Arrangements that differ by a rotation count as the same. How many different arrangements are there?", "144",
    "Comparing two overlapping triples shows corners three apart have the same remainder mod 3. So the corners split into three classes of three, each holding one remainder.",
    "A triple contains one corner of each class, so the three remainders must add to a multiple of 3. Each remainder appears on exactly 3 digits, so the classes get remainders 0, 1, 2 in some order.",
    "Choose which class gets which remainder (3! = 6), then place the digits within each class (3!³ = 216): 1296 labellings.",
    "All digits differ, so no rotation fixes a labelling, and each arrangement is counted 9 times: 1296/9 = 144.")

add(A + "6", "A parabola y = ax² + bx + c with a > 0 has vertex (1/4, −9/8), and a + b + c is an integer. The smallest possible a is p/q in lowest terms. Find p + q.", "11",
    "Write y = a(x − 1/4)² − 9/8. Then a + b + c is the value at x = 1, which is 9a/16 − 9/8.",
    "This must be an integer, and with a > 0 it is greater than −9/8, so the smallest choice is −1.",
    "9a/16 = 1/8 gives a = 2/9, so p + q = 11.")

add(A + "7", "For how many positive integers m are there nonnegative integers x₀, x₁, …, x₂₀₁₁ with m^(x₀) = m^(x₁) + m^(x₂) + … + m^(x₂₀₁₁)?", "16",
    "m = 1 fails, since 1 ≠ 2011. For m ≥ 2, every power of m leaves remainder 1 when divided by m − 1, so the equation forces 1 ≡ 2011 (mod m − 1), that is (m − 1) divides 2010.",
    "Conversely, if m − 1 divides 2010, start from one large power of m and keep splitting a power m^k into m copies of m^(k−1). Each split adds m − 1 terms without changing the total, so after 2010/(m − 1) splits there are exactly 2011 terms.",
    "2010 = 2 · 3 · 5 · 67 has 16 divisors, so there are 16 values of m.")

add(A + "9", "For x in [0, π/2], log base (24 sin x) of (24 cos x) equals 3/2. Find 24 cot²x.", "192",
    "24 cos x = (24 sin x)^(3/2). Squaring: 24² cos²x = 24³ sin³x, so cos²x = 24 sin³x.",
    "With s = sin x: 1 − s² = 24s³. s = 1/3 works (8/9 = 24/27), and the left side falls while the right side rises, so it is the only root.",
    "cot²x = (8/9)/(1/9) = 8, so 24 cot²x = 192.")

add(A + "10", "Three different corners of a regular n-gon are chosen at random. The chance they form an obtuse triangle is 93/125. Find the sum of all possible n.", "503",
    "A triangle is obtuse when its corners fit strictly inside a half-circle. Fix the first corner going round; the other two lie among the next k corners, with k = (n − 1)/2 for odd n and n/2 − 1 for even n.",
    "So there are n·C(k, 2) obtuse triangles out of C(n, 3).",
    "Odd n: the chance is 3(n − 3)/(4(n − 2)). Setting it to 93/125 gives n = 127.",
    "Even n: the chance is 3(n − 4)/(4(n − 1)). Setting it to 93/125 gives n = 376.",
    "The sum is 127 + 376 = 503.")

add(A + "11", "Let R be the set of remainders when powers 2⁰, 2¹, 2², … are divided by 1000, and S the sum of R. Find S mod 1000.", "7",
    "For n ≥ 3, 2ⁿ is divisible by 8, and modulo 125 the powers of 2 repeat every 100 steps. So 2³ to 2¹⁰² give 100 different remainders, and every later power repeats one.",
    "Together with 1, 2 and 4, R has 103 elements. The sum of the 100 repeating remainders is congruent to 2³ + … + 2¹⁰² = 2¹⁰³ − 8 (mod 1000).",
    "2¹⁰⁰ ≡ 376 (mod 1000), since 376 is 1 mod 125 and 0 mod 8. So 2¹⁰³ ≡ 8 · 376 ≡ 8, and that part is 0 mod 1000.",
    "S ≡ 1 + 2 + 4 = 7.")

add(A + "12", "Six men and w women stand in a random line. Let p be the probability that at least four men stand together, given that every man stands next to at least one other man. Find the least w with p at most 1%.", "594",
    "Given the condition, the men form blocks of at least 2: sizes 6; 4+2; 2+4; 3+3; or 2+2+2, placed in the w + 1 gaps between women (counting ends). Let g = w + 1.",
    "Arrangements of block patterns: 6 gives g; 4+2 and 2+4 give 2·C(g, 2); 3+3 gives C(g, 2); 2+2+2 gives C(g, 3). Ordering the men multiplies each by 6!, which cancels.",
    "p = [g + 2C(g, 2)]/[g + 3C(g, 2) + C(g, 3)], which simplifies to 6g/(g² + 6g − 1).",
    "p ≤ 1/100 means g² − 594g − 1 ≥ 0, so g ≥ 595 and w ≥ 594.")

add(A + "13", "A cube with edge 10 hangs above a plane. Its lowest corner is A, and the three corners joined to A are at heights 10, 11 and 12 above the plane. A's height is (r − √s)/t with positive integers r, s, t. Find r + s + t.", "330",
    "Let A be at height h and let n be the upward unit normal of the plane. The three edges from A are perpendicular and of length 10, so their height gains 10 − h, 11 − h, 12 − h are 10 times the components of n along three perpendicular directions.",
    "Those components square-add to 1: (10 − h)² + (11 − h)² + (12 − h)² = 100.",
    "This is 3h² − 66h + 265 = 0, so h = (66 − √1176)/6 = (33 − √294)/3 (the smaller root, since A is lowest).",
    "r + s + t = 33 + 294 + 3 = 330.")

add(A + "14", "In a regular octagon A₁…A₈, let M₁, M₃, M₅, M₇ be the midpoints of sides A₁A₂, A₃A₄, A₅A₆, A₇A₈. From each Mᵢ a ray Rᵢ goes into the octagon so that R₁ ⟂ R₃, R₃ ⟂ R₅, R₅ ⟂ R₇, R₇ ⟂ R₁. Consecutive rays meet at B₁, B₃, B₅, B₇. If B₁B₃ equals the octagon's side, then cos(2∠A₃M₃B₁) = m − √n. Find m + n.", "37",
    "By symmetry every ray makes the same angle φ with the inward perpendicular at its midpoint, and B₁B₃B₅B₇ is a square centred at the octagon's centre O.",
    "Side B₁B₃ lies on ray R₃, so O is at distance s/2 from line R₃ (s = octagon side). That line passes through M₃, at distance d = (s/2)(1 + √2) from O, tilted by φ, so its distance from O is d sin φ.",
    "So sin φ = 1/(1 + √2) = √2 − 1.",
    "∠A₃M₃B₁ = 90° ± φ, so cos(2∠A₃M₃B₁) = −cos 2φ = 2 sin²φ − 1 = 2(3 − 2√2) − 1 = 5 − √32.",
    "m + n = 5 + 32 = 37.")

add(A + "15", "For some integer m, the polynomial x³ − 2011x + m has three integer roots a, b, c. Find |a| + |b| + |c|.", "98",
    "a + b + c = 0 and ab + bc + ca = −2011. Two roots share a sign; call their sizes p and q, so the third is −(p + q) and p² + pq + q² = 2011.",
    "Then (p + q)² − pq = 2011 with 0 ≤ pq ≤ (p + q)²/4, so p + q is between 45 and 51.",
    "p and q are roots of t² − (p + q)t + ((p + q)² − 2011). Only p + q = 49 gives a square discriminant: 2401 − 4·390 = 841 = 29², so {p, q} = {39, 10}.",
    "The roots are 39, 10, −49 (up to sign), so |a| + |b| + |c| = 98.")

add(B + "1", "Gary bought a drink and drank m/n of it. Had he bought half as much and drunk twice as much, he would have wasted only 2/9 as much. Find m + n.", "37",
    "Take the drink as 1 and let x = m/n. He wasted 1 − x.",
    "In the other case he wastes 1/2 − 2x, which equals (2/9)(1 − x).",
    "1/2 − 2/9 = 2x − 2x/9, so 5/18 = 16x/9 and x = 5/32.",
    "m + n = 37.")

add(B + "2", "In square ABCD, E is on side AD and F on side BC with BE = EF = FD = 30. Find the area of the square.", "810",
    "Put A = (0, 0), B = (s, 0), C = (s, s), D = (0, s), with E = (0, e) and F = (s, f).",
    "Each of BE, EF, FD crosses the square horizontally, so s² + e² = s² + (f − e)² = s² + (s − f)² = 900.",
    "So e = f − e = s − f, each equal to s/3.",
    "s² + s²/9 = 900 gives s² = 810.")

add(B + "3", "The angles of a convex 18-sided polygon form an increasing arithmetic sequence of whole numbers of degrees. Find the smallest angle.", "143",
    "The angles add to 16 · 180 = 2880. With smallest angle a and step d: 18a + 153d = 2880, that is 2a + 17d = 320, so d is even.",
    "Convexity needs the largest angle a + 17d < 180. Substituting a = (320 − 17d)/2 gives 160 + 8.5d < 180, so d < 2.36.",
    "So d = 2 and a = (320 − 34)/2 = 143.")

add(B + "4", "In triangle ABC, AB = 20 and AC = 11. The bisector of angle A meets BC at D, and M is the midpoint of AD. Line BM meets AC at P. Then CP/PA = m/n in lowest terms. Find m + n.", "51",
    "The bisector gives BD : DC = 20 : 11. Put mass 11 at B and 20 at C, so D carries 31.",
    "M is the midpoint of AD, so A also carries 31 to balance at M.",
    "On line AC, P balances A (31) and C (20), so CP : PA = 31 : 20.",
    "m + n = 51.")

add(B + "5", "The first 2011 terms of a geometric sequence add to 200 and the first 4022 terms add to 380. Find the sum of the first 6033 terms.", "542",
    "The second block of 2011 terms is the first block times r²⁰¹¹, so 200 r²⁰¹¹ = 180 and r²⁰¹¹ = 0.9.",
    "The third block is the first times r⁴⁰²² = 0.81, which is 162.",
    "Total 380 + 162 = 542.")

add(B + "6", "How many quadruples of integers 1 ≤ a < b < c < d ≤ 10 have a + d > b + c?", "80",
    "There are C(10, 4) = 210 quadruples. Replacing (a, b, c, d) by (11 − d, 11 − c, 11 − b, 11 − a) swaps the cases a + d > b + c and a + d < b + c, so those cases are equally common.",
    "Equality means b − a = d − c. With x = b − a and y = c − b, we need a + 2x + y ≤ 10.",
    "x = 1 gives 28 choices of (a, y), x = 2 gives 15, x = 3 gives 6, x = 4 gives 1: 50 in all.",
    "So (210 − 50)/2 = 80 quadruples have a + d > b + c.")

add(B + "7", "Ed has 5 identical green marbles and plenty of identical red ones. He lines up the 5 green and some red marbles so that the number of marbles whose right neighbour matches their colour equals the number whose right neighbour differs. Let m be the most red marbles possible and N the number of such lines with m + 5 marbles. Find N mod 1000.", "3",
    "With n marbles there are n − 1 neighbour pairs, half matching and half not. Five green marbles allow at most 10 colour changes, so n − 1 ≤ 20 and at most 16 red.",
    "With 16 red we need exactly 10 changes, which means every green stands alone and the line starts and ends red: R G R G R G R G R G R.",
    "Then the 16 red marbles split into 6 nonempty runs: C(15, 5) = 3003 ways.",
    "3003 mod 1000 = 3.")

add(B + "8", "Let z₁, …, z₁₂ be the roots of z¹² = 2³⁶. For each j choose wⱼ to be zⱼ or i·zⱼ. The largest possible real part of w₁ + … + w₁₂ is m + √n. Find m + n.", "784",
    "The roots are 8(cos θ + i sin θ) for θ = 0°, 30°, …, 330°. Choosing zⱼ or i·zⱼ gives real part 8 cos θ or −8 sin θ, and we take the larger each time.",
    "In units of 8 the larger values are 1, √3/2, 1/2, 0, −1/2, −1/2, 0, 1/2, √3/2, 1, √3/2, √3/2.",
    "They add to 2 + 2√3, so the maximum is 16 + 16√3 = 16 + √768.",
    "m + n = 16 + 768 = 784.")

add(B + "9", "Nonnegative reals x₁, …, x₆ add to 1 and satisfy x₁x₃x₅ + x₂x₄x₆ ≥ 1/540. The largest possible value of x₁x₂x₃ + x₂x₃x₄ + x₃x₄x₅ + x₄x₅x₆ + x₅x₆x₁ + x₆x₁x₂ is p/q in lowest terms. Find p + q.", "559",
    "Expanding (x₁ + x₄)(x₂ + x₅)(x₃ + x₆) gives exactly the six-term sum plus x₁x₃x₅ + x₂x₄x₆.",
    "The three brackets add to 1, so by AM–GM their product is at most 1/27. Hence the sum is at most 1/27 − 1/540 = 19/540.",
    "Equality happens, for example, with x₁ = x₃ = 1/3, x₄ = x₆ = 0, x₂ = 19/60, x₅ = 1/60.",
    "p + q = 19 + 540 = 559.")

add(B + "10", "A circle with centre O has radius 25. Chord AB of length 30 and chord CD of length 14 cross at P, and the midpoints of the two chords are 12 apart. OP² = m/n in lowest terms. Find (m + n) mod 1000.", "57",
    "The midpoints M₁ of AB and M₂ of CD are 20 and 24 from O, by Pythagoras (25² − 15² and 25² − 7²).",
    "OM₁ ⟂ AB and OM₂ ⟂ CD, so O, M₁, P, M₂ lie on the circle with diameter OP, and M₁M₂ = OP · sin∠M₁OM₂.",
    "cos∠M₁OM₂ = (400 + 576 − 144)/(2 · 20 · 24) = 13/15, so the sine is 2√14/15.",
    "OP = 12 · 15/(2√14) = 90/√14, so OP² = 4050/7. Then m + n = 4057, which leaves 57.")

add(B + "11", "Let Mₙ be the n × n matrix with 10 on the diagonal, 3 just above and just below it, and 0 elsewhere, and let Dₙ be its determinant. The sum over n ≥ 1 of 1/(8Dₙ + 1) is p/q in lowest terms. Find p + q.", "73",
    "Expanding along the first row: Dₙ = 10Dₙ₋₁ − 9Dₙ₋₂, with D₁ = 10 and D₂ = 91.",
    "This gives Dₙ = (9ⁿ⁺¹ − 1)/8, so 8Dₙ + 1 = 9ⁿ⁺¹.",
    "The sum is 1/81 + 1/729 + … = (1/81)/(1 − 1/9) = 1/72.",
    "p + q = 73.")

add(B + "12", "Nine delegates, three from each of three countries, take random seats at a round table with nine seats. The probability that every delegate sits next to at least one person from another country is m/n in lowest terms. Find m + n.", "97",
    "A delegate fails only if both neighbours are compatriots, which means some country's three delegates sit together. Count seat patterns by country: 9!/(3!)³ = 1680.",
    "One given country together: 9 places for the block and C(6, 3) = 20 for the rest, so 180; for three countries 540.",
    "Two given countries together: 9 · 4 = 36, times 3 pairs = 108. All three: 9 · 2 = 18.",
    "Bad patterns: 540 − 108 + 18 = 450. Good: 1230, so the probability is 1230/1680 = 41/56.",
    "m + n = 97.")

add(B + "13", "Point P lies on diagonal AC of square ABCD with AP > CP. O₁ and O₂ are the circumcentres of triangles ABP and CDP. If AB = 12 and ∠O₁PO₂ = 120°, then AP = √a + √b. Find a + b.", "96",
    "Put A = (0, 0), B = (12, 0), C = (12, 12), D = (0, 12) and P = (t, t) with t > 6.",
    "O₁ is on x = 6 and equally far from A and P, which gives O₁ = (6, t − 6). Similarly O₂ = (6, t + 6).",
    "From P the vectors are (6 − t, −6) and (6 − t, 6), so cos∠O₁PO₂ = ((t − 6)² − 36)/((t − 6)² + 36) = −1/2.",
    "That gives (t − 6)² = 12, so t = 6 + 2√3 and AP = t√2 = 6√2 + 2√6 = √72 + √24.",
    "a + b = 96.")

add(B + "14", "Count the orderings (a₁, …, a₃₀) of 1, 2, …, 30 such that for each m in {2, 3, 5}, m divides aₙ₊ₘ − aₙ whenever both positions exist. Give the count mod 1000.", "440",
    "The condition says the remainder of aₙ mod m depends only on n mod m, for m = 2, 3 and 5.",
    "So the position classes mod 2 are matched one-to-one with the remainders mod 2, and the same for 3 and 5: 2! · 3! · 5! = 1440 choices.",
    "By the Chinese remainder theorem each choice gives exactly one valid ordering, since the three remainders pin down a number from 1 to 30.",
    "1440 mod 1000 = 440.")

add(B + "15", "Let P(x) = x² − 3x − 9. Pick x at random in [5, 15]. The probability that ⌊√P(x)⌋ = √P(⌊x⌋) is (√a + √b + √c − d)/e. Find a + b + c + d + e.", "850",
    "√P(⌊x⌋) must be a whole number. For ⌊x⌋ = 5, …, 14, P gives 1, 9, 19, 31, 45, 61, 79, 99, 121, 145, so only 5, 6 and 13 work, with roots 1, 3, 11.",
    "⌊x⌋ = 5: need P(x) < 4, that is x < (3 + √61)/2, giving length (√61 − 7)/2.",
    "⌊x⌋ = 6: need P(x) < 16, so x < (3 + √109)/2, length (√109 − 9)/2. ⌊x⌋ = 13: need P(x) < 144, so x < (3 + √621)/2, length (√621 − 23)/2.",
    "Total length (√61 + √109 + √621 − 39)/2 out of 10, so the probability is (√61 + √109 + √621 − 39)/20.",
    "a + b + c + d + e = 61 + 109 + 621 + 39 + 20 = 850.")
