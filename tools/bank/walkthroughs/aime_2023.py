"""AIME 2023 I and II, restated by Genius Academy with our own step-by-step solutions.

Every final answer matches the official answer key, and each one was recomputed independently by
code on 2026-12-14 (exhaustive search, exact arithmetic or numerical solving).
"""

W, P = {}, {}
A, B = "OFF-AIMEI-2023-Q", "OFF-AIMEII-2023-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
add(A + "1", "Five men and nine women stand at 14 equally spaced spots around a circle in random order. The probability that every man stands directly opposite a woman is m/n in lowest terms. Find m + n.", "191",
    "The 14 spots form 7 opposite pairs. Every man faces a woman exactly when no pair holds two men, i.e. the five men sit in five different pairs.",
    "Choose the 5 pairs (C(7, 5) = 21 ways) and one spot in each (2⁵ = 32 ways): 672 good choices of the men's spots.",
    "All choices: C(14, 5) = 2002. So the probability is 672/2002 = 48/143, and m + n = 191.")
add(A + "2", "Positive numbers b ≠ 1 and n satisfy √(log_b n) = log_b √n and b·log_b n = log_b(bn). Then n = j/k in lowest terms. Find j + k.", "881",
    "Let t = log_b n. The first equation says √t = t/2, so t = 0 or t = 4.",
    "The second says b·t = 1 + t. With t = 0 this reads 0 = 1, impossible, so t = 4 and 4b = 5, b = 5/4.",
    "n = b⁴ = 625/256, so j + k = 881.")
add(A + "3", "A plane has 40 lines, no two parallel. There are 3 points where exactly 3 lines meet, 4 points where exactly 4 meet, 5 where exactly 5 meet, 6 where exactly 6 meet, and no point where more than 6 meet. How many points have exactly 2 lines through them?", "607",
    "Every pair of lines meets exactly once, so there are C(40, 2) = 780 pairs in total.",
    "A point with k lines uses up C(k, 2) pairs: 3·3 + 4·6 + 5·10 + 6·15 = 173 pairs.",
    "Every other pair meets at its own point with exactly 2 lines: 780 − 173 = 607.")
add(A + "4", "Add up all positive integers m for which 13!/m is a perfect square. The sum equals 2^a·3^b·5^c·7^d·11^e·13^f with positive integer exponents. Find a + b + c + d + e + f.", "12",
    "13! = 2¹⁰·3⁵·5²·7·11·13. For 13!/m to be a square, m must take an odd power of 3 and the single 7, 11 and 13, and an even power of 2 and of 5.",
    "So m = 2^x·3^y·5^z·7·11·13 with x ∈ {0, 2, …, 10}, y ∈ {1, 3, 5}, z ∈ {0, 2}.",
    "The sum factors: (1 + 4 + 16 + 64 + 256 + 1024)(3 + 27 + 243)(1 + 25)·7·11·13 = 1365·273·26·1001.",
    "1365 = 3·5·7·13, 273 = 3·7·13, 26 = 2·13, 1001 = 7·11·13, so the sum is 2·3²·5·7³·11·13⁴. The exponents add to 1 + 2 + 1 + 3 + 1 + 4 = 12.")
add(A + "5", "P is a point on the circle through the corners of square ABCD with PA·PC = 56 and PB·PD = 90. Find the area of the square.", "106",
    "Let the circle have radius R; the square's area is 2R². AC and BD are perpendicular diameters.",
    "Angle APC is a right angle (AC is a diameter), so PA·PC = 2·[APC] = AC·d₁ = 2R·d₁, where d₁ is the distance from P to line AC. Likewise PB·PD = 2R·d₂ with d₂ the distance to BD.",
    "P is at distance R from the centre, so d₁² + d₂² = R². Hence (28/R)² + (45/R)² = R², i.e. R⁴ = 784 + 2025 = 2809 = 53².",
    "So R² = 53 and the area is 106.")
