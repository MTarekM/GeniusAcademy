"""AIME 2013 I and II: our own restatements and worked solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2013-Q", "OFF-AIMEII-2013-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "A triathlon is a 0.5-mile swim, a 30-mile bike ride and an 8-mile run. Tom runs 5 times as fast as he swims and bikes twice as fast as he runs. He finishes in 4 hours 15 minutes. How many minutes does he spend on the bike?", "150",
    "Let his swimming speed be s mph. Then he runs at 5s and bikes at 10s.",
    "Total time: 0.5/s + 8/(5s) + 30/(10s) = (0.5 + 1.6 + 3)/s = 5.1/s hours.",
    "5.1/s = 4.25 gives s = 1.2, so he bikes at 12 mph.",
    "The ride takes 30/12 = 2.5 hours = 150 minutes.")

add(A + "2", "How many five-digit numbers are divisible by 5, have the same first and last digit, and have a digit sum divisible by 5?", "200",
    "Divisible by 5 means the last digit is 0 or 5. The first digit equals the last and cannot be 0, so both are 5.",
    "Those two digits add to 10, so the three middle digits must have a sum divisible by 5.",
    "The middle digits form a number from 000 to 999. For any first two middle digits, exactly 2 of the 10 choices for the third digit make the sum a multiple of 5.",
    "So there are 10 · 10 · 2 = 200 such numbers.")

add(A + "3", "In square ABCD, E lies on AB and F on BC. The line through E parallel to BC and the line through F parallel to AB cut the square into two squares and two other rectangles. The two squares together cover 9/10 of ABCD. Find AE/EB + EB/AE.", "18",
    "Let AE = x and EB = y, so the side is x + y and the two squares have sides x and y.",
    "x² + y² = (9/10)(x + y)², so 10x² + 10y² = 9x² + 18xy + 9y², which gives x² + y² = 18xy.",
    "Dividing by xy: x/y + y/x = 18.")

add(A + "4", "A plus-shaped array of 13 squares has a centre square and four arms of 3 squares each, laid out so that a quarter turn about the centre maps the array onto itself. Eight squares are coloured red and five blue, at random. The probability that the colouring looks the same after a quarter turn about the centre is 1/n. Find n.", "429",
    "A quarter turn moves the 12 non-centre squares in 3 groups of 4. A colouring is unchanged exactly when each group is one colour.",
    "Five blue squares must then be the centre plus one whole group of 4, which gives 3 colourings.",
    "There are C(13, 5) = 1287 colourings in all, so the probability is 3/1287 = 1/429.")

add(A + "5", "The real root of 8x³ − 3x² − 3x − 1 = 0 can be written (∛a + ∛b + 1)/c with positive integers a, b, c. Find a + b + c.", "98",
    "Rewrite the equation as 9x³ = x³ + 3x² + 3x + 1 = (x + 1)³.",
    "Taking cube roots: ∛9 · x = x + 1, so x = 1/(∛9 − 1).",
    "Use u³ − 1 = (u − 1)(u² + u + 1) with u = ∛9: x = (∛81 + ∛9 + 1)/8.",
    "So a + b + c = 81 + 9 + 8 = 98.")

add(A + "6", "Melinda has 12 textbooks, 3 of them maths books, and three empty boxes that hold exactly 3, 4 and 5 books. She packs the books in random order. The probability that all three maths books land in the same box is m/n in lowest terms. Find m + n.", "47",
    "The three maths books occupy 3 random places out of 12, giving C(12, 3) = 220 equally likely sets.",
    "They share the 3-box in C(3,3) = 1 way, the 4-box in C(4,3) = 4 ways and the 5-box in C(5,3) = 10 ways.",
    "The probability is 15/220 = 3/44, so m + n = 47.")

add(A + "7", "A box is 12 inches wide, 16 inches long and h = m/n inches tall (lowest terms). At one corner three faces meet, and the centres of those three faces form a triangle of area 30 square inches. Find m + n.", "41",
    "Put the corner at the origin. The face centres are (6, 8, 0), (6, 0, h/2) and (0, 8, h/2).",
    "From the first point the edge vectors are u = (0, −8, h/2) and v = (−6, 0, h/2), with cross product (−4h, −3h, −48).",
    "Its length is √(25h² + 2304), and the area is half of that: √(25h² + 2304) = 60.",
    "So 25h² = 1296, h = 36/5, and m + n = 41.")

add(A + "8", "The function f(x) = arcsin(log_m(nx)), with positive integers m > 1 and n, has as its domain a closed interval of length 1/2013. Find the smallest possible value of m + n, divided by 1000, and give the remainder.", "371",
    "We need −1 ≤ log_m(nx) ≤ 1, that is 1/(mn) ≤ x ≤ m/n.",
    "The length is m/n − 1/(mn) = (m² − 1)/(mn) = 1/2013, so n = 2013(m² − 1)/m.",
    "m and m² − 1 share no factor, so m must divide 2013 = 3 · 11 · 61. The smallest choice m = 3 gives n = 2013 · 8/3 = 5368.",
    "Larger m makes n far larger, so the least sum is 3 + 5368 = 5371, with remainder 371.")

add(A + "9", "An equilateral paper triangle ABC has side 12. It is folded so that corner A lands on side BC at the point 9 units from B. The crease has length m√p/n with m, n coprime and p squarefree. Find m + n + p.", "113",
    "Call the landing point A′. The crease is the set of points equally far from A and A′; it meets AB at M and AC at N.",
    "With AM = x: MA′² = (12 − x)² + 81 − 9(12 − x) by the law of cosines at B. Setting this equal to x² gives 15x = 117, so x = 39/5.",
    "With AN = y and CA′ = 3: y² = (12 − y)² + 9 − 3(12 − y), so 21y = 117 and y = 39/7.",
    "The angle at A is 60°, so MN² = x² + y² − xy = 39²(1/25 + 1/49 − 1/35) = 39² · 39/1225.",
    "MN = 39√39/35, and m + n + p = 39 + 35 + 39 = 113.")

add(A + "10", "Nonzero integers a, b, r, s are such that r + si is a root of x³ − ax² + bx − 65. For each possible pair (a, b), let p be the sum of the roots. Find the total of p over all possible pairs (a, b).", "80",
    "The other roots are r − si and a real t, with (r² + s²)t = 65. Since a = 2r + t is an integer, t is an integer.",
    "With r, s nonzero, r² + s² is 5 (r, s from 1 and 2), 13 (2 and 3) or 65 (1 and 8, or 4 and 7), giving t = 13, 5 or 1.",
    "Changing the sign of s gives the same polynomial, so each pair (a, b) comes from one value of r. The sum of roots is 2r + t, and the values of r come in pairs ±r, so the 2r parts cancel.",
    "Add up t over the r values: 4 · 13 + 4 · 5 + 8 · 1 = 52 + 20 + 8 = 80.")

add(A + "11", "A class has 16 pupils and a huge number N of blocks. If 16, 15 or 14 pupils are present, the blocks share out evenly. There are three numbers 0 < x < y < z < 14 such that with x, y or z pupils present, sharing the blocks equally leaves exactly 3 over. For the smallest such N, find the sum of its distinct prime factors.", "148",
    "N is a multiple of lcm(14, 15, 16) = 1680 = 2⁴ · 3 · 5 · 7.",
    "A remainder of 3 means the divisor does not divide N. The only numbers below 14 that do not divide 1680 are 9, 11 and 13, so x, y, z = 9, 11, 13.",
    "Write N = 1680k. Since 1680 ≡ 6 (mod 9), 8 (mod 11), 3 (mod 13), we need k ≡ 2 (mod 3), k ≡ 10 (mod 11), k ≡ 1 (mod 13).",
    "The smallest such k is 131, so N = 220080 = 2⁴ · 3 · 5 · 7 · 131.",
    "The distinct primes add to 2 + 3 + 5 + 7 + 131 = 148.")

add(A + "12", "Triangle PQR has angle P = 75° and angle Q = 60°. A regular hexagon ABCDEF with side 1 sits inside it with side AB on PQ, side CD on QR, and one of the other corners on RP. The area of PQR is (a + b√c)/d with a, d coprime and c squarefree. Find a + b + c + d.", "21",
    "The hexagon's angles are 120°, so triangle QBC has 60° at B and C: it is equilateral with side 1, and QA = QD = 2.",
    "Put Q at the origin with QP along the x-axis. Then the hexagon's centre is (3/2, √3/2) and the corners off the two sides are E = (2, √3) and F = (5/2, √3/2). Only the choice F on RP keeps E inside the triangle.",
    "Line RP meets QP at 75°. Going down from F to the x-axis moves it (√3/2)·cot 75° = √3 − 3/2 to the right, so QP = 1 + √3.",
    "Angle R is 45°, so QR = QP · sin 75°/sin 45° = (1 + √3)(√3 + 1)/2 = 2 + √3.",
    "Area = ½ · QP · QR · sin 60° = (√3/4)(5 + 3√3) = (9 + 5√3)/4, so a + b + c + d = 9 + 5 + 3 + 4 = 21.")

add(A + "13", "Triangle AB₀C₀ has AB₀ = 12, B₀C₀ = 17, C₀A = 25. For each n ≥ 1, points Bₙ on AB₍ₙ₋₁₎ and Cₙ on AC₍ₙ₋₁₎ are chosen so that triangles ABₙCₙ, B₍ₙ₋₁₎CₙC₍ₙ₋₁₎ and AB₍ₙ₋₁₎C₍ₙ₋₁₎ are similar in that order. The union of all triangles B₍ₙ₋₁₎CₙBₙ has area p/q in lowest terms. Find q.", "961",
    "Heron's formula gives area 90 for the first triangle (semi-perimeter 27, and 27·15·10·2 = 8100).",
    "Triangle B₀C₁C₀ is similar to AB₀C₀ with ratio 17/25, so C₁C₀ = 17 · 17/25 = 289/25 and AC₁ = 25 − 289/25 = 336/25. Each new triangle ABₙCₙ is the previous one scaled by k = 336/625.",
    "Triangle B₀C₁B₁ is triangle AB₀C₁ minus AB₁C₁: 90k − 90k² = 90k(1 − k). Each later one is k² times the one before, and they do not overlap.",
    "Total = 90k(1 − k)/(1 − k²) = 90k/(1 + k) = 90 · 336/961 = 30240/961.",
    "961 = 31², and 31 does not divide 30240, so q = 961.")

add(A + "14", "For π ≤ θ < 2π, let P = ½cos θ − ¼sin 2θ − ⅛cos 3θ + (1/16)sin 4θ + (1/32)cos 5θ − … and Q = 1 − ½sin θ − ¼cos 2θ + ⅛sin 3θ + (1/16)cos 4θ − (1/32)sin 5θ − …, with the sign and sine/cosine patterns continuing. Given P/Q = 2√2/7, sin θ = −m/n in lowest terms. Find m + n.", "36",
    "Let w = i·e^(iθ)/2. Expanding wⁿ term by term shows Q + iP = 1 + w + w² + … = 1/(1 − w).",
    "So Q + iP = 2/(2 − i·e^(iθ)) = 2/(2 + sin θ − i cos θ), whose real and imaginary parts are in the ratio (2 + sin θ) : cos θ. Hence P/Q = cos θ/(2 + sin θ).",
    "7 cos θ = 2√2(2 + sin θ). Squaring with s = sin θ: 49(1 − s²) = 8(2 + s)², so 57s² + 32s − 17 = 0.",
    "The roots are s = 1/3 and s = −17/19. On π ≤ θ < 2π the sine is not positive, so sin θ = −17/19 and m + n = 36.")

add(A + "15", "Count the triples (A, B, C) of integers with 0 ≤ A < B < C ≤ 99 for which there are integers b < a < c and a prime p with 0 ≤ b < a < c < p, such that p divides A − a, B − b and C − c, and both (A, B, C) and (b, a, c) are arithmetic progressions.", "272",
    "Let (b, a, c) have step d > 0 and (A, B, C) have step D. Modulo p, D ≡ B − A ≡ b − a = −d and D ≡ C − B ≡ c − b = 2d.",
    "So 3d ≡ 0 (mod p). Since 0 < d < p, p must be 3, so d = 1 and (b, a, c) = (0, 1, 2).",
    "Then A ≡ 1 and D ≡ 2 (mod 3), and B, C automatically have the right remainders. Write A = 3i + 1 and D = 3j + 2.",
    "C = A + 2D ≤ 99 becomes i + 2j ≤ 31. For j = 0 to 15 there are 32 − 2j choices of i.",
    "Total: Σ (32 − 2j) = 16 · 32 − 2 · 120 = 272.")

add(B + "1", "Suppose a day is split into 10 metric hours of 100 metric minutes each, so clocks read 0:00 at midnight and 9:99 just before it. What reading A:BC matches the old time 6:36 AM? Give 100A + 10B + C.", "275",
    "6:36 AM is 396 minutes after midnight, out of 1440 in a day.",
    "The new day has 1000 metric minutes, so the time is 396 · 1000/1440 = 275 metric minutes.",
    "That reads 2:75, so the answer is 275.")

add(B + "2", "Positive integers a and b satisfy log₂(log_{2^a}(log_{2^b}(2^1000))) = 0. Find the sum of all possible values of a + b.", "881",
    "The outer log is 0, so log_{2^a}(log_{2^b}(2^1000)) = 1, which means log_{2^b}(2^1000) = 2^a.",
    "log_{2^b}(2^1000) = 1000/b, so b = 1000/2^a must be a whole number: a = 1, 2 or 3.",
    "That gives (a, b) = (1, 500), (2, 250), (3, 125), with sums 501, 252 and 128.",
    "Their total is 881.")

add(B + "3", "A candle 119 cm tall burns its k-th centimetre from the top in 10k seconds. It burns out completely after T seconds. Its height T/2 seconds after lighting is h cm. Find 10h.", "350",
    "T = 10(1 + 2 + … + 119) = 10 · 7140 = 71400, so T/2 = 35700.",
    "The first n centimetres take 5n(n + 1) seconds. 5n(n + 1) = 35700 gives n(n + 1) = 7140, so n = 84 exactly.",
    "The height is then 119 − 84 = 35 cm, and 10h = 350.")

add(B + "4", "Let A = (1, 0) and B = (2, 2√3). Equilateral triangle ABC has C in the first quadrant, and its centre is P = (x, y). Then x·y = p√q/r with p, r coprime and q squarefree. Find p + q + r.", "40",
    "AB = (1, 2√3). Turning it 60° clockwise about A gives (1/2 + 3, −√3/2 + √3) = (7/2, √3/2), so C = (9/2, √3/2), which is in the first quadrant.",
    "P is the average of the corners: x = (1 + 2 + 9/2)/3 = 5/2 and y = (0 + 2√3 + √3/2)/3 = 5√3/6.",
    "x·y = 25√3/12, so p + q + r = 25 + 3 + 12 = 40.")

add(B + "5", "In equilateral triangle ABC, points D and E split BC into three equal parts. sin(∠DAE) = a√b/c with a, c coprime and b squarefree. Find a + b + c.", "20",
    "Take BC = 3 with D = (−1/2, 0), E = (1/2, 0) and A = (0, 3√3/2).",
    "AD = AE = √(1/4 + 27/4) = √7, and DE = 1.",
    "By the law of cosines cos∠DAE = (7 + 7 − 1)/14 = 13/14, so sin∠DAE = √(1 − 169/196) = √27/14 = 3√3/14.",
    "a + b + c = 3 + 3 + 14 = 20.")

add(B + "6", "Find the smallest positive integer N such that the 1000 consecutive integers starting at 1000N include no perfect square.", "282",
    "Consecutive squares k² and (k + 1)² differ by 2k + 1, so a gap of 1000 needs 2k + 1 > 1000, that is k ≥ 500.",
    "We need k² < 1000N and (k + 1)² > 1000N + 999 for some k. Squares from 500² on are 250000, 251001, 252004, … and their last three digits climb by about 2k each time.",
    "Checking the blocks [1000N, 1000N + 999] for N from 250 upward, the first one with no square is N = 282: 531² = 281961 and 532² = 283024, so 282000 to 282999 contains none.",
    "Every smaller N ≥ 250 contains a square, and N < 250 is impossible because there the squares are less than 1000 apart. So N = 282.")

add(B + "7", "Some clerks must sort 1775 files, each sorting 30 files per hour. After the first hour some clerks leave; after the second hour the same number leave again, and after the third hour the same number again. The job finishes in 3 hours 10 minutes. How many files were sorted in the first hour and a half?", "945",
    "Start with n clerks, and let x leave at each hour mark. Then 30n + 30(n − x) + 30(n − 2x) + 5(n − 3x) = 1775.",
    "This simplifies to 95n − 105x = 1775, that is 19n − 21x = 355.",
    "Reducing modulo 21 gives n ≡ 1, so n = 22 with x = 3 (the next option n = 43, x = 22 leaves a negative number of clerks).",
    "The first 1.5 hours sort 30 · 22 + 15 · 19 = 660 + 285 = 945 files.")

add(B + "8", "A hexagon inscribed in a circle has sides 22, 22, 20, 22, 22, 20 in order. The radius is p + √q with positive integers p and q. Find p + q.", "272",
    "A chord of 22 subtends a centre angle 2α with sin α = 11/R; a chord of 20 subtends 2β with sin β = 10/R.",
    "The centre angles total 360°: 4(2α) + 2(2β) = 360°, so 2α + β = 90°.",
    "Then sin β = cos 2α = 1 − 2 sin²α, so 10/R = 1 − 242/R², that is R² − 10R − 242 = 0.",
    "R = 5 + √267, so p + q = 272.")

add(B + "9", "A 7 × 1 strip is covered by tiles of length 1 to 7 laid end to end, each tile red, blue or green. Count the tilings that use all three colours, and give the count modulo 1000.", "106",
    "Splitting 7 into m tiles in order can be done in C(6, m − 1) ways.",
    "With m tiles, the colourings using all three colours number 3^m − 3·2^m + 3 by inclusion–exclusion.",
    "m = 3: 15 · 6 = 90; m = 4: 20 · 36 = 720; m = 5: 15 · 150 = 2250; m = 6: 6 · 540 = 3240; m = 7: 1 · 1806 = 1806.",
    "Total 8106, which leaves 106.")

add(B + "10", "A circle has centre O and radius √13. Point A is at distance 4 + √13 from O, and B is the point of the circle nearest A. A line through A cuts the circle at K and L. The largest possible area of triangle BKL is (a − b√c)/d with a, d coprime and c squarefree. Find a + b + c + d.", "146",
    "Let h be the distance from O to the line. Then KL = 2√(13 − h²).",
    "B lies on segment OA with AB = 4. Distances to the line scale along OA from A, so B is at distance 4h/(4 + √13) from it.",
    "Area = ½ · KL · that distance = 4h√(13 − h²)/(4 + √13). The product h√(13 − h²) is largest at h² = 13/2, where it equals 13/2.",
    "Maximum area 26/(4 + √13) = 26(4 − √13)/3 = (104 − 26√13)/3.",
    "a + b + c + d = 104 + 26 + 13 + 3 = 146.")

add(B + "11", "Let A = {1, 2, …, 7}. Count the functions f from A to A for which f(f(x)) is the same value for every x, and give the count modulo 1000.", "399",
    "Let that value be c (7 choices). Applying f to f(f(c)) = c and comparing with f(f(f(c))) = c shows f(c) = c.",
    "Let S be the k elements other than c sent straight to c (k ≥ 1). Every remaining element must land in S, so that its second step reaches c.",
    "So the count for fixed c is Σ C(6, k) k^(6−k) = 6 + 240 + 540 + 240 + 30 + 1 = 1057.",
    "In total 7 · 1057 = 7399, which leaves 399.")

add(B + "12", "Count the polynomials z³ + az² + bz + c with integer a, b, c whose roots all have absolute value 20 or 13.", "540",
    "Real roots must be ±20 or ±13, and non-real roots come in conjugate pairs.",
    "Three real roots: a multiset of 3 from 4 values, C(6, 3) = 20 polynomials.",
    "One real root and a pair: the pair gives z² − tz + R² with t = 2·(real part), which must be an integer with |t| < 2R. That is 79 choices for R = 20 and 51 for R = 13, 130 in all.",
    "Times 4 real roots gives 520. Total 20 + 520 = 540.")

add(B + "13", "In triangle ABC with AC = BC, point D on BC has CD = 3·BD, and E is the midpoint of AD. Given CE = √7 and BE = 3, the area of ABC is m√n with n squarefree. Find m + n.", "10",
    "Put C = (0, h), A = (−x, 0), B = (x, 0). Then D = (3x/4, h/4) and E = (−x/8, h/8).",
    "CE² = x²/64 + 49h²/64 = 7 gives x² + 49h² = 448. BE² = 81x²/64 + h²/64 = 9 gives 81x² + h² = 576.",
    "Substituting h² = 576 − 81x² into the first: 3968x² = 27776, so x² = 7 and h² = 9.",
    "The area is x·h = 3√7, so m + n = 10.")

add(B + "14", "For positive integers n and k let f(n, k) be the remainder of n divided by k, and for n > 1 let F(n) be the largest f(n, k) over 1 ≤ k ≤ n/2. Find F(20) + F(21) + … + F(100) modulo 1000.", "512",
    "For k between n/3 and n/2 the remainder is n − 2k, largest at the smallest such k, ⌊n/3⌋ + 1. Divisors k ≤ n/3 give remainders below k, which is smaller, so F(n) = n − 2(⌊n/3⌋ + 1).",
    "So F(3q) = q − 2, F(3q + 1) = q − 1 and F(3q + 2) = q.",
    "Over n = 20 to 100: multiples of 3 give 5 + … + 31 = 486, n ≡ 1 gives 6 + … + 32 = 513, n ≡ 2 gives 6 + … + 32 = 513.",
    "The total is 1512, which leaves 512.")

add(B + "15", "The angles of a triangle, with A and C acute, satisfy cos²A + cos²B + 2 sin A sin B cos C = 15/8 and cos²B + cos²C + 2 sin B sin C cos A = 14/9. Then cos²C + cos²A + 2 sin C sin A cos B = (p − q√r)/s with p + q and s coprime and r squarefree. Find p + q + r + s.", "222",
    "Using cos C = −cos(A + B), one checks cos²A + cos²B + 2 sin A sin B cos C = 2 − sin²C, and the same pattern holds for the other two sums.",
    "So sin²C = 1/8 and sin²A = 4/9. With A and C acute, cos C = √14/4 and cos A = √5/3.",
    "cos B = −cos(A + C) = sin A sin C − cos A cos C = (2 − √35)/(6√2). (B turns out obtuse.)",
    "The third sum is 2 − sin²B = 1 + cos²B = 1 + (39 − 4√35)/72 = (111 − 4√35)/72.",
    "p + q + r + s = 111 + 4 + 35 + 72 = 222.")
