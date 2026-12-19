"""AMC 12A 2018: our own restatements and step-by-step solutions (answers checked by code). Problems 8, 11, 15, 20, 22-24 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2018-Q"

q(A + "1", "An urn has 100 balls, 36% red and the rest blue. How many blue balls must be removed so that red makes up 72%? (No red removed.)",
  "(D) 50",
  "The 36 red balls must be 72% of what's left.",
  ["36 = 0.72 x total, so the total is 50.", "Remove 100 - 50 = 50 blue balls."],
  "36 of 50 is 72%.",
  "Removing 36 (doubling the percent by halving blues) gives 36/64.",
  ["28", "32", "36", "50", "64"])

q(A + "2", "Rocks: 5 lb worth $14, 4 lb worth $11, 1 lb worth $2, plenty of each. A person can carry 18 lb. What is the most value?",
  "(C) $50",
  "Compare value per pound: 5-lb rocks $2.80, 4-lb $2.75, 1-lb $2.",
  ["Three 5-lb rocks (15 lb, $42) plus three 1-lb ($6) = $48.", "Two 5-lb and two 4-lb rocks use exactly 18 lb: 28 + 22 = $50.", "No mix does better (checked over all combinations)."],
  "A code search over all mixes finds $50 as the best.",
  "Filling greedily with 5-lb rocks leaves 3 lb of poor 1-lb rocks.",
  ["48", "49", "50", "51", "52"])

q(A + "3", "Three different maths courses go into a 6-period day with no two in consecutive periods. How many schedules are there?",
  "(E) 24",
  "Choose the periods, then order the courses.",
  ["Non-adjacent sets of 3 periods out of 6: {1,3,5}, {1,3,6}, {1,4,6}, {2,4,6}: 4.", "Arrange the 3 courses: 3! = 6.", "4 x 6 = 24."],
  "The 'gap' count: C(6 - 3 + 1, 3) = 4.",
  "Forgetting to order the courses gives 4.",
  ["3", "6", "12", "18", "24"])

q(A + "4", "Three hikers say: 'at least 6 miles', 'at most 5 miles', 'at most 4 miles' to the nearest town. All three are wrong. Which interval holds the distance d?",
  "(D) (5, 6)",
  "Negate each claim.",
  ["Not at least 6: d < 6. Not at most 5: d > 5. Not at most 4: d > 4.", "Together: 5 < d < 6."],
  "d = 5.5 makes all three false.",
  "Keeping 'd > 4' alone gives (4, 6).",
  ["(0, 4)", "(4, 5)", "(4, 6)", "(5, 6)", "(5, infinity)"])

q(A + "5", "Find the sum of all k for which x^2 - 3x + 2 and x^2 - 5x + k share a root.",
  "(E) 10",
  "The first polynomial has roots 1 and 2.",
  ["Root 1: 1 - 5 + k = 0 gives k = 4.", "Root 2: 4 - 10 + k = 0 gives k = 6.", "Sum 10."],
  "k = 4: (x - 1)(x - 4); k = 6: (x - 2)(x - 3).",
  "Finding only one shared root.",
  ["3", "4", "5", "6", "10"])

q(A + "6", "Positive whole numbers m and n have m + 10 < n + 1, and the set {m, m+4, m+10, n+1, n+2, 2n} has mean and median both equal to n. Find m + n.",
  "(B) 21",
  "The order is m, m+4, m+10, n+1, n+2, 2n, so the median is the average of m + 10 and n + 1.",
  ["Median: (m + 11 + n)/2 = n gives m = n - 11.", "Mean: 3m + 14 + 4n + 3 = 6n gives 3m + 17 = 2n.", "3(n - 11) + 17 = 2n gives n = 16, m = 5, sum 21."],
  "Set 5, 9, 15, 17, 18, 32: median 16, total 96 = 6 x 16.",
  "Taking the median as one middle value (set has 6 numbers).",
  ["20", "21", "22", "23", "24"])

q(A + "7", "For how many whole numbers n (positive, zero or negative) is 4000 x (2/5)^n a whole number?",
  "(E) 9",
  "4000 = 2^5 x 5^3; (2/5)^n multiplies by 2^n and divides by 5^n.",
  ["For n >= 0 we need 5^n to divide 5^3: n <= 3.", "For n < 0 we divide by 2^|n|, needing |n| <= 5.", "n from -5 to 3: 9 values."],
  "n = 3: 4000 x 8/125 = 256; n = -5: 4000 x 3125/32 = 390625.",
  "Ignoring negative n gives 4.",
  ["3", "4", "6", "8", "9"])

q(A + "9", "For which y in [0, pi] does sin(x + y) <= sin x + sin y hold for every x in [0, pi]?",
  "(E) all y in [0, pi]",
  "Expand: sin x cos y + cos x sin y.",
  ["On [0, pi], sin x and sin y are at least 0.", "cos y <= 1 and cos x <= 1, so sin x cos y + cos x sin y <= sin x + sin y.", "So it holds for every y in the interval."],
  "y = pi: sin(x + pi) = -sin x <= sin x.",
  "Testing a few values and stopping early.",
  ["y = 0", "0 <= y <= pi/4", "0 <= y <= pi/2", "0 <= y <= 3 pi/4", "0 <= y <= pi"])

q(A + "10", "How many real pairs (x, y) satisfy x + 3y = 3 and ||x| - |y|| = 1?",
  "(C) 3",
  "The second equation draws the lines |x| - |y| = +/- 1; meet each with x = 3 - 3y.",
  ["Work through the sign cases of x and y.", "Solutions: (0, 1), (3/2, 1/2) and (-3, 2).", "Each checks: e.g. |-3| - |2| = 1."],
  "A careful case check finds no others.",
  "Ignoring the absolute values gives just 1 or 2.",
  ["1", "2", "3", "4", "8"])

q(A + "12", "S is a set of 6 numbers from 1 to 12 in which no element is a multiple of a smaller one. What is the least possible smallest element?",
  "(C) 4",
  "Split 1 to 12 into chains of multiples; S takes exactly one from each.",
  ["Chains: (1, 2, 4, 8), (3, 6, 12), (5, 10), (7), (9), (11): six chains for six elements.", "9 must be in S, so 3 can't be; then the 3-chain gives 6 or 12, so 2 (and 1) can't be in S either.", "So the smallest is at least 4, and {4, 5, 6, 7, 9, 11} works."],
  "No number in {4, 5, 6, 7, 9, 11} divides another.",
  "Trying 2 first and missing the clash with 9.",
  ["2", "3", "4", "5", "7"])

q(A + "13", "How many non-negative whole numbers can be written as a7 3^7 + ... + a1 3 + a0 with each a_i in {-1, 0, 1}?",
  "(D) 3281",
  "This is 'balanced ternary': each whole number in a range has exactly one such form.",
  ["The 3^8 = 6561 choices give each number from -3280 to 3280 once.", "Non-negative ones: 0 to 3280, that's 3281."],
  "By symmetry, half of 6561 - 1 plus zero: 3280 + 1.",
  "Counting all 6561.",
  ["512", "729", "1094", "3281", "59,048"])

q(A + "14", "Solve log_(3x) 4 = log_(2x) 8 for positive x (not 1/3 or 1/2) as p/q; find p + q.",
  "(D) 31",
  "Change to base 2: 2/log2(3x) = 3/log2(2x).",
  ["2 log2(2x) = 3 log2(3x), so (2x)^2 = (3x)^3.", "4x^2 = 27x^3, so x = 4/27.", "p + q = 31."],
  "With x = 4/27: log base 4/9 of 4 and log base 8/27 of 8 are both about -1.71.",
  "Dropping the factor 2 from log 4.",
  ["5", "13", "17", "31", "35"])

q(A + "16", "For which a do x^2 + y^2 = a^2 and y = x^2 - a meet at exactly 3 points?",
  "(E) a > 1/2",
  "Substitute x^2 = y + a into the circle.",
  ["y + a + y^2 = a^2 gives (y + a)(y - a + 1) = 0: y = -a or y = a - 1.", "y = -a gives x = 0, one point.", "y = a - 1 gives x^2 = 2a - 1, two points when a > 1/2. Three points in all exactly when a > 1/2."],
  "a = 1: points (0, -1) and (+/- 1, 0).",
  "Thinking tangency at a = 1/4 matters (that gives 1 point).",
  ["a = 1/4", "1/4 < a < 1/2", "a > 1/4", "a = 1/2", "a > 1/2"])

q(A + "17", "A 3-4-5 right-triangle field has a small square left unplanted in the right-angle corner. The square's far corner is 2 units from the hypotenuse. What fraction is planted?",
  "(D) 145/147",
  "Put the corner at the origin; the hypotenuse is 3x + 4y = 12 and the square's far corner is (s, s).",
  ["Distance from (s, s) to the hypotenuse: (12 - 7s)/5 = 2, so s = 2/7.", "Square area 4/49 out of 6.", "Planted: 1 - 4/294 = 145/147."],
  "s = 2/7 is small, as the picture suggests.",
  "Measuring the distance from the corner (0,0) instead of the square's far corner.",
  ["25/27", "26/27", "73/75", "145/147", "74/75"])

q(A + "18", "Triangle ABC has AB = 50, AC = 10, area 120. D, E are the midpoints of AB, AC. The bisector of angle A meets DE at F and BC at G. Find the area of FDBG.",
  "(D) 75",
  "The bisector splits BC in ratio 50 : 10; the midline halves everything near A.",
  ["BG : GC = 5 : 1, so area ABG = (5/6)(120) = 100.", "F is the midpoint of AG (DE is the midline), so triangle ADF is ABG scaled by 1/2: area 25.", "FDBG = 100 - 25 = 75."],
  "Coordinates computed by code give 75.",
  "Using area ADE (30) instead of ADF.",
  ["60", "65", "70", "75", "80"])

q(A + "19", "Add the reciprocals of all positive whole numbers whose only prime factors are 2, 3 and 5. The sum is m/n in lowest terms. Find m + n.",
  "(C) 19",
  "The sum factors into three geometric series.",
  ["(1 + 1/2 + 1/4 + ...)(1 + 1/3 + 1/9 + ...)(1 + 1/5 + 1/25 + ...).", "= 2 x 3/2 x 5/4 = 15/4.", "m + n = 19."],
  "Every such number appears exactly once when the brackets are multiplied out.",
  "Adding the three series instead of multiplying.",
  ["16", "17", "19", "23", "36"])

q(A + "21", "Which has the greatest real root: x^19 + 2018x^11 + 1, x^17 + 2018x^11 + 1, x^19 + 2018x^13 + 1, x^17 + 2018x^13 + 1, or 2019x + 2018?",
  "(B) x^17 + 2018x^11 + 1",
  "All roots are between -1 and 0; there, smaller odd powers are bigger in size.",
  ["The x^11 polynomials have roots near -(1/2018)^(1/11), about -0.5007; the x^13 ones near -0.557; 2019x + 2018 has root about -0.9995.", "Between the first two: at the root r^11 = -(1 + r^n)/2018. With n = 17, r^n is more negative than with n = 19, so |r| is smaller and the root is closer to 0.", "So x^17 + 2018x^11 + 1 has the greatest root."],
  "Numeric roots: -0.5006709 versus -0.5006711.",
  "Picking the linear one because its root looks simple.",
  ["x^19 + 2018x^11 + 1", "x^17 + 2018x^11 + 1", "x^19 + 2018x^13 + 1", "x^17 + 2018x^13 + 1", "2019x + 2018"])

q(A + "25", "A_n is the n-digit number aa...a, B_n is bb...b (n digits), and C_n is cc...c with 2n digits (a, b, c nonzero digits). What is the largest a + b + c for which C_n - B_n = A_n^2 for at least two values of n?",
  "(D) 18",
  "Write each as a multiple of (10^n - 1)/9 and compare for two different n.",
  ["With t = 10^n: c(t^2 - 1)/9 - b(t - 1)/9 = a^2 (t - 1)^2/81.", "Divide by (t - 1)/81: 9c(t + 1) - 9b = a^2 (t - 1). For two values of t, the coefficients must match: a^2 = 9c and 9c - 9b = -a^2, so b = 2c.", "c = 4 gives a = 6, b = 8: sum 18 (c = 1 gives only 6; c = 9 makes b too big)."],
  "n = 1: 44 - 8 = 36 = 6^2; n = 2: 4444 - 88 = 4356 = 66^2.",
  "Allowing c = 9 with b = 18, which isn't a digit.",
  ["12", "14", "16", "18", "20"])
