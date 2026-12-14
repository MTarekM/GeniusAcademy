"""Genius Academy step-by-step solutions for AIME 2025 I and II.

The statements belong to the MAA and stay linked (AoPS wiki); these walkthroughs are written by
Genius Academy in its own words. Every final answer matches the official answer key, and the
key computations were re-checked by code (brute force, exact arithmetic or numerics) on 2026-12-14.
"""

W = {}


def w(rid, answer, *steps):
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
w("OFF-AIMEI-2025-Q1", "70",
  "In base b, 17 means b + 7 and 97 means 9b + 7.",
  "Write 9b + 7 = 9(b + 7) − 56. So b + 7 divides 9b + 7 exactly when b + 7 divides 56.",
  "Since b > 9, b + 7 > 16. The divisors of 56 above 16 are 28 and 56, giving b = 21 and b = 49.",
  "The sum is 21 + 49 = 70.")
w("OFF-AIMEI-2025-Q2", "588",
  "Side AB is split 4 + 16 + 8 = 28 and side AC is split 13 + 52 + 26 = 91, so AD/AB = AF/AC = 1/7 and AE/AB = AG/AC = 5/7.",
  "Triangles sharing angle A have areas in the ratio of the products of their sides: [ADF] = (1/7)(1/7)[ABC] = [ABC]/49 and [AEG] = (5/7)(5/7)[ABC] = 25[ABC]/49.",
  "DEGF is triangle AEG with triangle ADF removed, so [DEGF] = 24[ABC]/49 = 288, giving [ABC] = 588.",
  "Place A at the origin with AB on the x-axis and use the shoelace formula for AFNBCEM. Because F is the midpoint of DM and E is the midpoint of GN, the terms for M and N cancel exactly against what the heptagon leaves out, and the heptagon's area comes out equal to [ABC] for every shape of the triangle (checked for several shapes).",
  "So the heptagon's area is 588.")
w("OFF-AIMEI-2025-Q3", "16",
  "Let the numbers choosing chocolate, vanilla and strawberry be c > v > s ≥ 1 with c + v + s = 9.",
  "The only triples are (6, 2, 1), (5, 3, 1) and (4, 3, 2).",
  "Assign flavours to the 9 named players: 9!/(6!2!1!) = 252, 9!/(5!3!1!) = 504 and 9!/(4!3!2!) = 1260.",
  "N = 252 + 504 + 1260 = 2016, so N mod 1000 = 16.")
w("OFF-AIMEI-2025-Q4", "117",
  "Factor: 12x² − xy − 6y² = (3x + 2y)(4x − 3y).",
  "If 3x + 2y = 0, then (x, y) = (2t, −3t). We need |3t| ≤ 100, so t runs from −33 to 33: 67 pairs.",
  "If 4x − 3y = 0, then (x, y) = (3t, 4t). We need |4t| ≤ 100, so t runs from −25 to 25: 51 pairs.",
  "The pair (0, 0) is counted twice, so the total is 67 + 51 − 1 = 117.")
w("OFF-AIMEI-2025-Q5", "279",
  "Divisible by 22 means even (last digit even) and divisible by 11.",
  "Divisibility by 11: the digits in odd positions and in even positions have sums that differ by a multiple of 11. The two sums add to 36 and can differ by at most 16, so both equal 18.",
  "There are 8 ways to choose which four digits sum to 18 and go in the even positions, and each such set contains exactly two even digits.",
  "Fill the odd positions in 4! = 24 ways. For the even positions, the last place takes one of the 2 even digits and the other three go in 3! = 6 ways: 12 ways.",
  "N = 8 × 24 × 12 = 2304, and N − 2025 = 279.")
w("OFF-AIMEI-2025-Q6", "504",
  "A circle of radius 3 touches both parallel sides, so the height is 6.",
  "Area = (r + s)/2 × 6 = 72, so r + s = 24.",
  "A quadrilateral with an inscribed circle has equal sums of opposite sides, so the two equal legs add to 24: each leg is 12.",
  "Each leg spans height 6 and horizontal distance |r − s|/2, so (r − s)²/4 = 12² − 6² = 108 and (r − s)² = 432.",
  "r² + s² = ((r + s)² + (r − s)²)/2 = (576 + 432)/2 = 504.")
