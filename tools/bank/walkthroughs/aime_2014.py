"""AIME 2014 I and II: our own restatements and worked solutions.

Every answer matches the official key and was recomputed by code on 2026-12-14.
"""
W, P = {}, {}
A, B = "OFF-AIMEI-2014-Q", "OFF-AIMEII-2014-Q"


def add(rid, problem, answer, *steps):
    P[rid] = problem
    W[rid] = {"answer": answer, "steps": list(steps)}


add(A + "1", "A shoe has 8 lace holes at the corners and along the long sides of a 50 mm by 80 mm rectangle: four holes on each 80 mm side, evenly spaced, with holes at all four corners. The lace runs straight across one 50 mm end, then zigzags diagonally from each hole to the next hole on the opposite side until it reaches the two holes at the far end. Each loose end must then stick out at least 200 mm for tying. What is the shortest possible lace length in mm?", "790",
    "Neighbouring holes on a long side are 80/3 mm apart, and the two long sides are 50 mm apart.",
    "Each diagonal step goes 50 mm across and 80/3 mm along, so it has length √(50² + (80/3)²) = √(28900/9) = 170/3 mm.",
    "Getting from the first pair of holes to the last pair takes 6 diagonal steps: 6 × 170/3 = 340 mm.",
    "Add the 50 mm straight piece and two free ends of 200 mm: 50 + 340 + 400 = 790 mm.")

add(A + "2", "Box one holds 4 green and 6 blue marbles. Box two holds 16 green and N blue marbles. One marble is drawn at random from each box, and the chance that the two marbles match in colour is 0.58. Find N.", "144",
    "P(both green) = (4/10)·16/(16+N) and P(both blue) = (6/10)·N/(16+N).",
    "So (6.4 + 0.6N)/(16 + N) = 0.58, which gives 6.4 + 0.6N = 9.28 + 0.58N.",
    "Then 0.02N = 2.88, so N = 144.")

add(A + "3", "How many fractions r with 0 < r < 1 have the property that, written in lowest terms, numerator plus denominator equals 1000?", "200",
    "Write r = n/(1000 − n). Since r < 1 we need n < 500.",
    "The fraction is in lowest terms exactly when gcd(n, 1000 − n) = gcd(n, 1000) = 1.",
    "The numbers from 1 to 999 coprime to 1000 number φ(1000) = 400, and they pair up as n and 1000 − n, one below 500 and one above.",
    "So there are 400/2 = 200 such fractions.")

add(A + "4", "Two cyclists ride beside a pair of east–west train tracks: Jon goes east and Steve goes west, each at 20 mph. Two trains of the same length run in opposite directions at different constant speeds. Each train takes exactly 1 minute to pass Jon. The westbound train takes 10 times as long as the eastbound train to pass Steve. The train length is m/n miles in lowest terms. Find m + n.", "49",
    "Let the eastbound train go e mph and the westbound w mph, with length L. Passing time is L divided by the relative speed.",
    "Passing Jon: L = (e − 20)/60 = (w + 20)/60, so e = w + 40.",
    "Passing Steve: L/(w − 20) = 10·L/(e + 20), so e + 20 = 10(w − 20). With e = w + 40 this gives w + 60 = 10w − 200, so w = 260/9.",
    "Then L = (260/9 + 20)/60 = (440/9)/60 = 22/27, and m + n = 22 + 27 = 49.")

add(A + "5", "S is the set of the 12 corners of a regular 12-sided polygon. Call a subset Q of S separable if some circle has every point of Q strictly inside it and every other point of S strictly outside it. Counting the empty set, how many separable subsets are there?", "134",
    "The corners lie on one circle. A second circle meets that circle in at most two points, so the corners inside it form one unbroken run of consecutive corners.",
    "Conversely every run of consecutive corners can be cut off this way, and so can the empty set and the whole set.",
    "A run of 1 to 11 consecutive corners is fixed by its starting corner (12 choices) and its length (11 choices): 132 runs.",
    "Adding the empty set and the full set gives 132 + 2 = 134.")

