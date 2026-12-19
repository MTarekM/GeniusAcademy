"""AMC 12A 2016: our own restatements and step-by-step solutions (answers checked by code). Problems 5, 8, 9, 13, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2016-Q"

q(A + "1", "Compute (11! - 10!)/9!.",
  "(B) 100",
  "Factor out 10!.",
  ["11! - 10! = 10!(11 - 1) = 10 x 10!.", "Dividing by 9! leaves 10 x 10 = 100."],
  "10!/9! = 10.",
  "Answering 110 (11!/9!) forgets to subtract 10!/9! = 10.",
  ["99", "100", "110", "121", "132"])

q(A + "2", "Solve 10^x x 100^(2x) = 1000^5.",
  "(C) 3",
  "Write everything as powers of 10.",
  ["10^x x 10^(4x) = 10^15.", "5x = 15, so x = 3."],
  "10^3 x 100^6 = 10^3 x 10^12 = 10^15.",
  "Treating 100^(2x) as 10^(2x).",
  ["1", "2", "3", "4", "5"])

q(A + "3", "rem(x, y) = x - y floor(x/y). Find rem(3/8, -2/5).",
  "(B) -1/40",
  "Floor of a negative number goes down.",
  ["(3/8)/(-2/5) = -15/16, whose floor is -1.", "rem = 3/8 - (-2/5)(-1) = 3/8 - 2/5 = -1/40."],
  "The remainder has the same sign as the divisor here, as this definition gives.",
  "Taking the floor of -15/16 as 0 gives 3/8.",
  ["-3/8", "-1/40", "0", "3/8", "31/40"])

q(A + "4", "The seven values 60, 100, x, 40, 50, 200, 90 have mean, median and mode all equal to x. Find x.",
  "(D) 90",
  "The mean condition alone fixes x.",
  ["The others add to 540, so (540 + x)/7 = x gives x = 90.", "Check: 90 appears twice (the mode) and the sorted list 40, 50, 60, 90, 90, 100, 200 has median 90."],
  "All three are 90.",
  "Using the median first and guessing 60.",
  ["50", "60", "75", "90", "100"])

q(A + "6", "2016 coins form a triangle with 1, 2, 3, ..., N coins in the rows. What is the digit sum of N?",
  "(D) 9",
  "N(N + 1)/2 = 2016.",
  ["N(N + 1) = 4032 = 63 x 64.", "N = 63, digit sum 9."],
  "63 x 64 / 2 = 2016.",
  "Solving N^2 = 2016 roughly gives about 45.",
  ["6", "7", "8", "9", "10"])

q(A + "7", "Describe the graph of x^2(x + y + 1) = y^2(x + y + 1).",
  "(D) three lines that do not all pass through one point",
  "Move everything to one side and factor.",
  ["(x^2 - y^2)(x + y + 1) = 0, i.e. (x - y)(x + y)(x + y + 1) = 0.", "Lines y = x, y = -x and y = -x - 1.", "The last two are parallel, so the three lines don't share a point."],
  "y = x meets the other two at (0,0) and (-1/2, -1/2), different points.",
  "Dividing by (x + y + 1) loses one of the lines.",
  ["two parallel lines", "two intersecting lines", "three lines through a common point", "three lines not through a common point", "a line and a parabola"])

q(A + "10", "Five friends sit in seats 1 to 5. One leaves; meanwhile one moves 2 seats right, one moves 1 seat left, and two swap. An end seat is left for the one who left. Where had she been sitting?",
  "(B) 2",
  "The total of everyone's seat numbers stays 15.",
  ["The moves change the total by +2 - 1 + 0 = +1, so the absent friend's seat must drop by 1.", "Her new seat is an end seat, 1 or 5; dropping by 1 means she went from 2 to 1."],
  "Seat 6 doesn't exist, so the 5 option fails.",
  "Ignoring the swap's zero effect.",
  ["1", "2", "3", "4", "5"])

q(A + "11", "Each of 100 campers can sing, dance or act (at least one, never all three). 42 can't sing, 65 can't dance, 29 can't act. How many have exactly two talents?",
  "(E) 64",
  "Count talents: everyone has 1 or 2, so the extra over 100 is the two-talent group.",
  ["Singers 58, dancers 35, actors 71: 164 talents in total.", "164 - 100 = 64 campers have two talents."],
  "64 with two and 36 with one give 128 + 36 = 164.",
  "Subtracting the 'can't' numbers from 100 the wrong way.",
  ["16", "25", "36", "49", "64"])

q(A + "12", "Triangle ABC has AB = 6, BC = 7, CA = 8. The bisector from A meets BC at D and the bisector from B meets AD at F. Find AF : FD.",
  "(C) 2 : 1",
  "Use the angle bisector theorem twice.",
  ["D splits BC as BD : DC = 6 : 8, so BD = 3.", "In triangle ABD, BF bisects angle B, so AF : FD = AB : BD = 6 : 3 = 2 : 1."],
  "A shortcut: AF : FD = (AB + AC) : BC = 14 : 7.",
  "Using BC instead of BD in the second step.",
  ["3 : 2", "5 : 3", "2 : 1", "7 : 3", "5 : 2"])

q(A + "14", "The numbers 1 to 8 label the vertices of a cube so every face has the same sum. Counting rotations as the same, how many labellings are there?",
  "(C) 6",
  "Every vertex is on 3 faces, which fixes each face sum at 18.",
  ["Each vertex lies on 3 faces, so 6 x (face sum) = 3 x 36 and each face sums to 18.", "A computer check of all 8! placements finds 144 that work.", "Each arrangement appears in 24 rotated forms, so 144/24 = 6."],
  "The 24 rotations of a cube never fix a labelling with all different numbers.",
  "Counting reflections as the same too halves the count.",
  ["1", "3", "6", "12", "24"])

q(A + "15", "Circles of radii 1, 2, 3 with centres P, Q, R sit on line l, touching it at P', Q', R' with Q' in the middle. The middle circle touches the other two. Find the area of triangle PQR.",
  "(D) sqrt(6) - sqrt(2)",
  "Two touching circles on a line have touch points 2 sqrt(r1 r2) apart.",
  ["P'Q' = 2 sqrt(2) and Q'R' = 2 sqrt(6).", "Put Q = (0, 2), P = (-2 sqrt 2, 1), R = (2 sqrt 6, 3).", "Shoelace: area = (1/2)|(-2 sqrt 2)(1) - (-1)(2 sqrt 6)| = sqrt(6) - sqrt(2)."],
  "Numerically about 1.035.",
  "Spacing the centres by the sums of radii along the line.",
  ["0", "sqrt(6)/3", "1", "sqrt(6) - sqrt(2)", "sqrt(6)/2"])

q(A + "16", "The graphs of y = log_3 x, y = log_x 3, y = log_(1/3) x and y = log_x (1/3) are drawn. How many points with x > 0 lie on two or more of them?",
  "(D) 5",
  "With t = log_3 x the four graphs are y = t, 1/t, -t and -1/t.",
  ["t = 1/t and -t = -1/t give t = +/-1: points (3, 1), (1/3, -1), (3, -1), (1/3, 1).", "t = -t gives t = 0 (x = 1): the point (1, 0); the 1/t curves aren't defined there.", "t = -1/t and 1/t = -t are impossible, and 1/t never equals -1/t. Total 5."],
  "Each found point checked on both curves.",
  "Forgetting (1, 0), where only the first and third graphs meet.",
  ["2", "3", "4", "5", "6"])

q(A + "17", "Square ABCD has equilateral triangles built outward on each side; E, F, G, H are their centres. What is area EFGH / area ABCD?",
  "(B) (2 + sqrt(3))/3",
  "Each centre is (half side + inradius of the triangle) from the square's centre.",
  ["Side 1: distance = 1/2 + sqrt(3)/6.", "EFGH is a square with that half-diagonal, so its area is 2d^2 = 2(1/2 + sqrt 3/6)^2.", "= 2(1/4 + sqrt 3/6 + 1/12) = (2 + sqrt 3)/3."],
  "About 1.244, a bit bigger than the square.",
  "Using the triangle's height instead of its inradius.",
  ["1", "(2 + sqrt 3)/3", "sqrt(2)", "(sqrt 2 + sqrt 3)/2", "sqrt(3)"])

q(A + "18", "For some n, 110 n^3 has 110 divisors. How many divisors does 81 n^4 have?",
  "(D) 325",
  "110 = 2 x 5 x 11; the exponents of 2, 5, 11 in 110n^3 are 1 + 3(their exponent in n).",
  ["The divisor count is a product of (3e + 2) factors that must give 2 x 5 x 11, so the exponents in n are 0, 1 and 3 among 2, 5, 11, and n has no other primes.", "Example: n = 2^3 x 5 = 40, 110n^3 = 2^10 5^4 11: 11 x 5 x 2 = 110 divisors.", "81n^4 = 3^4 x 2^12 x 5^4: 5 x 13 x 5 = 325 (any order of the exponents gives the same)."],
  "A code check with n = 40 gives 110 and 325.",
  "Forgetting the 3^4 from 81.",
  ["110", "191", "261", "325", "425"])

q(A + "19", "Starting at 0, a fair coin is tossed 8 times: heads +1, tails -1. The probability of reaching 4 at some point is a/b in lowest terms. Find a + b.",
  "(B) 151",
  "Reflection: paths that touch 4 and end below 4 match paths that end above 4.",
  ["P(reach 4) = P(end at 4) + 2 P(end above 4).", "End at 4: C(8,6) = 28; at 6: 8; at 8: 1.", "28 + 2 x 9 = 46 of 256 = 23/128. a + b = 151."],
  "A code check of all 256 sequences finds 46.",
  "Counting only sequences that end at 4 or more (37).",
  ["69", "151", "257", "293", "313"])

q(A + "20", "An operation has a (b c) = (a b) times c and a a = 1 for nonzero reals, where juxtaposition means the operation. Solve 2016 (6 x) = 100 as p/q in lowest terms; find p + q.",
  "(A) 109",
  "The rules are met by a (op) b = a/b.",
  ["Check: a/(b/c) = (a/b)c, and a/a = 1.", "2016/(6/x) = 336x = 100, so x = 25/84.", "p + q = 109."],
  "Putting a = b in the first rule shows the operation must be division.",
  "Treating the operation as multiplication breaks a (op) a = 1.",
  ["109", "201", "301", "3049", "33,601"])

q(A + "21", "A quadrilateral in a circle of radius 200 sqrt 2 has three sides of length 200. Find the fourth side.",
  "(E) 500",
  "Each 200 side has half-angle s with sin s = 200/(2 x 200 sqrt 2) = 1/(2 sqrt 2).",
  ["The fourth side's chord is 2R sin(3s) (it covers the rest of the circle).", "sin 3s = 3 sin s - 4 sin^3 s = 3/(2 sqrt 2) - 1/(4 sqrt 2) = 5/(4 sqrt 2).", "Length = 400 sqrt 2 x 5/(4 sqrt 2) = 500."],
  "A numeric check of the angles gives 500.0.",
  "Assuming the shape is a trapezoid with known angles.",
  ["200", "200 sqrt(2)", "200 sqrt(3)", "300 sqrt(2)", "500"])

q(A + "22", "How many ordered triples of positive whole numbers have lcm(x, y) = 72, lcm(x, z) = 600 and lcm(y, z) = 900?",
  "(A) 15",
  "Handle each prime separately: 72 = 2^3 3^2, 600 = 2^3 3 5^2, 900 = 2^2 3^2 5^2.",
  ["5s: x and y have none (lcm 72), so z has 5^2: 1 way.", "2s: x must have 2^3 (y and z can't, since lcm(y,z) has 2^2); y and z have at most 2^2 with one of them exactly 2^2: 5 ways.", "3s: y must have 3^2; x and z have at most 3^1, one of them exactly: 3 ways.", "Total 5 x 3 = 15."],
  "A code search finds 15 triples.",
  "Letting x carry a factor 5.",
  ["15", "16", "24", "27", "64"])

q(A + "23", "Three numbers are picked uniformly from [0, 1]. What is the probability they form a triangle with positive area?",
  "(C) 1/2",
  "It fails when one number is at least the sum of the other two.",
  ["P(c >= a + b) is the volume under the plane: 1/6.", "Three numbers can each play the role of the longest: 3 x 1/6 = 1/2 fails.", "So 1/2 succeeds."],
  "A simulation gives about 0.5.",
  "Forgetting there are three choices for the longest side gives 5/6.",
  ["1/6", "1/3", "1/2", "2/3", "5/6"])

q(A + "24", "a is the smallest positive real for which some positive b makes all roots of x^3 - ax^2 + bx - a real. For that a, b is unique. Find b.",
  "(B) 9",
  "The roots are positive and their sum equals their product.",
  ["Real roots with positive sum, pairwise-product sum and product must all be positive.", "r + s + t = rst = a. AM-GM: (a/3)^3 >= rst = a, so a^2 >= 27 and a >= 3 sqrt 3.", "Equality needs r = s = t = sqrt 3, so b = 3 x 3 = 9."],
  "(x - sqrt 3)^3 = x^3 - 3 sqrt 3 x^2 + 9x - 3 sqrt 3.",
  "Not noticing that the roots must be positive.",
  ["8", "9", "10", "11", "12"])