w("OFF-AIMEI-2025-Q7", "821",
  "The last word is the one whose first letter is largest. G can be in it as the first or the second letter.",
  "G first: G must pair with one of H, I, J, K, L (probability 5/11), and the other four of those letters must each pair with one of A–F. Out of the 945 pairings of the remaining 10 letters, 6 × 5 × 4 × 3 = 360 do this, so this case has probability (5/11)(8/21) = 40/231.",
  "G second: G pairs with a smaller letter X, and no word may start after X. That forces X = F (with a smaller X, too many large letters would need smaller partners). G–F has probability 1/11, and then H–L must each pair with A–E: 5! = 120 of 945 pairings. Probability (1/11)(8/63) = 8/693.",
  "Total: 40/231 + 8/693 = 128/693, already in lowest terms, so m + n = 821.")
w("OFF-AIMEI-2025-Q8", "77",
  "The first condition is the circle with centre (25, 20) and radius 5.",
  "The second says z is the same distance from (4 + k, 0) and (k, 3), so z lies on the perpendicular bisector of that segment: the line −4x + 3y + 4k + 7/2 = 0.",
  "Exactly one solution means the line is tangent to the circle: |−100 + 60 + 4k + 7/2| / 5 = 5, so |4k − 73/2| = 25.",
  "So k = 123/8 or k = 23/8, with sum 146/8 = 73/4. Then m + n = 77.")
w("OFF-AIMEI-2025-Q9", "62",
  "A point P lies on both curves exactly when P and P turned back by 60° both lie on y = x² − 4.",
  "Turning (x, x² − 4) by −60° and substituting into the parabola gives 3x⁴ + 2√3x³ − 25x² − 6√3x + 40 = 0.",
  "This factors as (3x² − √3x − 10)(x² + √3x − 4) = 0.",
  "The fourth-quadrant point comes from x² + √3x − 4 = 0 with x > 0: x = (√19 − √3)/2. There x² − 4 = −√3x, so y = −√3(√19 − √3)/2 = (3 − √57)/2.",
  "So a + b + c = 3 + 57 + 2 = 62.")
w("OFF-AIMEI-2025-Q10", "81",
  "Fill the first 3 × 3 block with 1–9 in any order: 9! ways.",
  "Next decide which three digits go in each row of the second block (each row must avoid the digits already in its row); the third block's row sets are then forced. Counting the cases (2 where the row sets shift whole, 54 mixed ones) gives 56 choices.",
  "Within each of the 6 rows of blocks 2 and 3, the three chosen digits can be ordered in 3! ways: 6⁶.",
  "Total = 9! × 56 × 6⁶ = 2¹⁶ · 3¹⁰ · 5 · 7².",
  "So 2·16 + 3·10 + 5·1 + 7·2 = 81.")
w("OFF-AIMEI-2025-Q11", "259",
  "Since x = 34y² and f only takes values in [−1, 1], intersections have 0 ≤ x ≤ 34.",
  "On a rising piece, f(x) = x − 4k for x in [4k − 1, 4k + 1): substituting x = 34y² gives 34y² − y − 4k = 0, whose two roots add to 1/34.",
  "On a falling piece, f(x) = 4k + 2 − x for x in [4k + 1, 4k + 3): this gives 34y² + y − (4k + 2) = 0, whose roots add to −1/34.",
  "Check k = 0 to 8 and keep only roots whose x lies in the right piece. Almost all pairs cancel; what is left is (1 + 5√185)/68.",
  "So a + b + c + d = 1 + 5 + 185 + 68 = 259.")
