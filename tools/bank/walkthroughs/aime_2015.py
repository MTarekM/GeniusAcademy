"""AIME 2015 I and II: our own restatements and step-by-step solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2015-Q", "OFF-AIMEII-2015-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Let A = 1×2 + 3×4 + 5×6 + … + 37×38 + 39 and B = 1 + 2×3 + 4×5 + … + 36×37 + 38×39 (multiplication and addition alternate). Find |A − B|.", "722",
    "A = Σ_{k=1}^{19} (2k − 1)(2k) + 39 and B = 1 + Σ_{k=1}^{19} 2k(2k + 1).",
    "B − A = 1 − 39 + Σ 2k[(2k + 1) − (2k − 1)] = −38 + Σ_{k=1}^{19} 4k = −38 + 760 = 722.")

add(A + "2", "Nine delegates: 2 from Mexico, 3 from Canada, 4 from the United States. Three fall asleep at random. The chance that exactly two of the sleepers share a country is m/n in lowest terms. Find m + n.", "139",
    "Choose the pair's country and the pair, then a third sleeper from another country: C(2,2)·7 + C(3,2)·6 + C(4,2)·5 = 7 + 18 + 30 = 55.",
    "There are C(9,3) = 84 equally likely groups, so the chance is 55/84.",
    "m + n = 139.")

add(A + "3", "A prime p makes 16p + 1 a perfect cube. Find p.", "307",
    "Write 16p = k³ − 1 = (k − 1)(k² + k + 1). k is odd, so k² + k + 1 is odd and 16 divides k − 1.",
    "Since p is prime, the factorisation forces k − 1 = 16 and p = k² + k + 1 with k = 17.",
    "p = 289 + 17 + 1 = 307, which is prime.")

add(A + "4", "B lies on segment AC with AB = 16 and BC = 4. Equilateral triangles ABD and BCE are built on the same side of AC. M is the midpoint of AE and N the midpoint of CD. The area of triangle BMN is x. Find x².", "507",
    "Coordinates: A(0,0), B(16,0), C(20,0), D(8, 8√3), E(18, 2√3).",
    "M = (9, √3) and N = (14, 4√3).",
    "Area = ½|(M − B) × (N − B)| = ½|(−7)(4√3) − (√3)(−2)| = 13√3.",
    "x² = 169·3 = 507.")

add(A + "5", "A drawer has 5 pairs of socks in 5 colours. Sandy takes 2 random socks on Monday, 2 of the remaining 8 on Tuesday and 2 of the remaining 6 on Wednesday. The chance that Wednesday is the first day she gets a matching pair is m/n in lowest terms. Find m + n.", "341",
    "Monday no match: 1 − 5/45 = 8/9. That leaves 3 full pairs and 2 odd socks.",
    "Of the 28 Tuesday choices, 3 match. Of the 25 others: both odd socks (1 way) leaves 3 pairs; one odd sock and one from a pair (12 ways) leaves 2 pairs; two from different pairs (12 ways) leaves 1 pair.",
    "Wednesday then matches with chance 3/15, 2/15 or 1/15. Total: (8/9)·(1·3 + 12·2 + 12·1)/(28·15) = (8/9)·(39/420) = 26/315.",
    "m + n = 341.")

add(A + "6", "Points A, B, C, D, E are equally spaced on a minor arc of one circle. Points E, F, G, H, I, A are equally spaced on a minor arc of a second circle centred at C. Angle ABD is 12° larger than angle AHG. Find angle BAG.", "58",
    "Let each step on the first circle cover a central angle of 2θ. Then ∠ABD = ½(360° − 6θ) = 180° − 3θ.",
    "On the first circle, ∠ECA = ½(360° − 8θ) = 180° − 4θ. Call it α; each step on the second circle covers α/5, and ∠AHG = ½(360° − 3α/5) = 180° − 3α/10.",
    "The condition gives 3α/10 − 3θ = 12°, so (180° − 4θ)/10 − θ = 4° and θ = 10°, α = 140°.",
    "∠BAC = θ = 10° (inscribed on arc BC). Triangle ACG has CA = CG and apex angle 3α/5 = 84°, so ∠CAG = 48°.",
    "∠BAG = 10° + 48° = 58°.")

add(A + "7", "ABCD is a square and E is the midpoint of AD. Square FGHJ has F, G on CE, H on AB and J on BC. Square KLMN has K, L on GH, M on AD and N on AB. KLMN has area 99. Find the area of FGHJ.", "539",
    "Line CE has slope ratio 1 : 2, so every right triangle in the figure (HBJ, ANM and so on) has legs in ratio 1 : 2. Put B at the origin with side S.",
    "J = (a, 0), H = (0, 2a), so HJ = a√5. The distance from line HJ (2x + y = 2a) to CE (2x + y = 2S) must equal a√5: 2(S − a)/√5 = a√5 gives a = 2S/7.",
    "Likewise N = (0, S − u), M = (2u, S), MN = u√5, and the distance from MN to GH (x − 2y + 4a = 0) must equal u√5: 2S − 2u − 4a = 5u gives u = 6S/49.",
    "The areas are in ratio (a/u)² = (7/3)² = 49/9.",
    "Area of FGHJ = 99·49/9 = 539.")

add(A + "8", "Let s(n) be the digit sum of n. Find the least positive n with s(n) = s(n + 864) = 20.", "695",
    "Each carry when adding 864 lowers the digit sum by 9, so s(n + 864) = s(n) + 18 − 9c. Equal sums need exactly c = 2 carries.",
    "Two digits sum to at most 18, so n has at least 3 digits. With digit sum 20 the hundreds digit is at least 2, so the hundreds place always carries.",
    "So exactly one of the units and tens places carries. If the units carries, the tens digit is at most 2, forcing n = 929. If the units does not carry (units ≤ 5), the tens must (tens ≥ 4), and the smallest choice is hundreds 6, tens 9, units 5.",
    "The least is 695 (695 + 864 = 1559, digit sum 20).")

add(A + "9", "For each ordered triple (a₁, a₂, a₃) of integers from 1 to 10, define aₙ = aₙ₋₁·|aₙ₋₂ − aₙ₋₃| for n ≥ 4. For how many triples does the sequence ever reach 0?", "494",
    "a₄ = a₃|a₂ − a₁| and a₅ = a₄|a₃ − a₂|, so a zero appears early if |a₂ − a₁| ≤ 1 or |a₃ − a₂| ≤ 1 (note a₄ − a₃ = a₃(|a₂ − a₁| − 1), so a₆ = 0 when |a₂ − a₁| = 1).",
    "The complement, |a₂ − a₁| ≥ 2 and |a₃ − a₂| ≥ 2, has Σ over a₂ of (choices)²: 8² + 8² + 8·7² = 520 triples, so 480 triples are caught early.",
    "One more case: a₆ = a₅ exactly when a₃(|a₂ − a₁| − 1) = 1, that is a₃ = 1 and |a₂ − a₁| = 2, and then a₈ = 0. With a₂ ≥ 3 (so |a₃ − a₂| ≥ 2) there are 14 such triples.",
    "A computer check of all 1000 triples confirms no other sequence reaches 0. Total: 480 + 14 = 494.")

add(A + "10", "A cubic f with real coefficients has |f(1)| = |f(2)| = |f(3)| = |f(5)| = |f(6)| = |f(7)| = 12. Find |f(0)|.", "72",
    "f − 12 and f + 12 each have at most 3 roots, so f = 12 at three of the points and f = −12 at the other three.",
    "f − 12 = a(x − p)(x − q)(x − r) and f + 12 = a(x − s)(x − t)(x − u) differ by a constant, so p + q + r = s + t + u = 12 and the pairwise sums of products match.",
    "The only split of {1, 2, 3, 5, 6, 7} into two triples with sum 12 is {1, 5, 6} and {2, 3, 7}, and both have pairwise products adding to 41.",
    "At x = 0: −30a + 12 = −42a − 12, so a = −2 and f(0) = 60 + 12 = 72.")

add(A + "11", "Triangle ABC has integer sides with AB = AC, and the bisectors of angles B and C meet at I with BI = 8. Find the smallest possible perimeter.", "108",
    "Let BC = b and AB = s. Then cos(B/2) = (b/2)/8 and cos B = (b/2)/s.",
    "cos B = 2cos²(B/2) − 1 gives s = 64b/(b² − 128).",
    "We need b² > 128 and b < 16, so b is 12, 13, 14 or 15. Only b = 12 gives an integer: s = 768/16 = 48.",
    "Perimeter: 48 + 48 + 12 = 108.")

add(A + "12", "For every 1000-element subset of {1, 2, …, 2015} take its least element. The average of these least elements is p/q in lowest terms. Find p + q.", "431",
    "The number of subsets with least element m is C(2015 − m, 999).",
    "Σ m·C(2015 − m, 999) = C(2016, 1001) by counting 1001-element subsets of {0, …, 2015} (hockey stick), while the number of subsets is C(2015, 1000).",
    "Average: C(2016, 1001)/C(2015, 1000) = 2016/1001 = 288/143.",
    "p + q = 431.")

add(A + "13", "In degrees, Π_{k=1}^{45} csc²(2k − 1)° = mⁿ with m, n > 1 integers. Find m + n.", "91",
    "Use Π_{j=1}^{n−1} sin(jπ/n) = n/2^{n−1}. With n = 180: Π_{j=1}^{179} sin j° = 180/2^{179}. With n = 90: Π_{j=1}^{89} sin 2j° = 90/2^{89}.",
    "Dividing, the odd angles give Π_{k=1}^{90} sin(2k − 1)° = 2/2^{90} = 2^{−89}.",
    "Since sin(180° − x) = sin x, that product equals (Π_{k=1}^{45} sin(2k − 1)°)², so Π csc² = 2^{89}.",
    "m + n = 2 + 89 = 91.")

add(A + "14", "For n ≥ 2 let A(n) be the area of the region 1 ≤ x ≤ n, 0 ≤ y ≤ x⌊√x⌋. For how many n with 2 ≤ n ≤ 1000 is A(n) an integer?", "483",
    "On [j, j + 1] with k = ⌊√x⌋ fixed (k² ≤ j < (k + 1)²), the area is k(2j + 1)/2 = kj + k/2.",
    "So A(n) is an integer exactly when Σ_{j=1}^{n−1} ⌊√j⌋ is even.",
    "Inside a block with k even the parity does not change; with k odd it flips at every step. Tallying the parity block by block for n = 2, …, 1000 gives 483 values.")

add(A + "15", "A painted cylinder of radius 6 and height 8 has points A and B on the rim of one face, 120° apart. It is cut by the plane through A, B and the centre of the cylinder. One unpainted face has area aπ + b√c with c squarefree. Find a + b + c.", "53",
    "The chord AB is 3 from the axis at height 4 above the centre, so the cutting plane rises 4/3 per unit of horizontal distance; it makes angle φ with the base where cos φ = 3/5.",
    "Within the cylinder the plane stays between the two faces only where the horizontal distance is at most 3. So the cut face projects onto the part of the radius-6 disc between two parallel chords at distance 3 from the centre.",
    "Each chord cuts off a 120° segment of area 12π − 9√3, so the projection has area 36π − 2(12π − 9√3) = 12π + 18√3.",
    "The face itself is larger by 5/3: 20π + 30√3, so a + b + c = 20 + 30 + 3 = 53.")

add(B + "1", "Let N be the least positive integer that is 22% less than one integer and 16% more than another. Find N modulo 1000.", "131",
    "N = 0.78a = 39a/50 and N = 1.16b = 29b/25.",
    "So 39 divides 50N, hence N, and 29 divides 25N, hence N. The least N is 39·29 = 1131.",
    "1131 mod 1000 = 131.")

add(B + "2", "A school is 40% freshmen, 30% sophomores, 20% juniors, 10% seniors. All freshmen take Latin, as do 80% of sophomores, 50% of juniors and 20% of seniors. The chance that a random Latin student is a sophomore is m/n in lowest terms. Find m + n.", "25",
    "Per 100 students, Latin students number 40 + 24 + 10 + 2 = 76, of whom 24 are sophomores.",
    "24/76 = 6/19, so m + n = 25.")

add(B + "3", "Find the least positive multiple of 17 whose digits add to 17.", "476",
    "A number and its digit sum agree mod 9, so 17k ≡ 17 mod 9, which means k ≡ 1 mod 9.",
    "Try k = 1, 10, 19, 28: 17, 170, 323, 476 with digit sums 8, 8, 8, 17.",
    "The answer is 476.")

add(B + "4", "An isosceles trapezoid has bases log 3 and log 192 and height log 16. Its perimeter is log(2^p 3^q). Find p + q.", "18",
    "Each leg sticks out (log 192 − log 3)/2 = log 8 = 3 log 2 horizontally and rises log 16 = 4 log 2.",
    "So each leg is 5 log 2 = log 32.",
    "Perimeter: log 3 + log 192 + 2 log 32 = log(3·192·1024) = log(2¹⁶·3²), so p + q = 18.")

add(B + "5", "Two different unit squares are chosen at random from an n × n grid. Find the least n for which the chance that they share a side is below 1/2015.", "90",
    "There are 2n(n − 1) adjacent pairs out of C(n², 2) pairs, so the chance is 4/(n(n + 1)).",
    "We need n(n + 1) > 8060. 89·90 = 8010 is too small and 90·91 = 8190 works.",
    "n = 90.")

add(B + "6", "P(x) = 2x³ − 2ax² + (a² − 81)x − c has only positive integer roots, with a and c positive integers. Several such polynomials exist, and even after a is revealed there are two possible values of c. Find the sum of those two values.", "440",
    "With roots r, s, t: r + s + t = a, rs + st + tr = (a² − 81)/2 and c = 2rst.",
    "Then r² + s² + t² = a² − (a² − 81) = 81.",
    "The positive solutions are {1, 4, 8} (a = 13), {4, 4, 7} (a = 15) and {3, 6, 6} (a = 15). Only a = 15 leaves two choices.",
    "c = 2·4·4·7 = 224 or 2·3·6·6 = 216, which add to 440.")

add(B + "7", "Triangle ABC has AB = 12, BC = 25, CA = 17. Rectangle PQRS has P on AB, Q on AC and R, S on BC. With PQ = w its area is αw − βw². Write β = m/n in lowest terms and find m + n.", "161",
    "Heron: s = 27 and the area is √(27·15·10·2) = 90, so the height from A to BC is 7.2.",
    "By similar triangles, the rectangle's height is 7.2(1 − w/25).",
    "Area = 7.2w − (7.2/25)w², so β = 36/125 and m + n = 161.")

add(B + "8", "Positive integers a, b satisfy (ab + 1)/(a + b) < 3/2. The largest possible value of (a³b³ + 1)/(a³ + b³) is p/q in lowest terms. Find p + q.", "36",
    "The condition is 2ab + 2 < 3a + 3b, that is (2a − 3)(2b − 3) < 5.",
    "With a ≤ b: a = 1 works for any b but gives value 1; a = 2 needs b ≤ 3; a ≥ 3 is impossible.",
    "(2,2) gives 65/16 and (2,3) gives 217/35 = 31/5, the larger.",
    "p + q = 36.")

add(B + "9", "A cylindrical barrel of radius 4 and height 10 is full of water. A cube of side 8 is lowered in with a space diagonal vertical. The displaced volume is v. Find v².", "384",
    "Only the bottom corner of the cube goes in. The three edges from that corner meet the rim of the barrel at three points forming an equilateral triangle inscribed in a circle of radius 4.",
    "That triangle has side 4√3, so each submerged edge has length 4√3/√2 = 2√6.",
    "The submerged part is a corner pyramid with three perpendicular edges 2√6: v = (2√6)³/6 = 8√6.",
    "v² = 384.")

add(B + "10", "A permutation a₁, …, aₙ of 1, …, n is quasi-increasing if aₖ ≤ aₖ₊₁ + 2 for every k. How many quasi-increasing permutations of 1, …, 7 are there?", "486",
    "Removing n from a quasi-increasing permutation leaves one, and in a valid permutation n is last or followed directly by n − 1 or n − 2.",
    "So each valid permutation of n − 1 numbers extends in exactly 3 ways for n ≥ 3, and there are 2 for n = 2.",
    "Count for 7: 2·3⁵ = 486.")

add(B + "11", "Acute triangle ABC has circumcentre O. The line through O perpendicular to OB meets lines AB and BC at P and Q. AB = 5, BC = 4, BQ = 4.5, and BP = m/n in lowest terms. Find m + n.", "23",
    "The line PQ is perpendicular to OB, so it is parallel to the tangent at B.",
    "The tangent at B makes with BA the angle ∠BCA (tangent and chord), so ∠BPQ = ∠BCA and triangles BPQ and BCA are similar.",
    "BP/BC = BQ/BA gives BP = 4·4.5/5 = 18/5.",
    "m + n = 23.")

add(B + "12", "How many strings of 10 letters, each A or B, have no run of more than 3 equal letters in a row?", "548",
    "Such a string is a choice of first letter followed by runs of length 1, 2 or 3 adding to 10.",
    "Ways to write n as an ordered sum of 1s, 2s and 3s: 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274 for n = 0, …, 10.",
    "Total: 2·274 = 548.")

add(B + "13", "Let aₙ = sin 1 + sin 2 + … + sin n (radians). Find the index of the 100th term with aₙ < 0.", "628",
    "aₙ = sin(n/2)·sin((n + 1)/2)/sin(1/2) = (cos(1/2) − cos(n + 1/2))/(2 sin(1/2)).",
    "aₙ < 0 exactly when cos(n + 1/2) > cos(1/2), that is when n lies strictly between 2πk − 1 and 2πk for some k.",
    "Each k gives exactly one such n, namely ⌊2πk⌋. The 100th is ⌊200π⌋ = 628.")

add(B + "14", "Real x, y satisfy x⁴y⁵ + x⁵y⁴ = 810 and x³y⁶ + x⁶y³ = 945. Find 2x³ + (xy)³ + 2y³.", "89",
    "With s = x + y and p = xy: p⁴s = 810 and p³(x³ + y³) = p³(s³ − 3ps) = 945.",
    "p³s³ − 3p⁴s = 810³/p⁹ − 2430 = 945, so p⁹ = 810³/3375 = 54³ and p³ = 54.",
    "Then x³ + y³ = 945/54 = 35/2.",
    "2(x³ + y³) + p³ = 35 + 54 = 89.")

add(B + "15", "Circles of radii 1 and 4 touch externally at A. A common external tangent touches them at B and C. A line ℓ through A meets the small circle again at D and the large one at E, with B and C on the same side of ℓ, and triangles DBA and ACE have equal areas. That area is m/n in lowest terms. Find m + n.", "129",
    "Coordinates: the tangent line is y = 0, B = (0,0), C = (4,0), centres (0,1) and (4,4), so A = (4/5, 8/5).",
    "The half-turn-and-scale about A taking the small circle to the large one gives AE = 4·AD, so equal areas need the distance from B to ℓ to be 4 times the distance from C to ℓ.",
    "So ℓ passes through the point X = (16/3, 0) on BC with XB = 4·XC, and its direction is (17, −6).",
    "The chord AD of the small circle has length 2|(−0.8, −0.6)·(17, −6)|/(5√13) = 4/√13, and B is 32/(5√13) from ℓ.",
    "Area = ½·(4/√13)·(32/(5√13)) = 64/65, so m + n = 129.")