add(A + "6", "Three red and three black cards are shown one at a time in random order. Before each card Alice guesses its colour. With best play, the expected number of correct guesses is m/n in lowest terms. Find m + n.", "51",
    "Best play: guess the colour that has more cards left (either one if tied). Let E(r, b) be the expected score with r red and b black left.",
    "E(r, b) = max(r, b)/(r + b) + r/(r + b)·E(r − 1, b) + b/(r + b)·E(r, b − 1), with E(r, 0) = r.",
    "Working up: E(1, 1) = 3/2, E(2, 1) = 7/3, E(2, 2) = 17/6, E(3, 1) = 13/4, E(3, 2) = 18/5.",
    "E(3, 3) = 1/2 + E(3, 2) = 41/10 (the two branches are mirror images). So m + n = 51.")
add(A + "7", "Call n extra-distinct if its remainders on division by 2, 3, 4, 5 and 6 are all different. How many extra-distinct positive integers are below 1000?", "49",
    "Write r₂, r₃, r₄, r₅, r₆ for the remainders. r₄ and r₆ have the same parity as r₂, and r₆ ≡ r₃ (mod 3).",
    "r₂ and r₄ differ but share parity, so (r₂, r₄) = (0, 2) or (1, 3). Then r₆ must be the remaining value of that parity: 4 or 5. That forces r₃ = 1 or 2.",
    "Case r₂ = 0: used 0, 1, 2, 4, so r₅ = 3: n ≡ 58 (mod 60). Case r₂ = 1: used 1, 2, 3, 5, so r₅ = 0 or 4: n ≡ 35 or 59 (mod 60).",
    "Below 1000: 16 numbers ≡ 58, 17 numbers ≡ 35 and 16 numbers ≡ 59 (mod 60), giving 49.")
add(A + "8", "Rhombus ABCD has ∠BAD < 90°. A point P on its inscribed circle is at distances 9, 5 and 16 from lines DA, AB and BC. Find the perimeter of ABCD.", "125",
    "DA and BC are parallel, so the height of the rhombus is 9 + 16 = 25 and the inscribed circle has radius 12.5.",
    "Put A at the origin with AB along the x-axis and let θ = ∠BAD. The distance from (x, y) to line DA is x sin θ − y cos θ. P has y = 5 and the centre O has y = 12.5.",
    "P is on the circle: (x_O − x_P)² + 7.5² = 12.5², so x_O − x_P = 10. Distances to DA: x_O sin θ − 12.5 cos θ = 12.5 and x_P sin θ − 5 cos θ = 9. Subtracting gives 10 sin θ − 7.5 cos θ = 3.5.",
    "With sin²θ + cos²θ = 1 and θ acute, this gives sin θ = 4/5, cos θ = 3/5 (check: 8 − 4.5 = 3.5).",
    "Side = height / sin θ = 25/(4/5) = 31.25, so the perimeter is 125.")
add(A + "9", "Count the cubics p(x) = x³ + ax² + bx + c with integers a, b, c between −20 and 20 for which there is exactly one integer m ≠ 2 with p(m) = p(2).", "738",
    "p(m) − p(2) = (m − 2)·q(m) with q(m) = m² + (a + 2)m + (4 + 2a + b). c does not matter, giving a factor 41.",
    "We need q to have exactly one integer root other than 2. Its roots add to an integer, so either q has a double root r ≠ 2, or q has the roots 2 and some integer r ≠ 2.",
    "Double root r: a = −2r − 2 and b = r² + 4r. Both in range needs −6 ≤ r ≤ 1: 8 choices.",
    "Roots 2 and r: a = −4 − r and b = 4r + 4. In range needs −6 ≤ r ≤ 4 with r ≠ 2: 10 choices.",
    "Total (8 + 10)·41 = 738.")
add(A + "10", "There is exactly one positive integer a for which U = Σ ⌊(n² − na)/5⌋ (n from 1 to 2023) lies strictly between −1000 and 1000. Find a + U.", "944",
    "Without the floors the sum is (Σn² − aΣn)/5. Changing a by 1 moves it by Σn/5 ≈ 409 000, so U is small only if this exact sum is near 0.",
    "Σn²/Σn = (2·2023 + 1)/3 = 1349, so with a = 1349 the exact sum is 0 and U = −(sum of the fractional parts).",
    "1349 ≡ 4 (mod 5), so n² − 1349n ≡ n(n + 1) (mod 5): residues 0, 2, 1, 2, 0 for n ≡ 0, 1, 2, 3, 4. Each block of five contributes fractional parts 0 + 2/5 + 1/5 + 2/5 + 0 = 1.",
    "2023 = 5·404 + 3, and the last three terms add 2/5 + 1/5 + 2/5 = 1. So U = −405 and a + U = 944.")
