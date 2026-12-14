"""AIME 2016 I and II: our own restatements and step-by-step solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2016-Q", "OFF-AIMEII-2016-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "For −1 < r < 1 let S(r) = 12 + 12r + 12r² + …. A number a in (−1, 1) satisfies S(a)·S(−a) = 2016. Find S(a) + S(−a).", "336",
    "S(r) = 12/(1 − r), so S(a)S(−a) = 144/(1 − a²) = 2016 and 1 − a² = 1/14.",
    "S(a) + S(−a) = 12/(1 − a) + 12/(1 + a) = 24/(1 − a²) = 24·14 = 336.")

add(A + "2", "Two dice are weighted so that face k comes up with probability proportional to k. The chance that the two dice total 7 is m/n in lowest terms. Find m + n.", "71",
    "Face k has probability k/21.",
    "P(total 7) = Σ_{k=1}^{6} k(7 − k)/441 = (6 + 10 + 12 + 12 + 10 + 6)/441 = 56/441 = 8/63.",
    "m + n = 71.")

add(A + "3", "A regular icosahedron is placed with one vertex on top, one at the bottom, an upper ring of 5 vertices joined to the top and a lower ring of 5 joined to the bottom. Count the paths from top to bottom along edges that only go down or sideways and never repeat a vertex.", "810",
    "Step down from the top to one of 5 upper-ring vertices.",
    "Inside a ring you may walk sideways 0 to 4 steps in either direction without repeating: 1 + 4 + 4 = 9 options.",
    "Each upper vertex has 2 edges down to the lower ring; then 9 sideways options again, then down to the bottom.",
    "Total: 5·9·2·9 = 810.")

add(A + "4", "A right prism of height h has regular hexagon bases of side 12. A vertex A and its three neighbours form a triangular pyramid. The face of the pyramid lying in the base and the face not containing A meet at a 60° angle. Find h².", "108",
    "The neighbours of A are its two neighbours B, F in the hexagon and A′ straight above it. The two faces are ABF and A′BF, meeting along BF.",
    "In the hexagon the angle at A is 120°, so the distance from A to BF is 12·cos 60° = 6.",
    "The dihedral angle along BF satisfies tan 60° = h/6, so h = 6√3.",
    "h² = 108.")

add(A + "5", "Anh reads n pages in t minutes on day 1, n + 1 pages in t + 1 minutes on day 2, and so on, adding one page and one minute each day, until she finishes a 374-page book after 319 minutes in total. Find n + t.", "53",
    "Over k days: kn + k(k − 1)/2 = 374 and kt + k(k − 1)/2 = 319, so k(n − t) = 55 and k(2n + k − 1) = 748 = 4·11·17.",
    "k divides 55 and she reads on at least two days, so k is 5, 11 or 55. Only k = 11 makes 2n + k − 1 = 748/k a whole number: 2n + 10 = 68, n = 29.",
    "t = n − 55/11 = 24.",
    "n + t = 53.")

add(A + "6", "In triangle ABC with incentre I, the bisector of angle C meets AB at L and the circumcircle again at D. If LI = 2 and LD = 3, then IC = p/q in lowest terms. Find p + q.", "13",
    "D is the midpoint of arc AB, and the well-known fact DA = DB = DI gives DA = DI = 2 + 3 = 5.",
    "Triangles DAL and DCA share angle D and ∠DAL = ∠DAB = ∠DCB = ∠DCA, so they are similar and DL·DC = DA² = 25.",
    "DC = 25/3, so IC = DC − DI = 25/3 − 5 = 10/3.",
    "p + q = 13.")

add(A + "7", "For integers a, b consider √(ab + 2016)/(ab + 100) − (√|a + b|/(ab + 100))·i. For how many ordered pairs (a, b) is this a real number?", "103",
    "Case ab + 2016 ≥ 0: the imaginary part must vanish, so a + b = 0. Then −a² ≥ −2016 means |a| ≤ 44, giving 89 pairs; remove a = ±10, where ab + 100 = 0. That leaves 87.",
    "Case ab + 2016 < 0: the first term is imaginary too, and the number is real when √(−ab − 2016) = √|a + b|, that is ab + |a + b| = −2016.",
    "If a + b ≥ 0 this is (a + 1)(b + 1) = −2015; if a + b < 0 it is (a − 1)(b − 1) = −2015. With 2015 = 5·13·31 there are 16 ordered factor pairs of −2015, and in each case exactly the 8 pairs with the right sign of the sum work.",
    "Total: 87 + 16 = 103.")

add(A + "8", "For an ordering p of the digits 1 to 9, s(p) is the sum of the three 3-digit numbers formed by digits 1–3, 4–6 and 7–9. Let m be the least s(p) whose last digit is 0, and n the number of orderings with s(p) = m. Find |m − n|.", "162",
    "To keep s small put 1, 2, 3 in the hundreds places (sum 6). With units sum u, the tens sum is 39 − u and s = 600 + 10(39 − u) + u = 990 − 9u.",
    "s ends in 0 exactly when u ends in 0. The largest possible u from 4 to 9 is 24, so u = 20 and m = 810.",
    "Three digits from 4 to 9 add to 20 as {4,7,9}, {5,6,9} or {5,7,8}. Each choice can be arranged in 3!·3!·3! = 216 ways: n = 648.",
    "|m − n| = 162.")

add(A + "9", "Triangle ABC has AB = 40, AC = 31 and sin A = 1/5. It sits in rectangle AQRS with B on QR and C on RS. Find the largest possible area of AQRS.", "744",
    "Let AB make angle θ with AQ. Then AQ = 40 cos θ and AS = 31 sin(θ + A).",
    "Area = 1240 cos θ sin(θ + A) = 620(sin(2θ + A) + sin A).",
    "The largest value is 620(1 + 1/5) = 744, reached when 2θ + A = 90°.")

add(A + "10", "A strictly increasing sequence of positive integers has a_{2k−1}, a_{2k}, a_{2k+1} geometric and a_{2k}, a_{2k+1}, a_{2k+2} arithmetic for every k. If a₁₃ = 2016, find a₁.", "504",
    "Write a₂/a₁ = s₂/s₁ in lowest terms. Since a₃ = a₁(s₂/s₁)² is an integer, a₁ = t·s₁².",
    "Then every term fits the pattern a_{2k−1} = t·s_k², a_{2k} = t·s_k·s_{k+1} with s_k = s₁ + (k − 1)d and d = s₂ − s₁ > 0. Both the geometric and the arithmetic conditions check out.",
    "a₁₃ = t·s₇² = t(s₁ + 6d)² = 2016 = 2⁵·3²·7. The square factor s₇² divides 2016 and s₇ ≥ 7, so s₇ = 12, giving d = 1, s₁ = 6, t = 14.",
    "a₁ = 14·36 = 504.")

add(A + "11", "A nonzero polynomial P satisfies (x − 1)P(x + 1) = (x + 2)P(x) for all real x, and P(2)² = P(3). Then P(7/2) = m/n in lowest terms. Find m + n.", "109",
    "x = 1 gives P(1) = 0; x = −2 gives P(−1) = 0; x = 0 gives −P(1) = 2P(0), so P(0) = 0.",
    "Write P(x) = x(x − 1)(x + 1)R(x). The equation becomes R(x + 1) = R(x), so R is a constant c.",
    "P(2) = 6c and P(3) = 24c, so 36c² = 24c and c = 2/3.",
    "P(7/2) = (2/3)(7/2)(5/2)(9/2) = 105/4, so m + n = 109.")

add(A + "12", "Find the least positive m for which m² − m + 11 is a product of at least four primes (repeats allowed).", "132",
    "m² − m + 11 is never divisible by 2, 3, 5 or 7 (check m(m − 1) + 11 for each residue), so every prime factor is at least 11.",
    "Four such factors need m² − m + 11 ≥ 11⁴ = 14641, so m ≥ 122. The only candidate below 11³·13 = 17303 is 11⁴ itself, and m² − m + 11 = 14641 has no integer solution.",
    "m = 132 gives 17424 − 132 + 11 = 17303 = 11³·13, four prime factors.",
    "So m = 132.")

add(A + "13", "A frog starts at (0, 21) and jumps 1 unit up, down, left or right at random, stopping when it reaches the line y = 24. On the line y = 0 it never jumps down and picks evenly among the other three directions. Find the expected number of jumps.", "273",
    "Only the height matters. Let E(y) be the expected jumps from height y, with E(24) = 0.",
    "For y ≥ 1: E(y) = 1 + ½E(y) + ¼E(y + 1) + ¼E(y − 1). With D_y = E(y) − E(y + 1) this says D_y = D_{y−1} + 4.",
    "At y = 0: E(0) = 1 + ⅔E(0) + ⅓E(1), so D₀ = 3 and D_y = 4y + 3.",
    "E(21) = D₂₁ + D₂₂ + D₂₃ = 87 + 91 + 95 = 273.")

add(A + "14", "Around every lattice point sit a circle of radius 1/10 and an axis-parallel square of side 1/5. The segment from (0,0) to (1001, 429) meets m squares and n circles. Find m + n.", "574",
    "The segment is 143 copies of the step (7, 3), so it passes through the 144 lattice points (7k, 3k).",
    "Any other lattice point (x, y) is |3x − 7y|/√58 ≥ 1/√58 > 1/10 from the line, so n = 144.",
    "A square centred at (x, y) meets the line 3X = 7Y exactly when |3x − 7y| ≤ (3 + 7)/10 = 1, that is 3x − 7y ∈ {−1, 0, 1}.",
    "Besides the 144 lattice points on the line, there are 143 points with 3x − 7y = 1 (x ≡ 5 mod 7) and 143 with 3x − 7y = −1 (x ≡ 2 mod 7) along the segment, so m = 430.",
    "m + n = 574.")

add(A + "15", "Circles ω₁ and ω₂ meet at X and Y, and a common tangent touches them at A and B, nearer to X than to Y. A circle ω through A and B meets ω₁ again at D and ω₂ again at C, and C, Y, D are collinear. If XC = 67, XY = 47 and XD = 37, find AB².", "270",
    "Tangent and chord: ∠YAB = ∠ADY in ω₁ and ∠ABY = ∠BCY in ω₂.",
    "ABCD is cyclic, so ∠ABC = 180° − ∠ADC = 180° − ∠YAB. Hence ∠YBC = 180° − ∠YAB − ∠ABY = ∠AYB, and in the same way ∠DAY = ∠AYB.",
    "So triangle DAY ~ triangle AYB, giving DY = AB·AY/BY, and triangle CBY ~ triangle BYA, giving CY = AB·BY/AY. Multiplying: CY·DY = AB².",
    "Also ∠DXY = ∠DAY = ∠AYB and ∠YXC = ∠YBC = ∠AYB, so XY bisects angle DXC. The bisector length formula gives XY² = XC·XD − CY·DY.",
    "AB² = XC·XD − XY² = 67·37 − 47² = 2479 − 2209 = 270.")

add(B + "1", "Alex, Betty and Charlie had 444 peanuts in total, forming a geometric progression with Charlie having the most and Alex the least. After Alex eats 5, Betty 9 and Charlie 25, the amounts form an arithmetic progression. How many peanuts did Alex have at first?", "108",
    "Let the amounts be a, ar, ar² with r > 1.",
    "The arithmetic condition 2(ar − 9) = (a − 5) + (ar² − 25) gives a(r − 1)² = 12. Also a(1 + r + r²) = 444.",
    "Dividing: 1 + r + r² = 37(r − 1)², so 36r² − 75r + 36 = 0 and r = 4/3.",
    "a = 12/(1/3)² = 108.")

add(B + "2", "It rains on Saturday with probability 40% and on Sunday with probability 30%, and rain on Sunday is twice as likely after a rainy Saturday as after a dry one. The chance of rain on at least one day is a/b in lowest terms. Find a + b.", "107",
    "Let the chance of Sunday rain be 2x after rain and x after a dry Saturday: 0.4·2x + 0.6·x = 0.3, so x = 3/14.",
    "No rain at all: 0.6·(1 − 3/14) = 33/70.",
    "At least one rainy day: 37/70, so a + b = 107.")

add(B + "3", "Real x, y, z satisfy log₂(xyz − 3 + log₅x) = 5, log₃(xyz − 3 + log₅y) = 4 and log₄(xyz − 3 + log₅z) = 4. Find |log₅x| + |log₅y| + |log₅z|.", "265",
    "With s = xyz: s − 3 + log₅x = 32, s − 3 + log₅y = 81, s − 3 + log₅z = 256.",
    "Adding and using log₅x + log₅y + log₅z = log₅s: 3s + log₅s = 378. The left side increases with s and s = 125 works.",
    "Then log₅x = −90, log₅y = −41, log₅z = 134.",
    "Sum of absolute values: 90 + 41 + 134 = 265.")

add(B + "4", "An a × b × c box of unit cubes is coloured red, green and yellow. Each of the a layers of size 1 × b × c has exactly 9 red and 12 green cubes; each of the b layers of size a × 1 × c has exactly 20 green and 25 yellow cubes. Find the smallest possible volume.", "180",
    "Count green two ways: 12a = 20b, so a = 5t and b = 3t.",
    "Count red two ways: 9a = b(ac − 45), since each b-layer has ac − 45 red cubes. So 45t = 3t(5tc − 45), giving tc = 12.",
    "Volume = abc = 15t²c = 180t, smallest at t = 1: a box 5 × 3 × 12.",
    "It works: give every line of 12 cubes along the c direction 3 red, 4 green and 5 yellow cubes. So the answer is 180.")

add(B + "5", "Triangle ABC₀ has a right angle at C₀, pairwise coprime integer sides and perimeter p. C₁ is the foot of the altitude to AB, and for n ≥ 2, Cₙ is the foot of the altitude to C_{n−2}B in triangle C_{n−2}C_{n−1}B. If Σ_{n≥2} C_{n−2}C_{n−1} = 6p, find p.", "182",
    "Let a = BC₀, b = AC₀, c = AB and θ = angle B. Each new right triangle shares angle θ at B, so each segment is the previous one times cos θ = a/c.",
    "C₀C₁ = ab/c, so the sum is (ab/c)/(1 − a/c) = ab/(c − a) = 6(a + b + c).",
    "With a = 2mn, b = m² − n², c = m² + n²: c − a = (m − n)² and the equation becomes 2n/(m − n) = 12, so 7n = 6m: m = 7, n = 6, the triangle 84, 13, 85.",
    "The other choice, a = m² − n², forces m = 13n, which is not a primitive triple. So p = 84 + 13 + 85 = 182.")

add(B + "6", "Let P(x) = 1 − x/3 + x²/6 and Q(x) = P(x)P(x³)P(x⁵)P(x⁷)P(x⁹) = Σ aᵢxⁱ. Then Σ|aᵢ| = m/n in lowest terms. Find m + n.", "275",
    "Replace x by −x: since all exponents 1, 3, 5, 7, 9 are odd, each factor becomes 1 + x^k/3 + x^{2k}/6 with positive coefficients.",
    "So Q(−x) has nonnegative coefficients, which are exactly the |aᵢ|, and Σ|aᵢ| = Q(−1) evaluated as P(−1)⁵.",
    "P(−1) = 1 + 1/3 + 1/6 = 3/2, so Σ|aᵢ| = 243/32.",
    "m + n = 275.")

add(B + "7", "Squares ABCD and EFGH share a centre with AB ∥ EF. ABCD has area 2016 and EFGH a smaller positive integer area. Square IJKL has a vertex on each side of ABCD, and each vertex of EFGH lies on a side of IJKL. Find the difference between the largest and smallest possible integer areas of IJKL.", "840",
    "If IJKL is turned by angle θ, its side is S/(cos θ + sin θ) where S is the side of ABCD, and it is also t(cos θ + sin θ) where t is the side of EFGH.",
    "Multiplying, (area of IJKL)² = S²t² = 2016·e, where e is the area of EFGH. Since 1 ≤ (cos θ + sin θ)² ≤ 2, the area of IJKL lies between 1008 and 2016 (below 2016 because e < 2016).",
    "An integer k with k² = 2016e must be a multiple of 168 (2016 = 2⁵·3²·7). The options are 1008, 1176, 1344, 1512, 1680, 1848.",
    "Difference: 1848 − 1008 = 840.")

add(B + "8", "How many sets {a, b, c} of three distinct positive integers have product 11·21·31·41·51·61?", "728",
    "The product is 3²·7·11·17·31·41·61.",
    "Ordered triples: the two 3s can be shared out in 6 ways and each of the other six primes in 3 ways: 6·3⁶ = 4374.",
    "Triples with a repeated entry: the repeated number squared must divide the product, so it is 1 or 3, each giving 3 orderings: 6 triples. No triple has all three equal.",
    "Sets: (4374 − 6)/6 = 728.")

add(B + "9", "An increasing arithmetic sequence 1, a₂, a₃, … and an increasing geometric sequence 1, b₂, b₃, … of positive integers give cₙ = aₙ + bₙ. For some k, c_{k−1} = 100 and c_{k+1} = 1000. Find c_k.", "262",
    "With common difference d and ratio r: (k − 2)d + r^{k−2} = 99 and kd + r^k = 999.",
    "k = 3: d + r = 99 and 3d + r³ = 999, so r³ − 3r = 702, giving r = 9 and d = 90.",
    "For k ≥ 4, r^{k−2} < 99 leaves few options, and checking them all gives no solution.",
    "c₃ = 1 + 180 + 81 = 262.")

add(B + "10", "Triangle ABC is inscribed in circle ω. P and Q lie on AB with AP = 4, PQ = 3, QB = 6. Rays CP and CQ meet ω again at S and T, with AS = 7 and BT = 5. Then ST = m/n in lowest terms. Find m + n.", "43",
    "Triangles APS and CPB are similar (same arcs), so AS/CB = AP/CP and CB = 7·CP/4. Likewise triangles BQT and CQA give AC = 5·CQ/6.",
    "With R the circumradius, ST = 2R·sin∠PCQ.",
    "Area of triangle CPQ: ½·CP·CQ·sin∠PCQ = ½·PQ·h, where h is the height from C to AB. Also CA·CB = 2R·h.",
    "So ST = PQ·CA·CB/(CP·CQ) = 3·(5/6)·(7/4) = 35/8.",
    "m + n = 43.")

add(B + "11", "N is called k-nice if some positive integer a has a^k with exactly N divisors. How many positive integers below 1000 are neither 7-nice nor 8-nice?", "749",
    "a^k has Π(k·eᵢ + 1) divisors, a product of numbers ≡ 1 mod k, so a k-nice N is ≡ 1 mod k. Conversely N ≡ 1 mod k is reached by a = 2^{(N−1)/k}.",
    "Below 1000: 143 numbers are ≡ 1 mod 7, 125 are ≡ 1 mod 8, and 18 are ≡ 1 mod 56.",
    "Nice numbers: 143 + 125 − 18 = 250. Neither: 999 − 250 = 749.")

add(B + "12", "A ring is split into 6 sections in a circle. Each is painted one of 4 colours so that neighbouring sections differ. How many paintings are there?", "732",
    "For a cycle of n sections and k colours, the count is (k − 1)ⁿ + (−1)ⁿ(k − 1).",
    "With n = 6 and k = 4: 3⁶ + 3 = 732.")

add(B + "13", "Six rooks are placed on a 6 × 6 board, one per row and column. A square's value is its row number plus its column number, and the score of an arrangement is the smallest value of an occupied square. The average score is p/q in lowest terms. Find p + q.", "371",
    "The average is Σ_{s≥1} P(score ≥ s). Scores are at least 2 and at most 7.",
    "Score ≥ s means rook i sits in a column ≥ s − i. Filling rows 1, …, s − 1 in order gives 8 − s choices each, and the other rows (7 − s)! ways: N(s) = (8 − s)^{s−1}(7 − s)!.",
    "N(3) = 600, N(4) = 384, N(5) = 162, N(6) = 32, N(7) = 1, out of 720.",
    "Average: 2 + 1179/720 = 291/80, so p + q = 371.")

add(B + "14", "Equilateral triangle ABC has side 600. Points P and Q are on opposite sides of its plane with PA = PB = PC and QA = QB = QC, and planes PAB and QAB meet at a 120° dihedral angle. A point O is at distance d from A, B, C, P and Q. Find d.", "450",
    "P, Q and O lie on the axis through the centre G of ABC, and PQ is a diameter of the sphere, so d = (GP + GQ)/2.",
    "The circle where the sphere meets the plane of ABC has radius GA = 200√3, so GP·GQ = GA² = 120000.",
    "From the midpoint N of AB (GN = 100√3), the angles to P and Q have tangents u = GP/(100√3) and v = GQ/(100√3), and they add to 120°. Since uv = 4, tan 120° = (u + v)/(1 − 4) gives u + v = 3√3.",
    "GP + GQ = 3√3·100√3 = 900, so d = 450.")

add(B + "15", "Let aᵢ = 1/2^i for 1 ≤ i ≤ 215 and a₂₁₆ = 1/2^{215}. Positive reals x₁, …, x₂₁₆ add to 1 and satisfy Σ_{i<j} xᵢxⱼ = 107/215 + Σ aᵢxᵢ²/(2(1 − aᵢ)). The largest possible x₂ is m/n in lowest terms. Find m + n.", "863",
    "Σ_{i<j} xᵢxⱼ = (1 − Σxᵢ²)/2, so the condition becomes Σ xᵢ²/(1 − aᵢ) = 1/215.",
    "The aᵢ add to 1, so Σ(1 − aᵢ) = 215. By Cauchy–Schwarz, 1 = (Σxᵢ)² ≤ Σ xᵢ²/(1 − aᵢ) · Σ(1 − aᵢ) = 1.",
    "Equality forces xᵢ = (1 − aᵢ)/215 for every i, so x₂ = (3/4)/215 = 3/860.",
    "m + n = 863.")