w("OFF-AIMEI-2025-Q12", "510",
  "Rewrite the inequalities: x − yz < y − zx is (x − y)(1 + z) < 0, and y − zx < z − xy is (y − z)(1 + x) < 0.",
  "The only bounded region is x > −1, z > −1 with x < y < z on the plane x + y + z = 75.",
  "Its corners are where the boundaries meet: (−1, −1, 77), (−1, 38, 38) and (25, 25, 25).",
  "Edge vectors (0, 39, −39) and (26, 26, −52) have cross product (−1014, −1014, −1014), of length 1014√3, so the area is 507√3.",
  "a + b = 507 + 3 = 510.")
w("OFF-AIMEI-2025-Q13", "204",
  "For chords in general position, regions = 1 + (number of chords) + (number of crossing points inside).",
  "The two diameters cross once. A new chord joining adjacent quadrants (probability 2/3) crosses one diameter, and one joining opposite quadrants (1/3) crosses both: on average 4/3 crossings, so 25 × 4/3 = 100/3.",
  "Two new chords cross with probability 17/36 (casework on which quadrants their endpoints use). There are 300 pairs: 300 × 17/36 = 425/3.",
  "Expected regions = 1 + 27 + 1 + 100/3 + 425/3 = 204.")
w("OFF-AIMEI-2025-Q14", "60",
  "Triangle ABC has AB = 2·BC and angle B = 60°, so it is a 30-60-90 triangle with a right angle at C and AC = 7√3. In the same way triangle AED has a right angle at D and AD = 13√3.",
  "Putting the pentagon in coordinates gives BE = 38, so BX + EX ≥ 38 for every X.",
  "For AX + CX + DX, the minimum is at the Fermat point of triangle ACD. With sides 7√3, 13√3 and 24 and area 78√3, its value squared is (147 + 507 + 576)/2 + 2√3 · 78√3 = 1083, so the minimum is 19√3.",
  "The Fermat point of ACD lies on segment BE, so both minima happen at the same point and f has least value 38 + 19√3 (confirmed numerically).",
  "m + n + p = 38 + 19 + 3 = 60.")
w("OFF-AIMEI-2025-Q15", "735",
  "Work with cubes modulo 3⁷ = 2187 and sort a, b, c by how many factors of 3 they contain.",
  "A number not divisible by 3 has a cube that is not divisible by 3; a number with exactly one factor 3 has a cube with exactly three factors 3, and so on. A sum of three cubes can only reach 3⁷ when the low powers of 3 cancel, which limits the cases.",
  "Count each case with the structure of cubes modulo powers of 3 (cubes of units modulo 3ᵏ form a subgroup of index 3).",
  "Adding the cases gives N = 885735 (also confirmed by counting all triples by computer), so N mod 1000 = 735.")

# ------------------------------------------------------------------ AIME II
w("OFF-AIMEII-2025-Q1", "468",
  "Put the line on a number line with A = 0. Then C = 26, E = 57, F = 73, D = 73 − 33 = 40 and B = 40 − 22 = 18.",
  "Triangle CDG has sides CD = 14, CG = 40 and DG = 30. Heron's formula with s = 42 gives area √(42 · 28 · 12 · 2) = 168.",
  "So the height of G above the line is 2 × 168/14 = 24.",
  "BE = 57 − 18 = 39, so the area of BGE is 39 × 24/2 = 468.")
w("OFF-AIMEII-2025-Q2", "49",
  "Work modulo n + 2, where n ≡ −2.",
  "3(n + 3)(n² + 9) ≡ 3 · 1 · 13 = 39, so n + 2 must divide 39.",
  "With n ≥ 1, n + 2 is 3, 13 or 39, so n = 1, 11 or 37.",
  "The sum is 49.")
w("OFF-AIMEII-2025-Q3", "82",
  "Split the 12 edges into the 4 inside edges (each shared by two squares) and the 8 outside edges (each square has 2).",
  "Fix the colours of the inside edges. A square whose two inside edges hold j red edges needs 2 − j red among its 2 outside edges: 1 way if j = 0 or 2, and 2 ways if j = 1.",
  "So each inside colouring contributes 2^(number of squares with exactly one red inside edge).",
  "The 4 inside edges form a ring around the centre, and each square touches two neighbours on the ring. Summing over the 16 inside colourings gives 82 (also checked over all 4096 colourings).")
