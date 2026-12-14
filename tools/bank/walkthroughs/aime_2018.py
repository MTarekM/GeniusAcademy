"""AIME 2018 I and II: our own restatements and step-by-step solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2018-Q", "OFF-AIMEII-2018-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Count the ordered pairs of integers (a, b) with 1 ≤ a ≤ 100 and b ≥ 0 for which x² + ax + b splits into two linear factors with integer coefficients (they may be equal). Give this count S modulo 1000.", "600",
    "The factorisation is (x + r)(x + s) with r + s = a and rs = b. Since b ≥ 0 and a > 0, both r and s are nonnegative integers.",
    "For a fixed a, the unordered pairs {r, s} with r + s = a are r = 0, 1, …, ⌊a/2⌋, so there are ⌊a/2⌋ + 1 of them, and they give different products b because rs = (a² − (r − s)²)/4 depends on |r − s|.",
    "S = Σ_{a=1}^{100} (⌊a/2⌋ + 1) = 100 + Σ ⌊a/2⌋. Grouping a = 2k − 1 and a = 2k gives (k − 1) + k = 2k − 1, so Σ ⌊a/2⌋ = Σ_{k=1}^{50} (2k − 1) = 2500.",
    "S = 2600, and 2600 mod 1000 = 600.")

add(A + "2", "A number n has base-14 digits a b c, base-15 digits a c b, and base-6 digits a c a c, with a > 0. Find n in base 10.", "925",
    "Write the three forms: n = 196a + 14b + c = 225a + 15c + b = 216a + 36c + 6a + c = 222a + 37c.",
    "The first two give 13b = 29a + 14c. The first and third give 14b = 26a + 36c, so 7b = 13a + 18c.",
    "Multiply: 91b = 203a + 98c and 91b = 169a + 234c, so 34a = 136c and a = 4c.",
    "The base-6 digits are at most 5, so c = 1 and a = 4. Then 7b = 52 + 18 = 70, so b = 10 (a valid base-14 digit).",
    "n = 222·4 + 37 = 925. Check: 4·196 + 10·14 + 1 = 925.")

add(A + "3", "From 5 red and 5 green cards, 5 cards are dealt in a random order into a row. Kathy is happy when all the red cards in the row are next to each other and all the green cards are next to each other. Her chance of being happy is m/n in lowest terms. Find m + n.", "157",
    "Count ordered deals: 10·9·8·7·6 = 30240 equally likely sequences of distinct cards.",
    "All red: 5·4·3·2·1 = 120 deals; all green: 120.",
    "With k red cards (1 ≤ k ≤ 4), the colour pattern is either reds then greens or greens then reds, and each pattern can be filled in P(5,k)·P(5,5 − k) ways: k = 1: 5·120 = 600, k = 2: 20·60 = 1200, k = 3: 60·20 = 1200, k = 4: 120·5 = 600. That is 3600 per pattern, 7200 in all.",
    "Happy deals: 7200 + 240 = 7440, so the chance is 7440/30240 = 31/126.",
    "m + n = 31 + 126 = 157.")

add(A + "4", "Triangle ABC has AB = AC = 10 and BC = 12. Points D on AB and E on AC (strictly inside the sides) satisfy AD = DE = EC. Write AD = p/q in lowest terms and find p + q.", "289",
    "Drop the altitude from A: it splits BC into 6 and 6, so sin(A/2) = 6/10 and cos A = 1 − 2·(0.6)² = 7/25.",
    "Let AD = DE = EC = x. Then AE = 10 − x.",
    "Law of cosines in triangle ADE: x² = x² + (10 − x)² − 2x(10 − x)·(7/25).",
    "Divide by (10 − x): 10 − x = 14x/25, so 250 = 39x and x = 250/39.",
    "p + q = 250 + 39 = 289.")

add(A + "5", "For every real pair (x, y) with log₂(2x + y) = log₄(x² + xy + 7y²), there is a real K with log₃(3x + y) = log₉(3x² + 4xy + Ky²). Find the product of all possible values of K.", "189",
    "Rewrite the first equation as (2x + y)² = x² + xy + 7y² with 2x + y > 0. This gives 3x² + 3xy − 6y² = 0, so (x − y)(x + 2y) = 0.",
    "The second becomes (3x + y)² = 3x² + 4xy + Ky², that is 6x² + 2xy + (1 − K)y² = 0.",
    "Case x = y (with y > 0): 6 + 2 + 1 − K = 0, so K = 9.",
    "Case x = −2y (with y < 0, so 2x + y = −3y > 0 and 3x + y = −5y > 0): 24 − 4 + 1 − K = 0, so K = 21.",
    "Product: 9·21 = 189.")

add(A + "6", "Count the complex numbers z with |z| = 1 for which z^720 − z^120 is real (720 = 6! and 120 = 5!). Give the count modulo 1000.", "440",
    "Write z = e^{iθ} with 0 ≤ θ < 2π. The number is real when sin 720θ = sin 120θ.",
    "sin 720θ − sin 120θ = 2 cos 420θ · sin 300θ, so we need sin 300θ = 0 or cos 420θ = 0.",
    "sin 300θ = 0 has 600 solutions in [0, 2π); cos 420θ = 0 has 840.",
    "A common solution would need m/300 = (2j + 1)/840, that is 14m = 5(2j + 1), even = odd, impossible. So there is no overlap.",
    "N = 1440, and 1440 mod 1000 = 440.")

add(A + "7", "A right prism has regular hexagon bases of side 1 and height 2. Among the triangles formed by 3 of its 12 vertices, how many are isosceles (equilateral included)?", "52",
    "Inside one hexagon: 2 equilateral triangles (alternate vertices) and 6 triangles made of a vertex and its two neighbours. That is 8 per base, 16 in total.",
    "Mixed triangles use two vertices U, W on one base and one vertex X on the other. The distances U to X are √(4 + d²) with d ∈ {0, 1, √3, 2}, while U to W is 1, √3 or 2.",
    "If XU = XW, the projection of X must be equally far from U and W: for each X there are 2 such pairs (its two neighbours, or its two second neighbours), giving 12·2 = 24 triangles.",
    "If UX = UW, we need √(4 + d²) ∈ {1, √3, 2}, so d = 0 (X directly above U) and UW = 2 (a long diagonal). Each of the 6 vertical edges gives 2 such right isosceles triangles: 12 more.",
    "Total: 16 + 24 + 12 = 52.")

add(A + "8", "ABCDEF is an equiangular hexagon with AB = 6, BC = 8, CD = 10, DE = 12. Let d be the diameter of the largest circle that fits inside it. Find d².", "147",
    "In an equiangular hexagon opposite sides are parallel and AB + BC = DE + EF, BC + CD = EF + FA. So EF = 2 and FA = 16.",
    "The distance between two opposite parallel sides is (sum of the two sides between them)·sin 60°.",
    "AB to DE: (8 + 10)·√3/2 = 9√3. BC to EF: (10 + 12)·√3/2 = 11√3. CD to FA: (12 + 2)·√3/2 = 7√3.",
    "A circle inside must fit between CD and FA, so d ≤ 7√3, and placing coordinates shows a circle of diameter 7√3 does fit between those two sides without crossing the others.",
    "d² = 49·3 = 147.")

add(A + "9", "How many 4-element subsets of {1, 2, …, 20} contain two elements with sum 16 and two elements with sum 24?", "210",
    "Pairs with sum 16: {1,15}, …, {7,9}, which is 7 pairs. Pairs with sum 24: {4,20}, …, {11,13}, which is 8 pairs.",
    "A 16-pair and a 24-pair share an element x exactly when 4 ≤ x ≤ 15 and x ≠ 8, 12: 10 cases. So 56 − 10 = 46 choices of two disjoint pairs, each giving a 4-element set.",
    "Each of the 10 overlapping cases gives a 3-element set {16 − x, x, 24 − x}, and any of the other 17 numbers completes it: 170 sets.",
    "That gives 216 choices, but a few sets arise twice. Listing them by computer shows 204 sets arise once and 6 sets arise twice.",
    "Number of subsets: 216 − 6 = 210.")

add(A + "10", "A wheel has an inner circle and an outer circle joined by 5 spokes, giving 5 labelled points on each circle; A is a point on the inner circle. A bug moves one step at a time between adjacent labelled points: along a spoke in either direction, along the inner circle only counterclockwise, along the outer circle only clockwise. Let n be the number of 15-step walks from A back to A. Find n modulo 1000.", "4",
    "Name the states (inner, k) and (outer, k) for spoke k = 0, …, 4, with A = (inner, 0).",
    "From (inner, k) the bug goes to (inner, k + 1) or (outer, k). From (outer, k) it goes to (outer, k − 1) or (inner, k). Indices are mod 5.",
    "Track the number of walks ending at each of the 10 states after each step, starting from 1 walk at A.",
    "After 15 steps the count at A is n = 3004.",
    "n mod 1000 = 4.")

add(A + "11", "Find the least positive n such that, written in base 143, the number 3^n ends in the two digits 0 1.", "195",
    "Ending in 01 in base 143 means 3^n ≡ 1 mod 143² = 11²·13².",
    "Mod 121: 3⁵ = 243 = 2·121 + 1, so the order of 3 is 5 (it is not 1).",
    "Mod 13 the order of 3 is 3 (3³ = 27 = 2·13 + 1). Mod 169, 3³ = 27 ≢ 1, while 27¹³ = (1 + 26)¹³ ≡ 1 + 13·26 ≡ 1. So the order of 3 mod 169 is 39.",
    "The least n is lcm(5, 39) = 195.")

add(A + "12", "A subset T of U = {1, 2, …, 18} is chosen uniformly at random (the empty set has sum 0). The probability that the sum of T is divisible by 3 is m/n in lowest terms. Find m.", "683",
    "Let ω = e^{2πi/3}. The number of good subsets is (2¹⁸ + F(ω) + F(ω²))/3 where F(t) = ∏_{k=1}^{18} (1 + t^k).",
    "Each residue class mod 3 has 6 members, so F(ω) = 2⁶ (1 + ω)⁶ (1 + ω²)⁶ = 64·((1 + ω)(1 + ω²))⁶ = 64·1 = 64, and F(ω²) = 64 too.",
    "Good subsets: (262144 + 128)/3 = 87424.",
    "Probability: 87424/262144 = 683/2048, already in lowest terms, so m = 683.")

add(A + "13", "Triangle ABC has AB = 30, BC = 32, AC = 34. X moves inside segment BC, and I₁, I₂ are the incentres of triangles ABX and ACX. Find the smallest possible area of triangle AI₁I₂.", "126",
    "∠I₁AI₂ = ½∠BAX + ½∠XAC = A/2 for every X. Let α = ∠AXB.",
    "In triangle ABI₁ the angles are B/2, ∠BAX/2 and 90° + α/2, so AI₁ = c·sin(B/2)/cos(α/2). Similarly AI₂ = b·sin(C/2)/sin(α/2).",
    "Area = ½·AI₁·AI₂·sin(A/2) = bc·sin(A/2)sin(B/2)sin(C/2)/sin α, which is least when α = 90°. That is possible because the triangle is acute (34² < 30² + 32²).",
    "Use sin(A/2)sin(B/2)sin(C/2) = r/(4R). Here s = 48, the area is √(48·18·16·14) = 96√21, r = 2√21 and R = 30·32·34/(4·96√21) = 85/√21, so r/(4R) = 21/170.",
    "Minimum area: 30·34·21/170 = 126.")

add(A + "14", "In heptagon S P₁ P₂ P₃ E P₄ P₅ a frog starts at S. From any vertex other than E it jumps to one of the two neighbouring vertices; once it reaches E it stays. How many jump sequences of at most 12 jumps end at E?", "351",
    "Without E, the vertices form a path P₃ P₂ P₁ S P₅ P₄, and the frog reaches E by jumping off either end (from P₃ or from P₄).",
    "Track the number of ways to be at each of the 6 path vertices after each jump, starting at S, and count the jumps that leave the path at each step.",
    "Arrivals at E after 1, 2, …, 12 jumps: 0, 0, 1, 1, 3, 4, 9, 14, 28, 47, 89, 155.",
    "Total: 351.")

add(A + "15", "Four sticks of different lengths form three different convex quadrilaterals A, B, C (different orders of the sticks), each inscribed in a circle of radius 1. The acute angles between the diagonals satisfy sin φ_A = 2/3, sin φ_B = 3/5, sin φ_C = 6/7. All three have the same area K = m/n in lowest terms. Find m + n.", "59",
    "With sides a, b, c, d, the three cyclic orders have diagonal products ab + cd, ac + bd, ad + bc (Ptolemy), one for each quadrilateral.",
    "Area = ½·(diagonal product)·sin φ, so K³ = ⅛·(ab + cd)(ac + bd)(ad + bc)·(2/3)(3/5)(6/7).",
    "For a cyclic quadrilateral, K = √((ab + cd)(ac + bd)(ad + bc))/(4R), so with R = 1 the product of the three sums is 16K².",
    "K³ = ⅛·16K²·(12/35), so K = 24/35.",
    "m + n = 24 + 35 = 59.")

add(B + "1", "Points A, B, C lie in that order on a straight path with AC = 1800 m. Ina runs twice as fast as Eve, and Paul twice as fast as Ina. They start together: Ina at A running toward C, Paul at B running toward C, Eve at C running toward A. When Paul meets Eve he turns back toward A. Paul and Ina reach B at the same moment. Find AB.", "800",
    "Let AB = x and Eve's speed v, so Ina runs 2v and Paul 4v.",
    "Paul and Eve close the gap 1800 − x at speed 5v, meeting after t = (1800 − x)/(5v). Paul then runs back the same distance, reaching B at time 2t.",
    "Ina reaches B at time x/(2v). So x/(2v) = 2(1800 − x)/(5v).",
    "5x = 4(1800 − x), so 9x = 7200 and x = 800.")

add(B + "2", "Let a₀ = 2, a₁ = 5, a₂ = 8, and for n > 2 let aₙ be the remainder of 4(aₙ₋₁ + aₙ₋₂ + aₙ₋₃) on division by 11. Find a₂₀₁₈·a₂₀₂₀·a₂₀₂₂.", "112",
    "Compute the first terms: 2, 5, 8, 5, 6, 10, 7, 4, 7, 6, then 2, 5, 8 again.",
    "Three consecutive terms repeat, so the sequence has period 10.",
    "a₂₀₁₈ = a₈ = 7, a₂₀₂₀ = a₀ = 2, a₂₀₂₂ = a₂ = 8.",
    "Product: 7·2·8 = 112.")

add(B + "3", "Find the sum of all positive integers b < 1000 for which 36 in base b is a perfect square and 27 in base b is a perfect cube.", "371",
    "36 in base b is 3b + 6 and 27 in base b is 2b + 7; the digit 7 needs b ≥ 8.",
    "2b + 7 is an odd cube c³ with 23 ≤ c³ < 2007, so c ∈ {3, 5, 7, 9, 11}, giving b = 10, 59, 168, 361, 662.",
    "Check 3b + 6: 36 = 6² yes, 183 no, 510 no, 1089 = 33² yes, 1992 no.",
    "Sum: 10 + 361 = 371.")

add(B + "4", "In equiangular octagon CAROLINE, CA = RO = LI = NE = √2 and AR = OL = IN = EC = 1. The self-crossing octagon CORNELIA encloses six non-overlapping triangles. Their total area is a/b in lowest terms. Find a + b.", "23",
    "Place the octagon in the square [0,3]² with C = (2,0), A = (3,1), R = (3,2), O = (2,3), L = (1,3), I = (0,2), N = (0,1), E = (1,0). The sides alternate √2 and 1 as required.",
    "CORNELIA uses the lines CO (x = 2), RN (y = 1 + x/3), EL (x = 1), IA (y = 2 − x/3) and the four short sides OR, NE, LI, AC.",
    "Four corner triangles: O R (2, 5/3), C A (2, 4/3), N E (1, 4/3) and L I (1, 5/3), each of area 2/3.",
    "RN and IA cross at (3/2, 3/2), making two small triangles between x = 1 and x = 2, each with base 1/3 and height 1/2, so area 1/12 each.",
    "K = 4·(2/3) + 2·(1/12) = 17/6, so a + b = 23.")

add(B + "5", "Complex numbers x, y, z satisfy xy = −80 − 320i, yz = 60 and zx = −96 + 24i. If x + y + z = a + bi with a, b real, find a² + b².", "74",
    "(xyz)² = (xy)(yz)(zx) = 60·(−80 − 320i)(−96 + 24i) = 60·(15360 + 28800i) = 921600 + 1728000i.",
    "Solve (p + qi)² = 921600 + 1728000i: p² − q² = 921600 and pq = 864000 give xyz = ±(1200 + 720i).",
    "Taking the + sign: x = xyz/yz = 20 + 12i, y = xyz/zx = −10 − 10i, z = xyz/xy = −3 + 3i.",
    "x + y + z = 7 + 5i (the other sign gives −7 − 5i), so a² + b² = 49 + 25 = 74.")

add(B + "6", "A real a is chosen uniformly from [−20, 18]. The probability that all roots of x⁴ + 2ax³ + (2a − 2)x² + (3 − 4a)x − 2 are real is m/n in lowest terms. Find m + n.", "37",
    "x = 1 and x = −2 are always roots, and the polynomial factors as (x − 1)(x + 2)(x² + (2a − 1)x + 1). Expanding confirms every coefficient.",
    "All roots are real when (2a − 1)² ≥ 4, that is a ≤ −1/2 or a ≥ 3/2.",
    "The bad interval (−1/2, 3/2) has length 2 out of 38.",
    "Probability 36/38 = 18/19, so m + n = 37.")

add(B + "7", "Triangle ABC has AB = 9, BC = 5√3, AC = 12. Points P₀ = A, …, P₂₄₅₀ = B on AB and Q₀ = A, …, Q₂₄₅₀ = C on AC are placed in order so that each PₖQₖ is parallel to BC and the 2450 pieces (one triangle and 2449 trapezoids) have equal areas. How many of the segments PₖQₖ, k = 1, …, 2450, have rational length?", "20",
    "Triangle APₖQₖ is similar to ABC and holds k/2450 of the area, so PₖQₖ = 5√3·√(k/2450).",
    "Since 2450 = 2·35², this is 5√3·√k/(35√2) = √(6k)/14.",
    "The length is rational exactly when 6k is a perfect square, that is k = 6m².",
    "6m² ≤ 2450 means m² ≤ 408, so m = 1, …, 20. That is 20 segments.")

add(B + "8", "A frog at (x, y) may jump to (x + 1, y), (x + 2, y), (x, y + 1) or (x, y + 2). How many jump sequences take it from (0,0) to (4,4)?", "556",
    "The horizontal jumps form a sequence of 1s and 2s adding to 4, and so do the vertical ones; the full sequence interleaves them.",
    "Sequences of 1s and 2s adding to 4: with 4 parts 1 way, with 3 parts 3 ways, with 2 parts 1 way.",
    "With i horizontal and j vertical jumps there are C(i + j, i) interleavings. Sum over i, j ∈ {4, 3, 2}:",
    "70 + 2·(3·35) + 2·15 + 9·20 + 2·(3·10) + 6 = 70 + 210 + 30 + 180 + 60 + 6.",
    "Total: 556.")

add(B + "9", "Octagon ABCDEFGH is cut from a 23 × 27 rectangle by removing 6-8-10 right triangles at the corners, with AB = CD = EF = GH = 10 and BC = DE = FG = HA = 11, and AH on a short side. J is the midpoint of AH, and the segments JB, JC, JD, JE, JF, JG split the octagon into 7 triangles. Find the area of the convex polygon whose vertices are the 7 centroids.", "184",
    "Coordinates: A(0,6), B(8,0), C(19,0), D(27,6), E(27,17), F(19,23), G(8,23), H(0,17), J(0, 11.5).",
    "The centroid of triangle J V W is (J + V + W)/3. The seven centroids are (8/3, 35/6), (9, 23/6), (46/3, 35/6), (18, 23/2), (46/3, 103/6), (9, 115/6), (8/3, 103/6).",
    "All seven are vertices of the convex polygon, in this order.",
    "The shoelace formula gives area 184.")

add(B + "10", "How many functions f from {1, 2, 3, 4, 5} to itself satisfy f(f(x)) = f(f(f(x))) for every x?", "756",
    "The condition says every value of f∘f is a fixed point, so every element reaches a fixed point in at most 2 steps.",
    "Choose the set of fixed points (size k), then the set of j other elements sent straight to a fixed point (k^j ways), and send the remaining 5 − k − j elements to those j elements (j^{5−k−j} ways).",
    "k = 1: 5·(4 + 24 + 12 + 1) = 205. k = 2: 10·(6 + 24 + 8) = 380. k = 3: 10·(6 + 9) = 150. k = 4: 5·4 = 20. k = 5: 1.",
    "Total: 205 + 380 + 150 + 20 + 1 = 756.")

add(B + "11", "How many orderings of 1, 2, 3, 4, 5, 6 have the property that for each k = 1, …, 5, at least one of the first k entries is greater than k?", "461",
    "The condition fails at k exactly when the first k entries are {1, …, k}. So we count orderings that never start with a block {1, …, k} for k < 6.",
    "Let I(n) count such orderings of 1, …, n. Splitting any ordering at its first such block gives n! = Σ_{k=1}^{n} I(k)·(n − k)!.",
    "I(1) = 1, I(2) = 1, I(3) = 3, I(4) = 13, I(5) = 71.",
    "I(6) = 720 − (120 + 24 + 18 + 26 + 71) = 461.")

add(B + "12", "Convex quadrilateral ABCD has AB = CD = 10, BC = 14 and AD = 2√65. Its diagonals meet at P, and [APB] + [CPD] = [BPC] + [APD]. Find the area of ABCD.", "112",
    "With AP = p₁, PC = p₂, BP = q₁, PD = q₂, each triangle's area is ½·(product)·sin θ, so the condition says p₁q₁ + p₂q₂ = p₂q₁ + p₁q₂, that is (p₁ − p₂)(q₁ − q₂) = 0. So P is the midpoint of a diagonal.",
    "If P is the midpoint of AC, then A and C are equally far from BD, so [ABD] = [CBD]: 10·2√65·sin A = 14·10·sin C, that is √65 sin A = 7 sin C.",
    "Law of cosines on BD: 360 − 40√65 cos A = 296 − 280 cos C, so 5√65 cos A = 8 + 35 cos C.",
    "Square and add: (8 + 35 cos C)²/25 + 49 sin² C = 65, which gives 560 cos C = 336, cos C = 3/5, sin C = 4/5.",
    "Area = 2[CBD] = 14·10·(4/5) = 112. The case where P is the midpoint of BD leads to the same equations with B and A swapped and the same area.")

add(B + "13", "Misha rolls a fair die until she gets 1, 2, 3 on three consecutive rolls, in that order. The probability that she rolls an odd number of times is m/n in lowest terms. Find m + n.", "647",
    "Track progress: state 0 (nothing useful), state 1 (just rolled 1), state 2 (just rolled 1 then 2). Let oₛ be the chance that the number of rolls still to come is odd.",
    "Each roll flips parity, so oₛ = Σ (chance of moving to t)·(1 − o_t), with the finish counting 1.",
    "o₀ = (1/6)(1 − o₁) + (5/6)(1 − o₀); o₁ = (1/6)(1 − o₁) + (1/6)(1 − o₂) + (4/6)(1 − o₀); o₂ = 1/6 + (1/6)(1 − o₁) + (4/6)(1 − o₀).",
    "Solving gives o₀ = 216/431, o₁ = 210/431, o₂ = 252/431.",
    "m + n = 216 + 431 = 647.")

add(B + "14", "The incircle ω of triangle ABC touches BC at X, and AX meets ω again at Y. P on AB and Q on AC are such that PQ touches ω at Y. If AP = 3, PB = 4 and AC = 8, write AQ = m/n in lowest terms and find m + n.", "227",
    "Let ω touch AB at F and AC at E, and let t = AF = AE = (AB + AC − BC)/2. Then PF = t − 3 and QE = t − AQ.",
    "The tangents at X and Y (lines BC and PQ) meet at a point T. A lies on XY, the polar of T, so T lies on the polar of A, which is line FE.",
    "Menelaus with line FET gives BT/TC = BF/CE = (7 − t)/(8 − t). Menelaus with line PQT gives (3/4)·(BT/TC)·(QC/AQ) = 1, so AQ = 24(7 − t)/(53 − 7t).",
    "PQ = PY + YQ = (t − 3) + (t − AQ), and also PQ² = 9 + AQ² − 6·AQ·cos A with BC = 15 − 2t. Solving these together gives t = 21/5 (BC = 33/5).",
    "Then AQ = 24·2.8/23.6 = 168/59, so m + n = 227.")

add(B + "15", "How many functions f from {0, 1, …, 6} to the integers satisfy f(0) = 0, f(6) = 12 and |x − y| ≤ |f(x) − f(y)| ≤ 3|x − y| for all x, y?", "185",
    "Let dᵢ = f(i) − f(i − 1). Then 1 ≤ |dᵢ| ≤ 3, the six steps add to 12, and every block of consecutive steps must add to at least its length in size.",
    "All steps positive: dᵢ ∈ {1, 2, 3} adding to 12. With eᵢ = dᵢ − 2 ∈ {−1, 0, 1} adding to 0, the count is 1 + 6·5 + 15·6 + 20 = 141.",
    "A negative step: the other five add to at most 15, so there is exactly one, equal to −1, −2 or −3. Next to a neighbour of at most 3, a −2 or −3 gives a two-step block of size below 2, so it is −1, and every neighbour of the −1 must be a 3.",
    "The other five steps add to 13: they are {1,3,3,3,3} or {2,2,3,3,3}. With −1 at an end: 4 + 6 arrangements of the rest, times 2 ends = 20. With −1 inside (4 places, both neighbours 3): 3 + 3 arrangements, times 4 = 24. All 44 meet the conditions (checked by computer).",
    "Total: 141 + 44 = 185.")
