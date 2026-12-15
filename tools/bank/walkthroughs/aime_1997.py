"""AIME 1997: our own restatements and worked solutions.

14 of 15 problems (problem 13 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A = "OFF-AIME-1997-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "How many integers from 1 to 1000 are a difference of squares of two non-negative integers?", "750",
    "a² − b² = (a − b)(a + b), and the two factors have the same parity.",
    "Odd numbers work (n = 1 · n) and multiples of 4 work (n = 2 · n/2). Numbers that are 2 mod 4 never work, since same-parity factors give an odd number or a multiple of 4.",
    "Of 1 to 1000, 250 are 2 mod 4, so 750 work.")

add(A + "2", "The lines of an 8 × 8 board form r rectangles, s of them squares. s/r = m/n in lowest terms. Find m + n.", "125",
    "A rectangle is a choice of 2 of the 9 vertical lines and 2 of the 9 horizontal ones: r = 36² = 1296.",
    "Squares of side k: (9 − k)², so s = 1² + ⋯ + 8² = 204.",
    "204/1296 = 17/108, so m + n = 125.")

add(A + "3", "Someone meant to multiply a two-digit number by a three-digit number but wrote them side by side, getting a five-digit number exactly 9 times the intended product. Find the sum of the two numbers.", "126",
    "With a two-digit and b three-digit: 1000a + b = 9ab, so b = 1000a/(9a − 1).",
    "a and 9a − 1 share no factor, so 9a − 1 divides 1000, and it lies between 89 and 890. Among 100, 125, 200, 250, 500 only 125 is one less than a multiple of 9.",
    "a = 14, b = 112, sum 126.")

add(A + "4", "Circles of radii 5, 5, 8 and m/n are all externally tangent to each other. Find m + n.", "17",
    "Descartes' circle theorem: the curvatures (1/radius) satisfy k₄ = k₁ + k₂ + k₃ + 2√(k₁k₂ + k₂k₃ + k₃k₁) for the small circle in the gap.",
    "k₁ + k₂ + k₃ = 1/5 + 1/5 + 1/8 = 21/40, and k₁k₂ + k₂k₃ + k₃k₁ = 1/25 + 1/40 + 1/40 = 9/100.",
    "k₄ = 21/40 + 3/5 = 9/8, so the radius is 8/9 and m + n = 17.")

add(A + "5", "A number r = 0.abcd (four decimal places, digits may be 0) is to be approximated by a fraction with numerator 1 or 2. The closest such fraction is 2/7. How many values can r have?", "417",
    "The neighbours of 2/7 among such fractions are 1/4 below and 1/3 above (2/7 lies between, and 2/8, 2/6 equal them).",
    "r must be closer to 2/7 than to either: between (1/4 + 2/7)/2 = 0.267857… and (2/7 + 1/3)/2 = 0.309523….",
    "Four-place decimals from 0.2679 to 0.3095: 3095 − 2679 + 1 = 417.")

add(A + "6", "B is outside the regular n-gon A₁A₂…Aₙ and A₁A₂B is equilateral. Find the largest n for which A₁, Aₙ, B can be consecutive corners of a regular polygon.", "42",
    "At A₁ the angle AₙA₁B is 360° − (180° − 360°/n) − 60° = 120° + 360°/n.",
    "This must be an interior angle 180° − 360°/m of a regular m-gon, so 1/n + 1/m = 1/6, that is (n − 6)(m − 6) = 36.",
    "The largest n is 42, with m = 7.")

add(A + "7", "A car drives east at 2/3 mile per minute. A storm circle of radius 51 moves southeast at √2/2 mile per minute. At time 0 the storm's centre is 110 miles due north of the car. The car is in the storm from time t₁ to t₂. Find (t₁ + t₂)/2.", "198",
    "With the car starting at the origin: car (2t/3, 0), storm centre (t/2, 110 − t/2).",
    "Inside when (t/6)² + (110 − t/2)² ≤ 51², that is (5/18)t² − 110t + (110² − 51²) ≤ 0.",
    "t₁ and t₂ are the roots, with sum 110 · 18/5 = 396, so the answer is 198.")

add(A + "8", "How many 4 × 4 arrays of 1s and −1s have every row sum and every column sum equal to 0?", "90",
    "Each row and column has exactly two 1s. Split on how the first two rows overlap.",
    "Same positions (6 ways): rows 3 and 4 must both be the other two places: 6 arrays.",
    "No overlap (6 ways): every column has one 1 so far, so row 3 is anything (6) and row 4 its complement: 36. One shared column (24 ways): rows 3 and 4 both fill the empty column and split the two half-filled ones: 2 each, 48.",
    "Total 6 + 36 + 48 = 90.")

add(A + "9", "a > 0 has the same fractional part for 1/a and a², and 2 < a² < 3. Find a¹² − 144/a.", "233",
    "a > 1, so the fractional part of 1/a is 1/a, while that of a² is a² − 2. So a² − 2 = 1/a.",
    "a³ − 2a − 1 = (a + 1)(a² − a − 1) = 0, so a = φ = (1 + √5)/2.",
    "Using φⁿ = Fₙφ + Fₙ₋₁: φ¹² = 144φ + 89, and 1/φ = φ − 1.",
    "a¹² − 144/a = 144φ + 89 − 144φ + 144 = 233.")

add(A + "10", "A deck of 27 cards has every combination of 3 shapes, 3 colours and 3 shades. Three cards are complementary if, for each of shape, colour and shade, they are all the same or all different. How many complementary sets are there?", "117",
    "For any two different cards there is exactly one third card that completes a complementary set (in each feature: same if they match, the remaining value if not).",
    "Each set is counted by its 3 pairs, so there are C(27, 2)/3 = 351/3 = 117.")

add(A + "11", "x = (Σ cos n°)/(Σ sin n°), both sums for n = 1 to 44. Find ⌊100x⌋.", "241",
    "Sums of cosines and sines in arithmetic progression share the factor sin 22°/sin 0.5°, and then have cos 22.5° and sin 22.5° respectively.",
    "So x = cot 22.5° = 1 + √2 ≈ 2.4142.",
    "⌊100x⌋ = 241.")

add(A + "12", "f(x) = (ax + b)/(cx + d) with a, b, c, d non-zero has f(19) = 19, f(97) = 97 and f(f(x)) = x wherever defined. Find the one number not in the range of f.", "58",
    "f(f(x)) = x for all x forces d = −a.",
    "Fixed points solve (ax + b)/(cx − a) = x, that is cx² − 2ax − b = 0, with roots 19 and 97, so 2a/c = 116.",
    "f never takes the value a/c (the horizontal asymptote), and a/c = 58.")

add(A + "14", "v and w are two different random roots of z¹⁹⁹⁷ = 1. The chance that |v + w| ≥ √(2 + √3) is m/n in lowest terms. Find m + n.", "582",
    "Turn so v = 1 and w = e^(2πik/1997), k = 1 to 1996. Then |v + w| = 2|cos(πk/1997)|.",
    "√(2 + √3) = 2cos 15°, so we need the angle 2πk/1997 within 30° of 0, that is k or 1997 − k at most 1997/12 ≈ 166.4.",
    "332 good values of k out of 1996: 83/499, so m + n = 582.")

add(A + "15", "A rectangle has sides 10 and 11. Find the largest equilateral triangle that fits inside; its area is p√q − r. Find p + q + r.", "554",
    "The largest one has a corner at a corner of the rectangle and its other two corners on the two far sides.",
    "With the corner at the origin and sides at angles θ and θ + 60°: s cos θ = 11 and s sin(θ + 60°) = 10, so s sin θ = 20 − 11√3.",
    "s² = 121 + (20 − 11√3)² = 884 − 440√3.",
    "Area = (√3/4)s² = 221√3 − 330, so p + q + r = 554.")