add(A + "6", "The parabolas y = 3(x − h)² + j and y = 2(x − h)² + k cross the y-axis at 2013 and 2014 respectively, and each one meets the x-axis at two positive whole numbers. Find h.", "36",
    "From the y-intercepts, j = 2013 − 3h² and k = 2014 − 2h².",
    "The first parabola is 3x² − 6hx + 2013, so its roots add to 2h and multiply to 671 = 11·61.",
    "The second is 2x² − 4hx + 2014, so its roots add to 2h and multiply to 1007 = 19·53.",
    "Factor pairs of 671 add to 672 or 72; factor pairs of 1007 add to 1008 or 72. The common sum is 72, so 2h = 72 and h = 36.")

add(A + "7", "Complex numbers w and z have |w| = 1 and |z| = 10. Let θ be the argument of (w − z)/z. The largest possible value of tan²θ is p/q in lowest terms. Find p + q.", "100",
    "(w − z)/z = w/z − 1, and w/z can be any point on the circle of radius 1/10 about 0.",
    "So (w − z)/z runs over the circle of radius 1/10 centred at −1. Its angle seen from 0 is extreme when the ray from 0 touches that circle.",
    "At tangency the right triangle has hypotenuse 1 and opposite side 1/10, so the adjacent side is √(99)/10 and tan²θ = (1/100)/(99/100) = 1/99.",
    "So p + q = 1 + 99 = 100.")

add(A + "8", "A positive integer N and its square N² end in the same four digits abcd, where the digit a is not 0. Find the three-digit number abc.", "937",
    "We need N² ≡ N (mod 10000), that is N(N − 1) divisible by 2⁴·5⁴ = 16·625.",
    "N and N − 1 share no factor, so one is divisible by 625 and the other by 16.",
    "N ≡ 1 (mod 625) and N ≡ 0 (mod 16) ends in 0625, which has a = 0, so it fails.",
    "N ≡ 0 (mod 625) and N ≡ 1 (mod 16): checking multiples of 625 gives 9375, so N ends in 9376 (and 9376² = 87909376 confirms it). So abc = 937.")

add(A + "9", "Let x₁ < x₂ < x₃ be the three real roots of √2014·x³ − 4029x² + 2 = 0. Find x₂(x₁ + x₃).", "2",
    "Put a = √2014, so 4029 = 2a² + 1 and the equation is a x³ − (2a² + 1)x² + 2 = 0.",
    "It factors as (ax − 1)(x² − 2ax − 2) = 0, which you can check by multiplying out.",
    "The roots are 1/a and a ± √(a² + 2). Since a − √(a² + 2) < 0 < 1/a < a + √(a² + 2), the middle root is x₂ = 1/a.",
    "The other two add to 2a, so x₂(x₁ + x₃) = (1/a)(2a) = 2.")

add(A + "10", "A disc of radius 1 sits outside and touching a fixed disc of radius 5 at point A. Let C be the small disc's centre and E the big disc's centre. The small disc rolls without slipping around the outside of the big one until it has itself turned a full 360°. Its centre is then at D, and the point of the small disc that started at A is now at B, so BD is parallel to AC. Then sin²(∠BEA) = m/n in lowest terms. Find m + n.", "58",
    "If the contact point moves through angle φ around E, the small disc turns through (5 + 1)/1 · φ = 6φ. A full turn means 6φ = 360°, so φ = 60°.",
    "Take E = (0, 0), A = (5, 0), C = (6, 0). Then D = 6(cos 60°, sin 60°) = (3, 3√3).",
    "Since BD is parallel to AC with the same direction and length, B = D + (A − C) = (2, 3√3).",
    "So sin²(∠BEA) = (3√3)²/(2² + (3√3)²) = 27/31, and m + n = 58.")

add(A + "11", "A counter starts at (0, 0) and makes six random unit steps, each up, down, left or right with equal chance. The probability that it finishes on the graph of |y| = |x| is m/n in lowest terms. Find m + n.", "391",
    "Use u = x + y and v = x − y: each step changes u by ±1 and v by ±1, independently and evenly. So the number of 6-step walks to (x, y) is C(6, (6+u)/2)·C(6, (6+v)/2).",
    "On |y| = |x| one of u, v is 0 and the other is 0, ±2, ±4 or ±6. The origin gives C(6,3)² = 400 walks.",
    "Points (±1, ±1): 4 × 15 × 20 = 1200. Points (±2, ±2): 4 × 6 × 20 = 480. Points (±3, ±3): 4 × 1 × 20 = 80.",
    "Total 2160 of 4⁶ = 4096 walks, so the probability is 2160/4096 = 135/256 and m + n = 391.")