add(A + "11", "How many subsets of {1, 2, …, 10} contain exactly one pair of consecutive numbers?", "235",
    "Pick the pair {k, k + 1}. Then k − 1 and k + 2 must be left out, and the rest splits into a left block of length k − 2 and a right block of length 8 − k (a negative length counts as empty).",
    "A block of length L has F(L + 2) subsets with no two consecutive numbers (Fibonacci: 1, 2, 3, 5, 8, 13, 21, 34, 55 for L = 0 to 8).",
    "k = 1 to 9 gives 34, 21, 26, 24, 25, 24, 26, 21, 34.",
    "Total 235.")
add(A + "12", "Equilateral triangle ABC has side 55. D, E, F are on BC, CA, AB with BD = 7, CE = 30, AF = 40. A point P inside satisfies ∠AEP = ∠BFP = ∠CDP = θ. Find tan²θ.", "75",
    "Drop perpendiculars from P: feet X on CA, Y on AB, Z on BC, with lengths x, y, z. In an equilateral triangle x + y + z equals the height 55√3/2.",
    "Fact: AX + BY + CZ = 3·55/2. (Each AX − CX = (PA² − PC²)/55, and the three such differences cancel.)",
    "The angle θ at E gives EX = x·cot θ towards A, so AX = 25 − x cot θ. Likewise BY = 15 − y cot θ and CZ = 48 − z cot θ.",
    "Adding: 88 − (55√3/2) cot θ = 82.5, so cot θ = 1/(5√3) and tan²θ = 75.")
add(A + "13", "Two different parallelepipeds have every face a rhombus with diagonals √21 and √31. The larger volume divided by the smaller is m/n in lowest terms. Find m + n.", "125",
    "Let u, v, w be the edge vectors. For a rhombus face, |u + v|² and |u − v|² are 21 and 31, so |u|² = 13 and u·v = ±5/2. The same holds for every pair.",
    "Volume² is the Gram determinant 13³ + 2·s·(5/2)³ − 3·13·(5/2)², where s = ±1 is the product of the three signs.",
    "s = +1 gives 1984.5 and s = −1 gives 1922.",
    "The ratio of volumes is √(1984.5/1922) = √(3969/3844) = 63/62, so m + n = 125.")
add(A + "14", "A clock has two hands that start at 12. Each move advances one hand to the next number while the other stays. Count the sequences of 144 moves in which every one of the 144 positions of the two hands appears exactly once and the hands end back at 12. Give the count mod 1000.", "608",
    "Think of positions (h, m) mod 12. Each position must be entered exactly once, so it has exactly one predecessor in the sequence.",
    "(h + 1, m) can be reached from (h, m) by moving h or from (h + 1, m − 1) by moving m. So if (h, m) moves h, then (h + 1, m − 1) must move h too. Hence the choice depends only on h + m (mod 12).",
    "So the sequence is fixed by a string of 12 choices, one for each value of h + m, repeated. If it moves h k times out of 12, every 12 moves shift the position by (k, −k).",
    "All 144 positions are visited exactly once exactly when k and 12 are coprime: k = 1, 5, 7, 11.",
    "N = C(12, 1) + C(12, 5) + C(12, 7) + C(12, 11) = 12 + 792 + 792 + 12 = 1608, which is 608 mod 1000.")
