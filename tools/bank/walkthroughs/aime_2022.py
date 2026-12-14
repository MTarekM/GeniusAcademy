"""AIME 2022 I and II, restated by Genius Academy with our own step-by-step solutions.

Every final answer matches the official answer key, and each one was recomputed independently by
code on 2026-12-14 (exhaustive search, exact arithmetic or numerical solving).
"""

W, P = {}, {}
A, B = "OFF-AIMEI-2022-Q", "OFF-AIMEII-2022-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


# ------------------------------------------------------------------ AIME I
add(A + "1", "Quadratics P(x) and Q(x) have leading coefficients 2 and −2. Both graphs pass through (16, 54) and (20, 53). Find P(0) + Q(0).", "116",
    "P + Q has no x² term, so it is a straight line, and it passes through (16, 108) and (20, 106).",
    "Its slope is −2/4 = −1/2, so at x = 0 it equals 108 + 16/2 = 116.")
add(A + "2", "Find the three-digit number abc (digits a, b, c) whose base-nine representation is bca.", "227",
    "We need 100a + 10b + c = 81b + 9c + a, i.e. 99a = 71b + 8c, with base-nine digits a, b, c ≤ 8 and a ≥ 1.",
    "Trying a = 1 to 8: a = 2 gives 198 = 71·2 + 8·7, and no other a works with b, c ≤ 8.",
    "So the number is 227 (check: 227 = 2·81 + 7·9 + 2, i.e. 272 in base nine).")
add(A + "3", "Isosceles trapezoid ABCD has parallel sides AB = 500 and CD = 650, and AD = BC = 333. The bisectors of angles A and D meet at P, and those of angles B and C meet at Q. Find PQ.", "242",
    "P is equally far from AB, AD and CD, so it lies on the midline (halfway between the parallel sides). The same holds for Q.",
    "Angles A and D add to 180°, so ∠APD = 90°. Then P is at distance AD/2 = 166.5 from the midpoint of AD, and that midpoint is on the midline too.",
    "The midline has length (500 + 650)/2 = 575 and ends at the midpoints of AD and BC, so PQ = 575 − 2·166.5 = 242.")
add(A + "4", "Let w = (√3 + i)/2 and z = (−1 + i√3)/2. Count the ordered pairs (r, s) of positive integers up to 100 with i·wʳ = zˢ.", "834",
    "In angles: i is a quarter turn (3 twelfths of a turn), w is 1 twelfth and z is 4 twelfths. So we need 3 + r ≡ 4s (mod 12).",
    "So r ≡ 4s − 3 (mod 12): r ≡ 9 if 3 | s, r ≡ 1 if s ≡ 1, r ≡ 5 if s ≡ 2 (mod 3).",
    "Up to 100 there are 8 values r ≡ 9, 9 values r ≡ 1 and 8 values r ≡ 5. There are 33, 34 and 33 values of s in the three classes.",
    "Total 33·8 + 34·9 + 33·8 = 834.")
add(A + "5", "A river 264 m wide flows east at 14 m/min. Melanie starts D metres downstream (east) of Sherry on the south bank. Relative to the water Melanie swims at 80 m/min and Sherry at 60 m/min. Both swim in straight lines to the point on the north bank equally far from their starting points and arrive together. Find D.", "550",
    "Work in the water's frame, where the target drifts west at 14 m/min. If they arrive after T minutes, Melanie covers horizontal distance D/2 + 14T and Sherry D/2 − 14T, each across 264.",
    "(D/2 + 14T)² + 264² = (80T)² and (D/2 − 14T)² + 264² = (60T)².",
    "Subtracting: 28DT = 2800T², so D = 100T. Then (64T)² + 264² = (80T)², so 2304T² = 69696 and T = 5.5.",
    "D = 550.")
