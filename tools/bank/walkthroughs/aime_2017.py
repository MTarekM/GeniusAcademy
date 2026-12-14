"""AIME 2017 I and II: our own restatements and step-by-step solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2017-Q", "OFF-AIMEII-2017-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "On triangle ABC we mark 15 points: the three vertices, 3 more points on AB, 4 more on BC and 5 more on CA. How many triangles of positive area have all three vertices among these points?", "390",
    "Choose any 3 of the 15 points: C(15,3) = 455.",
    "Remove the collinear triples. Side AB holds 5 marked points, BC holds 6 and CA holds 7, so we remove C(5,3) + C(6,3) + C(7,3) = 10 + 20 + 35 = 65.",
    "455 − 65 = 390.")

add(A + "2", "702, 787 and 855 all leave the same positive remainder r on division by m, and 412, 722, 815 all leave the same positive remainder s ≠ r on division by n. Find m + n + r + s.", "62",
    "m divides the differences 85, 68 and 153, whose gcd is 17. With m = 1 the remainder would be 0, so m = 17 and r = 702 mod 17 = 5.",
    "n divides 310, 93 and 403, whose gcd is 31, so n = 31 and s = 412 mod 31 = 9 (and s ≠ r).",
    "m + n + r + s = 17 + 31 + 5 + 9 = 62.")

add(A + "3", "Let dₙ be the last digit of 1 + 2 + … + n. Find Σ_{n=1}^{2017} dₙ modulo 1000.", "69",
    "n(n + 1)/2 mod 10 repeats every 20 values of n.",
    "The last digits for n = 1, …, 20 are 1, 3, 6, 0, 5, 1, 8, 6, 5, 5, 6, 8, 1, 5, 0, 6, 3, 1, 0, 0, adding to 70. The first 17 add to 69.",
    "2017 = 100·20 + 17, so the sum is 100·70 + 69 = 7069.",
    "7069 mod 1000 = 69.")

add(A + "4", "A pyramid has a triangular base with sides 20, 20, 24, and its three slanted edges all have length 25. Its volume is m√n with n squarefree. Find m + n.", "803",
    "The base has height √(400 − 144) = 16 over the side 24, so its area is 192.",
    "Equal slanted edges put the apex directly above the circumcentre of the base. The circumradius is abc/(4·area) = 20·20·24/768 = 12.5.",
    "Height: √(625 − 156.25) = √468.75 = 12.5√3.",
    "Volume: ⅓·192·12.5√3 = 800√3, so m + n = 803.")

add(A + "5", "A rational number is ab.cd in base 8 and bb.ba in base 12, with all digits nonzero. Find the three-digit base-10 number abc.", "321",
    "Equal numbers have equal whole parts: 8a + b = 12b + b, so 8a = 12b and 2a = 3b. As base-8 digits, (a, b) = (3, 2) or (6, 4).",
    "Fractional parts: (8c + d)/64 = (12b + a)/144.",
    "(a, b) = (6, 4): the right side is 54/144 = 24/64, so 8c + d = 24, which forces d = 0 or d = 8, not allowed.",
    "(a, b) = (3, 2): the right side is 27/144 = 12/64, so 8c + d = 12, giving c = 1, d = 4.",
    "So abc = 321.")

add(A + "6", "An isosceles triangle with base angles x° is inscribed in a circle. Two random points on the circle are joined by a chord. The chance that the chord meets the triangle is 14/25. Find the difference between the largest and smallest possible x.", "48",
    "The chord misses the triangle exactly when both endpoints lie on the same arc cut off by one side. The arcs are 2x, 2x and 360 − 4x degrees.",
    "With u = x/180, the arcs are fractions u, u, 1 − 2u of the circle, so the miss chance is 2u² + (1 − 2u)² = 11/25.",
    "This gives 75u² − 50u + 7 = 0, so u = 7/15 or u = 1/5, that is x = 84 or x = 36.",
    "Difference: 84 − 36 = 48.")

add(A + "7", "For nonnegative integers a, b with a + b ≤ 6, let T(a, b) = C(6,a)·C(6,b)·C(6,a+b). Find the sum S of all T(a, b) modulo 1000.", "564",
    "Write C(6, a + b) = C(6, c) with c = 6 − a − b. Then S = Σ_{a+b+c=6} C(6,a)C(6,b)C(6,c).",
    "That is the number of ways to choose 6 items from three groups of 6, so S = C(18,6) = 18564.",
    "18564 mod 1000 = 564.")

add(A + "8", "a and b are chosen independently and uniformly from (0, 75). With OP = 200, points Q and R lie on the same side of line OP with ∠POQ = a°, ∠POR = b° and right angles at Q and R (∠OQP = ∠ORP = 90°). The chance that QR ≤ 100 is m/n in lowest terms. Find m + n.", "41",
    "Q and R lie on the circle with diameter OP = 200, and chord QR is seen from O at angle |a − b|. So QR = 200 sin|a − b|.",
    "QR ≤ 100 means |a − b| ≤ 30.",
    "In the 75 × 75 square, the parts with |a − b| > 30 are two right triangles with legs 45, of total area 45². The chance is 1 − (45/75)² = 16/25.",
    "m + n = 41.")

add(A + "9", "Let a₁₀ = 10 and aₙ = 100aₙ₋₁ + n for n > 10. Find the least n > 10 with 99 | aₙ.", "45",
    "Since 100 ≡ 1 mod 99, aₙ ≡ 10 + 11 + … + n = n(n + 1)/2 − 45 = (n − 9)(n + 10)/2.",
    "11 must divide n − 9 or n + 10, so n ≡ 9 or 1 mod 11. The factors differ by 19, so 3 cannot divide both, and 9 must divide one of them: n ≡ 0 or 8 mod 9.",
    "The four combinations give n ≡ 9, 45, 53, 89 mod 99. The least value above 10 is 45.",
    "Check: 45·46/2 − 45 = 990 = 99·10.")

add(A + "10", "Let z₁ = 18 + 83i, z₂ = 18 + 39i, z₃ = 78 + 99i. Among the complex z for which ((z₃ − z₁)/(z₂ − z₁))·((z − z₂)/(z − z₃)) is real, take the one with the largest imaginary part. Find its real part.", "56",
    "The expression is real exactly when z lies on the circle through z₁, z₂, z₃ (equal or supplementary angles subtended by z₂z₃).",
    "The centre is equally far from all three points. z₁ and z₂ share real part 18 and have imaginary parts 83 and 39, so the centre has imaginary part 61. Equal distance to z₁ and z₃ then gives real part 56.",
    "The highest point of the circle is straight above the centre, so its real part is 56.")

add(A + "11", "The numbers 1 to 9 are placed in a 3 × 3 grid. Let a₁, a₂, a₃ be the row medians and m the median of these three. Let Q be the number of grids with m = 5. Find Q modulo 1000.", "360",
    "m = 5 forces 5 to be the median of its own row, so that row holds one number from 1 to 4 and one from 6 to 9.",
    "Choose the row of 5 (3 ways), its smaller partner (4) and larger partner (4), and their order in the row (3! = 6).",
    "The other 6 numbers are 3 small and 3 large. The two remaining rows cannot both hold 2 small numbers, nor both hold 2 large ones, so one median is below 5 and one above, whatever the placement: 6! = 720 ways.",
    "Q = 3·4·4·6·720 = 207360, and Q mod 1000 = 360.")

add(A + "12", "A set S is product-free if no a, b, c ∈ S (not necessarily different) satisfy ab = c. How many subsets of {1, 2, …, 10} are product-free?", "252",
    "1 can never be in S (1·1 = 1), and 7 is never in a product, so it doubles the count. The products to avoid among the rest are 2·2 = 4, 2·3 = 6, 2·4 = 8, 2·5 = 10 and 3·3 = 9.",
    "Without 2: only {3, 9} is banned among {3, 4, 5, 6, 8, 9, 10}, giving 2⁷ − 2⁵ = 96 sets.",
    "With 2: 4 is out; 8 is free (2 ways); from {5, 10} at most one (3 ways); from {3, 6, 9}, 3 may not join 6 or 9 (5 ways). That is 2·3·5 = 30.",
    "Total: (96 + 30)·2 = 252.")

add(A + "13", "For m ≥ 2 let Q(m) be the least positive integer such that every n ≥ Q(m) has a cube k³ with n < k³ ≤ mn. Find Σ_{m=2}^{2017} Q(m) modulo 1000.", "59",
    "If k³ ≤ n < (k + 1)³ then (k + 1)³ ≤ 8k³ ≤ 8n, so Q(m) = 1 for m ≥ 8.",
    "m = 2: the last failure is n = 31 (27 ≤ 31 and 64 > 62), and for k ≥ 4, (k + 1)³ < 2k³, so Q(2) = 32.",
    "m = 3: n = 8 fails (27 > 24) but n ≥ 9 works, so Q(3) = 9. For m = 4, …, 7 only n = 1 fails, so Q = 2.",
    "Sum: 32 + 9 + 4·2 + 2010·1 = 2059, which is 59 mod 1000.")

add(A + "14", "Real numbers a > 1 and x > 1 satisfy log_a(log_a(log_a 2) + log_a 24 − 128) = 128 and log_a(log_a x) = 256. Find x modulo 1000.", "896",
    "The first equation says log_a(24·log_a 2) = 128 + a¹²⁸.",
    "Write a = 2^{1/t}, so log_a 2 = t. The equation becomes t·log₂(24t) = 128 + 2^{128/t}. The left side increases with t and the right side decreases, so there is one solution, and t = 64/3 works: (64/3)·log₂ 512 = 192 = 128 + 64.",
    "So a = 2^{3/64} and a²⁵⁶ = 2¹².",
    "log_a x = a²⁵⁶ = 4096, so x = a⁴⁰⁹⁶ = 2¹⁹².",
    "2¹⁹² mod 1000 = 896 (by repeated squaring).")

add(A + "15", "A right triangle has legs 2√3 and 5 and hypotenuse √37. Find the smallest area of an equilateral triangle with one vertex on each side of it, written m√p/n with m, n coprime and p squarefree, and give m + n + p.", "145",
    "Place the right angle at C = (0,0), B = (0, 2√3), A = (5, 0). Put P = (0, p) on CB and Q = (q, 0) on CA; the third vertex R is Q turned 60° about P.",
    "R = (q/2 + (√3/2)p, p/2 + (√3/2)q). Line AB is 2√3·x + 5y = 10√3.",
    "Substituting gives the linear condition 11p + 7√3·q = 20√3.",
    "The side squared is p² + q², the squared distance from the origin to that line in the (p, q) plane: (20√3)²/(121 + 147) = 300/67.",
    "Area = (√3/4)·300/67 = 75√3/67, so m + n + p = 75 + 67 + 3 = 145.")

add(B + "1", "How many subsets of {1, …, 8} are subsets of neither {1, 2, 3, 4, 5} nor {4, 5, 6, 7, 8}?", "196",
    "There are 2⁸ = 256 subsets; 2⁵ = 32 lie inside each of the two sets, and 2² = 4 lie inside both (subsets of {4, 5}).",
    "256 − 32 − 32 + 4 = 196.")

add(B + "2", "Four teams T₁, …, T₄ play semifinals T₁ v T₄ and T₂ v T₃, and the winners meet in the final. Tᵢ beats Tⱼ with probability i/(i + j), independently. The chance that T₄ wins the title is p/q in lowest terms. Find p + q.", "781",
    "T₄ beats T₁ with probability 4/5.",
    "In the final T₄ meets T₂ (chance 2/5) and wins with 4/6, or meets T₃ (chance 3/5) and wins with 4/7.",
    "Chance: (4/5)·(2/5·2/3 + 3/5·4/7) = (4/5)·(28/105 + 36/105) = 256/525.",
    "p + q = 781.")

add(B + "3", "Triangle A(0,0), B(12,0), C(8,10). A random point inside it is closer to B than to A and to C with probability p/q in lowest terms. Find p + q.", "409",
    "Closer to B than A means x > 6. Closer to B than C means below the perpendicular bisector of BC, which passes through (10, 5) and is y = 0.4x + 1.",
    "The region is the quadrilateral (6,0), (12,0), (10,5), (6, 3.4).",
    "Its area by the shoelace formula is 21.8, and the triangle's area is 60.",
    "21.8/60 = 109/300, so p + q = 409.")

add(B + "4", "How many positive integers up to 2017 have no digit 0 in base 3?", "222",
    "2017 in base 3 is 2202201.",
    "With 1 to 6 digits, each digit is 1 or 2: 2 + 4 + 8 + 16 + 32 + 64 = 126 numbers.",
    "With 7 digits: leading 1 gives 2⁶ = 64; leading 21 gives 2⁵ = 32; leading 22 would need a third digit at most 0, which is impossible.",
    "Total: 126 + 64 + 32 = 222.")

add(B + "5", "A set has four numbers. Its six pairwise sums are, in some order, 189, 320, 287, 234, x and y. Find the largest possible x + y.", "791",
    "With elements a, b, c, d and S = a + b + c + d, the six sums split into three pairs each adding to S, so x + y = 3S − 1030.",
    "To make S as large as possible, let two of the known sums pair up: the largest choice is S = 320 + 287 = 607. Then 189 and 234 pair with x = 418 and y = 373.",
    "This works with a = 51.5, b = 137.5, c = 182.5, d = 235.5.",
    "x + y = 3·607 − 1030 = 791.")

add(B + "6", "Find the sum of all positive integers n for which √(n² + 85n + 2017) is an integer.", "195",
    "Set n² + 85n + 2017 = m² and multiply by 4: 4m² − (2n + 85)² = 8068 − 7225 = 843 = 3·281.",
    "(2m − 2n − 85)(2m + 2n + 85) = 843, with both factors positive.",
    "Factor pair 1·843 gives 2n + 85 = 421, n = 168. Factor pair 3·281 gives 2n + 85 = 139, n = 27.",
    "Sum: 168 + 27 = 195.")

add(B + "7", "How many integers k in [−500, 500] make log(kx) = 2 log(x + 2) have exactly one real solution?", "501",
    "The equation means kx = (x + 2)² with x > −2 and kx > 0, that is x² + (4 − k)x + 4 = 0.",
    "k < 0: x must lie in (−2, 0). The quadratic is 2k < 0 at x = −2 and 4 > 0 at x = 0, so there is exactly one root there: all 500 values k = −500, …, −1 work.",
    "k > 0: x must be positive. The roots have product 4, so both have the same sign; there is exactly one solution only for a double root, (4 − k)² = 16, that is k = 8 (x = 2). k = 0 gives nothing.",
    "Total: 500 + 1 = 501.")

add(B + "8", "How many positive integers n < 2017 make 1 + n + n²/2! + n³/3! + n⁴/4! + n⁵/5! + n⁶/6! an integer?", "134",
    "Multiply by 720: we need n⁶ + 6n⁵ + 30n⁴ + 120n³ + 360n² + 720n + 720 ≡ 0 mod 720, that is n⁵(n + 6) ≡ 0 mod 720 = 16·9·5.",
    "Mod 16: n odd fails (n⁵(n + 6) is odd); n even works. Mod 9: if 3 ∤ n then 3 ∤ n + 6, so we need 3 | n, which works. Mod 5: n ≡ 0 or 4.",
    "So n ≡ 0 or 24 mod 30.",
    "Below 2017: 67 multiples of 30 (30 to 2010) and 67 numbers ≡ 24 (24 to 1994). Total 134.")

add(B + "9", "A deck has 49 cards, one for each pair (number 1 to 7, colour out of 7). Sharon draws 8 cards and is told every colour and every number appears. The chance that she can throw one card away and still have every colour and number is p/q in lowest terms. Find p + q.", "13",
    "Think of the cards as cells of a 7 × 7 grid. Eight cells covering all rows and columns have exactly one doubled row and one doubled column.",
    "A card can be thrown away only if both its row and its column are doubled, so it must be the cell where they cross.",
    "Crossing cell present: 49 places, 6 choices for the other cell in that row, 6 for the other cell in that column, and 5! for the rest: 49·36·120.",
    "Crossing cell absent: 49 places, C(6,2) pairs in the row, C(6,2) in the column, 4! for the rest: 49·225·24.",
    "Chance: 36·120/(36·120 + 225·24) = 4320/9720 = 4/9, so p + q = 13.")

add(B + "10", "Rectangle ABCD has AB = 84, AD = 42. M is the midpoint of AD, N the trisection point of AB nearer A, and O the intersection of CM and DN. A point P on the boundary of quadrilateral BCON makes BP split its area in half. Find the area of triangle CDP.", "546",
    "Coordinates: A(0,0), B(84,0), C(84,42), D(0,42), M(0,21), N(28,0). Lines CM and DN meet at O(12,24).",
    "[BCON] = [BCO] + [BON] = 1512 + 672 = 2184, so each half is 1092.",
    "Since [BCO] = 1512 > 1092, P lies on CO with [BCP] = 1092, so P = C + (13/18)(O − C) = (32, 29).",
    "[CDP] = ½·84·(42 − 29) = 546.")

add(B + "11", "Five towns have one road between each pair. In how many ways can every road be made one-way so that every town can still reach every other?", "544",
    "Let S(k) count such orientations on k towns, out of 2^{C(k,2)} in all. If not every town can reach every other, there is a unique top group (size j < k) that reaches all others but is not reached; it is itself good, it beats everyone else, and the rest is arbitrary.",
    "So 2^{C(k,2)} = S(k) + Σ_{j=1}^{k−1} C(k,j)·S(j)·2^{C(k−j,2)}.",
    "S(1) = 1, S(2) = 0, S(3) = 8 − 6 = 2, S(4) = 64 − 40 = 24.",
    "S(5) = 1024 − (5·64 + 0 + 10·2·2 + 5·24) = 1024 − 480 = 544.")

add(B + "12", "Circle C₀ has radius 1 and A₀ is on it. Circle C₁ of radius r < 1 touches C₀ internally at A₀, and A₁ is the point 90° counterclockwise from A₀ on C₁. In general Cₙ has radius rⁿ and touches Cₙ₋₁ internally at Aₙ₋₁, and Aₙ is 90° counterclockwise from Aₙ₋₁ on Cₙ. One point B lies inside all the circles. For r = 11/60, the distance from the centre of C₀ to B is m/n in lowest terms. Find m + n.", "110",
    "Use complex numbers with the centre of C₀ at 0 and A₀ = 1. The centre of C₁ is 1 − r along the direction of A₀.",
    "Each new centre moves (r^{n−1} − rⁿ) toward the previous touch point, and that direction turns 90° each time, so it is multiplied by i.",
    "B = Σ (1 − r)·r^{n−1}·i^{n−1} = (1 − r)/(1 − ri).",
    "|B| = (1 − r)/√(1 + r²) = (49/60)/(61/60) = 49/61, so m + n = 110.")

add(B + "13", "For n ≥ 3 let f(n) be the number of 3-element vertex sets of a regular n-gon forming an isosceles (or equilateral) triangle. Find the sum of all n with f(n + 1) = f(n) + 78.", "245",
    "Each vertex is the apex of ⌊(n − 1)/2⌋ isosceles triangles. Equilateral ones are counted 3 times, so f(n) = n⌊(n − 1)/2⌋, minus 2n/3 when 3 | n.",
    "Without corrections, f(n + 1) − f(n) is 3k for n = 2k and k for n = 2k + 1.",
    "n even with no multiple of 3 involved: 3k = 78 gives n = 52. n even with 3 | n: 3k + 4k/3 = 78 gives n = 36. n odd with no multiple of 3 involved: k = 78 gives n = 157. The other cases have no integer solution.",
    "Sum: 36 + 52 + 157 = 245.")

add(B + "14", "The 10 × 10 × 10 grid consists of the points (i, j, k) with each coordinate from 1 to 10. How many lines pass through exactly 8 of these points?", "168",
    "If a step along the line changes some coordinate by 2 or more, the line holds at most 5 points, so every step changes each coordinate by 0 or ±1. A step that changes one coordinate gives lines with 10 points.",
    "Space diagonals (all three change): the start point has smallest coordinate 1, and 8 points means its largest coordinate is 3. There are 27 − 8 − 8 + 1 = 12 such starts per direction, and 4 directions: 48 lines.",
    "Plane diagonals (two change): the start pair needs min 1 and max 3, so (1,3) or (3,1), and there are 2 diagonal directions: 4 lines in each of the 30 coordinate planes, 120 lines.",
    "Total: 48 + 120 = 168.")

add(B + "15", "Tetrahedron ABCD has AD = BC = 28, AC = BD = 44, AB = CD = 52. Let f(X) = AX + BX + CX + DX. The least value of f is m√n with n squarefree. Find m + n.", "682",
    "Opposite edges are equal, so the tetrahedron sits in a box with face diagonals 28, 44, 52, using alternate corners. The box edges satisfy p² + q² + r² = (784 + 1936 + 2704)/2 = 2712.",
    "The three half-turns about the axes through the box centre O swap the vertices in pairs, so f takes the same value at X and its three images. f is convex, so at the average of the four images, which is O, f is no larger.",
    "So the minimum is f(O) = 4 × (half the box diagonal) = 4·√2712/2 = 4√678.",
    "m + n = 4 + 678 = 682.")
