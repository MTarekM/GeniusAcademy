"""AIME 2002 I and II: our own restatements and worked solutions.

28 of 30 problems (I7 and II7 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2002-Q", "OFF-AIMEII-2002-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "A licence plate is three letters then three digits, all equally likely. The chance that the letters or the digits (or both) read the same backwards is m/n in lowest terms. Find m + n.", "59",
    "Three letters are a palindrome when the first matches the last: chance 1/26. For digits: 1/10.",
    "At least one: 1/26 + 1/10 − 1/260 = 35/260 = 7/52.",
    "m + n = 59.")

add(A + "2", "Twenty equal circles sit in a rectangle in three rows: 7 along the bottom, 6 in the middle nestled between them, 7 along the top. They touch each other and the sides of the rectangle. The long side over the short side is (√p − q)/2. Find p + q.", "154",
    "With radius 1 the long side is 14.",
    "Centres of touching circles in neighbouring rows form equilateral triangles of side 2, so rows are √3 apart. The short side is 2 + 2√3.",
    "Ratio 14/(2 + 2√3) = 7/(1 + √3) = 7(√3 − 1)/2 = (√147 − 7)/2.",
    "p + q = 147 + 7 = 154.")

add(A + "3", "Jane is 25 and Dick is older. In n years (n a positive whole number) both ages will be two-digit numbers, with Jane's age the digits of Dick's age reversed. How many pairs (d, n) are possible, where d is Dick's age now?", "25",
    "In n years Dick is 10b + a and Jane 10a + b with b > a, since Dick is older. Each such pair gives one (d, n).",
    "Jane will be over 25: 10a + b ≥ 26, so a ≥ 2, and a = 2 needs b ≥ 6.",
    "a = 2: b = 6 to 9 (4). a = 3 to 8: 6, 5, 4, 3, 2, 1 choices.",
    "Total 4 + 6 + 5 + 4 + 3 + 2 + 1 = 25.")

add(A + "4", "Let aₖ = 1/(k² + k). Whole numbers m < n have aₘ + aₘ₊₁ + ⋯ + aₙ₋₁ = 1/29. Find m + n.", "840",
    "aₖ = 1/k − 1/(k + 1), so the sum collapses to 1/m − 1/n.",
    "1/m − 1/n = 1/29 rearranges to (29 − m)(n + 29) = 29².",
    "Since n + 29 > 29, the only option is 29 − m = 1 and n + 29 = 841: m = 28, n = 812.",
    "m + n = 840.")

add(A + "5", "How many squares in the plane of a regular 12-gon have at least two of their corners at corners of the 12-gon?", "183",
    "Each of the C(12, 2) = 66 pairs of corners is a side of 2 squares and a diagonal of 1 square: 198 counts.",
    "No square has exactly three corners on the 12-gon, because three corners of a square fix its circumcircle, which is then the 12-gon's circle.",
    "Squares with all four corners on the 12-gon (there are 3) were counted 6 times each, once per pair of their corners.",
    "198 − 3 · 5 = 183.")

add(A + "6", "The system log₂₂₅ x + log₆₄ y = 4 and log_x 225 − log_y 64 = 1 has two solutions (x₁, y₁) and (x₂, y₂). Find log₃₀(x₁y₁x₂y₂).", "12",
    "Let a = log₂₂₅ x and b = log₆₄ y. Then a + b = 4 and 1/a − 1/b = 1, so b − a = ab.",
    "With b = 4 − a: a² − 6a + 4 = 0, so a₁ + a₂ = 6 and b₁ + b₂ = 2.",
    "x₁x₂y₁y₂ = 225⁶ · 64² = 15¹² · 2¹² = 30¹².",
    "So the answer is 12.")

add(A + "8", "Find the smallest k for which more than one non-decreasing sequence of positive integers with aₙ = aₙ₋₁ + aₙ₋₂ has a₉ = k.", "748",
    "Unrolling the rule: a₉ = 13a₁ + 21a₂ with 1 ≤ a₁ ≤ a₂.",
    "If (a₁, a₂) works, the only other ways to get the same k are (a₁ + 21t, a₂ − 13t). For t = 1 to keep a₁ ≤ a₂ we need a₂ ≥ a₁ + 34.",
    "Smallest: a₁ = 1, a₂ = 35, giving k = 13 + 735 = 748 (also from (22, 22)).")

add(A + "9", "Three people paint a long fence: one starts at picket 1 and paints every h-th picket, one starts at picket 2 and paints every t-th, one starts at picket 3 and paints every u-th. Call 100h + 10t + u paintable when every picket gets painted exactly once. Add up all paintable numbers.", "757",
    "h = 1 paints everything and h = 2 paints picket 3 twice, so h ≥ 3.",
    "h = 3: picket 5 can't be the third painter's (u = 2 would hit 7, already painted), so t = 3 and then u = 3. That gives 333.",
    "h = 4: picket 4 must be the second painter's, so t = 2 (all even pickets), and then u = 4 covers 3, 7, 11, …. That gives 424.",
    "h ≥ 5 forces t = 2 and then the odd pickets other than the first painter's can't be covered without a clash. So the sum is 333 + 424 = 757.")

add(A + "10", "Triangle ABC has a right angle at B, AB = 12 and AC = 37. AD bisects angle A with D on BC. E is on AB with AE = 3 and F on AC with AF = 10. EF meets AD at G. Find the whole number closest to the area of quadrilateral DCFG.", "148",
    "BC = 35. By the bisector ratio BD : DC = 12 : 37, so DC = 185/7 and area ADC = (1/2)(185/7)(12) = 1110/7.",
    "sin A = 35/37, so area AEF = (1/2)(3)(10)(35/37) = 525/37.",
    "AG bisects angle A in triangle AEF, so EG : GF = 3 : 10 and area AGF = (10/13)(525/37) = 5250/481.",
    "DCFG = 1110/7 − 5250/481 ≈ 147.66, which rounds to 148.")

add(A + "11", "ABCD and BCFG are faces of a cube with edge 12. Light leaves A, hits face BCFG at P, which is 7 from edge BG and 5 from edge BC, and keeps bouncing off faces. The path from A until it first reaches a corner has length m√n. Find m + n.", "230",
    "Reflect the cube instead of the beam: the light goes in a straight line through a grid of copies, in direction (12, 7, 5) from A.",
    "It reaches a corner when 12s, 7s and 5s are all multiples of 12, first at s = 12.",
    "Length 12 · √(144 + 49 + 25) = 12√218, so m + n = 230.")

add(A + "12", "F(z) = (z + i)/(z − i), z₀ = 1/137 + i, and zₙ = F(zₙ₋₁). Then z₂₀₀₂ = a + bi. Find a + b.", "275",
    "F(F(z)) works out to i(z + 1)/(z − 1), and applying F once more gives z back. So the sequence repeats every 3 steps.",
    "2002 leaves 1 on division by 3, so z₂₀₀₂ = F(z₀) = (1/137 + 2i)/(1/137) = 1 + 274i.",
    "a + b = 275.")

add(A + "13", "In triangle ABC the medians from A and C have lengths 18 and 27, and AB = 24. The median from C, extended, meets the circumcircle at F. The area of triangle AFB is m√n. Find m + n.", "63",
    "Put A = (0, 0), B = (24, 0), so the median from C goes to E = (12, 0). With C = (x, y): CE = 27 and the median from A gives x = 15/8, y = 27√55/8.",
    "Power of the point E: EC · EF = EA · EB = 144, so EF = 16/3.",
    "F is on the other side of AB, at height y · (16/3)/27 = 2√55/3.",
    "Area AFB = (1/2)(24)(2√55/3) = 8√55, so m + n = 63.")

add(A + "14", "A set S of distinct positive integers contains 1 and has 2002 as its largest element. For every x in S, the mean of the other elements is a whole number. Find the largest possible size of S.", "30",
    "With n elements and total T, n − 1 divides T − x for every x, so all elements leave the same remainder mod n − 1, namely that of 1.",
    "So n − 1 divides 2001 = 3 · 23 · 29, and the elements are among 1, 1 + (n − 1), …, 2002: only 2001/(n − 1) + 1 of them.",
    "Need 2001/(n − 1) + 1 ≥ n. n − 1 = 29 gives 70 ≥ 30, fine; n − 1 = 69 gives 30 < 70, too few.",
    "So at most 30 elements, and 1, 30, 59, … with 2002 included works.")

add(A + "15", "Polyhedron ABCDEFG has six faces: square ABCD with side 12; trapezoid ABFG with AB ∥ GF, GF = 6 and AG = BF = 8; triangle CDE with CE = DE = 14; and faces ADEG, BCEF, EFG. E is 12 above the square's plane. EG² = p − q√r. Find p + q + r.", "163",
    "Put A = (0, 0, 0), B = (12, 0, 0), C = (12, 12, 0), D = (0, 12, 0). E = (6, y, 12) with 36 + (12 − y)² + 144 = 196; with E over the square, y = 8.",
    "The trapezoid gives G = (3, g, h) and F = (9, g, h) with 9 + g² + h² = 64.",
    "ADEG is flat. The plane through A, D, E is 2x = z, so h = 6 and g² = 19, g = √19.",
    "EG² = 9 + (8 − √19)² + 36 = 128 − 16√19, so p + q + r = 163.")

add(B + "1", "x and y are three-digit numbers, y is x with its digits reversed, and z = |x − y|. How many different values can z take?", "9",
    "With x = 100a + 10b + c, z = 99|a − c|.",
    "Both a and c are 1 to 9 (y must also have three digits), so |a − c| is 0 to 8.",
    "That is 9 values.")

add(B + "2", "Three corners of a cube are (7, 12, 10), (8, 8, 1) and (11, 3, 9). Find the cube's surface area.", "294",
    "The three distances squared are 1 + 16 + 81, 16 + 81 + 1 and 9 + 25 + 64, all 98.",
    "Three corners all √98 apart must be ends of face diagonals, so the edge is √98/√2 = 7.",
    "Surface area 6 · 49 = 294.")

add(B + "3", "Positive integers a < b < c form a geometric sequence with log₆ a + log₆ b + log₆ c = 6, and b − a is a perfect square. Find a + b + c.", "111",
    "abc = b³ = 6⁶, so b = 36 and ac = 1296.",
    "a < 36 with 36 − a a square: a = 35, 32, 27, 20, 11. Only 27 divides 1296, giving c = 48.",
    "a + b + c = 27 + 36 + 48 = 111.")

add(B + "4", "Hexagonal tiles of side 1 are laid edge to edge in a closed hexagonal ring with n tiles along each side, outlining a garden. For n = 202 the garden's area inside the ring is m(√3/2). Find m mod 1000.", "803",
    "The ring with n tiles per side encloses a hexagon of tiles with n − 1 per side, which holds 3(n − 1)(n − 2) + 1 tiles.",
    "For n = 202 that is 3 · 201 · 200 + 1 = 120601 tiles.",
    "Each tile has area 3√3/2, so m = 3 · 120601 = 361803, which leaves 803.")

add(B + "5", "Add up all a = 2ⁿ3ᵐ (n, m ≥ 0) for which a⁶ does not divide 6ᵃ.", "42",
    "a⁶ = 2⁶ⁿ3⁶ᵐ divides 6ᵃ = 2ᵃ3ᵃ unless 6n > a or 6m > a.",
    "If n, m ≥ 1 then a ≥ 3 · 2ⁿ ≥ 6n and a ≥ 2 · 3ᵐ ≥ 6m, so it divides.",
    "m = 0: 6n > 2ⁿ for n = 1 to 4, giving 2, 4, 8, 16. n = 0: 6m > 3ᵐ for m = 1, 2, giving 3, 9.",
    "Sum 2 + 4 + 8 + 16 + 3 + 9 = 42.")

add(B + "6", "Find the whole number closest to 1000 Σ 1/(n² − 4) for n = 3 to 10000.", "521",
    "1/(n² − 4) = (1/4)(1/(n − 2) − 1/(n + 2)), so the sum collapses.",
    "It is (1/4)(1 + 1/2 + 1/3 + 1/4 − 1/9999 − 1/10000 − 1/10001 − 1/10002).",
    "That is about (1/4)(25/12 − 0.0004) = 0.52073, so 1000 times it rounds to 521.")

add(B + "8", "Find the smallest positive k for which ⌊2002/n⌋ = k has no whole-number solution n.", "49",
    "2002/40 = 50.05 and 2002/41 = 48.8, so 49 is skipped.",
    "Every k from 41 to 48 comes from n = 41 to 48 or 50, and for n ≥ 45 consecutive values of 2002/n are less than 1 apart, so every smaller k is hit.",
    "The answer is 49.")

add(B + "9", "Let n be the number of ways to pick two non-empty disjoint subsets of {1, …, 10} (an unordered pair). Find n mod 1000.", "501",
    "Ordered pairs: each element goes in the first set, the second set or neither: 3¹⁰ = 59049.",
    "Take away those with an empty first or second set: 2 · 2¹⁰ − 1 = 2047. That leaves 57002.",
    "Unordered: 28501, which leaves 501.")

add(B + "10", "The two smallest positive x for which sin of x degrees equals sin of x radians are mπ/(n − π) and pπ/(q + π). Find m + n + p + q.", "900",
    "x degrees is πx/180 radians. Equal sines need πx/180 = x + 2πk or πx/180 = π − x + 2πk.",
    "The second with k = 0: x = 180π/(180 + π) ≈ 3.09.",
    "The first with k = −1: x(1 − π/180) = 2π, so x = 360π/(180 − π) ≈ 6.40. Nothing smaller appears in between.",
    "m + n + p + q = 360 + 180 + 180 + 180 = 900.")

add(B + "11", "Two different infinite geometric series of real numbers both add to 1 and have the same second term. One has third term 1/8. The second term is (√m − n)/p. Find 100m + 10n + p.", "518",
    "A series with ratio r adding to 1 has first term 1 − r, second term r(1 − r) and third term r²(1 − r).",
    "r²(1 − r) = 1/8 gives (2r − 1)(4r² − 2r − 1) = 0. r = 1/2 can't be it: its partner with the same second term would also have r = 1/2.",
    "So r = (1 ± √5)/4. With r = (1 − √5)/4 the partner would need ratio 1 − r > 1, so r = (1 + √5)/4, whose partner has ratio (3 − √5)/4.",
    "The shared second term is r(1 − r) = (√5 − 1)/8.",
    "m = 5, n = 1, p = 8: 100m + 10n + p = 518.")

add(B + "12", "A player makes each shot with chance 0.4. Let aₙ be the fraction made after n shots. The chance that a₁₀ = 0.4 and aₙ ≤ 0.4 for n = 1 to 9 is pᵃqᵇr/sᶜ with p, q, r, s prime. Find (p + q + r + s)(a + b + c).", "660",
    "The limits on makes after n shots are 0, 0, 1, 1, 2, 2, 2, 3, 3 for n = 1 to 9, and exactly 4 after 10. So shot 10 is a make and 3 of the first 9 are.",
    "The three makes need positions at least 3, 5 and 8. Counting those: 9 ways with the last at 8, 14 with it at 9, so 23 sequences.",
    "Chance 23 · (2/5)⁴ · (3/5)⁶ = 2⁴ · 3⁶ · 23/5¹⁰.",
    "(2 + 3 + 23 + 5)(4 + 6 + 10) = 33 · 20 = 660.")

add(B + "13", "In triangle ABC, D is on BC with CD = 2 and DB = 5, E is on AC with CE = 1 and EA = 3, and AB = 8. AD and BE cross at P. Q and R are on AB with PQ ∥ CA and PR ∥ CB. Area PQR over area ABC is m/n in lowest terms. Find m + n.", "901",
    "Balance masses: A and C balance at E when 3·(mass A) = 1·(mass C); B and C balance at D when 5·(mass B) = 2·(mass C). Masses A 5, B 6, C 15 work, so P is (5A + 6B + 15C)/26.",
    "Triangle PQR is triangle CAB shrunk, with P in place of C. The scale is P's height over AB divided by C's, which is 15/26.",
    "Area ratio (15/26)² = 225/676, so m + n = 901.")

add(B + "14", "Triangle APM has a right angle at A and perimeter 152. A circle of radius 19 centred at O on AP touches AM and PM. OP = m/n in lowest terms. Find m + n.", "98",
    "The circle touches AM at A, so the two tangent lengths from M are equal: if it touches PM at T, MT = MA = a.",
    "Triangles PTO and PAM are similar with ratio 19/a, so PT = 19·PA/a and PO = PA − 19 = 19·PM/a = 19(PT + a)/a. These give PA = 38a²/(a² − 361).",
    "Perimeter: PA + PT + 2a = 152 becomes 38a/(a − 19) = 2(76 − a), that is (a − 38)² = 0. So a = 38 and PA = 152/3.",
    "OP = 152/3 − 19 = 95/3, so m + n = 98.")

add(B + "15", "Two circles meet at two points, one being (9, 6), and their radii multiply to 68. Both touch the x-axis and the line y = mx with m > 0. m = a√b/c in lowest form. Find a + b + c.", "282",
    "Both centres lie on the bisector of the angle between the lines. If the line makes angle θ with the axis and k = tan(θ/2), a circle of radius r has centre (r/k, r).",
    "Passing through (9, 6): (9 − r/k)² + (6 − r)² = r², that is r²/k² − (18/k + 12)r + 117 = 0.",
    "Its two roots are the radii, with product 117k² = 68, so k = 2√17/(3√13).",
    "m = tan θ = 2k/(1 − k²) = 234k/49 = 12√221/49, so a + b + c = 12 + 221 + 49 = 282.")