add(A + "6", "How many integer pairs (a, b) make 3, 4, 5, a, b, 30, 40, 50 strictly increasing with no four of its terms (in any positions) forming an arithmetic progression?", "228",
    "We need 5 < a < b < 30: C(24, 2) = 276 pairs before the AP condition.",
    "Bad four-term progressions: 3, 4, 5, 6 (a = 6: 23 pairs); 20, 30, 40, 50 (a = 20 or b = 20: 23 pairs); these share (6, 20). That is 45 pairs.",
    "The rest: 3, 5, 7, 9 gives (7, 9); 3, 12, 21, 30 gives (12, 21); 4, 16, 28, 40 gives (16, 28). The others (such as 4, 5, 6, 7 and 10, 20, 30, 40) are already counted.",
    "276 − 48 = 228.")
add(A + "7", "a, b, …, i are the digits 1 to 9 in some order. The smallest positive value of (abc − def)/(ghi), with abc meaning the product a·b·c, is m/n in lowest terms. Find m + n.", "289",
    "The best we can hope for is a numerator of 1 over a large denominator.",
    "With g, h, i = 4, 8, 9 (product 288) the digits 1, 2, 3, 5, 6, 7 remain, and 1·5·7 = 35, 2·3·6 = 36 differ by 1. So 1/288 is possible.",
    "A smaller value would need a denominator above 288 with numerator 1. The only such denominators are 504, 432, 378, 360, 336 and 315, and for each one the six leftover digits cannot be split into two triples with products differing by 1 (checked one by one).",
    "So the minimum is 1/288 and m + n = 289.")
add(A + "8", "Equilateral triangle ABC sits in a circle ω of radius 18. Circle ω_A touches AB and AC and touches ω from inside; ω_B and ω_C are defined the same way. The three circles meet in six points; the three nearer the centre form an equilateral triangle with side √a − √b. Find a + b.", "378",
    "The centre of ω_A is on line AO at distance d from A, and its radius is d·sin 30° = d/2. Internal tangency to ω means its distance from O, d − 18, equals 18 − d/2. So d = 24 and the radius is 12.",
    "So the three circles have radius 12, and their centres are 6 from O, at 120° apart, on the far side from their vertices.",
    "Two centres are 6√3 apart, so their common points lie on the line through O and the third vertex, at 3√13 from the midpoint of the centres, which is 3 from O. The inner point is 3√13 − 3 from O.",
    "The small triangle has circumradius 3√13 − 3, so its side is √3(3√13 − 3) = √351 − √27, and a + b = 378.")
add(A + "9", "Twelve blocks, two of each of six colours, are put in a random row. Call the row even if between the two blocks of each colour there is an even number of blocks. The probability of an even row is m/n in lowest terms. Find m + n.", "247",
    "An even number of blocks between two positions means the positions have opposite parity. So a row is even exactly when each colour uses one odd and one even position.",
    "Count such rows: put the six colours on the six odd places (6! ways) and on the six even places (6! ways).",
    "All rows: 12!/2⁶. So the probability is (6!)²·2⁶/12! = 16/231, and m + n = 247.")
add(A + "10", "Three spheres of radii 11, 13, 19 touch each other externally. A plane cuts them in three equal circles centred at A, B, C, with all sphere centres on the same side. AB² = 560. Find AC².", "756",
    "Let h₁, h₂, h₃ be the heights of the centres above the plane. Equal circles of radius ρ mean hᵢ² = rᵢ² − ρ².",
    "AB² = (11 + 13)² − (h₁ − h₂)², so (h₁ − h₂)² = 16. Also h₁² − h₂² = 121 − 169 = −48. So h₁ − h₂ = −4 and h₁ + h₂ = 12: h₁ = 4, h₂ = 8.",
    "h₃² = h₁² + 19² − 11² = 256, so h₃ = 16.",
    "AC² = (11 + 19)² − (16 − 4)² = 900 − 144 = 756.")
