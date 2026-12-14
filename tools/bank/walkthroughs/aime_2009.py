"""AIME 2009 I and II: our own restatements and worked solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2009-Q", "OFF-AIMEII-2009-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "A three-digit number is called geometric if its three digits are all different and, read left to right, form a geometric sequence. Find the largest geometric number minus the smallest.", "840",
    "For the largest, start with 9. The ratio 2/3 gives 9, 6, 4, so 964 works; any larger middle digit (8 or 7) gives a non-integer or repeated last digit.",
    "For the smallest, start with 1. The ratio 2 gives 1, 2, 4, so 124 works, and nothing starting 10_ or 11_ can be geometric with different digits.",
    "964 − 124 = 840.")

add(A + "2", "A complex number z with imaginary part 164 and a positive integer n satisfy z/(z + n) = 4i. Find n.", "697",
    "z = 4i(z + n), so z(1 − 4i) = 4in.",
    "z = 4in/(1 − 4i) = 4in(1 + 4i)/17 = (−16n + 4ni)/17.",
    "The imaginary part is 4n/17 = 164, so n = 697.")

add(A + "3", "A coin lands heads with probability p (0 < p < 1). In eight flips, the chance of exactly 3 heads is 1/25 of the chance of exactly 5 heads. If p = m/n in lowest terms, find m + n.", "11",
    "C(8, 3) p³(1 − p)⁵ = (1/25) C(8, 5) p⁵(1 − p)³, and C(8, 3) = C(8, 5).",
    "So (1 − p)² = p²/25, giving 1 − p = p/5 and p = 5/6.",
    "m + n = 11.")

add(A + "4", "In parallelogram ABCD, M is on AB with AM/AB = 17/1000 and N is on AD with AN/AD = 17/2009. Diagonal AC meets MN at P. Find AC/AP.", "177",
    "Use vectors from A: AC = AB + AD, M = (17/1000)AB and N = (17/2009)AD.",
    "P = t(AB + AD) lies on MN exactly when its coefficients over 17/1000 and 17/2009 add to 1: t(1000 + 2009)/17 = 1.",
    "t = 17/3009, so AC/AP = 3009/17 = 177.")

add(A + "5", "Triangle ABC has AC = 450 and BC = 300. K is the midpoint of AC and L is on AB with CL bisecting angle C. BK meets CL at P, and M on line BK makes K the midpoint of PM. If AM = 180, find LP.", "72",
    "K is the midpoint of both AC and PM, so APCM is a parallelogram and AM is parallel to CL.",
    "In triangle BCK, CP bisects angle C, so BP/PK = BC/CK = 300/225 = 4/3. Write BP = 4u, PK = KM = 3u, so BM = 10u.",
    "AM ∥ LP makes triangles BLP and BAM similar, so LP = AM · BP/BM = 180 · 4/10 = 72.")

add(A + "6", "How many positive integers N below 1000 make x^⌊x⌋ = N solvable for some x?", "412",
    "If ⌊x⌋ = k, then x runs over [k, k + 1) and x^k takes every value in [k^k, (k + 1)^k).",
    "k = 0 gives only 1. k = 1 gives 1. k = 2 gives 4 to 8 (5 values). k = 3 gives 27 to 63 (37 values). k = 4 gives 256 to 624 (369 values). k = 5 starts at 3125.",
    "Total 1 + 5 + 37 + 369 = 412.")

add(A + "7", "A sequence has a₁ = 1 and 5^(a_(n+1) − a_n) − 1 = 1/(n + 2/3) for n ≥ 1. Find the least k > 1 for which a_k is an integer.", "41",
    "Rewrite: 5^(a_(n+1) − a_n) = (3n + 5)/(3n + 2).",
    "Multiplying from n = 1 to k − 1 telescopes: 5^(a_k − 1) = (3k + 2)/5.",
    "a_k is an integer exactly when 3k + 2 is a power of 5. 3k + 2 = 5 gives k = 1, 3k + 2 = 25 has no integer solution, and 3k + 2 = 125 gives k = 41.")

add(A + "8", "Take S = {2⁰, 2¹, …, 2¹⁰} and add up all positive differences of two of its elements. Find the remainder of the total N when divided by 1000.", "398",
    "2^k is the larger number in k pairs and the smaller in 10 − k pairs, so N = Σ (2k − 10)·2^k over k = 0 to 10.",
    "Working it out gives N = 16398.",
    "N mod 1000 = 398.")

add(A + "9", "Three prizes each cost a whole number of dollars from 1 to 9999. A contestant must guess the three prices in order, and is told only that together they use the digits 1, 1, 1, 1, 3, 3, 3. How many guesses fit this hint?", "420",
    "First arrange the seven digits in a row: C(7, 3) = 35 ways to place the threes.",
    "Then cut the row into three prices of 1 to 4 digits each. Lengths a + b + c = 7 with each from 1 to 4: 15 compositions in all, minus the 3 that use a 5, leaves 12.",
    "Total 35 · 12 = 420.")

add(A + "10", "Five Martians, five Venusians and five Earthlings sit at a round table with chairs 1 to 15 clockwise. A Martian sits in chair 1 and an Earthling in chair 15. Going clockwise, an Earthling never comes right after a Martian, a Martian never right after a Venusian, and a Venusian never right after an Earthling. The number of seatings is N · (5!)³. Find N.", "346",
    "So after a Martian comes a Martian or Venusian, after a Venusian a Venusian or Earthling, after an Earthling an Earthling or Martian.",
    "Reading from chair 1 to chair 15, the species pattern is (Martians, Venusians, Earthlings) repeated k times, each block non-empty.",
    "Splitting five people of one species into k non-empty blocks in order can be done C(4, k − 1) ways, for each species.",
    "N = Σ C(4, k − 1)³ over k = 1 to 5 = 1 + 64 + 216 + 64 + 1 = 346.")

add(A + "11", "O is the origin, and P, Q are different points with non-negative integer coordinates on the line 41x + y = 2009. How many triangles OPQ have a positive integer area?", "600",
    "The points are (x, 2009 − 41x) for x = 0 to 49, which is 50 points.",
    "Area = |x₁y₂ − x₂y₁|/2 = 2009|x₁ − x₂|/2.",
    "2009 is odd, so the area is an integer exactly when x₁ and x₂ have the same parity. There are 25 even and 25 odd values.",
    "2 · C(25, 2) = 600.")

add(A + "12", "Right triangle ABC has hypotenuse AB, AC = 12 and BC = 35. CD is the altitude to AB, and ω is the circle with diameter CD. Point I outside the triangle has both IA and IB tangent to ω. The perimeter of triangle ABI divided by AB is m/n in lowest terms. Find m + n.", "11",
    "AB = 37. ω touches AB at D (CD is perpendicular to AB), so ω is the incircle of triangle ABI. Its radius is r = CD/2 = 210/37.",
    "Tangent lengths from A and B are AD = 12²/37 = 144/37 and BD = 35²/37 = 1225/37. Call the one from I x.",
    "For an incircle, r² = (product of tangent lengths)/(their sum): 44100/1369 = (176400/1369)x/(37 + x).",
    "So 37 + x = 4x and x = 37/3. The perimeter is 2(37 + 37/3) = 296/3, and dividing by 37 gives 8/3.",
    "m + n = 11.")

add(A + "13", "A sequence of positive integers satisfies a_(n+2) = (a_n + 2009)/(1 + a_(n+1)) for n ≥ 1. Find the smallest possible a₁ + a₂.", "90",
    "Write the rule as a_(n+2) + a_(n+2)a_(n+1) = a_n + 2009 and subtract it from the next one: (a_(n+3) − a_(n+1))(1 + a_(n+2)) = a_(n+2) − a_n.",
    "So each gap a_(n+2) − a_n is the previous gap divided by a number at least 2. Integer gaps cannot shrink forever unless they are 0, so a₃ = a₁.",
    "Then a₁(1 + a₂) = a₁ + 2009, so a₁a₂ = 2009 = 7² · 41, and the sequence just alternates.",
    "The best factor pair is 41 and 49: sum 90.")

add(A + "14", "Each of a₁, …, a₃₅₀ is 1, 2, 3 or 4. Let S_t be the sum of their t-th powers. If S₁ = 513 and S₄ = 4745, find the smallest possible S₂.", "905",
    "Let b, c, d be how many are 2, 3, 4 (the rest are 1). Then S₁ = 350 + b + 2c + 3d, so b + 2c + 3d = 163.",
    "S₄ = 350 + 15b + 80c + 255d, so 3b + 16c + 51d = 879. Subtracting 3 times the first gives 10c + 42d = 390, so 5c + 21d = 195.",
    "d must be a multiple of 5: (b, c, d) = (85, 39, 0) or (112, 18, 5).",
    "S₂ = 350 + 3b + 8c + 15d gives 917 or 905. The smallest is 905.")

add(A + "15", "Triangle ABC has AB = 10, BC = 14, CA = 16, and D is inside side BC. I_B and I_C are the incentres of triangles ABD and ACD. The circles through B, I_B, D and through C, I_C, D meet again at P. The largest possible area of triangle BPC is a − b√c with c squarefree. Find a + b + c.", "150",
    "cos A = (100 + 256 − 196)/320 = 1/2, so angle A = 60°.",
    "An incentre gives ∠BI_BD = 90° + ∠BAD/2, so ∠BPD = 90° − ∠BAD/2. Likewise ∠CPD = 90° − ∠CAD/2.",
    "Adding, ∠BPC = 180° − 30° = 150° for every D. So P lies on an arc over BC of a circle with radius 14/(2 sin 150°) = 14.",
    "That circle's centre is √(196 − 49) = 7√3 from BC, so P is at most 14 − 7√3 from BC.",
    "Largest area = (1/2) · 14 · (14 − 7√3) = 98 − 49√3, so a + b + c = 98 + 49 + 3 = 150.")

add(B + "1", "Bill had 130 oz of blue paint, 164 oz of red and 188 oz of white. He painted four equal stripes: blue, red, white, and pink (a mix of red and white in any proportion). Afterwards he had equal amounts of the three paints left. How much paint was left in total?", "114",
    "Say x oz of each colour is left. The blue stripe used 130 − x, so each stripe uses 130 − x.",
    "Red and white together went into three stripes: (164 − x) + (188 − x) = 3(130 − x).",
    "352 − 2x = 390 − 3x gives x = 38, so 3 · 38 = 114 oz are left.")

add(B + "2", "Positive reals a, b, c satisfy a^(log₃ 7) = 27, b^(log₇ 11) = 49 and c^(log₁₁ 25) = √11. Find a^((log₃ 7)²) + b^((log₇ 11)²) + c^((log₁₁ 25)²).", "469",
    "a^((log₃ 7)²) = (a^(log₃ 7))^(log₃ 7) = 27^(log₃ 7) = 3^(3 log₃ 7) = 7³ = 343.",
    "In the same way the second term is 49^(log₇ 11) = 11² = 121 and the third is (√11)^(log₁₁ 25) = 25^(1/2) = 5.",
    "Sum 343 + 121 + 5 = 469.")

add(B + "3", "Rectangle ABCD has AB = 100, and E is the midpoint of AD. Lines AC and BE are perpendicular. Find the greatest integer below AD.", "141",
    "Put A = (0, 0), B = (100, 0), D = (0, h), C = (100, h), E = (0, h/2).",
    "AC · BE = (100, h) · (−100, h/2) = −10000 + h²/2 = 0.",
    "h = 100√2 ≈ 141.4, so the answer is 141.")

add(B + "4", "In a grape-eating contest the winner ate n grapes and the child in k-th place ate n + 2 − 2k grapes. Together they ate 2009 grapes. Find the smallest possible n.", "89",
    "With c children, the total is c(n + 2) − c(c + 1) = c(n + 1 − c) = 2009.",
    "So c divides 2009 = 7² · 41, and n = 2009/c + c − 1. The last child eats n + 2 − 2c, which cannot be negative.",
    "c = 41 gives n = 89 (last child eats 9). c = 49 also gives 89 but the last child would eat −7. Other divisors give larger n.",
    "The smallest n is 89.")

add(B + "5", "An equilateral triangle is inscribed in circle A of radius 10. Circle B (radius 3) touches circle A from inside at one vertex, and circles C and D (radius 2 each) touch it from inside at the other two vertices. Circle E touches B, C and D from outside, and its radius is m/n in lowest terms. Find m + n.", "32",
    "Put A's centre at the origin. B's centre is (0, 7), and D's centre is 8 from the origin at angle −30°: (4√3, −4).",
    "By symmetry E's centre is (0, y) with radius r. Touching B: 7 − y = 3 + r, so r = 4 − y.",
    "Touching D: √(48 + (y + 4)²) = 2 + r = 6 − y. Squaring, 64 + 8y = 36 − 12y, so y = −7/5.",
    "r = 4 + 7/5 = 27/5, so m + n = 32.")

add(B + "6", "Let m be the number of five-element subsets of {1, 2, …, 14} that contain at least two consecutive numbers. Find m mod 1000.", "750",
    "There are C(14, 5) = 2002 subsets in all.",
    "Subsets with no two consecutive: subtract 0, 1, 2, 3, 4 from the sorted elements to get any five numbers from 1 to 10, so C(10, 5) = 252.",
    "m = 2002 − 252 = 1750, which leaves 750.")

add(B + "7", "Let n!! be n(n − 2)(n − 4)⋯ down to 1 or 2. Write the sum of (2i − 1)!!/(2i)!! for i = 1 to 2009 as a fraction in lowest terms with denominator 2^a · b, b odd. Find ab/10.", "401",
    "(2i − 1)!!/(2i)!! = C(2i, i)/4^i. Over the common denominator 4²⁰⁰⁹ = 2⁴⁰¹⁸, term i becomes C(2i, i) · 4^(2009 − i).",
    "The power of 2 in C(2i, i) is the number of 1s in i written in binary, s(i). So term i carries 2 to the power s(i) + 2(2009 − i).",
    "Since s(2009) ≤ s(i) + s(2009 − i) ≤ s(i) + (2009 − i), every term with i < 2009 has a higher power than the last term, whose power is s(2009) = 8 (2009 = 11111011001 in binary).",
    "So the numerator has exactly 2⁸, the reduced denominator is 2⁴⁰¹⁰, and a = 4010, b = 1.",
    "ab/10 = 401.")

add(B + "8", "Dave and Linda each roll a fair die until the first six. The probability that their numbers of rolls are equal or differ by one is m/n in lowest terms. Find m + n.", "41",
    "P(k rolls) = (5/6)^(k − 1) · (1/6).",
    "Equal: the sum of (1/36)(25/36)^(k − 1) is (1/36)/(11/36) = 1/11.",
    "Dave exactly one more: each term gains a factor 5/6, giving 5/66. Linda one more is also 5/66.",
    "1/11 + 10/66 = 16/66 = 8/33, so m + n = 41.")

add(B + "9", "Let m and n be the numbers of positive integer solutions of 4x + 3y + 2z = 2009 and of 4x + 3y + 2z = 2000. Find (m − n) mod 1000.", "0",
    "For 2009, 3y must be odd, so y is odd. For 2000, y is even.",
    "Adding 3 to y turns each solution for 2000 into a solution for 2009 with y ≥ 5, and every such solution comes from one this way.",
    "So m − n counts solutions for 2009 with y = 1 or 3. y = 1: 2x + z = 1003, 501 solutions. y = 3: 2x + z = 1000, 499 solutions.",
    "m − n = 1000, which leaves 0.")

add(B + "10", "Points A, B, C have AB = 5, BC = 12 and AC = 13. A point D makes ∠BAD = ∠CAD and ∠ACB = ∠DCB (with D on the far side of BC from A). Then AD = p√r/q with p, q, r positive integers, p and q coprime, r squarefree. Find p + q + r.", "96",
    "Angle B is right. Put B = (0, 0), A = (0, 5), C = (12, 0).",
    "AD bisects angle A, so it passes through the point of BC with BE/EC = 5/13, which is E = (10/3, 0). Direction (2, −3).",
    "CB bisects angle ACD, so line CD is the mirror image of CA in BC: the line from C through (0, −5), y = 5x/12 − 5.",
    "Points on AD are (2t, 5 − 3t). Setting 5 − 3t = 10t/12 − 5 gives t = 60/23.",
    "AD = t√13 = 60√13/23, so p + q + r = 60 + 23 + 13 = 96.")

add(B + "11", "For some pairs of positive integers m ≥ n there are exactly 50 positive integers k with |log m − log k| < log n. Find the sum of all possible products mn.", "125",
    "The condition says m/n < k < mn. The number of integers strictly in that range is mn − 1 − ⌊m/n⌋.",
    "So mn − ⌊m/n⌋ = 51. Write m = qn + r with 0 ≤ r < n: q(n² − 1) + rn = 51.",
    "n = 2: 3q + 2r = 51, so r = 0 and q = 17, m = 34. n = 3: 8q + 3r = 51, so r = 1 and q = 6, m = 19. For n ≥ 4, n² − 1 ≥ 15 and nothing fits (and n = 1 gives no k at all).",
    "The products are 68 and 57, which add to 125.")

add(B + "12", "Choose k pairs from {1, 2, …, 2009}, no number used twice, so that the k pair sums are all different and at most 2009. Find the largest possible k.", "803",
    "The 2k numbers used add to at least 1 + 2 + … + 2k = k(2k + 1).",
    "The k different sums add to at most 2009 + 2008 + … + (2010 − k) = 2009k − k(k − 1)/2.",
    "So 2k + 1 ≤ 2009 − (k − 1)/2, which gives 5k ≤ 4017 and k ≤ 803.",
    "803 works: pair 2j − 1 with 1607 − j for j = 1 to 402 (sums 1607 to 2008), and 2j with 1205 − j for j = 1 to 401 (sums 1206 to 1606). The numbers used are 1 to 1606, each once.")

add(B + "13", "A semicircle of radius 2 has ends A and B. Six points C₁, …, C₆ cut the arc into seven equal parts, and the twelve chords ACᵢ and BCᵢ are drawn. Let n be the product of their lengths. Find n mod 1000.", "672",
    "If Cₖ is k sevenths of the way from A, then ACₖ = 4 sin(kπ/14) and BCₖ = 4 cos(kπ/14).",
    "Each pair gives 16 sin(kπ/14)cos(kπ/14) = 8 sin(kπ/7).",
    "n = 8⁶ · ∏ sin(kπ/7) over k = 1 to 6, and that product is 7/2⁶.",
    "n = 2¹² · 7 = 28672, which leaves 672.")

add(B + "14", "A sequence has a₀ = 0 and a_(n+1) = (8/5)a_n + (6/5)√(4ⁿ − a_n²). Find ⌊a₁₀⌋.", "983",
    "Write a_n = 2ⁿ sin θ_n with 0 ≤ θ_n ≤ 90°. Then a_(n+1) = 2^(n+1)[(4/5) sin θ_n + (3/5) cos θ_n] = 2^(n+1) sin(θ_n + φ), where sin φ = 3/5, cos φ = 4/5.",
    "θ₁ = φ and θ₂ = 2φ, with sin 2φ = 24/25. Since 3φ passes 90°, θ₃ = 180° − 3φ, and then θ₄ = 180° − 2φ, which has the same sine as 2φ.",
    "From then on the sines alternate between 117/125 and 24/25, with 24/25 at every even index.",
    "a₁₀ = 1024 · 24/25 = 983.04, so the answer is 983.")

add(B + "15", "MN is a diameter of a circle of diameter 1. A and B lie on one semicircle, with A at its midpoint and MB = 3/5. C lies on the other semicircle. Let d be the distance between the points where chords AC and BC cross MN. The largest d is r − s√t with t squarefree. Find r + s + t.", "14",
    "Let V and W be where AC and BC cross MN. Comparing triangles MAC and NAC (their angles at M and N add to 180°), MV/VN = (MA · MC)/(NA · NC) = MC/NC.",
    "Let MC = sin θ and NC = cos θ. Then MV = sin θ/(sin θ + cos θ). For B, with MB = 3/5 and NB = 4/5, MW = 3 sin θ/(3 sin θ + 4 cos θ).",
    "Subtracting and writing t = tan θ: d = t/((t + 1)(3t + 4)) = 1/(3t + 7 + 4/t).",
    "3t + 4/t is smallest, 4√3, when t = 2/√3. So d is at most 1/(7 + 4√3) = 7 − 4√3.",
    "r + s + t = 7 + 4 + 3 = 14.")