w("OFF-AIMEII-2025-Q4", "106",
  "Each factor is (k² − 1)·log_k 5 divided by (k² − 4)·log_(k+1) 5.",
  "Split it as [(k − 1)/(k − 2)] · [(k + 1)/(k + 2)] · [ln(k + 1)/ln k].",
  "From k = 4 to 63 the three parts telescope: (k − 1)/(k − 2) gives 62/2 = 31, (k + 1)/(k + 2) gives 5/65 = 1/13, and the logs give ln 64/ln 4 = 3.",
  "The product is 31 · 3/13 = 93/13, so m + n = 106.")
w("OFF-AIMEII-2025-Q5", "336",
  "The circle through the midpoints D, E, F is the nine-point circle, so G, H, J are the feet of the altitudes from A, B, C.",
  "Triangle DEF has the same angles as ABC (D 84°, E 60°, F 36°), so arc DE = 2 × 36° = 72°.",
  "Using inscribed angles at the midpoints and the altitude feet, arc HJ = 24° and arc FG = 72°.",
  "The total is 72 + 2 · 24 + 3 · 72 = 336. (Arc sizes confirmed with coordinates.)")
w("OFF-AIMEII-2025-Q6", "293",
  "Put the centre of ω₂ at the origin with B = (15, 0). Then A = (9, 0), C = (−15, 0), and D = (9, 12) is on ω₂ with AD ⊥ BC.",
  "The rectangle has sides parallel to the axes, centre A, half-width w and half-height h with w² + h² = 36. From the closeness conditions, GH is the left side x = 9 − w and FG is the top side y = h.",
  "[DGF] = ½ · 2w · (12 − h) = w(12 − h) and [CHG] = ½ · 2h · (24 − w) = h(24 − w).",
  "Setting them equal gives 12w = 24h, so w = 2h. Then 5h² = 36.",
  "Area = 4wh = 8h² = 288/5, so m + n = 293.")
w("OFF-AIMEII-2025-Q7", "237",
  "2025 = 3⁴ · 5², so A has 15 divisors and there are 2¹⁵ subsets.",
  "The LCM is 2025 exactly when B contains a multiple of 3⁴ and a multiple of 5².",
  "Inclusion-exclusion: 3 divisors are multiples of 81 and 5 are multiples of 25, so the good count is 2¹⁵ − 2¹² − 2¹⁰ + 2⁸ = 27904. These are all nonempty.",
  "The probability is 27904/32768 = 109/128, so m + n = 237.")
w("OFF-AIMEII-2025-Q8", "610",
  "Greedy takes as many 25s as possible, then 10s, then 1s.",
  "Greedy loses exactly when N ≥ 25 and N mod 25 has last digit 5–9 (remainders 5–9 or 15–19): giving back one 25 and using 10s saves coins, for example 30 = 10 + 10 + 10 beats 25 + 1 + 1 + 1 + 1 + 1.",
  "Each remainder appears 40 times from 1 to 1000, once below 25, so 10 × 39 = 390 values of N fail.",
  "Greedy succeeds for 1000 − 390 = 610 values (checked against an exact minimum-coin computation).")
w("OFF-AIMEII-2025-Q9", "149",
  "sin(7π sin 5x) = 0 means 7 sin 5x is an integer m, with −7 ≤ m ≤ 7.",
  "As x runs over (0, 2π), 5x runs over 5 full turns. For each m with 0 < |m| < 7, sin 5x = m/7 has 10 solutions: 12 × 10 = 120.",
  "m = 0 gives 5x = π, 2π, ..., 9π: 9 solutions. m = ±7 gives sin 5x = ±1: 5 each, 10 in all. So n = 139.",
  "The graph touches the axis without crossing exactly where the inside function peaks, that is sin 5x = ±1: t = 10.",
  "n + t = 149.")