add(A + "11", "Parallelogram ABCD has ∠BAD < 90°. A circle touching DA, AB and BC meets diagonal AC at P and Q with AP = 3, PQ = 9, QC = 16. The area of ABCD is m√n with n squarefree. Find m + n.", "150",
    "Power of a point: the tangent from A has length √(3·12) = 6, and the tangent from C (along line BC) has length √(16·25) = 20.",
    "Let t = tan(∠A/2) and r the radius: r = 6t, and the tangent from B has length r·t = 6t² =: x. So AB = 6 + x and BC = x + 20.",
    "With u = t², cos A = (1 − u)/(1 + u). The law of cosines for AC = 28 simplifies to 784 = 676 + 144u, so u = 3/4.",
    "Then x = 4.5, AB = 10.5, BC = 24.5, sin A = 2t/(1 + t²) = 4√3/7. Area = 10.5·24.5·4√3/7 = 147√3, so m + n = 150.")
add(A + "12", "Sₙ is the sum of |A ∩ B| over all ordered pairs of subsets A, B of {1, …, n} with |A| = |B|. Then S₂₀₂₂/S₂₀₂₁ = p/q in lowest terms. Find (p + q) mod 1000.", "245",
    "Count by elements: each element x lies in A ∩ B for Σₖ C(n − 1, k − 1)² = C(2n − 2, n − 1) pairs. So Sₙ = n·C(2n − 2, n − 1) (this gives S₂ = 4 as in the example).",
    "S₂₀₂₂/S₂₀₂₁ = (2022/2021)·C(4042, 2021)/C(4040, 2020) = (2022/2021)·(4042·4041)/(2021·2021) = 2·2022·4041/2021².",
    "2021 = 43·47 shares no factor with 2·2022·4041 = 16 341 804, so p + q = 16 341 804 + 4 084 441 = 20 426 245.",
    "The remainder is 245.")
add(A + "13", "S is the set of numbers 0.abcdabcd… (repeating block of four digits, not all zero). Count the different numerators when they are written in lowest terms, and give the count mod 1000.", "392",
    "Each number is k/9999 with 1 ≤ k ≤ 9999, and 9999 = 3²·11·101. A number n is a numerator exactly when n < d for some divisor d of 9999 with gcd(n, d) = 1.",
    "n coprime to 9999: all of them below 9999 work: φ(9999) = 6000.",
    "Divisible by 3 only: need n < 1111: 370 − 33 − 3 = 334. Divisible by 11 only: need n < 909: 82 − 27 = 55. Divisible by 101 only: need n < 99, impossible. Divisible by 3 and 11: need n < 101: 33, 66, 99.",
    "Total 6000 + 334 + 55 + 3 = 6392, so the answer is 392.")
add(A + "14", "In triangle ABC, BC = 219 and AB, AC are integers. A splitting line through a point on a side cuts the triangle into two pieces of equal perimeter. The splitting lines through the midpoints of AB and AC meet at 30°. Find the perimeter.", "459",
    "Take the splitting line through M, the midpoint of AB, meeting AC at X. Equal perimeters give CX = (b − a)/2. With N the midpoint of AC, NX = a/2 = NM, so triangle MNX is isosceles and line MX is perpendicular to the bisector of angle C. (If it meets BC instead, the same holds.)",
    "Likewise the splitting line through the midpoint of AC is perpendicular to the bisector of angle B.",
    "So the two lines meet at the same angle as the bisectors of B and C, namely 90° − A/2. This is 30°, so A = 120°.",
    "Then b² + bc + c² = 219². The only integer solution is {b, c} = {51, 189}, and the perimeter is 219 + 240 = 459.")
add(A + "15", "Positive reals x, y, z satisfy √(2x − xy) + √(2y − xy) = 1, √(2y − yz) + √(2z − yz) = √2 and √(2z − zx) + √(2x − zx) = √3. Then [(1 − x)(1 − y)(1 − z)]² = m/n in lowest terms. Find m + n.", "33",
    "Substitute x = 2 sin²α, y = 2 sin²β, z = 2 sin²γ with angles between 0° and 90°. Then √(2x − xy) = 2 sin α cos β, so the first equation becomes 2 sin(α + β) = 1.",
    "Likewise sin(β + γ) = √2/2 and sin(γ + α) = √3/2.",
    "Take α + β = 30°, β + γ = 45°, γ + α = 60°: α = 22.5°, β = 7.5°, γ = 37.5°. (The other valid choice gives the same value.)",
    "1 − x = cos 2α, so the product is cos 45°·cos 15°·cos 75° = (√2/2)·(1/4) = √2/8. Its square is 1/32, so m + n = 33.")

