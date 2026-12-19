"""AMC 12A 2015: our own restatements and step-by-step solutions (answers checked by code). Problems 5, 7, 13, 23, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2015-Q"

q(A + "1", "Compute (2^0 - 1 + 5^2 - 0)^(-1) x 5.",
  "(C) 1/5",
  "Work out the bracket first: 1 - 1 + 25 - 0 = 25.",
  ["25^(-1) = 1/25.", "1/25 x 5 = 1/5."],
  "5/25 = 1/5.",
  "Taking 2^0 as 0 gives 1/24 x 5 = 5/24.",
  ["-125", "-120", "1/5", "5/24", "25"])

q(A + "2", "A triangle has two sides 20 and 15. Which perimeter is impossible: 52, 57, 62, 67 or 72?",
  "(E) 72",
  "The third side lies strictly between 5 and 35.",
  ["The perimeter is 35 + third side, so strictly between 40 and 70.", "72 is outside that range."],
  "67 needs a third side of 32, which is less than 35, so it works.",
  "Forgetting the triangle inequality and accepting any total.",
  ["52", "57", "62", "67", "72"])

q(A + "3", "14 of 15 tests average 80. With the last test included, the average is 81. What was the last score?",
  "(E) 95",
  "Compare totals.",
  ["14 x 80 = 1120 and 15 x 81 = 1215.", "Last score = 1215 - 1120 = 95."],
  "Adding 95 raises the average by 15/15 = 1.",
  "Answering 81 confuses the score with the new average.",
  ["81", "85", "91", "94", "95"])

q(A + "4", "The sum of two positive numbers is 5 times their difference. What is the larger divided by the smaller?",
  "(B) 3/2",
  "x + y = 5(x - y).",
  ["x + y = 5x - 5y gives 6y = 4x.", "x/y = 3/2."],
  "x = 3, y = 2: sum 5, difference 1.",
  "Solving for y/x gives 2/3, not offered.",
  ["5/4", "3/2", "9/5", "2", "5/2"])

q(A + "6", "Two years ago one cousin was 3 times as old as the other; two years before that, 4 times as old. In how many years will the ratio be 2 : 1?",
  "(B) 4",
  "Let the older be P and the younger C now.",
  ["P - 2 = 3(C - 2) and P - 4 = 4(C - 4).", "So P = 3C - 4 = 4C - 12, giving C = 8 and P = 20.", "20 + n = 2(8 + n) gives n = 4."],
  "In 4 years: 24 and 12.",
  "Measuring from two years ago instead of now gives 6.",
  ["2", "4", "5", "6", "8"])

q(A + "8", "A rectangle's sides are in ratio 4 : 3 and its diagonal is d. Its area is kd^2. Find k.",
  "(C) 12/25",
  "Sides 4t and 3t give diagonal 5t.",
  ["Area = 12t^2 and d = 5t, so t^2 = d^2/25.", "Area = 12d^2/25."],
  "A 4 by 3 rectangle: area 12, d^2 = 25.",
  "Using the ratio 4/3 directly.",
  ["2/7", "3/7", "12/25", "16/25", "3/4"])

q(A + "9", "A box has 2 red, 2 green and 2 yellow marbles. Three people take 2 each at random, in turn. What is the chance the last person gets a matching pair?",
  "(C) 1/5",
  "The last two marbles are just a random pair of the six.",
  ["There are C(6,2) = 15 equally likely pairs.", "3 of them are same-colour pairs.", "Probability 3/15 = 1/5."],
  "A simulation of all orders gives 1/5.",
  "Conditioning on what the first two people took is correct but much longer.",
  ["1/10", "1/6", "1/5", "1/3", "1/2"])

q(A + "10", "Whole numbers x > y > 0 satisfy x + y + xy = 80. Find x.",
  "(E) 26",
  "Add 1 to both sides to factor.",
  ["(x + 1)(y + 1) = 81.", "With x > y > 0: x + 1 = 27, y + 1 = 3.", "x = 26."],
  "26 + 2 + 52 = 80.",
  "Trying 9 x 9 forces x = y.",
  ["8", "10", "15", "18", "26"])

q(A + "11", "A circle of radius 2 and a circle of radius 3 are drawn with all lines tangent to both. The number of such lines is k. How many different values of k are possible?",
  "(D) 5",
  "The count depends on how the circles sit relative to each other.",
  ["One inside the other without touching: 0. Touching inside: 1.", "Crossing at two points: 2. Touching outside: 3. Apart: 4.", "So k can be 0, 1, 2, 3 or 4: 5 values."],
  "Different radii mean the circles can never coincide (which would give infinitely many).",
  "Forgetting the nested cases.",
  ["2", "3", "4", "5", "6"])

q(A + "12", "The parabolas y = ax^2 - 2 and y = 4 - bx^2 meet the axes in exactly four points, which form a kite of area 12. Find a + b.",
  "(B) 1.5",
  "Exactly four points forces both parabolas to cross the x-axis at the same two places.",
  ["x-intercepts: x^2 = 2/a and x^2 = 4/b must match, so b = 2a.", "The kite's diagonals are 6 (from y = -2 to y = 4) and 2 sqrt(2/a).", "Area (1/2)(6)(2 sqrt(2/a)) = 12 gives sqrt(2/a) = 2, so a = 1/2 and b = 1."],
  "x-intercepts at +/- 2 for both.",
  "Counting six points (separate x-intercepts) misreads 'exactly four'.",
  ["1", "1.5", "2", "2.5", "3"])

q(A + "14", "Find a with 1/log_2 a + 1/log_3 a + 1/log_4 a = 1.",
  "(D) 24",
  "1/log_k a = log_a k.",
  ["The sum is log_a 2 + log_a 3 + log_a 4 = log_a 24.", "log_a 24 = 1 gives a = 24."],
  "Each reciprocal log flips base and argument.",
  "Adding the bases (9) instead of multiplying them.",
  ["9", "12", "18", "24", "36"])

q(A + "15", "How many digits after the decimal point are needed to write 123456789/(2^26 x 5^4) exactly?",
  "(C) 26",
  "Multiply top and bottom by 5^22 to get a power of 10 below.",
  ["The fraction equals 123456789 x 5^22 / 10^26.", "The top ends in 5 (odd times a power of 5), so no zero can be cancelled.", "So 26 decimal places are needed."],
  "The last digit of the decimal is 5, in the 26th place.",
  "Using the 5^4 alone gives 4.",
  ["4", "22", "26", "30", "104"])

q(A + "16", "Tetrahedron ABCD has AB = 5, AC = 3, BC = 4, BD = 4, AD = 3 and CD = 12 sqrt(2)/5. Find its volume.",
  "(C) 24/5",
  "ABC and ABD are both 3-4-5 right triangles on AB, and their heights land at the same point of AB.",
  ["In each, the height to AB is 12/5 and its foot H is 9/5 from A.", "HC = HD = 12/5 and CD = 12 sqrt(2)/5, so angle CHD = 90 degrees and DH is perpendicular to the plane ABC.", "Volume = (1/3)(area ABC)(DH) = (1/3)(6)(12/5) = 24/5."],
  "The Cayley-Menger determinant computed by code gives 4.8.",
  "Using the slanted edge CD as the height.",
  ["3 sqrt(2)", "2 sqrt(5)", "24/5", "3 sqrt(3)", "(24/5) sqrt(2)"])

q(A + "17", "Eight people around a table flip fair coins; heads stand. What is the probability that no two neighbours stand?",
  "(A) 47/256",
  "Count head/tail patterns on a cycle of 8 with no two adjacent heads.",
  ["On a line of n the count is a Fibonacci number; on a cycle of n it is the Lucas number L(n).", "L(8) = 47 (Lucas numbers 2, 1, 3, 4, 7, 11, 18, 29, 47).", "Probability 47/256."],
  "A code check of all 256 patterns finds 47.",
  "Using the line count (55) ignores that seats 1 and 8 are neighbours.",
  ["47/256", "3/16", "49/256", "25/128", "51/256"])

q(A + "18", "The zeros of x^2 - ax + 2a are whole numbers. Find the sum of all possible a.",
  "(C) 16",
  "With roots r and s: r + s = a and rs = 2a, so (r - 2)(s - 2) = 4.",
  ["Factor pairs of 4: (1,4), (2,2), (-1,-4), (-2,-2) (and swaps).", "Roots: (3,6) gives a = 9; (4,4) gives 8; (1,-2) gives -1; (0,0) gives 0.", "Sum 9 + 8 - 1 + 0 = 16."],
  "x^2 - 9x + 18 = (x - 3)(x - 6).",
  "Forgetting the negative factor pairs gives 17.",
  ["7", "8", "16", "17", "18"])

q(A + "19", "Quadrilateral ABCD has whole-number sides, right angles at B and C, AB = 2 and CD = AD. How many perimeters below 2015 are possible?",
  "(B) 31",
  "Drop a perpendicular: with BC = x and CD = AD = y, x^2 + (y - 2)^2 = y^2.",
  ["x^2 = 4y - 4, so x is even: x = 2t and y = t^2 + 1.", "Perimeter = 2 + 2t + 2(t^2 + 1) = 2t^2 + 2t + 4.", "2t^2 + 2t + 4 < 2015 means t^2 + t <= 1005; t from 1 to 31 works."],
  "t = 31 gives 1988; t = 32 gives 2116.",
  "Allowing t = 0 makes BC = 0.",
  ["30", "31", "61", "62", "63"])

q(A + "20", "Isosceles triangles T (sides 5, 5, 8) and T' (sides a, a, b) are not congruent but share area and perimeter. Which is closest to b: 3, 4, 5, 6 or 8?",
  "(A) 3",
  "T has perimeter 18 and area 12; set up the same for T'.",
  ["2a + b = 18 and (b/2) x height = 12 with height^2 = a^2 - b^2/4.", "With a = 9 - b/2: height^2 = 81 - 9b, so b^2(81 - 9b)/4 = 144, i.e. b^2(9 - b) = 64.", "b = 8 is one root (that's T); the rest is b^2 - b - 8 = 0, giving b = (1 + sqrt 33)/2, about 3.37."],
  "a is about 7.31: perimeter 18, area 12 as required.",
  "Picking 8 gives T itself, which is excluded.",
  ["3", "4", "5", "6", "8"])

q(A + "21", "A circle of radius r passes through both foci of x^2 + 16y^2 = 16 and meets the ellipse at exactly four points. The possible r form [a, b). Find a + b.",
  "(D) sqrt(15) + 8",
  "The foci are (+/- sqrt 15, 0); the circle's centre is (0, k) with r^2 = 15 + k^2.",
  ["The smallest r is sqrt(15) (centre at the origin), which crosses the ellipse 4 times.", "As k grows, the circle eventually passes through the ellipse's bottom point (0, -1): r = k + 1 and r^2 = 15 + k^2 give k = 7, r = 8, where it only touches there.", "So r is in [sqrt 15, 8), and a + b = sqrt(15) + 8."],
  "At r = 8 the circle touches at (0, -1), so 8 is excluded.",
  "Allowing r beyond 8, where only two crossings remain.",
  ["5 sqrt(2) + 4", "sqrt(17) + 7", "6 sqrt(2) + 3", "sqrt(15) + 8", "12"])

q(A + "22", "S(n) counts strings of n letters A and B with no run of more than three equal letters. Find the remainder of S(2015) divided by 12.",
  "(D) 8",
  "Strings are built from runs of length 1 to 3, so S(n) = S(n-1) + S(n-2) + S(n-3).",
  ["S(1) = 2, S(2) = 4, S(3) = 8, and each later term is the sum of the previous three.", "Working modulo 12, the sequence repeats with a fixed period, so we only need 2015's place in the cycle.", "Running the recurrence mod 12 up to n = 2015 gives 8."],
  "S(4) = 14 by direct count (16 minus AAAA and BBBB) matches 2 + 4 + 8.",
  "Counting only strings that start with A gives half of S(n).",
  ["0", "4", "6", "8", "10"])

q(A + "24", "a and b are chosen at random from the 20 fractions n/d in [0, 2) with 1 <= d <= 5. What is the probability that (cos(a pi) + i sin(b pi))^4 is real?",
  "(D) 6/25",
  "With x = cos(a pi) and y = sin(b pi), the imaginary part of (x + iy)^4 is 4xy(x^2 - y^2).",
  ["So we need x = 0, y = 0 or |x| = |y|.", "x = 0 for a = 1/2, 3/2; y = 0 for b = 0, 1; |cos a pi| = |sin b pi| for matching pairs of angles.", "Counting all 400 pairs gives 96 that work: 96/400 = 6/25."],
  "A code count of every pair gives 96.",
  "Forgetting the |x| = |y| case leaves only 76 pairs.",
  ["3/50", "4/25", "41/200", "6/25", "13/50"])
