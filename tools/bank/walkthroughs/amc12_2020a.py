"""AMC 12A 2020: our own restatements and step-by-step solutions (answers checked by code). Problems 2 and 6 need their figures and stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2020-Q"

q(A + "1", "Carlos takes 70% of a pie. Maria takes one third of what is left. What percent of the pie remains?",
  "(C) 20%",
  "Work with what is left after each person.",
  ["After Carlos: 30% remains.", "Maria takes a third of 30%, which is 10%, leaving 20%."],
  "70 + 10 + 20 = 100.",
  "Taking a third of the whole pie instead of the remainder.",
  ["10%", "15%", "20%", "30%", "35%"])

q(A + "3", "A driver goes 2 hours at 60 mph, getting 30 miles per gallon. She earns $0.50 per mile and pays $2.00 per gallon for gas. What is her net pay per hour?",
  "(E) $26",
  "Find total earnings and total fuel cost, then divide by the hours.",
  ["Distance 120 miles, so pay is $60.", "Fuel: 120/30 = 4 gallons, costing $8.", "Net $52 over 2 hours: $26 per hour."],
  "Per hour: 60 miles earn $30 and use 2 gallons ($4); 30 - 4 = 26.",
  "Forgetting to divide by 2 hours at the end.",
  ["20", "22", "24", "25", "26"])

q(A + "4", "How many 4-digit numbers using only even digits are divisible by 5?",
  "(B) 100",
  "Divisible by 5 and even last digit forces the last digit 0.",
  ["First digit: 2, 4, 6 or 8 (4 ways, no 0).", "Two middle digits: 5 ways each. Last digit: 0.", "4 x 5 x 5 = 100."],
  "Example: 2480 fits all rules.",
  "Allowing 0 as the first digit gives 125.",
  ["80", "100", "125", "200", "500"])

q(A + "5", "The integers -10 to 14 are arranged in a 5 by 5 magic square (all rows, columns and both diagonals have the same sum). What is that sum?",
  "(C) 10",
  "The five rows together use every number once.",
  ["Sum of -10 to 14: 25 numbers with average 2, so 50.", "Five equal rows share it: 50/5 = 10."],
  "The middle number is 2, and a row of five averaging 2 sums to 10.",
  "Dividing by 25 instead of 5.",
  ["2", "5", "10", "25", "50"])

q(A + "7", "Seven cubes of side 7, 6, 5, 4, 3, 2, 1 are stacked from largest at the bottom to smallest on top. What is the total exposed surface area, bottom included?",
  "(B) 658",
  "Split into side faces, the bottom, and the visible tops.",
  ["Side faces: 4(49 + 36 + 25 + 16 + 9 + 4 + 1) = 4 x 140 = 560.", "Bottom: 49.", "Visible parts of the tops, looked at from above, cover exactly the bottom square: 49. Total 658."],
  "Tops: (49 - 36) + (36 - 25) + ... + 1 = 49.",
  "Counting each full top face, which double counts the covered parts.",
  ["644", "658", "664", "720", "749"])

q(A + "8", "What is the median of the 4040 numbers 1, 2, ..., 2020 and 1^2, 2^2, ..., 2020^2?",
  "(C) 1976.5",
  "The median is the average of the 2020th and 2021st smallest.",
  ["Squares at most 2020: 1^2 to 44^2 (44^2 = 1936).", "For m from 1936 to 2020, the count of numbers at most m is m + 44.", "m + 44 = 2020 gives m = 1976 as the 2020th, then 1977 is the 2021st. Median 1976.5."],
  "Sorting the full list by computer gives 1976.5.",
  "Forgetting the small squares and answering 2020.5 or 1010.5.",
  ["1974.5", "1975.5", "1976.5", "1977.5", "1978.5"])

q(A + "9", "How many solutions does tan(2x) = cos(x/2) have for x from 0 to 2 pi?",
  "(E) 5",
  "Count crossings on each branch of tan(2x).",
  ["tan(2x) has breaks at pi/4, 3pi/4, 5pi/4, 7pi/4: three full branches from -infinity to +infinity, plus a half branch at each end.", "cos(x/2) moves smoothly between 1 and -1, so each full branch crosses it once: 3.", "First half branch rises from 0 to infinity, starting below 1: one crossing. Last half branch rises from -infinity to 0, ending above -1: one crossing. Total 5."],
  "A fine numerical scan finds exactly 5 sign changes.",
  "Counting only the full branches.",
  ["1", "2", "3", "4", "5"])

q(A + "10", "The unique positive integer n has log2(log16 n) = log4(log4 n). What is the digit sum of n?",
  "(E) 13",
  "Write everything with L = log2 n.",
  ["log16 n = L/4 and log4 n = L/2.", "log4(L/2) = (1/2) log2(L/2), so 2 log2(L/4) = log2(L/2), i.e. (L/4)^2 = L/2.", "L = 8, n = 256, digit sum 13."],
  "log16 256 = 2 and log2 2 = 1; log4 256 = 4 and log4 4 = 1.",
  "Forgetting to change the outer base 4 into base 2.",
  ["4", "7", "8", "11", "13"])

q(A + "11", "A frog starts at (1, 2) and hops 1 unit up, down, left or right at random until it hits the boundary of the square with corners (0,0) and (4,4). What is the probability it ends on a vertical side?",
  "(B) 5/8",
  "Use symmetry to fill in the neighbouring points.",
  ["The centre (2, 2) gives 1/2 by symmetry. So do (1, 1) and (1, 3): the diagonal mirror swaps vertical and horizontal sides.", "From (1, 2): left hits a vertical side (1); the other three moves give 1/2 each.", "Probability = (1 + 1/2 + 1/2 + 1/2)/4 = 5/8."],
  "Solving the 9-point system exactly gives 0.625.",
  "Thinking (1, 1) favours the vertical side because it is next to x = 0.",
  ["1/2", "5/8", "2/3", "3/4", "7/8"])

q(A + "12", "Line 3x - 5y + 40 = 0 is turned 45 degrees counterclockwise about (20, 20). Where does the new line cross the x-axis?",
  "(B) 15",
  "(20, 20) is on the line, so it stays fixed; only the slope turns.",
  ["Old slope 3/5. New slope tan(theta + 45) = (3/5 + 1)/(1 - 3/5) = 4.", "New line through (20, 20) with slope 4: x-intercept at 20 - 20/4 = 15."],
  "3(20) - 5(20) + 40 = 0 confirms (20, 20) is on the line.",
  "Rotating about the origin instead of (20, 20).",
  ["10", "15", "20", "25", "30"])

q(A + "13", "Integers a, b, c > 1 satisfy (N (N N^(1/c))^(1/b))^(1/a) = N^(25/36) for all N > 1. What is b?",
  "(B) 3",
  "Compare exponents of N.",
  ["Exponent: 1/a + 1/(ab) + 1/(abc) = 25/36.", "a = 2 (a = 3 makes the total under 1/2). Then 1/b + 1/(bc) = 7/18.", "b = 2 needs 1/c negative; b = 3 gives 1/(3c) = 1/18, so c = 6."],
  "1/2 + 1/6 + 1/36 = 25/36.",
  "Adding the roots' exponents without dividing by the outer roots.",
  ["2", "3", "4", "5", "6"])

q(A + "14", "A regular octagon ABCDEFGH has area n; quadrilateral ACEG has area m. What is m/n?",
  "(B) sqrt 2/2",
  "Both are made from 8 triangles at the centre.",
  ["With circumradius R, the octagon is 8 triangles with angle 45 degrees: area 8 x (1/2) R^2 sin 45 = 2 sqrt 2 R^2.", "ACEG is a square with half-diagonal R: area 2R^2.", "Ratio 2/(2 sqrt 2) = sqrt 2/2."],
  "The ratio is about 0.71, less than 1 as needed.",
  "Comparing side lengths instead of areas.",
  ["sqrt 2/4", "sqrt 2/2", "3/4", "3 sqrt 2/5", "2 sqrt 2/3"])

q(A + "15", "A is the set of roots of z^3 = 8, B the roots of z^3 - 8z^2 - 8z + 64 = 0. What is the greatest distance from a point of A to a point of B?",
  "(D) 2 sqrt 21",
  "Factor the second polynomial by grouping.",
  ["A = {2, -1 + i sqrt 3, -1 - i sqrt 3}.", "z^2(z - 8) - 8(z - 8) = (z^2 - 8)(z - 8), so B = {2 sqrt 2, -2 sqrt 2, 8}.", "Farthest pair: -1 +/- i sqrt 3 and 8, distance sqrt(81 + 3) = sqrt 84 = 2 sqrt 21."],
  "2 to -2 sqrt 2 is only about 4.8, smaller than 9.2.",
  "Forgetting the two complex cube roots of 8.",
  ["2 sqrt 3", "6", "9", "2 sqrt 21", "9 + sqrt 3"])

q(A + "16", "A point is chosen at random in the square from (0,0) to (2020, 2020). The probability it is within d of a lattice point is 1/2. What is d to the nearest tenth?",
  "(B) 0.4",
  "Look at one unit square; each corner owns a quarter circle.",
  ["If d < 1/2, the four quarter circles in a unit square do not overlap and cover area pi d^2.", "pi d^2 = 1/2 gives d = sqrt(1/(2 pi)), about 0.399.", "To the nearest tenth: 0.4."],
  "0.399 < 0.5, so the no-overlap assumption holds.",
  "Using a full circle area per square without the quarters adding up to one.",
  ["0.3", "0.4", "0.5", "0.6", "0.7"])

q(A + "17", "A quadrilateral has corners on y = ln x at four consecutive whole-number x values. Its area is ln(91/90). What is the leftmost x?",
  "(D) 12",
  "Area = trapezoids under the top edges minus the trapezoid under the long bottom edge.",
  ["With corners at n to n + 3, the area simplifies to ln((n + 1)(n + 2)) - ln(n(n + 3)).", "So (n^2 + 3n + 2)/(n^2 + 3n) = 91/90, giving n^2 + 3n = 180.", "n = 12."],
  "13 x 14 = 182 and 12 x 15 = 180, ratio 91/90.",
  "Using the logs of the corners directly as side lengths.",
  ["6", "7", "10", "12", "13"])

q(A + "18", "Quadrilateral ABCD has angle ABC = angle ACD = 90 degrees, AC = 20, CD = 30. Diagonals meet at E with AE = 5. What is the area of ABCD?",
  "(D) 360",
  "Use coordinates: A = (0, 0), C = (20, 0), D = (20, 30), E = (5, 0).",
  ["Triangle ACD has area 300.", "B is on the circle with diameter AC, (x - 10)^2 + y^2 = 100, and on line DE, y = 2(x - 5).", "Substituting: x^2 - 12x + 20 = 0, so x = 2, y = -6 (the other point is on D's side). Triangle ABC area = 20 x 6/2 = 60. Total 360."],
  "Angle ABC: vectors (-2, 6) and (18, 6) have dot product 0.",
  "Taking the intersection point on D's side, which does not give a convex quadrilateral.",
  ["330", "340", "350", "360", "370"])

q(A + "19", "(2^289 + 1)/(2^17 + 1) is written as a sum of distinct powers of 2. How many powers are used?",
  "(C) 137",
  "Divide using x^17 + 1 with x = 2^17: 289 = 17 x 17.",
  ["(x^17 + 1)/(x + 1) = x^16 - x^15 + x^14 - ... - x + 1.", "Pair terms: x^(2m) - x^(2m-1) = 2^(17(2m-1)) (2^17 - 1), which is 17 ones in binary. There are 8 such pairs.", "8 x 17 + 1 (the final +1) = 137."],
  "Computing the quotient and counting its binary 1s gives 137.",
  "Counting 17 terms as 17 powers, ignoring the minus signs.",
  ["117", "136", "137", "273", "306"])

q(A + "20", "Triangle T has corners (0,0), (4,0), (0,3). Five moves are allowed: rotations of 90, 180, 270 degrees about the origin, and reflections in the x-axis and y-axis. How many of the 125 sequences of three moves return T exactly to where it started?",
  "(A) 12",
  "Reflections flip orientation, so an even number of them is needed.",
  ["No reflections: rotations by 90k with k1 + k2 + k3 a multiple of 4: (1,1,2) and (2,3,3) in any order, 3 + 3 = 6 sequences.", "Two reflections: they must be different (the same one twice cancels and leaves a non-zero turn), and x-flip then y-flip equals a 180 turn, so the third move must be the 180 rotation.", "The 180 turn commutes with everything, so all 3 x 2 = 6 orders work. Total 12."],
  "A computer check of all 125 sequences gives 12.",
  "Thinking the order of the moves never matters.",
  ["12", "15", "17", "20", "25"])

q(A + "21", "How many multiples n of 5 satisfy lcm(5!, n) = 5 gcd(10!, n)?",
  "(D) 48",
  "Compare prime by prime. 5! = 2^3 3 5 and 10! = 2^8 3^4 5^2 7.",
  ["Prime 5 (n has 5^c, c >= 1): max(1, c) = 1 + min(2, c) forces c = 3.", "Prime 2: max(3, a) = min(8, a) gives a from 3 to 8 (6 ways). Prime 3: b from 1 to 4 (4 ways). Prime 7: 0 or 1 (2 ways). No other primes.", "6 x 4 x 2 = 48."],
  "A computer search over all multiples of 5 up to 2 x 10^7 finds 48.",
  "Allowing 5^1 or 5^2 for the factor 5.",
  ["12", "24", "36", "48", "72"])

q(A + "22", "(2 + i)^n = a_n + b_n i. What is the sum over n >= 0 of a_n b_n / 7^n?",
  "(B) 7/16",
  "a_n b_n is half the imaginary part of (2 + i)^(2n) scaled correctly.",
  ["Write (2 + i)^n = 5^(n/2) e^(in theta). Then a_n b_n = (5^n/2) sin(2n theta).", "So the sum is (1/2) Im of the sum of w^n, with w = (5/7) e^(2i theta) = (3 + 4i)/7.", "1/(1 - w) = 7/(4 - 4i) = 7(4 + 4i)/32, imaginary part 7/8. Half: 7/16."],
  "Adding 200 terms numerically gives 0.4375.",
  "Using (2 + i)^n directly instead of the doubled angle.",
  ["3/8", "7/16", "1/2", "9/16", "4/7"])

q(A + "23", "Three dice are rolled. A player may reroll any subset, then wins if the total is exactly 7, and always plays to maximise the chance. What is the probability the best choice is to reroll exactly two dice?",
  "(A) 7/36",
  "Compare the win chances of each option.",
  ["Keep one die x, reroll two: (6 - x)/36. Keep two with sum at most 6, reroll one: 6/36. Reroll all: 15/216.", "Rerolling two is best only when no pair sums to 6 or less and x <= 3 (so it beats 15/216).", "Smallest die 1: others both 6 (3 orders). 2: others 5 or 6 (12). 3: others 4 to 6 (27). Total 42/216 = 7/36."],
  "Checking every roll and option by computer gives 7/36.",
  "Forgetting that rerolling one die is better whenever any two dice sum to 6 or less.",
  ["7/36", "5/24", "2/9", "17/72", "1/4"])

q(A + "24", "Equilateral triangle ABC of side s has a point P inside with AP = 1, BP = sqrt 3, CP = 2. What is s?",
  "(B) sqrt 7",
  "Turn the picture 60 degrees about B.",
  ["Rotate P about B by 60 degrees to P', so that C goes to A. Then BP' = PP' = sqrt 3 and AP' = CP = 2.", "Triangle APP' has sides 1, sqrt 3, 2, so its angle at P is 90 degrees. Angle APB = 90 + 60 = 150.", "s^2 = 1 + 3 - 2 sqrt 3 cos 150 = 4 + 3 = 7."],
  "Coordinates with s = sqrt 7 place P with AP = 1, BP = sqrt 3 and give CP = 2.",
  "Using the law of cosines with 90 degrees instead of 150.",
  ["1 + sqrt 2", "sqrt 7", "8/3", "sqrt(5 + sqrt 5)", "2 sqrt 2"])

q(A + "25", "a = p/q in lowest terms has the property that the solutions x of floor(x) times frac(x) = a x^2 add up to 420. What is p + q?",
  "(C) 929",
  "Write x = n + f and look at the ratio r = f/n.",
  ["Negative n gives a left side at most 0, so only x = 0 there. For n >= 1, n f = a(n + f)^2 becomes r = a(1 + r)^2, a fixed r for every n.", "Each n with r n < 1 gives one solution x = n(1 + r). If those n are 1 to N, the sum is (1 + r) N(N + 1)/2.", "r = 1/29 gives N = 28 and sum (30/29)(28 x 29/2) = 420. Then a = r/(1 + r)^2 = 29/900, so p + q = 929."],
  "Plugging a = 29/900 back gives r = 1/29 and a sum of exactly 420.",
  "Including n = 29, where f would equal 1.",
  ["245", "593", "929", "1331", "1332"])