# ------------------------------------------------------------------ AIME II
add(B + "1", "Adults were 5/12 of a concert crowd. After a bus with 50 more people arrived, adults were 11/25 of the crowd. Find the smallest possible number of adults after the bus arrived.", "154",
    "If the crowd was T, then 12 | T and 25 | T + 50, so 25 | T. Hence T is a multiple of 300.",
    "With T = 300 there were 125 adults, and after the bus 11·350/25 = 154 adults, so 29 of the 50 newcomers are adults, which is possible.",
    "Larger T gives more adults, so the minimum is 154.")
add(B + "2", "Azar, Carl, Jon and Sergey are paired at random for two semifinals; the winners meet in the final. Azar beats Carl with probability 2/3, and Azar or Carl beats Jon or Sergey with probability 3/4. The probability that Carl wins the tournament is p/q in lowest terms. Find p + q.", "125",
    "With probability 1/3 Carl meets Azar in the semifinal: he wins it with probability 1/3, then beats Jon or Sergey with 3/4. That gives 1/4.",
    "With probability 2/3 Carl meets Jon or Sergey: he wins with 3/4. The final is against Azar with probability 3/4 (Carl wins 1/3) or against the other player with 1/4 (Carl wins 3/4). That gives 3/4·(1/4 + 3/16) = 21/64.",
    "Total 1/3·1/4 + 2/3·21/64 = 29/96, so p + q = 125.")
add(B + "3", "A right square pyramid has volume 54 and base side 6. All five vertices lie on a sphere of radius m/n in lowest terms. Find m + n.", "21",
    "Volume 54 = 36h/3, so the height is h = 9/2. The base corners are 3√2 from the axis.",
    "The centre is on the axis at distance R below the apex: (h − R)² + 18 = R², so 81/4 + 18 = 9R and R = 17/4.",
    "m + n = 21.")
add(B + "4", "A positive x, not 1/20 or 1/2, satisfies log_(20x)(22x) = log_(2x)(202x). This common value equals log₁₀(m/n) in lowest terms. Find m + n.", "112",
    "Call the common value t, so 22x = (20x)ᵗ and 202x = (2x)ᵗ.",
    "Divide the first by the second: 22/202 = 10ᵗ, so t = log₁₀(11/101).",
    "m + n = 112.")
add(B + "5", "Twenty points on a circle are labelled 1 to 20. Join every two points whose labels differ by a prime. How many triangles have all three sides among these segments?", "72",
    "For labels a < b < c we need b − a, c − b and c − a all prime. The third is the sum of the first two, so one of them must be 2 and the other is p with p + 2 prime.",
    "Twin primes with p + 2 ≤ 19: (3, 5), (5, 7), (11, 13), (17, 19).",
    "For each, the gaps can be (p, 2) or (2, p), and a can be any of 20 − (p + 2) starting labels: 2·(15 + 13 + 7 + 1) = 72.")
add(B + "6", "Real numbers x₁ ≤ x₂ ≤ … ≤ x₁₀₀ have |x₁| + … + |x₁₀₀| = 1 and x₁ + … + x₁₀₀ = 0. The largest possible x₇₆ − x₁₆ is m/n in lowest terms. Find m + n.", "841",
    "The negative numbers add to −1/2 and the positive ones to 1/2.",
    "x₁ to x₁₆ are all at most x₁₆, and their sum is at least −1/2, so 16x₁₆ ≥ −1/2 and x₁₆ ≥ −1/32.",
    "x₇₆ to x₁₀₀ are all at least x₇₆ and add to at most 1/2, so x₇₆ ≤ 1/50.",
    "So x₇₆ − x₁₆ ≤ 1/50 + 1/32 = 41/800, reached with sixteen −1/32's, fifty-nine 0's and twenty-five 1/50's. m + n = 841.")
