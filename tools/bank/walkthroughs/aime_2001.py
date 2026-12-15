"""AIME 2001 I and II: our own restatements and worked solutions.

All 30 problems. Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2001-Q", "OFF-AIMEII-2001-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Add up all two-digit numbers that are divisible by each of their own digits.", "630",
    "A 0 digit is impossible, so both digits are 1 to 9.",
    "Checking each tens digit: 11, 12, 15; 22, 24; 33, 36; 44, 48; 55; 66; 77; 88; 99.",
    "Their sum is 630.")

add(A + "2", "A finite set S of real numbers has this property: adding 1 to S lowers the mean by 13, and adding 2001 to S raises the mean by 27. Find the mean of S.", "651",
    "Let S have n elements and mean μ. Adding 1: (nμ + 1)/(n + 1) = μ − 13, so μ − 1 = 13(n + 1).",
    "Adding 2001: (nμ + 2001)/(n + 1) = μ + 27, so 2001 − μ = 27(n + 1).",
    "Adding these: 2000 = 40(n + 1), so n = 49 and μ = 1 + 13 · 50 = 651.")

add(A + "3", "Find the sum of all roots, real and complex, of x²⁰⁰¹ + (1/2 − x)²⁰⁰¹ = 0 (there are no repeated roots).", "500",
    "The x²⁰⁰¹ terms cancel, so this is a polynomial of degree 2000.",
    "If r is a root, so is 1/2 − r, and r ≠ 1/2 − r (r = 1/4 is not a root). So the 2000 roots split into 1000 pairs each adding to 1/2.",
    "Sum = 1000 · 1/2 = 500.")

add(A + "4", "Triangle ABC has angle A = 60° and angle B = 45°. The bisector of angle A meets BC at T with AT = 24. The area is a + b√c. Find a + b + c.", "291",
    "Angle C = 75°. In triangle ATC the angle at A is 30° and at C is 75°, so the angle at T is 75° too and AC = AT = 24.",
    "In triangle ABT the angles are 30°, 45°, 105°, so AB = 24 sin 105°/sin 45° = 12(√3 + 1).",
    "Area = (1/2) · 12(√3 + 1) · 24 · sin 60° = 72√3(√3 + 1) = 216 + 72√3.",
    "a + b + c = 216 + 72 + 3 = 291.")

add(A + "5", "An equilateral triangle sits inside the ellipse x² + 4y² = 4 with corners on it. One corner is (0, 1) and one altitude lies along the y-axis. Each side is √(m/n) in lowest terms. Find m + n.", "937",
    "The other corners are (±a, b) with a² = 4 − 4b², and the side is 2a.",
    "Distance from (0, 1) to (a, b) equals 2a: a² + (1 − b)² = 4a², so (1 − b)² = 3(4 − 4b²).",
    "13b² − 2b − 11 = 0, and b ≠ 1, so b = −11/13. Then a² = 4 − 4 · 121/169 = 192/169.",
    "Side² = 4a² = 768/169, so m + n = 937.")

add(A + "6", "A fair die is rolled four times. The chance that each roll is at least as large as the one before is m/n in lowest terms. Find m + n.", "79",
    "A non-decreasing list of 4 rolls is a choice of 4 values from 6 with repeats allowed: C(9, 4) = 126.",
    "Out of 6⁴ = 1296 outcomes the chance is 126/1296 = 7/72.",
    "m + n = 79.")

add(A + "7", "Triangle ABC has AB = 21, AC = 22, BC = 20. D on AB and E on AC make DE parallel to BC, and DE passes through the incentre. DE = m/n in lowest terms. Find m + n.", "923",
    "DE is BC shrunk by the factor (h − r)/h, where h is the height from A and r the inradius.",
    "With area K and semi-perimeter s = 63/2: r = K/s and h = 2K/BC, so r/h = BC/(2s) = 20/63.",
    "DE = 20 · 43/63 = 860/63, so m + n = 923.")

add(A + "8", "Call N a 7-10 double if its base-7 digits, read as a base-10 number, give 2N (for example 51 is 102 in base 7). Find the largest 7-10 double.", "315",
    "With base-7 digits d_k … d₀: Σ dᵢ10ⁱ = 2 Σ dᵢ7ⁱ, so Σ dᵢ(10ⁱ − 2 · 7ⁱ) = 0.",
    "The weights are −1, −4, 2, 314, …. With digits at most 6, a 4-digit number would need 314d₃ ≤ 6 + 24, impossible, so N has 3 base-7 digits: 2d₂ = 4d₁ + d₀.",
    "Largest: d₂ = 6 gives 4d₁ + d₀ = 12, and d₁ = 3, d₀ = 0 is biggest. That is 630 in base 7, which is 315.")

add(A + "9", "Triangle ABC has AB = 13, BC = 15, CA = 17. D, E, F are on AB, BC, CA with AD = p·AB, BE = q·BC, CF = r·CA, where p, q, r > 0, p + q + r = 2/3 and p² + q² + r² = 2/5. Area DEF over area ABC is m/n in lowest terms. Find m + n.", "61",
    "Triangle ADF is p(1 − r) of the whole area, BED is q(1 − p), CFE is r(1 − q).",
    "So the ratio is 1 − (p + q + r) + (pq + qr + rp).",
    "pq + qr + rp = ((2/3)² − 2/5)/2 = 1/45. Ratio 1 − 2/3 + 1/45 = 16/45.",
    "m + n = 61.")

add(A + "10", "S is the set of integer points (x, y, z) with 0 ≤ x ≤ 2, 0 ≤ y ≤ 3, 0 ≤ z ≤ 4. Two different points of S are chosen at random. The chance their midpoint is also in S is m/n in lowest terms. Find m + n.", "200",
    "The midpoint is a lattice point when each coordinate pair has matching parity.",
    "x has 2 even and 1 odd value: 4 + 1 = 5 matching ordered pairs. y: 4 + 4 = 8. z: 9 + 4 = 13. That is 520 ordered pairs, including the 60 where both points are the same.",
    "So 460 good ordered pairs out of 60 · 59 = 3540, which is 23/177.",
    "m + n = 200.")

add(A + "11", "Points in 5 rows and N columns are numbered left to right, row by row from the top. P₁, …, P₅ are chosen with Pᵢ in row i, numbered xᵢ. Renumbering column by column from the left, top to bottom, gives Pᵢ the number yᵢ. It turns out x₁ = y₂, x₂ = y₁, x₃ = y₄, x₄ = y₅, x₅ = y₃. Find the smallest N.", "149",
    "If Pᵢ is in column cᵢ, then xᵢ = (i − 1)N + cᵢ and yᵢ = 5(cᵢ − 1) + i.",
    "The first two equations give c₁ = 5c₂ − 3 and N = 24c₂ − 19. The other three give c₅ = 5c₃ − 2 − 4N, c₄ = 5c₅ − 3N and 124c₃ = 117N + 51.",
    "Putting N = 24c₂ − 19 into the last: 124 must divide 2808c₂ − 2172, which reduces to 5c₂ ≡ 4 (mod 31), so c₂ ≡ 7 (mod 31).",
    "c₂ = 7 gives N = 149, with columns 32, 7, 141, 88, 107 all fitting. So N = 149.")

add(A + "12", "A ball is inscribed in the tetrahedron with corners (6, 0, 0), (0, 4, 0), (0, 0, 2) and (0, 0, 0). Its radius is m/n in lowest terms. Find m + n.", "5",
    "Volume = (1/6) · 6 · 4 · 2 = 8.",
    "The three right-angled faces have areas 12, 6 and 4. The slanted face has area half of |(−6, 4, 0) × (−6, 0, 2)| = |(8, 12, 24)|/2 = 14. Total 36.",
    "r = 3V/(surface area) = 24/36 = 2/3, so m + n = 5.")

add(A + "13", "In a circle, the chord of a d° arc is 22 long, and the chord of a 2d° arc is 20 longer than the chord of a 3d° arc, with d < 120. The chord of the 3d° arc is −m + √n. Find m + n.", "174",
    "With t = d/2 and radius R, chords are 2R sin t, 2R sin 2t, 2R sin 3t.",
    "(sin 2t − sin 3t)/sin t = 2cos t − 3 + 4sin²t = 1 + 2c − 4c² with c = cos t. This equals 20/22, so 44c² − 22c − 1 = 0 and c = (11 + √165)/44.",
    "The 3d chord is 22 sin 3t/sin t = 22(4c² − 1). From the quadratic 4c² = 2c + 1/11, so it is 44c − 20 = −9 + √165.",
    "m + n = 9 + 165 = 174.")

add(A + "14", "A mail carrier serves 19 houses in a row. No two neighbouring houses get mail on the same day, and there are never three houses in a row with no mail. How many delivery patterns are possible?", "351",
    "Write a pattern as a string of 1s (mail) and 0s with no 11 and no 000.",
    "After a 1 comes 0 or 00 and then a 1 again, so a valid string of length n ends in …01 or …001 after a shorter valid string. Counting by endings gives f(n) = f(n − 2) + f(n − 3), with f(1) = 2, f(2) = 3, f(3) = 4.",
    "Running it: 5, 7, 9, 12, 16, 21, 28, 37, 49, 65, 86, 114, 151, 200, 265, 351 for n = 4 to 19.",
    "So 351 patterns.")

add(A + "15", "The numbers 1 to 8 are written at random on the faces of a regular octahedron, one per face. The chance that no two consecutive numbers (8 and 1 count as consecutive) are on faces sharing an edge is m/n in lowest terms. Find m + n.", "85",
    "Faces of the octahedron correspond to corners of a cube, with shared edges matching cube edges. So consecutive numbers must sit on cube corners that are not joined by an edge.",
    "Non-adjacent corners are either at the same parity (they form a complete set of 4 within each parity class) or opposite. So we need 8-cycles in two K₄'s joined by the 4 opposite-corner links.",
    "Cycles using 2 of the links: 6 choices of links times 2 · 2 paths through each K₄, so 24. Cycles using all 4 links: 3 matchings in one K₄ times 2 suitable ones in the other, so 6. Total 30.",
    "Each cycle gives 8 · 2 = 16 labellings: 480 out of 8! = 40320, chance 1/84. m + n = 85.")

add(B + "1", "N is the largest positive integer in which every pair of neighbouring digits forms a perfect square. Find N's first three digits.", "816",
    "The two-digit squares are 16, 25, 36, 49, 64, 81.",
    "Following the chains: 8 → 1 → 6 → 4 → 9 is the longest, giving 81649 (others like 3649 are shorter).",
    "The first three digits are 816.")

add(B + "2", "Each of 2001 students studies Spanish or French, some both. Between 80% and 85% study Spanish and between 30% and 40% study French. Let m and M be the smallest and largest possible numbers studying both. Find M − m.", "298",
    "Spanish: 1601 to 1700 students. French: 601 to 800.",
    "Both = Spanish + French − 2001.",
    "m = 1601 + 601 − 2001 = 201 and M = 1700 + 800 − 2001 = 499. M − m = 298.")

add(B + "3", "x₁ = 211, x₂ = 375, x₃ = 420, x₄ = 523 and xₙ = xₙ₋₁ − xₙ₋₂ + xₙ₋₃ − xₙ₋₄ for n ≥ 5. Find x₅₃₁ + x₇₅₃ + x₉₇₅.", "898",
    "Writing the rule for xₙ₊₁ and adding the rule for xₙ gives xₙ₊₁ = −xₙ₋₄. So the sequence repeats every 10 terms.",
    "531, 753, 975 leave remainders 1, 3, 5 on division by 10.",
    "x₅ = 523 − 420 + 375 − 211 = 267, so the sum is 211 + 420 + 267 = 898.")

add(B + "4", "R = (8, 6). P is on the line 8y = 15x and Q on 10y = 3x, with R the midpoint of PQ. PQ = m/n in lowest terms. Find m + n.", "67",
    "Write P = (8t, 15t) and Q = (10s, 3s). The midpoint gives 8t + 10s = 16 and 15t + 3s = 12.",
    "So t = 4/7 and s = 8/7: P = (32/7, 60/7), Q = (80/7, 24/7).",
    "PQ = √(48² + 36²)/7 = 60/7, so m + n = 67.")

add(B + "5", "A set has the triangle property if three of its elements are the sides of a non-flat triangle. Find the largest n for which every 10-element subset of {4, 5, …, n} has the triangle property.", "253",
    "A set with no such triple, sorted, has each element at least the sum of the two before it.",
    "The slowest-growing such 10-element set starting at 4 is 4, 5, 9, 14, 23, 37, 60, 97, 157, 254.",
    "So n = 254 allows a bad subset, while for n ≤ 253 none exists. The answer is 253.")

add(B + "6", "Square ABCD is inscribed in a circle. Square EFGH has E and F on side CD and G and H on the circle. The area ratio EFGH : ABCD is m/n in lowest terms with m < n. Find 10n + m.", "251",
    "Take the circle of radius 1, so ABCD has side √2 and CD is 1/√2 from the centre.",
    "EFGH (side x) sits outside CD, centred on it, so a corner is at (x/2, 1/√2 + x) from the centre: x²/4 + (1/√2 + x)² = 1.",
    "5x²/4 + √2x − 1/2 = 0 gives x = √2/5, so the area ratio is (2/25)/2 = 1/25.",
    "10n + m = 250 + 1 = 251.")

add(B + "7", "Right triangle PQR has PQ = 90, PR = 120, QR = 150 and incircle C₁. ST is drawn with S on PR and T on QR, perpendicular to PR and tangent to C₁; UV with U on PQ and V on QR, perpendicular to PQ and tangent to C₁. C₂ and C₃ are the incircles of RST and QUV. The distance between their centres is √(10n). Find n.", "725",
    "Put P = (0, 0), R = (120, 0), Q = (0, 90). C₁ has radius (90 + 120 − 150)/2 = 30 and centre (30, 30).",
    "ST is the line x = 60, giving triangle RST with legs 60 and 45 and hypotenuse 75: inradius 15, centre (75, 15).",
    "UV is the line y = 60, giving triangle QUV with legs 30 and 40 and hypotenuse 50: inradius 10, centre (10, 70).",
    "Distance² = 65² + 55² = 7250 = 10 · 725, so n = 725.")

add(B + "8", "A function has f(3x) = 3f(x) for all x > 0 and f(x) = 1 − |x − 2| for 1 ≤ x ≤ 3. Find the smallest x with f(x) = f(2001).", "429",
    "f(2001) = 3⁶ f(2001/729), and 2001/729 is between 1 and 3, giving f = 729 − |2001 − 1458| = 186.",
    "On [3ᵏ, 3ᵏ⁺¹], f is a tent with peak 3ᵏ at 2 · 3ᵏ. A value of 186 first appears when 3ᵏ ≥ 186, so k = 5.",
    "243 − |x − 486| = 186 gives x = 429 as the smaller solution.")

add(B + "9", "Each square of a 3 × 3 grid is coloured red or blue at random. The chance that there is no 2 × 2 all-red block is m/n in lowest terms. Find m + n.", "929",
    "Count grids with at least one red 2 × 2 block by inclusion and exclusion over the four blocks.",
    "One block: 4 · 2⁵ = 128. Two blocks: 4 side-by-side pairs with 2² each and 2 diagonal pairs with 2 each: 20. Three blocks: 4 · 2 = 8. All four: 1.",
    "128 − 20 + 8 − 1 = 95 bad grids, so 512 − 95 = 417 good ones.",
    "Chance 417/512, so m + n = 929.")

add(B + "10", "How many multiples of 1001 can be written as 10ʲ − 10ⁱ with 0 ≤ i < j ≤ 99?", "784",
    "10ʲ − 10ⁱ = 10ⁱ(10ᵏ − 1) with k = j − i. Since 1001 shares no factor with 10, we need 1001 | 10ᵏ − 1.",
    "10³ ≡ −1 (mod 1001), so 10⁶ ≡ 1 and k must be a multiple of 6.",
    "For k = 6t (t = 1 to 16) there are 100 − 6t choices of i: Σ (100 − 6t) = 1600 − 816 = 784.")

add(B + "11", "A team plays 6 matches, each a win, loss or tie with chance 1/3. The chance it ends with more wins than losses is m/n in lowest terms. Find m + n.", "341",
    "By symmetry, more wins and more losses are equally likely, so the answer is (1 − P(wins = losses))/2.",
    "Equal wins and losses k: 6!/(k! k! (6 − 2k)!) ways, which is 1, 30, 90, 20 for k = 0 to 3: 141 of 729.",
    "(1 − 141/729)/2 = 294/729 = 98/243, so m + n = 341.")

add(B + "12", "P₀ is a regular tetrahedron of volume 1. To get Pᵢ₊₁, on every face of Pᵢ glue an outward regular tetrahedron onto the triangle joining the face's edge midpoints. The volume of P₃ is m/n in lowest terms. Find m + n.", "101",
    "Each step replaces each face by 6 smaller faces, so Pᵢ has 4 · 6ⁱ faces, and the new tetrahedra at step i + 1 have volume (1/8)ⁱ⁺¹.",
    "Added volume at step i + 1: 4 · 6ⁱ/8ⁱ⁺¹, which is 1/2, 3/8, 9/32.",
    "V₃ = 1 + 1/2 + 3/8 + 9/32 = 69/32, so m + n = 101.")

add(B + "13", "Quadrilateral ABCD has angle BAD = angle ADC and angle ABD = angle BCD, with AB = 8, BD = 10 and BC = 6. CD = m/n in lowest terms. Find m + n.", "69",
    "Extend AB and DC to meet at E. The base angles at A and D are equal, so EA = ED.",
    "Angle EBD and angle ECB are the supplements of the two equal angles, and the angle at E is shared, so triangles EBD and ECB are similar with ratio BD/CB = 5/3.",
    "With EB = x: ED = 5x/3 and EC = 3x/5. Also ED = EA = 8 + x, so x = 12, ED = 20 and EC = 36/5.",
    "CD = 20 − 36/5 = 64/5, so m + n = 69.")

add(B + "14", "There are 2n complex numbers with z²⁸ − z⁸ − 1 = 0 and |z| = 1, at angles 0 ≤ θ₁ < θ₂ < ⋯ < θ₂ₙ < 360 degrees. Find θ₂ + θ₄ + ⋯ + θ₂ₙ.", "840",
    "Rewrite as z⁸(z²⁰ − 1) = 1. Taking sizes, |z²⁰ − 1| = 1 with |z²⁰| = 1, so z²⁰ is at 60° or −60°.",
    "If z²⁰ is at 60°, then z⁸ = 1/(z²⁰ − 1) is at −120°, and z⁴ = z²⁰/z¹⁶ is at 300°. Conversely that z⁴ works. The other case is the mirror image: z⁴ at 60°.",
    "So the 8 angles are 15, 75, 105, 165, 195, 255, 285, 345.",
    "The even-numbered ones add to 75 + 165 + 255 + 345 = 840.")

add(B + "15", "A cube of edge 8 has corner E with neighbours along edges toward F, H, C, and A is the opposite corner. I, J, K are on EF, EH, EC with EI = EJ = EK = 2. A tunnel is drilled whose walls are the planes through IJ, JK, KI parallel to EA. The surface area of the resulting solid is m + n√p. Find m + n + p.", "417",
    "Put E at the origin with edges along the axes, so A = (8, 8, 8). The tunnel is the part of the cube with 2x − y − z ≥ −2, 2y − x − z ≥ −2 and 2z − x − y ≥ −2.",
    "On each face through E the tunnel removes a triangle of area 2. On each face through A it removes a quadrilateral like (6, 6), (8, 7), (8, 8), (7, 8), also of area 2. The cube keeps 384 − 12 = 372.",
    "Each wall is a pentagon such as J, (6, 8, 6), (7, 8, 8), (6, 6, 8), K in the plane 2x − y − z = −2, with area 13√6. Three walls give 39√6.",
    "Total 372 + 39√6, so m + n + p = 372 + 39 + 6 = 417.")