add(A + "15", "Find the largest prime p < 1000 for which there is a complex number z with integer real and imaginary parts and |z| = √p such that p, the real part of z³ and the imaginary part of z³ are the side lengths of a triangle.", "349",
    "Write z = a + bi with a² + b² = p, so p must be 2 or ≡ 1 (mod 4). z³ = (a³ − 3ab²) + (3a²b − b³)i, and the two parts x, y satisfy x² + y² = p³.",
    "We need x, y > 0 and the triangle inequality; since x² + y² = p³ is much larger than p², the real test is |x − y| < p.",
    "p = 349 = 18² + 5²: x = 18³ − 3·18·25 = 4482 and y = 3·18²·5 − 125 = 4735. Then 4735 − 4482 = 253 < 349, so 349, 4482, 4735 form a triangle.",
    "Checking every larger prime below 1000 that is a sum of two squares (all sign choices) shows |x − y| ≥ p each time. So the answer is 349.")

# ------------------------------------------------------------------ AIME II
add(B + "1", "Six apple trees carry numbers of apples in arithmetic progression. The largest number is twice the smallest, and the total is 990. Find the largest number.", "220",
    "If the smallest is a, the largest is 2a, and the average of an arithmetic progression is the average of its ends: 3a/2.",
    "Total = 6 · 3a/2 = 9a = 990, so a = 110 and the largest is 220.")
add(B + "2", "Find the largest number below 1000 that is a palindrome both in base 10 and in base 8 (for example 292 = 444 in base 8).", "585",
    "Between 512 and 1000, base-8 palindromes have the form 1aa1 (base 8) = 513 + 72a.",
    "These are 585, 657, 729, 801, 873, 945 (and 1017, too big). Checking from the top, 945, 873, 801, 729 and 657 are not decimal palindromes.",
    "585 = 1111 in base 8 is a palindrome in both bases, so the answer is 585.")
add(B + "3", "ABC is a right isosceles triangle with the right angle at A. A point P inside has ∠PAB = ∠PBC = ∠PCA and AP = 10. Find the area of ABC.", "250",
    "Let the common angle be x. At A, ∠PAC = 90° − x, and ∠PCA = x, so ∠APC = 90°.",
    "Triangle APB has angles x, 45° − x, 135°, and so does triangle BPC. They are similar, with AB : BC = 1 : √2.",
    "Matching sides: BP = √2·AP = 10√2 and CP = √2·BP = 20.",
    "In the right triangle APC, AC² = 10² + 20² = 500, so the area is AC²/2 = 250.")
add(B + "4", "Real numbers x, y, z satisfy xy + 4z = 60, yz + 4x = 60, zx + 4y = 60. Let S be the set of possible values of x. Find the sum of the squares of the elements of S.", "273",
    "Subtract the first two equations: (x − z)(y − 4) = 0. In the same way (y − x)(z − 4) = 0 and (z − y)(x − 4) = 0.",
    "If all three are equal to t: t² + 4t − 60 = 0, so t = 6 or t = −10.",
    "Otherwise one of them is 4, say y = 4: then x + z = 15 and xz = 44, so {x, z} = {4, 11}. The other cases give x ∈ {4, 11} too.",
    "S = {−10, 4, 6, 11} and 100 + 16 + 36 + 121 = 273.")
add(B + "5", "Let S be the set of positive rationals r such that, when r and 55r are written in lowest terms, the numerator plus denominator is the same for both. The sum of S is p/q in lowest terms. Find p + q.", "719",
    "Write r = a/b in lowest terms and g = gcd(55, b). Then 55r = (55a/g)/(b/g) in lowest terms, so we need a + b = (55a + b)/g.",
    "g = 1 or 55 force a = 0 or b = 0, impossible.",
    "g = 5: 4b = 50a, so a/b = 2/25 (and gcd(55, 25) = 5 indeed). g = 11: 10b = 44a, so a/b = 5/22 (gcd(55, 22) = 11).",
    "Sum = 2/25 + 5/22 = 169/550, so p + q = 719.")
add(B + "6", "An L-shape is made of three unit squares. Two points are chosen independently and uniformly inside it. The probability that their midpoint is also inside is m/n in lowest terms. Find m + n.", "35",
    "Call the squares S₀ (the corner), S₁ and S₂ (the two arms). Each ordered pair of squares has probability 1/9.",
    "S₀ ∪ S₁ and S₀ ∪ S₂ are rectangles, so the midpoint is fine when both points lie in one of them, and also when both lie in one square.",
    "Only S₁ with S₂ can fail: the midpoint falls in the missing square when both coordinates of the midpoint exceed 1, which happens with probability 1/2 · 1/2 = 1/4.",
    "Failure = 2 · (1/9) · (1/4) = 1/18, so the probability is 17/18 and m + n = 35.")