add(B + "7", "Circles of radius 6 and 24 touch externally. Find the area of the triangle formed by their three common tangent lines.", "192",
    "The two outer tangents meet at the point E with E-to-centre distances in the ratio 6 : 24; since the centres are 30 apart, these distances are 10 and 40.",
    "Each outer tangent makes an angle φ with the line of centres, where sin φ = 6/10, so tan φ = 3/4.",
    "The third tangent passes through the touching point, 16 from E, perpendicular to the line of centres. It cuts the outer tangents at 16·(3/4) = 12 on each side.",
    "Area = 16·12 = 192.")
add(B + "8", "For how many positive integers n ≤ 600 is n determined by the three values ⌊n/4⌋, ⌊n/5⌋, ⌊n/6⌋?", "80",
    "The triple changes only when n passes a multiple of 4, 5 or 6. So n is determined exactly when the triple changes at n and again at n + 1, i.e. both n and n + 1 are multiples of 4, 5 or 6.",
    "The pattern repeats every 60. From 1 to 60 the values are 4, 5, 15, 24, 35, 44, 54, 55: eight of them.",
    "So there are 10·8 = 80 values up to 600. (Officially 81 was also accepted, because of how n = 600 can be read.)")
add(B + "9", "Points A₁, …, A_m lie on one line and B₁, …, B_n on a parallel line, and every segment AᵢBⱼ is drawn, with no three segments meeting at one point between the lines. How many bounded regions are there when m = 7 and n = 5? (With m = 3, n = 2 there are 8.)", "244",
    "Every choice of two A's and two B's gives exactly one crossing, so there are I = C(m, 2)·C(n, 2) crossing points.",
    "As a plane graph: vertices m + n + I; edges mn + 2I (each crossing splits two segments) plus (m − 1) + (n − 1) pieces of the two lines.",
    "Euler's formula gives bounded regions = edges − vertices + 1 = mn + I − 1. Check: 6 + 3 − 1 = 8.",
    "For m = 7, n = 5: 35 + 21·10 − 1 = 244.")
add(B + "10", "Find the remainder when C(C(3,2),2) + C(C(4,2),2) + … + C(C(40,2),2) is divided by 1000.", "4",
    "C(C(k,2),2) counts pairs of different 2-element subsets of a k-set. Disjoint pairs: 3·C(k, 4); pairs sharing one element: 3·C(k, 3).",
    "So the term is 3(C(k, 4) + C(k, 3)) = 3·C(k + 1, 4).",
    "Summing k = 3 to 40 with the hockey-stick identity gives 3·C(42, 5) = 3·850 668 = 2 552 004.",
    "The remainder is 4.")
add(B + "11", "Convex quadrilateral ABCD has AB = 2, AD = 7, CD = 3, and the bisectors of the acute angles DAB and ADC meet at the midpoint M of BC. Find the square of the area of ABCD.", "180",
    "Reflect B in line AM to B′ on AD (AB′ = 2) and C in line DM to C′ on AD (DC′ = 3). MB′ = MB = MC = MC′, so M lies above the midpoint of B′C′, 3 from A and 4 from D. Let h be its height above AD.",
    "Put A = (0, 0), D = (7, 0), M = (3, h). Then B = 2(cos 2φ, sin 2φ) with tan φ = h/3, and C = D + 3(−cos 2ψ, sin 2ψ) with tan ψ = h/4.",
    "M is the midpoint of BC. The vertical part gives 6/(9 + h²) + 12/(16 + h²) = 1, i.e. h⁴ + 7h² − 60 = 0, so h² = 5.",
    "Area = [ABM] + [AMD] + [DMC] = 2[AMD] − [B′MC′] = 7h − h = 6h = 6√5, and its square is 180.")
add(B + "12", "Reals a > 4, b > 1, x, y satisfy x²/a² + y²/(a² − 16) = 1 and (x − 20)²/(b² − 1) + (y − 11)²/b² = 1. Find the smallest possible a + b.", "23",
    "The first is an ellipse with foci (±4, 0) and distance-sum 2a; the second has foci (20, 10) and (20, 12) and distance-sum 2b. The point (x, y) lies on both.",
    "So 2a + 2b = XF₁ + XF₂ + XG₁ + XG₂ ≥ F₁G₁ + F₂G₂ by the triangle inequality, pairing (−4, 0) with (20, 10) and (4, 0) with (20, 12).",
    "F₁G₁ = √(24² + 10²) = 26 and F₂G₂ = √(16² + 12²) = 20, so a + b ≥ 23.",
    "The two segments cross at X = (14, 7.5), giving a = 16 and b = 7, so 23 is reached.")