add(A + "12", "Let A = {1, 2, 3, 4}. Two functions f and g from A to A are picked at random (they may be the same). The probability that the ranges of f and g share no element is m/n in lowest terms. Find m.", "453",
    "The number of functions from A onto a set of k elements is 1, 14, 36, 24 for k = 1, 2, 3, 4.",
    "If f has range R of size k, then g must map into the other 4 − k elements: (4 − k)⁴ ways.",
    "Range size 1: 4·1·3⁴ = 324. Size 2: 6·14·2⁴ = 1344. Size 3: 4·36·1 = 144. Size 4: 0. Total 1812.",
    "The probability is 1812/4⁸ = 1812/65536 = 453/16384, so m = 453.")

add(A + "13", "In square ABCD, E lies on AB, F on BC, G on CD and H on DA, with EG perpendicular to FH and EG = FH = 34. They cross at P, and the quadrilaterals AEPH, BFPE, CGPF, DHPG have areas in the ratio 269 : 275 : 405 : 411. Find the area of the square.", "850",
    "The ratios add to 1360. Pieces at A and D lie on one side of EG and make (269 + 411)/1360 = 1/2 of the square, so EG cuts the square in half and passes through its centre O.",
    "Pieces at A and B lie on one side of FH and make 544/1360 = 2/5 of the square. That side is a trapezoid of height s (the side), so AH + BF = 0.8s and FH's midpoint M is 0.1s closer to side AB than the centre O is.",
    "Let α be the angle between EG and side BC, so s = 34 cos α. Two perpendicular lines through O cut the square into four equal pieces of area s²/4. FH is the perpendicular through O moved by d = 0.1s cos α, which removes a strip of area 0.1s² from the A and B pieces.",
    "EG meets FH at P, the foot from O, and PM = 0.1s sin α. Splitting the strip along EG, the B piece loses d(17 + PF)/2 and the A piece loses d(17 + PH)/2, so their difference is d·(PH − PF)/2 = d·PM = 0.01s² sin α cos α.",
    "This difference equals 6/1360 of s², so sin α cos α = 15/34, sin 2α = 15/17 and cos 2α = 8/17.",
    "Then cos²α = (1 + 8/17)/2 = 25/34 and the area is s² = 34² · 25/34 = 850.")

add(A + "14", "Let m be the largest real solution of 3/(x−3) + 5/(x−5) + 17/(x−17) + 19/(x−19) = x² − 11x − 4. There are positive integers a, b, c with m = a + √(b + √c). Find a + b + c.", "263",
    "Add 4 to both sides as 1 to each fraction: 3/(x−3) + 1 = x/(x−3), and so on. The equation becomes x[1/(x−3) + 1/(x−5) + 1/(x−17) + 1/(x−19)] = x(x − 11).",
    "Ignore x = 0 and put t = x − 11: 1/(t+8) + 1/(t−8) + 1/(t+6) + 1/(t−6) = t, so 2t/(t² − 64) + 2t/(t² − 36) = t.",
    "For t ≠ 0, with u = t²: 2(u − 36) + 2(u − 64) = (u − 64)(u − 36), so u² − 104u + 2504 = 0 and u = 52 ± √200.",
    "The largest solution is t = √(52 + √200), so m = 11 + √(52 + √200) and a + b + c = 11 + 52 + 200 = 263.")

add(A + "15", "Triangle ABC has AB = 3, BC = 4, CA = 5. A circle through B meets AB again at E, BC again at D, and CA at F and G. Given EF = DF and DG/EG = 3/4, the length DE equals a√b/c with a and c coprime and b squarefree. Find a + b + c.", "41",
    "Put B = (0, 0), C = (4, 0), A = (0, 3). The angle at B is 90°, so DE is a diameter and F, G sit on the arc facing B.",
    "EF = DF makes F the midpoint of arc DE, so BF bisects angle B. The bisector meets AC with AF : FC = 3 : 4, so F = (12/7, 12/7).",
    "Chords DG and EG subtend angles ∠DBG and ∠EBG at B, which add to 90°, so DG/EG = tan∠DBG = 3/4. Line BG has slope 3/4 and meets AC at its midpoint G = (2, 3/2).",
    "Write the circle as x² + y² + px + qy = 0 (it passes through B). F gives p + q = −24/7 and G gives 2p + 1.5q = −25/4, so p = −31/14 and q = −17/14.",
    "So BD = 31/14 and BE = 17/14, and DE = √(31² + 17²)/14 = √1250/14 = 25√2/14. The answer is 25 + 2 + 14 = 41.")

