"""AIME 2008 I and II: our own restatements and worked solutions.

27 of 30 problems (I15, II10 and II15 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2008-Q", "OFF-AIMEII-2008-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "At a party, 60% of the students are girls and 40% like to dance. Then 20 more boys arrive, all of whom like to dance, and now 58% of the party is girls. How many students at the party now like to dance?", "252",
    "Say there were n students. The girls, 0.6n, are now 58% of n + 20.",
    "0.6n = 0.58n + 11.6, so n = 580.",
    "Dancers: 0.4 · 580 + 20 = 232 + 20 = 252.")

add(A + "2", "Square AIME has side 10. Isosceles triangle GEM has base EM (a side of the square), and the triangle and square overlap in an area of 80. Find the height of triangle GEM from G to EM.", "25",
    "The overlap is less than the square's 100, so G is beyond the side opposite EM. Let the height be h > 10.",
    "The overlap is the triangle minus the small similar triangle above the square, which has height h − 10 and area 5(h − 10)²/h.",
    "5h − 5(h − 10)²/h = 80 gives h² − (h − 10)² = 16h, so 20h − 100 = 16h and h = 25.")

add(A + "3", "Ed and Sue each bike at the same whole-number speed b, jog at speed j and swim at speed s (km per hour). Ed covers 74 km biking 2 hours, jogging 3 and swimming 4. Sue covers 91 km jogging 2 hours, swimming 3 and biking 4. Find b² + j² + s².", "314",
    "2b + 3j + 4s = 74 and 4b + 2j + 3s = 91. Twice the first minus the second gives 4j + 5s = 57.",
    "So s is odd: s = 1, 5 or 9 (s = 13 is too big), giving j = 13, 8, 3.",
    "Only s = 5, j = 8 makes b whole: b = (74 − 24 − 20)/2 = 15.",
    "15² + 8² + 5² = 225 + 64 + 25 = 314.")

add(A + "4", "Positive integers x and y satisfy x² + 84x + 2008 = y², and they are unique. Find x + y.", "80",
    "Complete the square: (x + 42)² + 244 = y², so (y − x − 42)(y + x + 42) = 244.",
    "Both factors have the same parity, so they are both even: 2 and 122 (the only even split with the first one smaller).",
    "y = 62 and x + 42 = 60, so x = 18 and x + y = 80.")

add(A + "5", "A cone with base radius r and height h lies on its side and rolls on a table without slipping, its tip fixed. It first returns to where it started after 17 full turns. Then h/r = m√n with n squarefree. Find m + n.", "14",
    "The rim touches the table along a circle centred at the tip, of radius equal to the slant height l = √(r² + h²).",
    "One trip round that circle is 17 turns of the base: 2πl = 17 · 2πr, so l = 17r.",
    "h² = 289r² − r² = 288r², so h/r = 12√2 and m + n = 14.")

add(A + "6", "A triangular array has top row 1, 3, 5, …, 99. Each row below has one fewer entry, each the sum of the two entries just above it, down to a single entry. How many entries are multiples of 67?", "17",
    "By induction, the n-th entry of row k is 2^(k−1)(2n + k − 2): adding neighbours gives 2^(k−1)(4n + 2k − 2) = 2^k(2n + (k + 1) − 2).",
    "67 is odd, so it divides the entry exactly when it divides 2n + k − 2. Row k has 51 − k entries, so 2n + k − 2 is at most 100 − k.",
    "That means 2n + k − 2 = 67, which needs k odd and k ≤ 33. Each such row has exactly one hit.",
    "Odd k from 1 to 33: 17 entries.")

add(A + "7", "Let S_i be the set of integers from 100i to 100i + 99. How many of S₀, S₁, …, S₉₉₉ contain no perfect square?", "708",
    "Consecutive squares k² and (k + 1)² differ by 2k + 1. For k ≤ 49 that is under 100, so every set up to S₂₅ (which holds 50² = 2500) contains a square.",
    "From 50² on the gaps are over 100, so each later set has at most one square.",
    "The squares 51² = 2601 up to 316² = 99856 are 266 numbers, each in a different set from S₂₆ to S₉₉₉.",
    "Sets with a square: 26 + 266 = 292. Without: 1000 − 292 = 708.")

add(A + "8", "Find the positive integer n with arctan(1/3) + arctan(1/4) + arctan(1/5) + arctan(1/n) = π/4.", "47",
    "Use tan(x + y) = (tan x + tan y)/(1 − tan x tan y). The first two give (7/12)/(11/12) = 7/11.",
    "Adding the third: (7/11 + 1/5)/(1 − 7/55) = (46/55)/(48/55) = 23/24.",
    "We need (23/24 + 1/n)/(1 − 23/(24n)) = 1, so 23/24 + 1/n = 1 − 23/(24n), giving 47/(24n) = 1/24 and n = 47.")

add(A + "9", "Ten crates measuring 3 × 4 × 6 ft are stacked, each lying flat with one of its three dimensions upright, chosen at random with equal chances. The probability that the stack is exactly 41 ft tall is m/n in lowest terms. Find m.", "190",
    "Say a crates stand 3 ft tall, b stand 4 ft and c stand 6 ft: a + b + c = 10 and 3a + 4b + 6c = 41. Subtracting 3 times the first: b + 3c = 11.",
    "Options: (a, b, c) = (1, 8, 1), (3, 5, 2) or (5, 2, 3).",
    "Orderings: 10!/(1!8!1!) = 90, 10!/(3!5!2!) = 2520, 10!/(5!2!3!) = 2520. Total 5130 out of 3¹⁰.",
    "5130/59049 = 190/2187, so m = 190.")

add(A + "10", "Isosceles trapezoid ABCD has AD ∥ BC, longer base AD, and 60° angles at A and D. Its diagonals are 10√21 long. Point E is 10√7 from A and 30√7 from D. F is the foot of the perpendicular from C to AD. Then EF = m√n with n squarefree. Find m + n.", "32",
    "Put A = (0, 0), D = (L, 0). The legs have length 2t, so B = (t, t√3) and C = (L − t, t√3). The diagonal gives (L − t)² + 3t² = 2100, that is 4t² − 2Lt + L² − 2100 = 0.",
    "For real t this needs 4L² − 16(L² − 2100) ≥ 0, so L² ≤ 2800 and L ≤ 20√7.",
    "But E gives L ≥ ED − EA = 20√7. So L = 20√7, t = L/4 = 5√7, and E lies on line AD with A between E and D: E = (−10√7, 0).",
    "F = (L − t, 0) = (15√7, 0), so EF = 25√7 and m + n = 32.")

add(A + "11", "How many strings of length 14 made of A's and B's have every run of A's of even length and every run of B's of odd length? (For example AA, B and AABAA qualify, BBAB does not.)", "172",
    "Let aₙ count good strings of length n ending in A and bₙ those ending in B.",
    "Ending in A, the last two letters are AA, and removing them leaves a good string (or nothing): aₙ = aₙ₋₂ + bₙ₋₂. Ending in B, removing one B leaves a string ending in A, or removing BB leaves one ending in B: bₙ = aₙ₋₁ + bₙ₋₂.",
    "Start with a₁ = 0, b₁ = 1, a₂ = 1, b₂ = 0 and build up to a₁₄ = 80, b₁₄ = 92.",
    "Total 172.")

add(A + "12", "On a one-lane road all cars go at the same speed, and the gap from the back of one car to the front of the next is one car length for every 15 km/h of speed or part of it (so 52 km/h needs 4 car lengths). Cars are 4 m long and can go at any speed. Let M be the largest whole number of cars that can pass a counter in one hour. Find M divided by 10, rounded down.", "375",
    "At speed v, let k = ⌈v/15⌉. Each car takes up 4(k + 1) metres of road including its gap.",
    "For a given k the best speed is v = 15k, giving 15000k/(4(k + 1)) = 3750k/(k + 1) cars per hour.",
    "This is below 3750 but gets as close as we like. With a rate just under 3750 and a car at the counter at the start, 3750 cars can be counted in the hour, but never 3751.",
    "M = 3750, and 3750 divided by 10 is 375.")

add(A + "13", "p(x, y) is a cubic polynomial in x and y (ten coefficients). It vanishes at (0,0), (1,0), (−1,0), (0,1), (0,−1), (1,1), (1,−1) and (2,2). There is a point (a/c, b/c), with a, b, c positive integers, a and c coprime and c > 1, where every such p vanishes. Find a + b + c.", "40",
    "The conditions on the axes kill the constant, x², y² terms and force the x³ and y³ coefficients to be minus the x and y ones. The points (1, ±1) kill the xy² term and make the x²y coefficient minus the xy one.",
    "So p = a₁(x − x³) + a₂(y − y³) + a₄(xy − x²y), and p(2, 2) = 0 gives a₄ = −3(a₁ + a₂)/2.",
    "A common zero must make both x(1 − x)(1 + x − 3y/2) = 0 and y(1 − y²) − (3/2)xy(1 − x) = 0.",
    "Away from the given points, y = 2(1 + x)/3 and 1 − y² = (3/2)x(1 − x). Substituting gives 19x² − 43x + 10 = 0, so x = 5/19 (x = 2 is a given point).",
    "Then y = 16/19, and a + b + c = 5 + 16 + 19 = 40.")

add(A + "14", "AB is a diameter of circle ω with AB = 18. Extend AB past A to a point C, and let CT be tangent to ω at T. P is the foot of the perpendicular from A to line CT. Let m be the largest possible BP. Find m².", "432",
    "Let O be the centre, radius 9, and OC = x. Distances to line CT grow linearly along line CB, so A is 9(x − 9)/x from it and B is 9(x + 9)/x.",
    "Let Q be the foot from B. PQ is the shadow of AB on line CT: 18√(x² − 81)/x.",
    "BP² = BQ² + PQ². With u = 1/x this is 405 + 1458u − 19683u².",
    "That is largest at u = 1/27 (x = 27): 405 + 54 − 27 = 432.")

add(B + "1", "N = 100² + 99² − 98² − 97² + 96² + 95² − … + 4² + 3² − 2² − 1², with signs going in pairs. Find N mod 1000.", "100",
    "Group in fours: n² + (n − 1)² − (n − 2)² − (n − 3)² = 2(2n − 2) + 2(2n − 4) = 8n − 12, for n = 100, 96, …, 4.",
    "With n = 4m for m = 1 to 25, N = Σ (32m − 12) = 32 · 325 − 300 = 10100.",
    "N mod 1000 = 100.")

add(B + "2", "Rudolph bikes at a steady speed and rests 5 minutes after every mile. Jennifer bikes at 3/4 of his speed and rests 5 minutes after every two miles. They start together and reach the 50-mile mark at the same moment. How many minutes did it take?", "620",
    "Let Rudolph's speed be r miles per minute. He takes 50/r minutes riding plus 49 breaks: 50/r + 245.",
    "Jennifer rides 50/(3r/4) = 200/(3r) minutes plus 24 breaks: 200/(3r) + 120.",
    "Setting them equal: 125 = 50/(3r), so 50/r = 375.",
    "Time = 375 + 245 = 620 minutes.")

add(B + "3", "A 10 × 13 × 14 cm block of cheese has ten 1 cm slices cut off, each parallel to some face. What is the largest possible volume left?", "729",
    "Each slice shortens one dimension by 1, so the three dimensions always add up to 37 − 10 = 27 at the end.",
    "With a fixed sum, the product is largest when the three are equal (AM-GM): 9 × 9 × 9 = 729.",
    "This is possible: 1 slice off the 10, 4 off the 13 and 5 off the 14.")

add(B + "4", "2008 is written as a sum of distinct powers of 3, each with sign + or −: ±3^(n₁) ± 3^(n₂) ± … with n₁ > n₂ > … ≥ 0. Find n₁ + n₂ + ⋯ + n_r.", "21",
    "Use balanced base 3 (digits −1, 0, 1), working up from the bottom.",
    "2008 = 2187 − 243 + 81 − 27 + 9 + 1, that is 3⁷ − 3⁵ + 3⁴ − 3³ + 3² + 3⁰.",
    "The exponents add to 7 + 5 + 4 + 3 + 2 + 0 = 21.")

add(B + "5", "Trapezoid ABCD has BC ∥ AD, BC = 1000, AD = 2008, angle A = 37° and angle D = 53°. M and N are the midpoints of BC and AD. Find MN.", "504",
    "Extend the legs to meet at E. The angles at A and D add to 90°, so angle E is a right angle.",
    "In a right triangle the midpoint of the hypotenuse is as far from the right angle as from the ends: EN = 1004 and EM = 500.",
    "The same enlargement from E takes BC to AD, so E, M, N are in line and MN = 1004 − 500 = 504.")

add(B + "6", "a₀ = a₁ = 1 and aₙ = aₙ₋₁ + aₙ₋₁²/aₙ₋₂. Also b₀ = 1, b₁ = 3 and bₙ = bₙ₋₁ + bₙ₋₁²/bₙ₋₂. Find b₃₂/a₃₂.", "561",
    "Divide by the previous term: aₙ/aₙ₋₁ = 1 + aₙ₋₁/aₙ₋₂. So the ratio of consecutive terms goes up by 1 each step.",
    "For a, the ratios are 1, 2, 3, …, so aₙ = n!.",
    "For b, the first ratio is 3, so the ratios are 3, 4, 5, … and bₙ = (n + 2)!/2.",
    "b₃₂/a₃₂ = 34!/(2 · 32!) = 33 · 34/2 = 561.")

add(B + "7", "r, s, t are the roots of 8x³ + 1001x + 2008 = 0. Find (r + s)³ + (s + t)³ + (t + r)³.", "753",
    "There is no x² term, so r + s + t = 0 and r + s = −t, and so on.",
    "The sum is −(r³ + s³ + t³). When three numbers add to 0, their cubes add to three times their product.",
    "rst = −2008/8 = −251, so the answer is −3(−251) = 753.")

add(B + "8", "Let a = π/2008. Find the smallest positive integer n for which 2[cos(a)sin(a) + cos(4a)sin(2a) + cos(9a)sin(3a) + ⋯ + cos(n²a)sin(na)] is an integer.", "251",
    "2cos(k²a)sin(ka) = sin(k(k + 1)a) − sin(k(k − 1)a), so the sum telescopes to sin(n(n + 1)a).",
    "It is an integer only when it is 0 or ±1, that is when n(n + 1)π/2008 is a multiple of π/2, so 1004 = 4 · 251 divides n(n + 1).",
    "One of n, n + 1 must be a multiple of 251. n = 250 gives 250 · 251, only divisible by 2. n = 251 gives 251 · 252, and 4 divides 252.",
    "n = 251.")

add(B + "9", "A particle starts at (5, 0). One move is a 45° counterclockwise turn about the origin followed by a shift of 10 to the right. After 150 moves it is at (p, q). Find ⌊|p| + |q|⌋.", "19",
    "In complex numbers a move is z ↦ ωz + 10 with ω = e^(iπ/4). Its fixed point is c = 10/(1 − ω) = 5 + 5(1 + √2)i.",
    "After 150 moves, z = c + ω¹⁵⁰(5 − c), and ω¹⁵⁰ = ω⁶ = −i.",
    "z = (1 + i)c − 5i = −5√2 + (5 + 5√2)i.",
    "|p| + |q| = 5 + 10√2 ≈ 19.14, so the answer is 19.")

add(B + "11", "Triangle ABC has AB = AC = 100 and BC = 56. Circle P, radius 16, touches AC and BC. Circle Q touches circle P from outside and touches AB and BC, staying inside the triangle. Its radius is m − n√k with k a product of distinct primes. Find m + nk.", "254",
    "cos B = cos C = 28/100 = 7/25, so tan(B/2) = tan(C/2) = √(18/32) = 3/4.",
    "Put B = (−28, 0) and C = (28, 0). P's centre is 16/(3/4) = 64/3 from C: (20/3, 16). Q's centre, radius r, is (−28 + 4r/3, r).",
    "Touching means centre distance 16 + r: ((104 − 4r)/3)² + (16 − r)² = (16 + r)², which simplifies to (26 − r)² = 36r.",
    "r² − 88r + 676 = 0 gives r = 44 − 6√35 (the other root is too big).",
    "m + nk = 44 + 6 · 35 = 254.")

add(B + "12", "Two different flagpoles share 19 flags: 10 identical blue and 9 identical green. Each pole gets at least one flag, and no two green flags are next to each other on a pole. Let N be the number of arrangements. Find N mod 1000.", "310",
    "Line up 10 blue flags plus one extra blue that marks where the first pole ends. These 11 make 12 gaps, and the 9 greens go in different gaps: C(12, 9) = 220 ways, then 11 choices for which blue is the marker. That is 2420.",
    "This counts everything with greens never touching across or on poles, except it allows a pole to be empty.",
    "A pole is empty when the marker is at the very start or end with no green beyond it: 2 · C(11, 9) = 110 cases.",
    "N = 2420 − 110 = 2310, which leaves 310.")

add(B + "13", "A regular hexagon centred at 0 in the complex plane has opposite sides 1 apart, with one pair of sides parallel to the imaginary axis. R is the region outside it, and S is the set of 1/z for z in R. The area of S is aπ + √b. Find a + b.", "29",
    "The side on the line Re z = 1/2 maps under w = 1/z to the circle |w − 1| = 1, and the half-plane beyond it maps to the inside of that disc.",
    "So S is the union of six unit discs centred at the sixth roots of unity.",
    "Neighbouring discs cross at 0 and at points √3 from 0. Those six outer points form a hexagon of area 9√3/2, and each disc adds a 120° segment beyond it, of area π/3 − √3/4.",
    "Area = 9√3/2 + 6(π/3 − √3/4) = 2π + 3√3 = 2π + √27, so a + b = 29.")

add(B + "14", "Positive reals a ≥ b. Let ρ be the largest a/b for which a² + y² = b² + x² = (a − x)² + (b − y)² has a solution with 0 ≤ x < a and 0 ≤ y < b. Then ρ² = m/n in lowest terms. Find m + n.", "7",
    "The equations say the points O = (0, 0), P = (a, y) and Q = (x, b) are equally far apart: an equilateral triangle.",
    "Let OP have length s at angle θ, so OQ is at θ + 60°. Then a = s cos θ, y = s sin θ, x = s cos(θ + 60°), b = s sin(θ + 60°). x, y ≥ 0 means 0 ≤ θ ≤ 30°.",
    "a/b = cos θ/sin(θ + 60°), which falls as θ grows, so it is largest at θ = 0: 1/sin 60° = 2/√3.",
    "ρ² = 4/3, so m + n = 7.")