add(B + "13", "A polynomial P with integer coefficients equals (x²³¹⁰ − 1)⁶ / ((x¹⁰⁵ − 1)(x⁷⁰ − 1)(x⁴² − 1)(x³⁰ − 1)) for 0 < x < 1. Find the coefficient of x²⁰²² in P.", "220",
    "The signs cancel, so P = (1 − x²³¹⁰)⁶ / ((1 − x¹⁰⁵)(1 − x⁷⁰)(1 − x⁴²)(1 − x³⁰)). Below degree 2310 the numerator is 1.",
    "So we count solutions in non-negative integers of 105a + 70b + 42c + 30d = 2022.",
    "Reduce mod 2, 3, 5, 7: a is even, 3 | b, c ≡ 1 (mod 5), d ≡ 3 (mod 7). Writing a = 2a′, b = 3b′, c = 5c′ + 1, d = 7d′ + 3 turns the equation into 210(a′ + b′ + c′ + d′) = 1890.",
    "So a′ + b′ + c′ + d′ = 9, with C(12, 3) = 220 solutions.")
add(B + "14", "For stamp values a < b < c (cents), consider collections with at least one stamp of each value from which every amount from 1 to 1000 cents can be made. Let f(a, b, c) be the fewest stamps such a collection can have. Find the sum of the three smallest c for which f(a, b, c) = 97 for some a and b.", "188",
    "To make 1 cent, a = 1. Say the collection has p ones, q b's and r c's.",
    "It needs p ≥ b − 1 (amounts below b), p + qb ≥ c − 1 (amounts below c) and p + qb + rc ≥ 1000 (the top), and these are enough, so f(1, b, c) is the smallest p + q + r meeting them.",
    "Example c = 11, b = 7: p = 6, q = 1 and r = 90 (6 + 7 + 990 ≥ 1000) gives 97, and no smaller choice works. For c = 88 or 89 with b = 87: p = 86, then q + r = 11 is needed, again 97.",
    "Running these conditions for every b < c (by computer) shows no c below 11, and none from 12 to 87, gives 97. So the sum is 11 + 88 + 89 = 188.")
add(B + "15", "Circles ω₁ and ω₂ with centres O₁, O₂ touch externally. A circle Ω through O₁ and O₂ meets ω₁ at B, C and ω₂ at A, D, and ABO₁CDO₂ is a convex hexagon with AB = 2, O₁O₂ = 15, CD = 16. Find the hexagon's area.", "140",
    "All six points lie on Ω, with sides 2, r₁, r₁, 16, r₂, r₂ (O₁B = O₁C = r₁, O₂A = O₂D = r₂) and r₁ + r₂ = 15. A polygon inscribed in a circle keeps its area if its sides are reordered (it is a sum of triangles at the centre).",
    "Reorder as P₀…P₅ with sides 2, r₁, r₂, 16, r₁, r₂. Then P₀P₃ and P₁P₄ both span the same arcs as O₁O₂, so both equal 15, and P₁P₃ = P₄P₀ = d.",
    "So P₀P₁P₃P₄ is an isosceles trapezoid with parallel sides 2 and 16 and diagonals 15: its height is √(15² − 9²) = 12, area 108, and d² = 12² + 7² = 193.",
    "In triangle P₁P₂P₃ (sides r₁, r₂, d) the angle at P₂ has cosine −3/5 (it is supplementary to the trapezoid angle at P₀, whose cosine is 9/15). Then 193 = (r₁ + r₂)² − (4/5)r₁r₂, so r₁r₂ = 40 and the triangle's area is ½·40·(4/5) = 16. Same for P₄P₅P₀.",
    "Area = 108 + 2·16 = 140.")