w("OFF-AIMEII-2025-Q10", "907",
  "The condition says no three chosen chairs are consecutive.",
  "Count 8-chair subsets of 16 with no three in a row: think of 8 empty chairs making 9 gaps, each holding 0, 1 or 2 chosen chairs with total 8.",
  "Counting with i gaps holding 2 and 8 − 2i gaps holding 1: Σ C(9, i)·C(9 − i, 8 − 2i) = 2907.",
  "N mod 1000 = 907.")
w("OFF-AIMEII-2025-Q11", "113",
  "All 12 segments have the same length, so they all join vertices k steps apart for one k from 1 to 12.",
  "For a given k, chords of step k split the vertices into gcd(k, 24) cycles of length 24/gcd(k, 24). Each even cycle can be matched in 2 ways and an odd cycle cannot (k = 12 gives a single matching).",
  "Counts for k = 1 … 12: 2, 4, 8, 16, 2, 64, 2, 0, 8, 4, 2, 1.",
  "Total 113.")
w("OFF-AIMEII-2025-Q12", "19",
  "Let aᵢ = A₁Aᵢ. sin of each angle is 5/13, so each area condition gives aᵢaᵢ₊₁ = 26/5.",
  "So the lengths alternate: a₂ = a₄ = ... = x and a₃ = ... = a₁₁ = y with xy = 26/5.",
  "Each outer side satisfies AᵢAᵢ₊₁² = x² + y² − 2 · (26/5) · (12/13) = (x + y)² − 20.",
  "With s = x + y, the perimeter gives s + 9√(s² − 20) = 20, so 81(s² − 20) = (20 − s)², that is 4s² + 2s − 101 = 0.",
  "s = (9√5 − 1)/4, so m + n + p + q = 9 + 5 + 1 + 4 = 19.")
w("OFF-AIMEII-2025-Q13", "248",
  "Write xₖ = aₖ/bₖ in lowest terms. The rule gives xₖ₊₁ = (a² − ab + b²)/(3ab).",
  "Here 3 divides a + b each time, so 3 divides a² − ab + b², and the new fraction is a' = (a² − ab + b²)/3 over b' = ab, still in lowest terms.",
  "Then a' + b' = (a + b)²/3. With sₖ = aₖ + bₖ and s₁ = 36, sₖ = 3 · 12^(2^(k−1)).",
  "s₂₀₂₅ = 3 · 12^(2^2024). Modulo 8 it is 0, and modulo 125 it is 3 · 12^(2^2024 mod 100) since φ(125) = 100. Combining gives 248.")
w("OFF-AIMEII-2025-Q14", "104",
  "AK = AL = KL = 14, so triangle AKL is equilateral and angle KAL = 60°.",
  "Put A at the origin with AB on the x-axis and AC on the y-axis. Since KA = KB, K sits above the midpoint of AB; since LA = LC, L sits beside the midpoint of AC.",
  "The conditions are satisfied by AB = 16√3 and AC = 26: then K = (8√3, 2), L = (3√3, 13), every listed distance is 14, and BC² = 768 + 676 = 1444 = 38².",
  "[ABC] = ½ · 16√3 · 26 = 208√3, [ABK] = ½ · 16√3 · 2 = 16√3, [ACL] = ½ · 26 · 3√3 = 39√3, and [AKL] = 49√3.",
  "[BKLC] = 208√3 − 16√3 − 39√3 − 49√3 = 104√3, so n = 104.")
w("OFF-AIMEII-2025-Q15", "240",
  "Let m be the minimum value. The minimum is reached at exactly two points α, β when x·f(x) − m·x = (x − α)²(x − β)².",
  "Compare coefficients of (x − 18)(x − 72)(x − 98)(x − k) − m·x with (x² − sx + P)²: 2s = 188 + k, P² = 127008k, and s² + 2P equals the pairwise-product sum 10116 + 188k.",
  "So 10116 + 188k = (188 + k)²/4 + 2√(127008k). It has three positive solutions: k = 8, 32 and 200 (for example k = 8 gives 11620 on both sides).",
  "For each of these the function really does reach its minimum at two points (checked numerically). The sum is 8 + 32 + 200 = 240.")