add(B + "1", "Abe can paint a room alone in 15 hours. Bea paints 50% faster than Abe, and Coe paints twice as fast as Abe. Abe works alone for 1.5 hours, then Bea joins until half the room is done, then Coe joins too until the room is finished. How many minutes after Abe started is the room finished?", "334",
    "Rates in rooms per hour: Abe 1/15, Bea 1/10, Coe 2/15.",
    "Abe alone for 1.5 h paints 1/10 of the room.",
    "Abe and Bea together paint 1/6 per hour, and need another 2/5 to reach half: 2.4 h.",
    "All three paint 3/10 per hour and need the last 1/2: 5/3 h.",
    "Total 1.5 + 2.4 + 5/3 = 167/30 h = 334 minutes.")

add(B + "2", "A study tracks three risk factors A, B and C in a group of men. For each factor, the chance that a random man has that factor only is 0.1. For each pair, the chance he has exactly that pair is 0.14. Given that he has A and B, the chance he has all three is 1/3. Given that he does not have A, the chance he has none of the three is p/q in lowest terms. Find p + q.", "76",
    "Let x be the chance of all three. Having A and B means exactly A, B or all three, so x/(x + 0.14) = 1/3 and x = 0.07.",
    "P(none) = 1 − 3(0.1) − 3(0.14) − 0.07 = 0.21.",
    "P(A) = 0.1 + 0.14 + 0.14 + 0.07 = 0.45, so P(not A) = 0.55.",
    "P(none | not A) = 0.21/0.55 = 21/55, and p + q = 76.")

add(B + "3", "A rectangle has sides a and 36, with hinges at its corners and at the midpoints of the two sides of length 36. Pushing the two sides of length a towards each other while keeping them parallel turns it into a convex hexagon. When those sides are 24 apart, the hexagon has the same area as the original rectangle. Find a².", "720",
    "Each bent side of 36 becomes two 18-long pieces meeting at the hinge. They span 24 between the parallel sides, so each piece rises 12 and juts out √(18² − 12²) = √180.",
    "The hexagon is a 24-by-a rectangle plus two triangles with base 24 and height √180, so its area is 24a + 24√180.",
    "Setting this equal to 36a gives 12a = 24√180, so a = 2√180 and a² = 720.")

add(B + "4", "Digits a, b, c (not necessarily different) make the repeating decimals 0.ababab… and 0.abcabc… add up to 33/37. Find the three-digit number abc.", "447",
    "0.ababab… = (10a + b)/99 and 0.abcabc… = (100a + 10b + c)/999.",
    "Multiply the equation by 999: 111(10a + b)/11 + (100a + 10b + c) = 891.",
    "For the first term to be a whole number, 11 must divide 10a + b, so b = a and 10a + b = 11a. Then 111a + 110a + c = 891, so 221a + c = 891.",
    "With c a digit, a = 4 and c = 7, so abc = 447.")

add(B + "5", "Real numbers r and s are roots of p(x) = x³ + ax + b, and r + 4 and s − 3 are roots of q(x) = x³ + ax + b + 240. Find the sum of all possible values of |b|.", "420",
    "Neither cubic has an x² term, so the roots add to 0. The third roots are −(r + s) for p and −(r + s + 1) for q.",
    "Matching the x coefficient a: rs − (r + s)² = (r + 4)(s − 3) − (r + s + 1)². This simplifies to 5r − 2s + 13 = 0, so s = (5r + 13)/2.",
    "Matching constants: b = rs(r + s) and b + 240 = (r + 4)(s − 3)(r + s + 1). Subtracting and using s = (5r + 13)/2 gives 27(r² + 4r − 5) = 0, so r = 1 or r = −5.",
    "r = 1, s = 9 gives b = 9·10 = 90. r = −5, s = −6 gives b = 30·(−11) = −330.",
    "The sum of the values of |b| is 90 + 330 = 420.")

