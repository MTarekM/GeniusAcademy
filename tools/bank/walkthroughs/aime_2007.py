"""AIME 2007 I and II: our own restatements and worked solutions.

28 of 30 problems (II3 and II8 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2007-Q", "OFF-AIMEII-2007-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "How many positive perfect squares below 10⁶ are multiples of 24?", "83",
    "24 = 2³ · 3. A square has even exponents, so a square divisible by 24 is divisible by 2⁴ · 3² = 144.",
    "So the squares are (12m)² with 12m < 1000, which means m ≤ 83.",
    "There are 83 of them.")

add(A + "2", "A 100 ft moving walkway runs at 6 ft/s. Al steps on and stands. Two seconds later Bob steps on and walks along it at 4 ft/s. Two seconds after that Cy starts walking beside it at 8 ft/s. At some moment one of the three is exactly halfway between the other two. How far from the start of the walkway is that middle person then?", "52",
    "Measure t from Al's start. Al is at 6t, Bob at 10(t − 2), Cy at 8(t − 4).",
    "Al in the middle: 12t = 10(t − 2) + 8(t − 4), so t = 26/3. Then Al is at 52, Bob at 66⅔ and Cy at 37⅓, all on the walkway.",
    "Bob in the middle would need t = 4/3, before Cy starts, and Cy in the middle has no solution.",
    "So the middle person is 52 ft from the start.")

add(A + "3", "z = 9 + bi with b > 0, and z² and z³ have the same imaginary part. Find b.", "15",
    "The imaginary part of z² is 2 · 9 · b = 18b.",
    "The imaginary part of z³ is 3 · 81 · b − b³ = 243b − b³.",
    "18b = 243b − b³ gives b² = 225, so b = 15.")

add(A + "4", "Three planets circle a star in the same plane and direction at steady speeds, with periods 60, 84 and 140 years. Right now they and the star lie on one line. After how few years will that happen again?", "105",
    "In t years they turn t/60, t/84 and t/140 of a full circle. They are in line with the star when every two of them differ by a multiple of half a turn.",
    "t/60 − t/84 = t/210, t/84 − t/140 = t/210 and t/60 − t/140 = t/105.",
    "t/210 must be a multiple of 1/2, so t is a multiple of 105. The answer is 105.")

add(A + "5", "A Fahrenheit temperature F is turned into Celsius with C = (5/9)(F − 32), rounded to the nearest integer, turned back into Fahrenheit and rounded again. For how many integers F from 32 to 1000 does this give back F?", "539",
    "Write F = 32 + 9q + j with j from 0 to 8. Then (5/9)(F − 32) = 5q + 5j/9, and only j matters.",
    "Checking j = 0 to 8 one by one, the round trip returns F for j = 0, 2, 4, 5, 7 and fails for j = 1, 3, 6, 8. So 5 out of every 9 work.",
    "From 32 to 1000 there are 969 values: 107 full blocks of 9 plus j = 0 to 5, which adds 4 more.",
    "107 · 5 + 4 = 539.")

add(A + "6", "A frog starts at 0 on the number line. Each move takes it to either the next multiple of 3 above where it is, or the next multiple of 13 above where it is. How many different move sequences take it from 0 to 39?", "169",
    "Count ways to finish from each stop, working down from 39 (1 way). Each stop adds the counts for its next multiple of 3 and its next multiple of 13 (once if they are the same).",
    "36: 1, 33: 2, 30: 3, 27: 4, 26: 5 (27 or 39), 24: 9 (26 or 27), 21: 14, 18: 19, 15: 24, 13: 29, 12: 53 (13 or 15), 9: 82, 6: 111, 3: 140.",
    "From 0 the choices are 3 or 13: 140 + 29 = 169.")

add(A + "7", "Let N be the sum of k(⌈log_√2 k⌉ − ⌊log_√2 k⌋) for k = 1 to 1000. Find N mod 1000.", "477",
    "The bracket is 1, except it is 0 when log_√2 k is a whole number, that is when k is a power of √2.",
    "The integers like that up to 1000 are 1, 2, 4, …, 512, which add to 1023.",
    "N = 500500 − 1023 = 499477, which leaves 477.")

add(A + "8", "P(x) is a cubic. What is the largest k for which both x² + (k − 29)x − k and 2x² + (2k − 43)x + k divide P(x)?", "30",
    "Two quadratics dividing a cubic must share a root. Subtracting twice the first from the second gives 15x + 3k, so the shared root is x = −k/5.",
    "Putting x = −k/5 into the first: k²/25 − k(k − 29)/5 − k = 0, which is (k/25)(120 − 4k) = 0.",
    "So k = 0 or k = 30, and the largest is 30.")

add(A + "9", "Right triangle ABC has its right angle at C, CA = 30 and CB = 16. Two equal circles lie outside the triangle: one touches AB and the extension of CA beyond A, the other touches AB and the extension of CB beyond B, and they touch each other. Their radius is p/q in lowest terms. Find p + q.", "737",
    "AB = 34. The circle near A sits in the outside angle at A and touches AB at distance r · tan(A/2) from A. Likewise the other touches AB at r · tan(B/2) from B.",
    "tan(A/2) = sin A/(1 + cos A) = (16/34)/(64/34) = 1/4 and tan(B/2) = (30/34)/(50/34) = 3/5.",
    "The circles are equal and touch, so their contact points on AB are 2r apart: 34 = r(2 + 1/4 + 3/5) = 57r/20.",
    "r = 680/57, so p + q = 737.")

add(A + "10", "In a grid with 6 rows and 4 columns, 12 squares are shaded so that each row has exactly 2 shaded and each column exactly 3. Let N be the number of shadings. Find N mod 1000.", "860",
    "Each row picks one of the 6 pairs of columns. Let n₁₂ be how many rows pick columns 1 and 2, and so on.",
    "Column 1 + column 2 − column 3 − column 4 gives 2n₁₂ − 2n₃₄ = 0, so n₁₂ = n₃₄ = a. In the same way n₁₃ = n₂₄ = b and n₁₄ = n₂₃ = c, with a + b + c = 3.",
    "Arrangements of the rows: 6!/(a!² b!² c!²). (3,0,0) gives 20, three ways; (2,1,0) gives 180, six ways; (1,1,1) gives 720.",
    "N = 60 + 1080 + 720 = 1860, which leaves 860.")

add(A + "11", "For each positive integer p, b(p) is the positive integer nearest to √p (it is never a tie). For example b(6) = 2 and b(23) = 5. Find (b(1) + b(2) + ⋯ + b(2007)) mod 1000.", "955",
    "b(p) = k exactly when (k − 1/2)² < p < (k + 1/2)², that is for p from k² − k + 1 to k² + k: 2k values.",
    "For k = 1 to 44 that covers p up to 1980 and adds 2(1² + ⋯ + 44²) = 58740.",
    "The remaining p from 1981 to 2007 are 27 values with b = 45, adding 1215.",
    "Total 59955, which leaves 955.")

add(A + "12", "Isosceles triangle ABC has A = (0, 0), B = (20, 0), C in the first quadrant, AC = BC and angle A = 75°. Turn the triangle about A, counterclockwise, until C lands on the positive y-axis. The overlap of the old and new triangles has area p√2 + q√3 + r√6 + s with integers p, q, r, s. Find (p − q + r − s)/2.", "875",
    "The turn is 15°. The old triangle has AC = 10/cos 75° = 10(√6 + √2) and area 100 tan 75° = 200 + 100√3.",
    "The new side AB′ (at 15°) cuts off triangle ABP with a right angle at P on BC and AP = 20 sin 75°, area 10 · 20 sin 75° sin 15° = 50.",
    "The new side B′C′ meets AC at Q with angle AQB′ = 45°, so AQ = 20 sin 75°/sin 45° = 10√3 + 10, and QC = 10(√6 + √2 − √3 − 1).",
    "It cuts off triangle QCX (X on BC) with angles 30° at C, 135° at Q and 15° at X, so its area is QC²(√3 + 1)/4 = 750 + 450√3 − 500√2 − 300√6.",
    "Overlap = 150 + 100√3 − that = 500√2 − 350√3 + 300√6 − 600. Then (p − q + r − s)/2 = (500 + 350 + 300 + 600)/2 = 875.")

add(A + "13", "A square pyramid with base ABCD and top E has all eight edges of length 4. A plane passes through the midpoints of AE, BC and CD. The cross-section has area √p. Find p.", "80",
    "Put A = (−2, −2, 0), B = (2, −2, 0), C = (2, 2, 0), D = (−2, 2, 0), E = (0, 0, 2√2). The three midpoints are (−1, −1, √2), (2, 0, 0) and (0, 2, 0).",
    "The plane through them is x + y + 2√2 z = 2. It also cuts BE at (3/2, −3/2, √2/2) and DE at (−3/2, 3/2, √2/2), so the section is a pentagon.",
    "Flattened onto the base, the pentagon (−1, −1), (3/2, −3/2), (2, 0), (0, 2), (−3/2, 3/2) has area 8 by the shoelace formula.",
    "The plane tilts by a factor |n|/n_z = √10/(2√2) = √5/2, so the true area is 4√5 = √80, and p = 80.")

add(A + "14", "a₀ = a₁ = 3 and a_(n+1)a_(n−1) = a_n² + 2007. Find the greatest integer not above (a₂₀₀₆² + a₂₀₀₇²)/(a₂₀₀₆a₂₀₀₇).", "224",
    "Subtract the rule for n from the rule for n + 1: a_n(a_(n+2) + a_n) = a_(n+1)(a_(n+1) + a_(n−1)). So (a_(n+1) + a_(n−1))/a_n stays the same; with a₂ = 672 it is 675/3 = 225.",
    "Then a_(n+1)² − 225a_n a_(n+1) + a_n² = a_n² − a_(n+1)a_(n−1) = −2007 for every n.",
    "So the expression equals 225 − 2007/(a₂₀₀₆a₂₀₀₇). The terms grow fast, so that fraction is between 0 and 1.",
    "The answer is 224.")

add(A + "15", "ABC is equilateral. D is on BC with CD = 2, F is on AB with FA = 5, and E is on CA with angle DEF = 60°. Triangle DEF has area 14√3. The two possible side lengths are p ± q√r with r squarefree. Find r.", "989",
    "Angles AEF + CED = 120° and AEF + AFE = 120°, so AFE = CED and triangles AFE and CED are similar: AF/CE = AE/CD, so AE · CE = 10.",
    "Let the side be s and AE = x. Area DEF = area ABC − AFE − BDF − CDE = (√3/4)[s² − 5x − 2(s − x) − (s − 5)(s − 2)] = (√3/4)(5s − 3x − 10).",
    "Setting this to 14√3 gives x = (5s − 66)/3. Then x(s − x) = 10 becomes 5s² − 231s + 2223 = 0.",
    "s = (231 ± √8901)/10 and 8901 = 9 · 989, so r = 989.")

add(B + "1", "Plates carry five characters drawn from A, I, M, E, 2, 0, 0, 7, with no character used more often than it appears there (so 0 at most twice). How many plates N are possible? Give N/10.", "372",
    "At most one 0: choose and order 5 of the 7 different characters, 7 · 6 · 5 · 4 · 3 = 2520.",
    "Two 0s: place them in C(5, 2) = 10 ways and fill the rest from the other 6 characters in 6 · 5 · 4 = 120 ways: 1200.",
    "N = 3720, so N/10 = 372.")

add(B + "2", "How many ordered triples (a, b, c) of positive integers have a dividing both b and c, and a + b + c = 100?", "200",
    "Write b = am and c = an. Then a(1 + m + n) = 100, so t = 1 + m + n divides 100 and t ≥ 3.",
    "For each such t there are t − 2 choices of (m, n).",
    "t = 4, 5, 10, 20, 25, 50, 100 give 2 + 3 + 8 + 18 + 23 + 48 + 98 = 200.")

add(B + "4", "Making one widget takes every worker the same time, and so does one whoosit. In one hour 100 workers make 300 widgets and 200 whoosits. In two hours 60 workers make 240 widgets and 300 whoosits. In three hours 50 workers make 150 widgets and m whoosits. Find m.", "450",
    "Let a widget take w worker-hours and a whoosit h. Then 300w + 200h = 100 and 240w + 300h = 120.",
    "These give w = 1/7 and h = 2/7.",
    "Three hours of 50 workers is 150 worker-hours: 150/7 + 2m/7 = 150, so m = 450.")

add(B + "5", "The line 9x + 223y = 2007 is drawn on graph paper. How many unit squares lie fully below the line and inside the first quadrant?", "888",
    "The line cuts the axes at (223, 0) and (0, 9), making a 223 × 9 rectangle of 2007 squares with the line as a diagonal.",
    "9 and 223 share no factor, so the line passes through no lattice points inside and crosses 223 + 9 − 1 = 231 squares.",
    "The other squares split evenly between the two sides: (2007 − 231)/2 = 888.")

add(B + "6", "Call an integer parity-monotonic if each odd digit is followed by a larger digit and each even digit by a smaller one. How many four-digit parity-monotonic integers are there?", "640",
    "Count, for each digit e, which digits may come just before it: odd digits below e and even digits above e. For every e from 0 to 9 this is exactly 4 digits.",
    "So the number of valid strings of length n ending in each digit is 4^(n−1), whatever the first digit, and there are 10 · 4^(n−1) strings in all.",
    "A string can't start with 0 here anyway: 0 is even and no digit is smaller.",
    "Four-digit ones: 10 · 4³ = 640.")

add(B + "7", "For some integer k there are exactly 70 positive integers n with ⌊∛n⌋ = k and k dividing n. Find the largest value of n/k among them.", "553",
    "⌊∛n⌋ = k means k³ ≤ n < (k + 1)³. Write n = km: then m runs from k² up to ((k + 1)³ − 1)/k = k² + 3k + 3.",
    "That is 3k + 4 values, so 3k + 4 = 70 and k = 22.",
    "The largest n/k is 22² + 3 · 22 + 3 = 553.")

add(B + "9", "Rectangle ABCD has AB = 63 and BC = 448. E on AD and F on BC have AE = CF = 84. The incircle of triangle BEF touches EF at P and the incircle of triangle DEF touches EF at Q. Find PQ.", "259",
    "Put A = (0, 0), B = (63, 0), C = (63, 448), D = (0, 448), so E = (0, 84) and F = (63, 364).",
    "EF = √(63² + 280²) = 287, BE = DF = 105, BF = DE = 364.",
    "The incircle touch point is (two sides at that vertex minus the opposite side)/2 from it: EP = (287 + 105 − 364)/2 = 14 and EQ = (287 + 364 − 105)/2 = 273.",
    "PQ = 273 − 14 = 259.")

add(B + "10", "S has six elements. Subsets A and B of S are chosen at random, independently. The probability that B is inside A or inside S − A is m/n^r with n prime and m, n coprime. Find m + n + r.", "710",
    "Each element independently has 4 equally likely situations (in A or not, in B or not).",
    "B ⊆ A fails only if some element is in B but not A, so P(B ⊆ A) = (3/4)⁶. The same for B ⊆ S − A.",
    "Both happen only when B is empty: (1/2)⁶.",
    "P = 2 · 729/4096 − 64/4096 = 1394/4096 = 697/2¹¹, so m + n + r = 697 + 2 + 11 = 710.")

add(B + "11", "A tube of radius 72 rolls along the floor toward a fixed tube of radius 24 lying parallel to it, rolls over it without slipping, and carries on along the floor until it has made exactly one full turn. Its total shift is aπ + b√c with c squarefree. Find a + b + c.", "179",
    "While touching the small tube the centres are 96 apart and the big centre is 48 higher, so the big centre swings around the small one from 30° above the floor on one side to 30° on the other: 120°.",
    "Rolling round a circle, the big tube turns by (72 + 24)/72 times that angle: (4/3)(2π/3) = 8π/9. Meanwhile it moves 2 · 48√3 = 96√3 sideways.",
    "The rest of its full turn, 2π − 8π/9 = 10π/9, happens on the floor and moves it 72 · 10π/9 = 80π.",
    "x = 80π + 96√3, so a + b + c = 80 + 96 + 3 = 179.")

add(B + "12", "An increasing geometric sequence x₀, x₁, x₂, … consists of integer powers of 3. The sum of log₃ xₙ for n = 0 to 7 is 308, and log₃(x₀ + ⋯ + x₇) is between 56 and 57. Find log₃ x₁₄.", "91",
    "Write xₙ = 3^(a + nd) with d ≥ 1. The log sum is 8a + 28d = 308, so 2a + 7d = 77.",
    "The sum is dominated by its largest term: 3^(a+7d) < sum < 1.5 · 3^(a+7d), so its log is between a + 7d and a + 7d + 0.4. Hence a + 7d = 56.",
    "Together: a = 21, d = 5.",
    "log₃ x₁₄ = 21 + 70 = 91.")

add(B + "13", "A triangle of squares has rows of 1, 2, …, 11 squares, each square resting on two below. Put 0 or 1 in each square of the bottom row, and fill each other square with the sum of the two below it. For how many bottom rows is the top number a multiple of 3?", "640",
    "The top is Σ C(10, i)xᵢ over the bottom entries x₀ to x₁₀.",
    "Mod 3 (Lucas' theorem, with 10 = 101 in base 3), C(10, i) is non-zero only for i = 0, 1, 9, 10, and there it is 1.",
    "So the top is a multiple of 3 when x₀ + x₁ + x₉ + x₁₀ is 0 or 3: 1 + 4 = 5 choices. The other 7 entries are free.",
    "5 · 2⁷ = 640.")

add(B + "14", "f is a real polynomial with f(0) = 1, f(2) + f(3) = 125, and f(x)f(2x²) = f(2x³ + x) for all x. Find f(5).", "676",
    "Note (1 + x²)(1 + 4x⁴) = 1 + x² + 4x⁴ + 4x⁶ = 1 + (2x³ + x)². So f(x) = (1 + x²)ⁿ satisfies the rule.",
    "Comparing top coefficients forces leading coefficient 1, and tracking roots (each root r gives another root 2r³ + r) shows f must be of this form.",
    "f(2) + f(3) = 5ⁿ + 10ⁿ = 125 gives n = 2.",
    "f(5) = 26² = 676.")

add(B + "15", "Four circles of the same radius sit inside a 13-14-15 triangle ABC: one touches AB and AC, one touches BA and BC, one touches CA and CB, and the fourth touches all three from outside. Their radius is m/n in lowest terms. Find m + n.", "389",
    "The 13-14-15 triangle has inradius 4 and circumradius 65/8.",
    "The centres of the three corner circles form a copy of ABC shrunk towards the incentre by the factor (4 − r)/4.",
    "The fourth centre is 2r from each of them, so it is the circumcentre of that copy: 2r = (65/8)(4 − r)/4.",
    "64r = 260 − 65r, so r = 260/129 and m + n = 389.")
