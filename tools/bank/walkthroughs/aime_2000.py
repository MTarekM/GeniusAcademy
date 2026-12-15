"""AIME 2000 I and II: our own restatements and worked solutions.

27 of 30 problems (II1, II7 and II15 are missing from our source and stay as links).
Every answer matches the official key and was recomputed by code on 2026-12-15.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2000-Q", "OFF-AIMEII-2000-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "Find the smallest n such that however 10ⁿ is written as a product of two positive integers, at least one of them has a digit 0.", "8",
    "If one factor has both a 2 and a 5 in it, it ends in 0. So the only split to worry about is 2ⁿ × 5ⁿ.",
    "For n ≤ 7, neither 2ⁿ (up to 128) nor 5ⁿ (up to 78125) has a 0.",
    "5⁸ = 390625 has a 0, so n = 8.")

add(A + "2", "Integers 0 < v < u. A = (u, v); B is A reflected in y = x; C is B reflected in the y-axis; D is C reflected in the x-axis; E is D reflected in the y-axis. Pentagon ABCDE has area 451. Find u + v.", "21",
    "B = (v, u), C = (−v, u), D = (−v, −u), E = (v, −u).",
    "BCDE is a 2v by 2u rectangle (area 4uv), and triangle ABE has base 2u and height u − v (area u² − uv).",
    "u² + 3uv = u(u + 3v) = 451 = 11 · 41, so u = 11 and v = 10.",
    "u + v = 21.")

add(A + "3", "In (ax + b)²⁰⁰⁰ with a, b coprime positive integers, the coefficients of x² and x³ are equal. Find a + b.", "667",
    "The coefficients are C(2000, 2)a²b¹⁹⁹⁸ and C(2000, 3)a³b¹⁹⁹⁷.",
    "Equal means b · C(2000, 2) = a · C(2000, 3), so b = 1998a/3 = 666a.",
    "Coprime forces a = 1, b = 666, so a + b = 667.")

add(A + "4", "A rectangle with coprime whole-number sides is cut into nine squares: S1 in the bottom-left corner; S2 in the bottom-right corner, beside S1 and lower than it; S3 in the top-right corner, sitting on S2; S4 in the top-left corner, sitting on S1. Along the top between S4 and S3 is S5. Under S5 are S6 (on S1, beside S4) and S7 (beside S3). Under S7 are S8 (on S1's top right corner) and S9 (on S2, beside S1 and S3). Find the rectangle's perimeter.", "260",
    "Let S8 have side a and S9 side b. Then S7 = a + b, S6 = S7 + S8 = 2a + b, S5 = S6 + S7 = 3a + 2b and S4 = S5 + S6 = 5a + 3b.",
    "S3's left side is lined by S9, S7, S5: S3 = 4a + 4b. S2's top is S9 plus S3: S2 = 4a + 5b. S1's top is S4, S6, S8: S1 = 8a + 4b.",
    "Left height S1 + S4 equals right height S2 + S3: 13a + 7b = 8a + 9b, so 5a = 2b. Coprime sides give a = 2, b = 5.",
    "The rectangle is (S1 + S2) by (S1 + S4) = 69 by 61, perimeter 260.")

add(A + "5", "Two boxes hold 25 marbles in all, each with both black and white ones. One marble is drawn from each. The chance both are black is 27/50, and the chance both are white is m/n in lowest terms. Find m + n.", "26",
    "With box sizes a + b = 25 and black counts x, y: xy/(ab) = 27/50, so 50 divides ab. That means ab = 100 (5 and 20) or 150 (10 and 15).",
    "Sizes 10 and 15: xy = 81, so 9 and 9 black, whites 1 and 6: chance 6/150 = 1/25.",
    "Sizes 5 and 20: xy = 54 with x < 5, so 3 and 18, whites 2 and 2: chance 4/100 = 1/25.",
    "Either way 1/25, so m + n = 26.")

add(A + "6", "How many integer pairs 0 < x < y < 10⁶ have their arithmetic mean exactly 2 more than their geometric mean?", "997",
    "(x + y)/2 − √(xy) = 2 means (√y − √x)² = 4, so √y = √x + 2.",
    "Then y = x + 4√x + 4, so √x is rational, hence a whole number k, and y = (k + 2)².",
    "(k + 2)² < 10⁶ means k + 2 ≤ 999, so k = 1 to 997: 997 pairs.")

add(A + "7", "Positive x, y, z have xyz = 1, x + 1/z = 5 and y + 1/x = 29. Then z + 1/y = m/n in lowest terms. Find m + n.", "5",
    "1/z = xy, so x(1 + y) = 5. With y = 29 − 1/x: 30x − 1 = 5, so x = 1/5 and y = 24.",
    "z = 1/(xy) = 5/24, and z + 1/y = 5/24 + 1/24 = 1/4.",
    "m + n = 5.")

add(A + "8", "A sealed cone 12 tall with base radius 5 holds liquid 9 deep when point down. Held point up, the liquid is m − n∛p deep. Find m + n + p.", "52",
    "Point down, the liquid is a similar cone at scale 3/4, so it fills 27/64 of the volume.",
    "Point up, the air at the top is a cone holding 37/64 of the volume, so its height is 12 ∛(37/64) = 3∛37.",
    "Liquid depth 12 − 3∛37, so m + n + p = 52.")

add(A + "9", "The system log(2000xy) − log x · log y = 4, log(2yz) − log y · log z = 1, log(zx) − log z · log x = 0 (base 10) has two solutions. Find y₁ + y₂.", "25",
    "With a, b, c the logs of x, y, z, the equations become (1 − a)(1 − b) = log 2, (1 − b)(1 − c) = log 2, (1 − a)(1 − c) = 1.",
    "The first two give a = c, then (1 − a)² = 1, so 1 − a = ±1.",
    "1 − b = ±log 2, so log y = 1 ∓ log 2: y = 5 or y = 20.",
    "y₁ + y₂ = 25.")

add(A + "10", "Numbers x₁, …, x₁₀₀ are such that each xₖ is k less than the sum of the other 99. x₅₀ = m/n in lowest terms. Find m + n.", "173",
    "With total T: xₖ = T − xₖ − k, so xₖ = (T − k)/2.",
    "Adding all: T = (100T − 5050)/2, so T = 5050/98 = 2525/49.",
    "x₅₀ = (2525/49 − 50)/2 = 75/98, so m + n = 173.")

add(A + "11", "S is the sum of all a/b where a and b are coprime positive divisors of 1000. Find ⌊S/10⌋.", "248",
    "Coprime divisors of 2³5³ can't share a 2 or a 5, so a/b runs over 2ⁱ5ʲ with i, j from −3 to 3, each exactly once.",
    "S = (2⁻³ + ⋯ + 2³)(5⁻³ + ⋯ + 5³) = (127/8)(19531/125) = 2480.437.",
    "⌊S/10⌋ = 248.")

add(A + "12", "f(x) = f(398 − x) = f(2158 − x) = f(3214 − x) for all real x. What is the most different values the list f(0), f(1), …, f(999) can contain?", "177",
    "Combining the mirror rules: f(x) = f(x − 1760) and f(x) = f(x − 1056), so f repeats every gcd(1760, 1056) = 352.",
    "Together with f(x) = f(398 − x), values within one period pair up as x and 46 − x (mod 352). The only unpaired ones are 23 and 199.",
    "That gives (352 − 2)/2 + 2 = 177 classes, all appearing between 0 and 999, and a function can take a different value on each.")

add(A + "13", "A fire truck at the crossing of two perpendicular highways drives 50 mph on the highways and 14 mph across the prairie. The region it can reach in 6 minutes has area m/n in lowest terms. Find m + n.", "731",
    "In 0.1 hours it can go 5 miles along a highway, or 1.4 miles straight across the prairie.",
    "Leaving the highway partway gives circles shrinking toward (5, 0). Their outer edge is the line through (5, 0) tangent to the 1.4-mile circle, with slope −7/24 (sin of its angle is 14/50).",
    "In one quadrant the region is the kite (0, 0), (5, 0), (35/31, 35/31), (0, 5), where the two tangent lines meet, with area 175/31.",
    "Four quadrants: 700/31, so m + n = 731.")

add(A + "14", "Triangle ABC has angle B = angle C. P on AC and Q on AB satisfy AP = PQ = QB = BC. Angle ACB is r times angle APQ. Find ⌊1000r⌋.", "571",
    "Let angle A = x and PQ = 1. Triangle APQ is isosceles with apex P, so AQ = 2cos x and AB = 2cos x + 1.",
    "BC = 2·AB·sin(x/2) = 1 gives 4sin(x/2)cos x + 2sin(x/2) = 1, which simplifies to 2sin(3x/2) = 1.",
    "So x = 20° (the other solution makes AQ negative). Then angle C = 80° and angle APQ = 140°.",
    "r = 4/7 and 1000r = 571.4…, so the answer is 571.")

add(A + "15", "A stack of 2000 cards is dealt like this: put the top card on the table, move the next card to the bottom, and repeat, always placing new cards to the right. The cards on the table end up reading 1, 2, …, 2000. How many cards were above card 1999 at the start?", "927",
    "Number the starting positions 1 to 2000 from the top. The k-th card dealt is labelled k, so we want the position dealt 1999th.",
    "Each pass deals every other card: the stack shrinks 2000, 1000, 500, 250, 125, …. Following the passes, when four cards are left they are the ones from positions 416, 928, 1440, 1952, in that order, with a deal next.",
    "Deal 416, move 928; deal 1440, move 1952; deal 928 (the 1999th); deal 1952 last.",
    "So card 1999 started at position 928, with 927 cards above it.")

add(B + "2", "How many lattice points lie on x² − y² = 2000²?", "98",
    "(x − y)(x + y) = 2⁸5⁶, and both factors have the same parity, so both are even: 2d and 2e with de = 2⁶5⁶.",
    "Positive (d, e) pairs: 7 · 7 = 49. Negative pairs give 49 more.",
    "98 lattice points.")

add(B + "3", "A deck has four each of 1 to 10. A matching pair is removed. Then two random cards are drawn. The chance they match is m/n in lowest terms. Find m + n.", "758",
    "38 cards remain: nine numbers with four cards (6 pairs each) and one with two (1 pair). That is 55 matching pairs.",
    "Out of C(38, 2) = 703 pairs, the chance is 55/703.",
    "m + n = 758.")

add(B + "4", "Find the smallest positive integer with exactly six odd divisors and twelve even divisors.", "180",
    "Write n = 2ᵏ · m with m odd. Odd divisors: d(m) = 6. Even divisors: k · d(m) = 12, so k = 2.",
    "The smallest odd m with 6 divisors is 3² · 5 = 45.",
    "n = 4 · 45 = 180.")

add(B + "5", "With eight different rings, let n be the number of ways to wear five of them on the four fingers (not the thumb), where order on each finger matters and fingers may be empty. Find the first three non-zero digits of n.", "376",
    "Choose the 5 rings: C(8, 5) = 56. Put them in a line: 5! = 120.",
    "Cut the line into 4 finger groups (some empty): C(8, 3) = 56.",
    "n = 56 · 120 · 56 = 376320, starting 376.")

add(B + "6", "One base of a trapezoid is 100 longer than the other. The segment joining the legs' midpoints splits the area 2 : 3. Let x be the length of the segment parallel to the bases that splits the area in half. Find ⌊x²/100⌋.", "181",
    "Bases b and b + 100, midline b + 50. Both parts have the same height, so (2b + 50) : (2b + 150) = 2 : 3, giving b = 75.",
    "A parallel segment that halves the area has x² equal to the average of the squares of the bases: x² = (75² + 175²)/2 = 18125.",
    "x²/100 = 181.25, so the answer is 181.")

add(B + "8", "Trapezoid ABCD has leg BC perpendicular to bases AB and CD, and its diagonals are perpendicular. AB = √11 and AD = √1001. Find BC².", "110",
    "Put B = (0, 0), A = (√11, 0), C = (0, h), D = (d, h).",
    "AC ⟂ BD gives −√11 d + h² = 0, so d = h²/√11.",
    "AD² = (d − √11)² + h² = 1001. With t = h²: (t − 11)²/11 + t = 1001, so t² − 11t − 10890 = 0.",
    "t = (11 + 209)/2 = 110.")

add(B + "9", "A complex z has z + 1/z = 2cos 3°. Find the smallest integer greater than z²⁰⁰⁰ + 1/z²⁰⁰⁰.", "0",
    "z = cos 3° ± i sin 3°, so z²⁰⁰⁰ + 1/z²⁰⁰⁰ = 2cos 6000°.",
    "6000° = 16 · 360° + 240°, and 2cos 240° = −1.",
    "The smallest integer greater than −1 is 0.")

add(B + "10", "A circle is inscribed in quadrilateral ABCD, touching AB at P and CD at Q, with AP = 19, PB = 26, CQ = 37, QD = 23. Find the square of the radius.", "647",
    "The tangent lengths from A, B, C, D are 19, 26, 37, 23, and the half-angles at the corners have tangents r/19, r/26, r/37, r/23, adding to 180°.",
    "So arctan(r/19) + arctan(r/26) = 180° − (arctan(r/37) + arctan(r/23)). Taking tangents: 45r/(494 − r²) = −60r/(851 − r²).",
    "45(851 − r²) = −60(494 − r²) gives 105r² = 67935, so r² = 647.")

add(B + "11", "An isosceles trapezoid ABCD has integer corners with A = (20, 100) and D = (21, 107), no horizontal or vertical side, and AB ∥ CD as the only parallel sides. Add up the absolute values of all possible slopes of AB, as m/n in lowest terms. Find m + n.", "131",
    "Shift A to the origin, so D = (1, 7). Reflecting D in line AB gives a point D′ that must be a lattice point (it fixes where C goes), with |D′| = √50.",
    "Line AB points along D + D′. The lattice points at distance √50 other than D and −D (which give a degenerate shape) are (7, 1), (−7, −1), (5, 5), (−5, −5), (7, −1), (−7, 1), (5, −5), (−5, 5), (1, −7), (−1, 7).",
    "The last two give a horizontal or vertical AB. The rest give slopes 1, −1, 2, −1/2, 3/4, −4/3, 1/3, −3.",
    "Absolute values add to 119/12, so m + n = 131.")

add(B + "12", "A, B, C are on a sphere of radius 20 centred at O, with AB = 13, BC = 14, CA = 15. The distance from O to plane ABC is m√n/k. Find m + n + k.", "118",
    "The 13-14-15 triangle has area 84 and circumradius 13 · 14 · 15/(4 · 84) = 65/8.",
    "Distance² = 400 − 4225/64 = 21375/64, so the distance is 15√95/8.",
    "m + n + k = 15 + 95 + 8 = 118.")

add(B + "13", "2000x⁶ + 100x⁵ + 10x³ + x − 2 = 0 has two real roots, one of which is (m + √n)/r with m, r coprime and r > 0. Find m + n + r.", "200",
    "Group: 2(1000x⁶ − 1) + x(100x⁴ + 10x² + 1). Since 1000x⁶ − 1 = (10x² − 1)(100x⁴ + 10x² + 1), the polynomial is (100x⁴ + 10x² + 1)(20x² + x − 2).",
    "The first factor is always positive, so the real roots solve 20x² + x − 2 = 0: x = (−1 ± √161)/40.",
    "m + n + r = −1 + 161 + 40 = 200.")

add(B + "14", "Every positive k has a factorial-base expansion k = 1!f₁ + 2!f₂ + ⋯ + m!fₘ with 0 ≤ fᵢ ≤ i and fₘ > 0. Let (f₁, …, fⱼ) be the expansion of 16! − 32! + 48! − 64! + ⋯ + 1968! − 1984! + 2000!. Find f₁ − f₂ + f₃ − ⋯ + (−1)ʲ⁺¹fⱼ.", "495",
    "Regroup as 16! + (48! − 32!) + (80! − 64!) + ⋯ + (2000! − 1984!).",
    "(a + 16)! − a! = Σ i · i! for i = a to a + 15, so each bracket sets fᵢ = i for those 16 places. There are 62 brackets (a = 32, 64, …, 1984), and 16! adds f₁₆ = 1.",
    "In each bracket the alternating sum pairs as −a + (a + 1) = 1, eight times: 8. So 62 · 8 = 496.",
    "f₁₆ = 1 sits in an even place and counts −1. Total 495.")