add(B + "6", "Charles has a fair die and a loaded die that shows six with probability 2/3 and each other face with probability 1/15. He picks one die at random and rolls it three times. Given that the first two rolls were sixes, the probability the third roll is a six is p/q in lowest terms. Find p + q.", "167",
    "Chance of two sixes: fair die 1/36, loaded die 4/9 = 16/36.",
    "Given two sixes, the die is fair with probability 1/17 and loaded with probability 16/17.",
    "So the third roll is a six with probability (1/17)(1/6) + (16/17)(2/3) = 1/102 + 64/102 = 65/102.",
    "p + q = 65 + 102 = 167.")

add(B + "7", "Let f(x) = (x² + 3x + 2)^(cos πx). Find the sum of all positive integers n for which |log₁₀ f(1) + log₁₀ f(2) + … + log₁₀ f(n)| = 1.", "21",
    "log f(k) = cos(πk)·log((k+1)(k+2)) = (−1)^k [log(k+1) + log(k+2)], all logs base 10.",
    "The sum telescopes. For even n it is log(n + 2) − log 2 = log((n + 2)/2). For odd n it is −log 2 − log(n + 2) = −log(2(n + 2)).",
    "Even n: (n + 2)/2 = 10 gives n = 18 (the value 1/10 is impossible). Odd n: 2(n + 2) = 10 gives n = 3.",
    "The sum is 3 + 18 = 21.")

add(B + "8", "Circle C has radius 2 and diameter AB. Circle D sits inside C and touches it at A. Circle E sits inside C, touches C, touches D from outside, and touches line AB. The radius of D is three times the radius of E and can be written √m − n with m, n positive integers. Find m + n.", "254",
    "Put C's centre at O = (0, 0), A = (−2, 0). If E has radius r, D has radius 3r and centre (3r − 2, 0), and E's centre is (x, r).",
    "E inside C and touching: x² + r² = (2 − r)², so x² = 4 − 4r.",
    "E touching D: (x + 2 − 3r)² + r² = 16r². Using x² = 4 − 4r this gives x = (3r² + 8r − 4)/(2 − 3r).",
    "Square and substitute x² = 4 − 4r: r²(9r² + 84r − 44) = 0, so r = (−84 + 24√15)/18.",
    "Then 3r = 4√15 − 14 = √240 − 14, and m + n = 240 + 14 = 254.")

add(B + "9", "Ten chairs stand in a circle. How many subsets of the chairs include at least three chairs in a row?", "581",
    "Count the complement: subsets with no three neighbouring chairs, written as a circular string of 0s and 1s with no run 111.",
    "Let L(m) count straight strings of length m with no 111: L = 1, 2, 4, 7, 13, 24, 44, 81, 149 for m = 0 to 8 (each term is the sum of the previous three).",
    "Cut the circle by its leading run of i ones and trailing run of j ones, each next to a 0, with i + j ≤ 2. The middle part has length 8 − i − j.",
    "(i, j) = (0, 0) gives 149; (1, 0) and (0, 1) give 81 each; (2, 0), (0, 2), (1, 1) give 44 each. Total 443 subsets with no three in a row.",
    "So 1024 − 443 = 581 subsets contain three chairs in a row.")

add(B + "10", "Let z be a complex number with |z| = 2014. Let P be the polygon whose vertices are z and every w satisfying 1/(z + w) = 1/z + 1/w. The area of P is n√3 for an integer n. Find n mod 1000.", "147",
    "Clearing fractions: zw = (z + w)², so w² + zw + z² = 0.",
    "So w = zω or zω², where ω is a primitive cube root of 1. With z itself, the three vertices form an equilateral triangle inscribed in the circle of radius 2014.",
    "Its area is (3√3/4)·2014², so n = 3·2014²/4 = 3·1007² = 3042147.",
    "n mod 1000 = 147.")