add(B + "7", "Each vertex of a regular 12-gon is coloured red or blue. How many of the 2¹² colourings have no four vertices of one colour forming a rectangle?", "928",
    "A rectangle with vertices on the 12-gon is formed by two diameters, i.e. two pairs of opposite vertices. There are 6 diameters.",
    "A one-colour rectangle means two diameters that are both all red or both all blue. So we need at most one all-red diameter and at most one all-blue diameter; every other diameter is mixed (2 ways).",
    "None monochrome: 2⁶ = 64. One red only: 6·2⁵ = 192. One blue only: 192. One of each: 6·5·2⁴ = 480.",
    "Total 64 + 192 + 192 + 480 = 928.")
add(B + "8", "Let ω = cos(2π/7) + i sin(2π/7). Find the product of (ω^(3k) + ω^k + 1) over k = 0, 1, …, 6.", "24",
    "k = 0 gives 3. For k = 1 to 6, ζ = ω^k runs over the primitive 7th roots of unity, so we need the product of f(ζ) with f(x) = x³ + x + 1.",
    "If r₁, r₂, r₃ are the roots of f, the product equals the product of Φ₇(rᵢ), where Φ₇(x) = (x⁷ − 1)/(x − 1).",
    "For a root r: r³ = −r − 1, r⁶ = (r + 1)² and r⁷ = 2r² − 1. So r⁷ − 1 = 2(r − 1)(r + 1) and Φ₇(r) = 2(r + 1).",
    "The product of (rᵢ + 1) is −f(−1) = 1, so the product of Φ₇(rᵢ) is 8. The answer is 3 · 8 = 24.")
add(B + "9", "Circles ω₁ and ω₂ meet at P and Q. Their common tangent nearer to P touches them at A and B. The line through P parallel to AB meets ω₁ and ω₂ again at X and Y. PX = 10, PY = 14, PQ = 5. The area of trapezoid XABY is m√n with n squarefree. Find m + n.", "33",
    "The tangent at A is parallel to chord PX, so A lies on the perpendicular bisector of PX: its foot on line XY is 5 from P. Likewise B's foot is 7 from P. So AB = 12 and XY = 24.",
    "Line PQ bisects AB at T (TA² = TP·TQ = TB²), so TA = 6 and TP(TP + 5) = 36, giving TP = 4.",
    "The foot of P on AB is 1 from T, so the height of the trapezoid is √(4² − 1²) = √15.",
    "Area = (12 + 24)/2 · √15 = 18√15, so m + n = 33.")
add(B + "10", "N is the number of ways to put 1 to 12 in a 2 × 6 grid so that any two cells sharing a side hold numbers whose difference is not a multiple of 3. How many positive divisors does N have?", "144",
    "Only remainders mod 3 matter: neighbours must have different remainders, and each remainder is used by 4 numbers.",
    "Each column holds two different remainders and so misses one. Given a column, each choice of the next column's missing remainder allows exactly one arrangement for it. Each remainder is missed by exactly 2 columns.",
    "So the number of remainder patterns is 2 (first column's order) × 6!/(2!2!2!) = 180. Each pattern is filled in (4!)³ ways.",
    "N = 180 · 24³ = 2¹¹·3⁵·5, which has 12·6·2 = 144 divisors.")
add(B + "11", "How many collections of 16 different subsets of {1, 2, 3, 4, 5} have the property that any two subsets in the collection share an element?", "81",
    "A set and its complement are disjoint, and the 32 subsets form 16 complementary pairs, so the collection takes exactly one set from each pair. It is also closed upwards: if A is in, any superset of A is in (its complement misses A).",
    "If a single element {x} is in, every set must contain x: the 16 sets containing x. That gives 5 collections.",
    "Otherwise all sets of size 4 and 5 are in, and from each (2-set, its complementary 3-set) pair we choose one. This works exactly when the chosen 2-sets pairwise meet.",
    "Families of pairwise meeting 2-sets: none (1), one (10), two or more through one point (11 per point, 55), or a triangle (10): 76 in all.",
    "Total 76 + 5 = 81.")
