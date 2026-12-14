"""AIME 2004 I and II: our own restatements and worked solutions.

29 of 30 problems (I8 is missing from our source and stays as a link).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2004-Q", "OFF-AIMEII-2004-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "The digits of n are four consecutive integers in decreasing order, read left to right. Find the sum of all possible remainders of n on division by 37.", "217",
    "With smallest digit k (0 to 6), n = 1000(k + 3) + 100(k + 2) + 10(k + 1) + k = 1111k + 3210.",
    "1111 = 30 · 37 + 1 and 3210 = 86 · 37 + 28, so n leaves k + 28.",
    "For k = 0 to 6 the remainders are 28 to 34, which add to 217.")

add(A + "2", "Set A is m consecutive integers adding to 2m, and set B is 2m consecutive integers adding to m. Their largest elements differ by 99. Find m.", "201",
    "A has average 2, so its largest element is 2 + (m − 1)/2.",
    "B has average 1/2, so its largest element is 1/2 + (2m − 1)/2 = m.",
    "|m − 2 − (m − 1)/2| = |m − 3|/2 = 99, and m positive gives m = 201.")

add(A + "3", "A convex polyhedron has 26 vertices, 60 edges and 36 faces: 24 triangles and 12 quadrilaterals. A space diagonal joins two vertices that are not on a common face. How many space diagonals are there?", "241",
    "There are C(26, 2) = 325 pairs of vertices.",
    "Take away the 60 edges and the face diagonals: triangles have none and each quadrilateral has 2, so 24.",
    "325 − 60 − 24 = 241.")

add(A + "4", "A square has side 2. Consider all segments of length 2 with ends on two adjacent sides. Their midpoints enclose a region of area k (to the nearest hundredth). Find 100k.", "86",
    "A segment from (a, 0) to (0, b) with a² + b² = 4 has its midpoint at distance 1 from the corner.",
    "So the midpoints trace four quarter circles of radius 1, one at each corner.",
    "The enclosed region is the square minus those quarter circles: 4 − π ≈ 0.86, so 100k = 86.")

add(A + "5", "Over two days Alpha attempted 300 points then 200 points, scoring 160 then 140. Beta also attempted 500 points in all, but not 300 on day one, scored a positive whole number each day, and had a lower success rate than Alpha on each day. Beta's best possible overall ratio is m/n in lowest terms. Find m + n.", "849",
    "If Beta attempts x on day one, the scores satisfy s₁ < 8x/15 and s₂ < 7(500 − x)/10.",
    "So s₁ + s₂ < 350 − x/6, which means at most 349 for any x ≥ 1. And x = 1 fails because s₁ must be at least 1.",
    "x = 2 reaches it: s₁ = 1 (below 16/15) and s₂ = 348 (below 348.6).",
    "Best ratio 349/500, so m + n = 849.")

add(A + "6", "A number a₁a₂a₃⋯ is snakelike if aᵢ < aᵢ₊₁ for odd i and aᵢ > aᵢ₊₁ for even i. How many snakelike numbers from 1000 to 9999 have four different digits?", "882",
    "Four different digits can be arranged in the up-down-up pattern a₁ < a₂ > a₃ < a₄ in 5 ways.",
    "That gives 5 · C(10, 4) = 1050, but some start with 0.",
    "If 0 is among the digits and placed first, the other three must fit a₂ > a₃ < a₄: the smallest goes in the middle and the other two either way, 2 ways. That happens for C(9, 3) = 84 sets.",
    "1050 − 2 · 84 = 882.")

add(A + "7", "Let C be the coefficient of x² in (1 − x)(1 + 2x)(1 − 3x)⋯(1 + 14x)(1 − 15x). Find |C|.", "588",
    "The factors are 1 + cₖx with cₖ = (−1)^k k. The x² coefficient is the sum of cᵢcⱼ over pairs, which is ((Σcₖ)² − Σcₖ²)/2.",
    "Σcₖ = −1 + 2 − 3 + ⋯ − 15 = −8 and Σcₖ² = 1² + ⋯ + 15² = 1240.",
    "C = (64 − 1240)/2 = −588, so |C| = 588.")

add(A + "9", "A segment cuts a 3-4-5 triangle into a triangle U₁ and a trapezoid V₁. Another segment cuts a 6 × 7 rectangle into a triangle U₂ and a trapezoid V₂, with U₁ similar to U₂ and V₁ similar to V₂. The smallest possible area of U₁ is m/n in lowest terms. Find m + n.", "35",
    "U₁ is cut off by a line parallel to a side, so it is a 3-4-5 shape, and so is U₂. A triangle cut from the rectangle has one full side as a leg: legs 6 and 4.5, or legs 7 and 21/4 (the other choices don't fit).",
    "V₂ is then a right trapezoid with parallel sides 7 and 2.5 (height 6), or 6 and 3/4 (height 7). Either way its slanted side gives difference/height = 3/4, so V₁'s parallel sides lie along the leg of length 3.",
    "With the cut at height h along the 4-leg, V₁ has parallel sides 3 and 3 − 3h/4. Matching 14/5 gives h = 18/7 and U₁ area 75/98. Matching 8 gives h = 7/2 and U₁ legs 1/2 and 3/8.",
    "The smaller area is 3/32, so m + n = 35.")

add(A + "10", "A circle of radius 1 is placed at random, entirely inside a 15 × 36 rectangle ABCD. The chance it does not touch diagonal AC is m/n in lowest terms. Find m + n.", "817",
    "The centre is uniform in a 13 × 34 rectangle of area 442. Put A = (0, 0), C = (36, 15); the diagonal is 5x − 12y = 0 and has length 39.",
    "Not touching means |5x − 12y|/13 > 1. Below the diagonal, 5x − 12y > 13 within the centre region is the triangle (5, 1), (35, 1), (35, 13.5), with area (30 · 12.5)/2 = 187.5.",
    "By symmetry the region above has the same area.",
    "375/442, so m + n = 817.")

add(A + "11", "A solid cone of height 4 and base radius 3 is painted all over, including the base. A cut parallel to the base splits it into a small cone C and a frustum F so that the painted areas and the volumes are both in the ratio k. k = m/n in lowest terms. Find m + n.", "512",
    "Slant height 5. Painted area: side 15π plus base 9π, total 24π.",
    "If C is the cone scaled by t, its painted area is 15πt² and its volume ratio to F is t³/(1 − t³).",
    "15t²/(24 − 15t²) = t³/(1 − t³) simplifies to 15 = 24t, so t = 5/8.",
    "k = 125/(512 − 125) = 125/387, so m + n = 512.")

add(A + "12", "S is the set of (x, y) with 0 < x ≤ 1 and 0 < y ≤ 1 for which ⌊log₂(1/x)⌋ and ⌊log₅(1/y)⌋ are both even. Its area is m/n in lowest terms. Find m + n.", "14",
    "⌊log₂(1/x)⌋ = k means 1/2^(k+1) < x ≤ 1/2^k. Even k give total length 1/2 + 1/8 + 1/32 + ⋯ = 2/3.",
    "For y, even k give (4/5)(1 + 1/25 + ⋯) = 5/6.",
    "Area = (2/3)(5/6) = 5/9, so m + n = 14.")

add(A + "13", "P(x) = (1 + x + ⋯ + x¹⁷)² − x¹⁷ has 34 roots r_k(cos 2πa_k + i sin 2πa_k) with 0 < a₁ ≤ ⋯ ≤ a₃₄ < 1. a₁ + a₂ + a₃ + a₄ + a₅ = m/n in lowest terms. Find m + n.", "482",
    "Using 1 + ⋯ + x¹⁷ = (x¹⁸ − 1)/(x − 1): P(x) = (x³⁶ − x¹⁹ − x¹⁷ + 1)/(x − 1)² = (x¹⁹ − 1)(x¹⁷ − 1)/(x − 1)².",
    "So the roots are the 19th and 17th roots of unity other than 1, with a-values k/19 and k/17.",
    "The five smallest are 1/19, 1/17, 2/19, 2/17, 3/19, adding to 6/19 + 3/17 = 159/323.",
    "m + n = 482.")

add(A + "14", "A unicorn is tied by a 20 ft rope to the bottom of a cylindrical tower of radius 8 ft. The rope is attached at ground level to the tower and 4 ft up to the unicorn. Pulled tight, the unicorn's end is 4 ft from the nearest point of the tower. The length of rope touching the tower is (a − √b)/c with c prime. Find a + b + c.", "813",
    "Seen from above, the unicorn is 12 ft from the tower's centre, so the free part of the rope leaves the tower along a tangent of length √(144 − 64) = 4√5.",
    "Unroll the tower: the taut rope is a straight line rising 4 ft over a horizontal run of s + 4√5, where s is the arc it wraps.",
    "(s + 4√5)² + 16 = 400, so s + 4√5 = 8√6.",
    "The part on the tower is the same fraction of the rope: 20 · s/(8√6) = 20 − 5√30/3 = (60 − √750)/3.",
    "a + b + c = 60 + 750 + 3 = 813.")

add(A + "15", "For positive integers let f(1) = 1, f(x) = x/10 if 10 divides x, and f(x) = x + 1 otherwise. Starting from x and applying f repeatedly, let d(x) be the first position n at which the value is 1 (so d(100) = 3, d(87) = 7). Let m be the number of x with d(x) = 20. Find the sum of the distinct prime factors of m.", "511",
    "Work backwards from 1. Each step back either multiplies by 10 or subtracts 1, and a run of subtractions after a multiplication can be at most 9 long (at most 8 right after reaching 10, since 1 itself does not count).",
    "Let c(n) count the x with d(x) = n. Each step back doubles the choices, except for paths that would end in a run of 10 subtractions. That gives c(n) = 2c(n − 1) − c(n − 11) for n ≥ 13, with c(n) = 2^(n−2) up to n = 10, c(11) = 511 and c(12) = 1022.",
    "Running this up gives c(20) = 260608.",
    "260608 = 2⁹ · 509, so the sum of distinct primes is 2 + 509 = 511.")

add(B + "1", "A chord is perpendicular to a radius at the radius's midpoint. The larger region it cuts off divided by the smaller is (aπ + b√c)/(dπ − e√f) with a and e coprime and c, f squarefree. Find abcdef mod 1000.", "592",
    "Take radius 2. The chord is 1 from the centre, so it cuts off a 120° arc.",
    "Small region: (1/3)(4π) − (1/2)(4) sin 120° = 4π/3 − √3. Large region: 4π − that = 8π/3 + √3.",
    "Ratio = (8π + 3√3)/(4π − 3√3), so a, b, c, d, e, f = 8, 3, 3, 4, 3, 3.",
    "Product 2592, which leaves 592.")

add(B + "2", "A jar holds 10 red and 10 blue candies. Terry takes two at random, then Mary takes two of the rest. The chance they get the same colour combination (order ignored) is m/n in lowest terms. Find m + n.", "441",
    "Both red: (45/190)(28/153). Both blue: the same.",
    "Both one of each: (100/190)(81/153).",
    "Total (2520 + 8100)/29070 = 118/323.",
    "m + n = 441.")

add(B + "3", "A box made of N unit cubes is viewed so three faces show, and exactly 231 cubes are hidden. Find the smallest possible N.", "384",
    "For an a × b × c box the hidden cubes form an (a − 1) × (b − 1) × (c − 1) box, so (a − 1)(b − 1)(c − 1) = 231 = 3 · 7 · 11.",
    "Factors 3, 7, 11 give N = 4 · 8 · 12 = 384. Using a factor 1 (like 1, 21, 11 → 2 · 22 · 12 = 528) only makes N bigger.",
    "N = 384.")

add(B + "4", "How many positive integers below 10,000 use at most two different digits?", "927",
    "One-digit numbers: 9.",
    "For L digits (L = 2, 3, 4): numbers using one digit, 9; using a non-zero digit d and 0, 2^(L−1) − 1 for each of 9 choices of d; using two non-zero digits, 2^L − 2 for each of 36 pairs.",
    "L = 2: 9 + 9 + 72 = 90. L = 3: 9 + 27 + 216 = 252. L = 4: 9 + 63 + 504 = 576.",
    "Total 9 + 90 + 252 + 576 = 927.")

add(B + "5", "1000 workers are exactly enough to finish a job on schedule. The first quarter is done on schedule. Then 100 are laid off for the second quarter, and 100 more for the third. What is the smallest number of extra workers (beyond the 800 left) needed to finish the last quarter on or before schedule?", "766",
    "Let each quarter take 1 time unit with 1000 workers, so the schedule is 4 units.",
    "The quarters took 1, 1000/900 = 10/9 and 1000/800 = 5/4 units: 121/36 in all, leaving 23/36.",
    "The last quarter needs 1000 · 36/23 ≈ 1565.2 workers, so 1566.",
    "Extra workers: 1566 − 800 = 766.")

add(B + "6", "Three monkeys share bananas. The first takes some, keeps 3/4 and splits the rest equally between the other two. The second takes some, keeps 1/4 and splits the rest equally. The third takes the rest, keeps 1/12 and splits the rest equally. Every split gives whole bananas, and the final amounts are in the ratio 3 : 2 : 1. Find the smallest possible total.", "408",
    "Say they take x₁, x₂, x₃. Whole splits need 8 | x₁, 8 | x₂ and 24 | x₃.",
    "Times 24, the final amounts are 18x₁ + 9x₂ + 11x₃, 3x₁ + 6x₂ + 11x₃ and 3x₁ + 9x₂ + 2x₃.",
    "The ratio 3 : 2 : 1 gives 9x₁ − 18x₂ + 5x₃ = 0 and −3x₁ − 12x₂ + 7x₃ = 0, so x₁ : x₂ : x₃ = 11 : 13 : 27.",
    "With xᵢ = 11t, 13t, 27t the divisibility needs 8 | t. The smallest total is 51 · 8 = 408.")

add(B + "7", "Rectangle ABCD is folded so corner B lands on B′ on edge AD. The crease EF has E on AB and F on CD, with AE = 8, BE = 17 and CF = 3. The perimeter is m/n in lowest terms. Find m + n.", "293",
    "AB = 25. Folding keeps EB′ = 17, so AB′ = √(289 − 64) = 15.",
    "Put A = (0, 0), B = (25, 0), D = (0, h). Then B′ = (0, 15) and F = (22, h).",
    "F is on the crease, so FB = FB′: 9 + h² = 484 + (h − 15)², giving h = 70/3.",
    "Perimeter 2(25 + 70/3) = 290/3, so m + n = 293.")

add(B + "8", "How many divisors of 2004²⁰⁰⁴ have exactly 2004 divisors?", "54",
    "2004 = 2² · 3 · 167, so 2004²⁰⁰⁴ = 2⁴⁰⁰⁸ · 3²⁰⁰⁴ · 167²⁰⁰⁴.",
    "A divisor 2^a 3^b 167^c has (a + 1)(b + 1)(c + 1) divisors, so we need ordered triples of factors with product 2004 (all small enough).",
    "Split the prime powers among three slots: 2² in C(4, 2) = 6 ways, 3 in 3 ways, 167 in 3 ways.",
    "6 · 3 · 3 = 54.")

add(B + "9", "Positive integers a₁ = 1, a₂, … have each a₂ₙ₋₁, a₂ₙ, a₂ₙ₊₁ geometric and each a₂ₙ, a₂ₙ₊₁, a₂ₙ₊₂ arithmetic, and a₉ + a₁₀ = 646. Let a_n be the largest term below 1000. Find n + a_n.", "973",
    "With a₂ = r, working the rules forward gives a₂ₖ₊₁ = (kr − (k − 1))² and a₂ₖ = ((k − 1)r − (k − 2))(kr − (k − 1)).",
    "a₉ + a₁₀ = (4r − 3)(9r − 7) = 646 gives 36r² − 55r − 625 = 0, so r = 5.",
    "Then the odd terms are (4k + 1)² and the even ones (4k − 3)(4k + 1): …, a₁₅ = 841, a₁₆ = 957, a₁₇ = 1089.",
    "The largest below 1000 is a₁₆ = 957, so n + a_n = 973.")

add(B + "10", "S is the set of integers from 1 to 2⁴⁰ with exactly two 1s in binary. One is chosen at random. The chance it is divisible by 9 is p/q in lowest terms. Find p + q.", "913",
    "The numbers are 2^a + 2^b with 0 ≤ b < a ≤ 39: C(40, 2) = 780 of them.",
    "9 divides 2^b(2^(a−b) + 1) when 2^(a−b) ≡ −1 (mod 9). Powers of 2 repeat every 6 mod 9 and 2³ ≡ −1, so a − b ≡ 3 (mod 6).",
    "Differences 3, 9, 15, …, 39 occur 37, 31, 25, 19, 13, 7, 1 times: 133.",
    "133/780 is in lowest terms, so p + q = 913.")

add(B + "11", "A cone has base radius 600 and height 200√7. A fly starts on the surface 125 from the tip and crawls to the point on the exact opposite side that is 375√2 from the tip. Find the shortest crawl.", "625",
    "The slant height is √(600² + 280000) = 800.",
    "Unrolled, the surface is a sector of angle 2π · 600/800 = 3π/2. Opposite sides of the cone are half of that apart: 3π/4.",
    "Distance² = 125² + (375√2)² − 2 · 125 · 375√2 · cos 135° = 15625 + 281250 + 93750 = 390625.",
    "The shortest crawl is 625.")

add(B + "12", "Isosceles trapezoid ABCD has AB = 6, BC = DA = 5 and CD = 4. Circles of radius 3 are centred at A and B and of radius 2 at C and D. A circle inside the trapezoid touches all four. Its radius is (−k + m√n)/p with k, p coprime and n squarefree. Find k + m + n + p.", "134",
    "Put A = (−3, 0), B = (3, 0), C = (2, h), D = (−2, h) with h = √24 = 2√6. By symmetry the circle's centre is (0, y).",
    "Touching gives 9 + y² = (3 + r)² and 4 + (h − y)² = (2 + r)², so y² = r² + 6r and (h − y)² = r² + 4r.",
    "Subtracting: 2hy − 24 = 2r, so y = (r + 12)/(2√6). Then (r + 12)²/24 = r² + 6r, that is 23r² + 120r − 144 = 0.",
    "r = (−120 + 96√3)/46 = (−60 + 48√3)/23, so k + m + n + p = 60 + 48 + 3 + 23 = 134.")

add(B + "13", "Convex pentagon ABCDE has AB ∥ CE, BC ∥ AD, AC ∥ DE, angle ABC = 120°, AB = 3, BC = 5 and DE = 15. The area of triangle ABC over the area of triangle EBD is m/n in lowest terms. Find m + n.", "484",
    "Let F be where AD meets CE. Then ABCF is a parallelogram, so AF = 5, CF = 3 and angle AFC = 120°, giving AC² = 9 + 25 + 15 = 49, AC = 7.",
    "AC ∥ DE, so triangle FDE is triangle FAC enlarged by 15/7 on the other side of F.",
    "If F is t from line AC, then B is also t from AC (the parallelogram is symmetric), and DE is 15t/7 from F. So B is t + t + 15t/7 = 29t/7 from DE.",
    "Area ABC = 7t/2 and area EBD = 15 · 29t/14. Their ratio is 49/435, so m + n = 484.")

add(B + "14", "Plus signs are put into a string of n sevens (like 7 + 77 + 777 + 7 + 7). For how many n can the result be exactly 7000?", "108",
    "Only blocks 7, 77, 777 can be used (7777 is too big). With a, b, c of each, a + 11b + 111c = 1000 and n = a + 2b + 3c = 1000 − 9(b + 12c).",
    "So n is fixed by k = b + 12c, and we need some c with 11k − 21c ≤ 1000 and 12c ≤ k. The best is c = ⌊k/12⌋.",
    "This works for every k from 0 to 108 except k = 107 (1177 − 168 > 1000).",
    "So 108 values of n.")

add(B + "15", "A 1024-square paper strip is folded in half ten times, each time bringing the right end over onto the left end, until it is a single stack of 1024 squares. How many squares lie below the one that started 942nd from the left?", "593",
    "Track the square's position p and the number below it. When a strip of length L and thickness T is folded and p > L/2, the square flips over: new position L + 1 − p and new count below 2T − 1 − (old count).",
    "Following square 942: positions 83, 83, 83, 46, 19, 14, 3, 3, 2, 1 with counts below 1, 1, 1, 14, 17, 46, 81, 81, 430, 593.",
    "So 593 squares lie below it.")