add(B + "11", "In triangle RED, angle R is 75°, angle E is 45° and RD = 1. M is the midpoint of RD. Point C on side ED makes RC perpendicular to EM. Extend DE past E to a point A with CA = AR. Then AE = (a − √b)/c with a, c coprime and b a positive integer. Find a + b + c.", "56",
    "Angle D is 60°. Drop the perpendicular from R to line ED with foot F. Then RF = sin 60° = √3/2, FD = 1/2, and because angle E is 45°, EF = √3/2.",
    "Coordinates with F = (0, 0), R = (0, √3/2), E = (−√3/2, 0), D = (1/2, 0). Then M = (1/4, √3/4).",
    "C = (c, 0) with RC · EM = 0: c(1/4 + √3/2) − 3/8 = 0, so c = 3/(2(1 + 2√3)) = (6√3 − 3)/22.",
    "A lies on line ED left of F with AR = AC = AF + c, so AF² + 3/4 = (AF + c)², giving AF = (3/4 − c²)/(2c) = (7 + 8√3)/22.",
    "AE = AF − EF = (7 + 8√3)/22 − √3/2 = (7 − 3√3)/22 = (7 − √27)/22. So a + b + c = 7 + 27 + 22 = 56.")

add(B + "12", "The angles of triangle ABC satisfy cos 3A + cos 3B + cos 3C = 1. Two sides are 10 and 13. The largest possible length of the third side is √m for a positive integer m. Find m.", "399",
    "For angles adding to 180°, cos 3A + cos 3B + cos 3C = 1 − 4 sin(3A/2) sin(3B/2) sin(3C/2).",
    "So one of the sines is 0, which forces one angle to be 120°.",
    "The third side is longest when the 120° angle sits between the sides 10 and 13: c² = 100 + 169 + 2·10·13·(1/2) = 399.",
    "So m = 399.")

add(B + "13", "Ten adults throw their shoes into a pile. A child pairs each left shoe with a random right shoe. The probability that for every k from 1 to 4, no k of the child's pairs use the shoes of exactly k adults, is m/n in lowest terms. Find m + n.", "28",
    "The pairing is a random permutation of the 10 adults. A set of k pairs using exactly k adults' shoes is a union of cycles with total length k.",
    "So we need every cycle to have length at least 5: either one 10-cycle or two 5-cycles.",
    "One 10-cycle: 9! = 362880 permutations. Two 5-cycles: C(10,5)/2 · 4!·4! = 126 · 576 = 72576.",
    "Probability (362880 + 72576)/10! = 435456/3628800 = 3/25, so m + n = 28.")

add(B + "14", "In triangle ABC, AB = 10, angle A is 30° and angle C is 45°. On line BC, H is the foot of the altitude from A, D is where the bisector of angle A lands, and M is the midpoint of BC. N is the midpoint of HM, and P on ray AD has PN perpendicular to BC. Then AP² = m/n in lowest terms. Find m + n.", "77",
    "The angle bisector from A meets the circumcircle again at L, the midpoint of arc BC. L lies on the perpendicular bisector of BC, so it projects onto BC at M.",
    "Projecting along line AL onto BC, A goes to H and L goes to M. N is the midpoint of HM, so P is the midpoint of AL.",
    "The circumradius is R = AB/(2 sin C) = 10/√2 = 5√2. Angle B is 105°, and AL = 2R cos((B − C)/2) = 2·5√2·cos 30° = 5√6.",
    "So AP = 5√6/2 and AP² = 150/4 = 75/2, giving m + n = 77.")

add(B + "15", "For a positive integer k, let p(k) be the smallest prime not dividing k, and let X(k) be the product of all primes below p(k) (with X(k) = 1 when p(k) = 2). Start with x₀ = 1 and set x_{n+1} = x_n·p(x_n)/X(x_n). Find the smallest t with x_t = 2090.", "149",
    "Each x_n is a product of distinct primes. Write it as a binary number: digit i is 1 when the i-th prime (2, 3, 5, 7, …) divides x_n.",
    "The rule multiplies by the first missing prime and divides out all smaller primes. In binary this is exactly adding 1: the lowest 0 becomes 1 and the 1s below it become 0.",
    "So x_n corresponds to n written in binary.",
    "2090 = 2·5·11·19, the primes number 0, 2, 4 and 7, so t = 1 + 4 + 16 + 128 = 149.")