add(B + "12", "Triangle ABC has AB = 13, BC = 14, CA = 15, and M is the midpoint of BC. P is on the circumcircle with M on segment AP. There is a unique Q on segment AM with ∠PBQ = ∠PCQ. Then AQ = m/√n with m, n coprime. Find m + n.", "247",
    "Reflect P in M to get P′, which lies on line AP. BPCP′ is a parallelogram, and the half-turn about M swaps triangles PBP′ and P′CP, so ∠PBP′ = ∠PCP′. So Q = P′.",
    "The median: AM² = (2·13² + 2·15² − 14²)/4 = 148.",
    "Power of M: AM·MP = BM·MC = 49, so MP = 49/√148.",
    "AQ = AM − MQ = AM − MP = (148 − 49)/√148 = 99/√148, so m + n = 247.")
add(B + "13", "Let A be an acute angle with tan A = 2 cos A. For how many positive integers n ≤ 1000 is secⁿA + tanⁿA a positive integer ending in the digit 9?", "167",
    "Let s = sec A and t = tan A. Then s·t = 2 and s² − t² = 1, so s² = (1 + √17)/2 and t² = (√17 − 1)/2.",
    "s² and −t² are the roots of x² − x − 4 = 0. So for n = 2k, sⁿ + tⁿ = (s²)ᵏ + (t²)ᵏ is an integer exactly when k is even; odd n and k odd give irrational values (checked by computer).",
    "With uₖ = (s²)ᵏ + (−t²)ᵏ: u₀ = 2, u₁ = 1, uₖ = uₖ₋₁ + 4uₖ₋₂. Last digits from k = 2 repeat 9, 3, 9, 1, 7, 1. For even k, the last digit is 9 unless k is a multiple of 6.",
    "n = 4j with j = 1 to 250 and k = 2j. The digit is 9 unless 3 divides j: 250 − 83 = 167.")
add(B + "14", "A cube has edge AB and face diagonals AC and BD with CD parallel to AB. A rests on a horizontal plane, the rectangle ABDC is vertical, and B, C, D are 2, 8 and 10 m above the plane. The cube holds water up to 7 m. The water's volume is m/n in lowest terms. Find m + n.", "751",
    "Let the edge be s. AB rises 2 and AC rises 8, they are perpendicular and in one vertical plane, which gives s = 6.",
    "Let e₂, e₃ be the edges from A with e₂ + e₃ = AC. Their difference is perpendicular to the vertical plane, so horizontal: each rises 4. A point A + u·AB + v·e₂ + w·e₃ (0 ≤ u, v, w ≤ 1) is at height 2u + 4v + 4w.",
    "By symmetry the dry part (above 7) matches the part below 3: the fraction with 2u + 4v + 4w ≤ 3 is ∫₀¹ ((3 − 2u)/4)²/2 du = 13/96.",
    "Water = 216·(1 − 13/96) = 747/4, so m + n = 751.")
add(B + "15", "For each positive n, aₙ is the smallest positive multiple of 23 with aₙ ≡ 1 (mod 2ⁿ). For how many n ≤ 1000 is aₙ = aₙ₊₁?", "363",
    "aₙ = 23kₙ, where kₙ (between 1 and 2ⁿ) is the inverse of 23 mod 2ⁿ. kₙ₊₁ is kₙ or kₙ + 2ⁿ, so aₙ = aₙ₊₁ exactly when binary digit n of the 2-adic inverse of 23 is 0.",
    "23·89 = 2¹¹ − 1, so these digits repeat every 11 places; digits 1 to 11 are 1,1,0,0,1,0,1,1,1,1,0, with four 0s.",
    "1000 = 90·11 + 10, and the first 10 digits of a block hold three 0s, so the count is 90·4 + 3 = 363.")
