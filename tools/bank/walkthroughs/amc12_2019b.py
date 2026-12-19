"""AMC 12B 2019: our own restatements and step-by-step solutions (answers checked by code). Problems 10, 15, 19 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2019-Q"

q(A + "1", "A container 5/6 full of water is poured into an empty second container, which ends up 3/4 full. What is the ratio of the first container's volume to the second's?",
  "(D) 9/10",
  "The amount of water is the same in both.",
  ["(5/6) V1 = (3/4) V2.", "V1/V2 = (3/4)/(5/6) = 18/20 = 9/10."],
  "The first is smaller, which fits: 5/6 of it fills less than all of the second.",
  "Dividing the other way gives 10/9.",
  ["5/8", "4/5", "7/8", "9/10", "11/12"])

q(A + "2", "Which n is a counterexample to: 'If n is not prime, then n - 2 is prime'?",
  "(E) 27",
  "A counterexample needs n not prime and n - 2 not prime.",
  ["11 and 19 are prime, so they cannot be counterexamples.", "15 - 2 = 13 and 21 - 2 = 19 are prime. 27 - 2 = 25 = 5 x 5 is not prime."],
  "27 = 3 x 9 is not prime, so the 'if' part holds and the 'then' part fails.",
  "Picking a prime n, which makes the 'if' part false.",
  ["11", "15", "19", "21", "27"])

q(A + "3", "Which rigid motion sends A(-2, 1) to A'(2, -1) and B(-1, 4) to B'(1, -4)?",
  "(E) clockwise rotation about the origin by 180 degrees",
  "Look at how the coordinates change.",
  ["Both points go from (x, y) to (-x, -y).", "That is a half-turn about the origin (clockwise or counterclockwise is the same for 180 degrees)."],
  "A reflection in an axis would change only one sign.",
  "Choosing a reflection because one point seems to flip.",
  ["reflection in the y-axis", "counterclockwise rotation about the origin by 90 degrees", "translation 3 right and 5 down", "reflection in the x-axis", "clockwise rotation about the origin by 180 degrees"])

q(A + "4", "A positive integer n satisfies (n + 1)! + (n + 2)! = 440 n!. What is the sum of the digits of n?",
  "(C) 10",
  "Divide everything by n!.",
  ["(n + 1) + (n + 2)(n + 1) = 440, so (n + 1)(n + 3) = 440.", "440 = 20 x 22, so n = 19, digit sum 10."],
  "20! + 21! = 19!(20 + 420) = 440 x 19!.",
  "Writing (n + 2)! / n! as n + 2 instead of (n + 1)(n + 2).",
  ["2", "5", "10", "12", "15"])

q(A + "5", "Casper can buy exactly 12 red candies, or 14 green, or 15 blue, or n purple candies at 20 cents each. Prices are whole cents. What is the smallest n?",
  "(B) 21",
  "His money is a multiple of 12, 14 and 15, and also of 20.",
  ["lcm(12, 14, 15) = 420.", "420 is also a multiple of 20, so the smallest amount is 420 cents and n = 21."],
  "420/12 = 35, 420/14 = 30, 420/15 = 28 cents: all whole.",
  "Forgetting the 14 and getting a smaller total.",
  ["18", "21", "24", "25", "28"])

q(A + "6", "Points A and B are 10 apart. How many points C make triangle ABC have perimeter 50 and area 100?",
  "(A) 0",
  "Area 100 fixes C's distance from line AB.",
  ["Height from C = 2 x 100 / 10 = 20.", "AC + BC is smallest when C is on the perpendicular bisector: 2 sqrt(25 + 400) = 2 sqrt 425, about 41.2.", "So the perimeter is at least about 51.2, never 50. No points."],
  "Needed AC + BC = 40, but the minimum is 41.2.",
  "Assuming some point always works because there are two free coordinates.",
  ["0", "2", "4", "8", "infinitely many"])

q(A + "7", "What is the sum of all real x for which the median of 4, 6, 8, 17, x equals the mean?",
  "(A) -5",
  "The median is 6, x or 8 depending on where x sits.",
  ["Mean = (35 + x)/5.", "x <= 6: median 6, so 35 + x = 30, x = -5 (valid). 6 <= x <= 8: x = 35/4, not in range. x >= 8: 35 + x = 40 gives x = 5, not in range.", "Only x = -5, so the sum is -5."],
  "Data -5, 4, 6, 8, 17: mean 30/5 = 6 = median.",
  "Keeping 35/4 without checking it lies between 6 and 8.",
  ["-5", "0", "5", "15/4", "35/4"])

q(A + "8", "Let f(x) = x^2 (1 - x)^2. Find f(1/2019) - f(2/2019) + f(3/2019) - ... + f(2017/2019) - f(2018/2019).",
  "(A) 0",
  "f(x) = f(1 - x).",
  ["Pair the term k/2019 with (2019 - k)/2019. They are equal by symmetry.", "k and 2019 - k have opposite parity, so one has + and the other -. Every pair cancels."],
  "The 2018 terms split exactly into 1009 pairs.",
  "Trying to compute the terms one by one.",
  ["0", "1/2019^4", "2018^2/2019^4", "2020^2/2019^4", "1"])

q(A + "9", "For how many integers x do log2 x, log4 x and 3 form the sides of a triangle with positive area?",
  "(B) 59",
  "Write t = log4 x; then log2 x = 2t.",
  ["Sides 2t, t, 3. Triangle rules: t + 3 > 2t gives t < 3, and 3t > 3 gives t > 1.", "1 < log4 x < 3 means 4 < x < 64.", "Integers 5 to 63: 59 of them."],
  "x = 4 gives sides 2, 1, 3: flat, so excluded.",
  "Including the end points 4 and 64.",
  ["57", "59", "61", "62", "63"])

q(A + "11", "How many unordered pairs of edges of a cube lie in a common plane?",
  "(D) 42",
  "Two edges share a plane if they are parallel or meet.",
  ["Each edge is parallel to 3 others and meets 4 others (2 at each end).", "So each edge pairs with 7 edges. 12 x 7 / 2 = 42."],
  "The other 66 - 42 = 24 pairs are skew.",
  "Counting only edges that meet (24).",
  ["12", "28", "36", "42", "66"])

q(A + "12", "Isosceles right triangle ABC has legs AB = BC = 1. On its hypotenuse AC, right triangle ACD (right angle at C) is built outward, with the same perimeter as ABC. What is sin(2 angle BAD)?",
  "(D) 7/9",
  "Use the equal perimeters to find CD.",
  ["AC = sqrt 2, so perimeter 2 + sqrt 2. With CD = x: sqrt 2 + x + sqrt(2 + x^2) = 2 + sqrt 2.", "sqrt(2 + x^2) = 2 - x gives x = 1/2 and AD = 3/2.", "Angle BAD = 45 + phi with sin phi = 1/3. sin(90 + 2 phi) = cos 2 phi = 1 - 2/9 = 7/9."],
  "Triangle ACD: sqrt 2, 1/2, 3/2 satisfies 2 + 1/4 = 9/4.",
  "Forgetting the 45 degree angle BAC.",
  ["1/3", "sqrt 2/2", "3/4", "7/9", "sqrt 3/2"])

q(A + "13", "A red and a green ball are each tossed into bin k with probability 2^(-k), independently. What is the probability that the red ball lands in a higher bin?",
  "(C) 1/3",
  "Find the chance of the same bin, then use symmetry.",
  ["Same bin: sum of 4^(-k) = 1/3.", "Higher and lower are equally likely: (1 - 1/3)/2 = 1/3."],
  "1/3 + 1/3 + 1/3 = 1.",
  "Forgetting ties and answering 1/2.",
  ["1/4", "2/7", "1/3", "3/8", "3/7"])

q(A + "14", "Let S be the divisors of 100000. How many numbers are a product of two different elements of S?",
  "(C) 117",
  "100000 = 2^5 5^5, so products are 2^a 5^b with a, b from 0 to 10.",
  ["That is 11 x 11 = 121 candidates.", "Each can be split into two different divisors unless it is 1, 2^10, 5^10 or 2^10 5^10 (those force equal factors).", "121 - 4 = 117."],
  "Direct computer check gives 117.",
  "Forgetting the distinct rule and answering 121.",
  ["98", "100", "117", "119", "121"])

q(A + "16", "Lily pads are numbered 0 to 11. Pads 3 and 6 have predators; pad 10 has food. A frog starts at 0 and each hop goes +1 or +2 with equal chance. What is the probability it reaches 10 without landing on 3 or 6?",
  "(A) 15/256",
  "To pass 3 it must land on 2 and jump; to pass 6 it must land on 5 and jump.",
  ["Reach 2 from 0: 1/2 (jump) + 1/4 (two steps) = 3/4. Then jump to 4: 1/2.", "From 4 step to 5: 1/2. Then jump to 7: 1/2.", "From 7 reach 10: 1+1+1, 1+2, 2+1 give 1/8 + 1/4 + 1/4 = 5/8. Product 3/4 x 1/2 x 1/2 x 1/2 x 5/8 = 15/256."],
  "Exact computer check gives 15/256.",
  "Adding probabilities that must be multiplied.",
  ["15/256", "1/16", "15/128", "1/8", "1/4"])

q(A + "17", "How many nonzero complex z make 0, z and z^3 three distinct corners of an equilateral triangle?",
  "(D) 4",
  "z^3 is z turned by 60 degrees either way about 0.",
  ["Equilateral with 0: z^3 = z e^(i pi/3) or z e^(-i pi/3).", "So z^2 = e^(i pi/3) or e^(-i pi/3), each with 2 roots: 4 values.", "Each has |z| = 1 and z^3 different from z, so all are valid."],
  "|z^3| = |z| is needed, which forces |z| = 1, as found.",
  "Counting only one rotation direction.",
  ["0", "1", "2", "4", "infinitely many"])

q(A + "18", "Pyramid ABCDE has square base ABCD of side 3 and edge AE = 6 perpendicular to the base. P is 1/3 of the way from B to E, Q is 1/3 of the way from D to E, and R is 2/3 of the way from C to E. What is the area of triangle PQR?",
  "(C) 2 sqrt 2",
  "Put the pyramid on coordinates.",
  ["A = (0,0,0), B = (3,0,0), C = (3,3,0), D = (0,3,0), E = (0,0,6). Then P = (2,0,2), Q = (0,2,2), R = (1,1,4).", "PQ = sqrt 8 and PR = QR = sqrt 6, an isosceles triangle.", "Height = sqrt(6 - 2) = 2, so area = sqrt 8 x 2 / 2 = 2 sqrt 2."],
  "The cross-product formula gives the same 2.83.",
  "Measuring 'one third of the way' from E instead of from B.",
  ["3 sqrt 2/2", "3 sqrt 3/2", "2 sqrt 2", "2 sqrt 3", "3 sqrt 2"])

q(A + "20", "A(6, 13) and B(12, 11) lie on a circle, and the tangents at A and B meet on the x-axis. What is the circle's area?",
  "(C) 85 pi/8",
  "The tangents meet on the perpendicular bisector of AB, which also holds the centre.",
  ["Midpoint M = (9, 12); the bisector has direction (1, 3). It meets y = 0 at T = (5, 0).", "AM = sqrt 10 and TM = sqrt 160. In right triangle OAT, AM is the altitude, so AM^2 = OM x MT, giving OM = 10/sqrt 160.", "r^2 = AM^2 + OM^2 = 10 + 100/160 = 85/8."],
  "Coordinates of the centre computed directly give the same r^2 = 10.625.",
  "Using TA as the radius.",
  ["83 pi/8", "21 pi/2", "85 pi/8", "43 pi/4", "87 pi/8"])

q(A + "21", "How many quadratics ax^2 + bx + c (real, a not 0) have their set of roots equal to their set of coefficients {a, b, c}?",
  "(B) 4",
  "Call the roots r and s, label a = r, and try each choice for b and c.",
  ["b = c = r: roots r, r with sum -1 and product 1 has no real r.", "b = r, c = s: r + s = -1 and rs = s/r. s = 0 gives -x^2 - x; r = 1 gives x^2 + x - 2.", "b = s, c = r: rs = 1, which leads to r^3 + r + 1 = 0, one real root: one polynomial. b = c = s: r = 1, s = -1/2 gives x^2 - x/2 - 1/2. Total 4."],
  "x^2 + x - 2 = (x - 1)(x + 2): roots {1, -2}, coefficients {1, 1, -2}.",
  "Counting the same polynomial twice by swapping r and s.",
  ["3", "4", "5", "6", "infinitely many"])

q(A + "22", "x0 = 5 and x_(n+1) = (x_n^2 + 5x_n + 4)/(x_n + 6). Let m be the first index with x_m <= 4 + 1/2^20. Which interval holds m?",
  "(C) [81, 242]",
  "Track y_n = x_n - 4.",
  ["Then y_(n+1) = y_n (y_n + 9)/(y_n + 10). The factor is between 9/10 and 10/11 while 0 < y <= 1.", "So (9/10)^n <= y_n <= (10/11)^n with y0 = 1.", "Need y_m <= 2^-20: m is at least 20 ln2/ln(10/9), about 132, and at most 20 ln2/ln(11/10), about 146."],
  "Exact high-precision iteration gives m = 133.",
  "Using the factor 9/10 alone and claiming an exact value.",
  ["[9, 26]", "[27, 80]", "[81, 242]", "[243, 728]", "[729, infinity)"])

q(A + "23", "How many 0-1 strings of length 19 start and end with 0, have no two 0s in a row and no three 1s in a row?",
  "(C) 65",
  "The string is single 0s separated by blocks of one or two 1s.",
  ["With k blocks there are k + 1 zeros, so the blocks hold 18 - k ones, each 1 or 2: k <= 18 - k <= 2k, so 6 <= k <= 9.", "The number of blocks of size 2 is 18 - 2k, chosen among k blocks: C(6,6), C(7,4), C(8,2), C(9,0).", "1 + 35 + 28 + 1 = 65."],
  "A computer check of all strings gives 65.",
  "Forgetting that the string must start and end with 0.",
  ["55", "60", "65", "70", "75"])

q(A + "24", "Let w = -1/2 + (sqrt 3/2) i. S is the set of a + bw + cw^2 with a, b, c each between 0 and 1. What is the area of S?",
  "(C) 3 sqrt 3/2",
  "S is the sum of three unit segments in the directions 1, w, w^2.",
  ["The sum of three segments in different directions is a hexagon.", "Its area is the sum of the parallelogram areas of each pair: three pairs, each with angle 120 degrees, area sin 120 = sqrt 3/2.", "Total 3 sqrt 3/2: a regular hexagon of side 1."],
  "Regular hexagon of side 1 has area 6 x sqrt 3/4 = 3 sqrt 3/2.",
  "Treating S as a triangle with corners 1, w, w^2.",
  ["sqrt 3/2", "3 sqrt 3/4", "3 sqrt 3/2", "pi sqrt 3/2", "pi"])

q(A + "25", "Convex quadrilateral ABCD has BC = 2 and CD = 6. The centroids of ABC, BCD and ACD form an equilateral triangle. What is the largest possible area of ABCD?",
  "(C) 12 + 10 sqrt 3",
  "Differences of centroids are thirds of differences of corners.",
  ["G(ABC) - G(BCD) = (A - D)/3, G(BCD) - G(ACD) = (B - A)/3, G(ABC) - G(ACD) = (B - D)/3. So triangle ABD is equilateral.", "BD^2 = 4 + 36 - 24 cos C. Area = (sqrt 3/4) BD^2 + (1/2)(2)(6) sin C = 10 sqrt 3 + 6 sin C - 6 sqrt 3 cos C.", "6 sin C - 6 sqrt 3 cos C = 12 sin(C - 60), at most 12. Maximum 12 + 10 sqrt 3."],
  "At C = 150 degrees everything is consistent and convex.",
  "Assuming triangle BCD is the equilateral one.",
  ["27", "16 sqrt 3", "12 + 10 sqrt 3", "9 + 12 sqrt 3", "30"])
