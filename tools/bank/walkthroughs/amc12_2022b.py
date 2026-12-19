"""AMC 12B 2022: our own restatements and step-by-step solutions (answers checked by code). Problems 13, 18, 22, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2022-Q"

q(A + "1", "Let x <> y = |x - y|. What is (1 <> (2 <> 3)) - ((1 <> 2) <> 3)?",
  "(A) -2",
  "Work inside the brackets first.",
  ["2 <> 3 = 1, so 1 <> 1 = 0.", "1 <> 2 = 1, so 1 <> 3 = 2.", "0 - 2 = -2."],
  "The operation is not associative, which is the point of the question.",
  "Assuming the bracket order does not matter and answering 0.",
  ["-2", "-1", "0", "1", "2"])

q(A + "2", "In rhombus ABCD, P is on AD with BP perpendicular to AD, AP = 3 and PD = 2. What is the area of ABCD?",
  "(D) 20",
  "All sides of a rhombus are equal, so AB = AD = 5.",
  ["Right triangle ABP: BP = sqrt(25 - 9) = 4.", "BP is the height onto base AD: area = 5 x 4 = 20."],
  "3-4-5 triangle, as expected.",
  "Using AP = 3 as the base.",
  ["3 sqrt 5", "10", "6 sqrt 5", "20", "25"])

q(A + "3", "How many of the first ten numbers 121, 11211, 1112111, ... are prime?",
  "(A) 0",
  "Each number factors as a repunit times 10^k + 1.",
  ["121 = 11 x 11, 11211 = 111 x 101, 1112111 = 1111 x 1001.", "In general the number with k ones on each side is (11...1 with k + 1 ones) x (10^k + 1).", "Both factors exceed 1, so none is prime."],
  "1111 x 1001 = 1111000 + 1111 = 1112111.",
  "Testing a few small primes and guessing one survives.",
  ["0", "1", "2", "3", "4"])

q(A + "4", "For how many k does x^2 + kx + 36 have two distinct integer roots?",
  "(B) 8",
  "The roots are integers whose product is 36; k is minus their sum.",
  ["Distinct positive pairs: (1, 36), (2, 18), (3, 12), (4, 9). (6, 6) is not distinct.", "Each pair and its negative gives a different k: 8 values."],
  "k = -13 gives (x - 4)(x - 9).",
  "Forgetting negative roots, giving 4.",
  ["6", "8", "9", "14", "16"])

q(A + "5", "Rotate (-1, -2) by 270 degrees counterclockwise about (3, 1). Where does it land?",
  "(B) (0, 5)",
  "Move the centre to the origin, rotate, move back.",
  ["Relative position: (-4, -3).", "270 degrees counterclockwise = 90 clockwise: (x, y) -> (y, -x) gives (-3, 4).", "Add (3, 1): (0, 5)."],
  "Distance to the centre is 5 both before and after.",
  "Rotating about the origin instead of (3, 1).",
  ["(-3, -4)", "(0, 5)", "(2, -1)", "(4, 3)", "(6, -3)"])

q(A + "6", "The numbers 1 to 1000 are split into 100 blocks {1..10}, {11..20}, ..., {991..1000}. How many blocks contain exactly two multiples of 7?",
  "(B) 42",
  "A block has two multiples of 7 exactly when its first multiple is among its first three numbers.",
  ["The pattern of blocks repeats every 70 numbers (7 blocks), and 3 of those 7 blocks start with a multiple of 7 in positions 1 to 3.", "98 blocks = 14 full cycles: 42.", "Last two blocks: 991-1000 has only 994; 981-990 has only 987. Total 42."],
  "1-10 has only 7; 11-20 has 14; 21-30 has 21 and 28 (two).",
  "Dividing 1000 by 7 and guessing.",
  ["40", "42", "43", "49", "50"])

q(A + "7", "Five positive integers have a unique mode 2 more than their median, and median 2 more than their mean. What is the smallest possible mode?",
  "(D) 11",
  "Let the mean be m; median m + 2; mode m + 4.",
  ["The mode is above the median, so the two largest numbers are both m + 4. The two smallest a, b must differ (else a second mode).", "Sum: a + b + (m + 2) + 2(m + 4) = 5m gives a + b = 2m - 10.", "a + b >= 1 + 2 = 3 needs m >= 7. m = 7: 1, 3, 9, 11, 11 works. Mode 11."],
  "Mean 35/5 = 7, median 9, mode 11.",
  "Allowing a = b, which creates a tie for the mode.",
  ["5", "7", "9", "11", "13"])

q(A + "8", "What is the graph of y^4 + 1 = x^4 + 2y^2?",
  "(D) a circle and a hyperbola",
  "Complete the square in y^2.",
  ["(y^2 - 1)^2 = (x^2)^2, so y^2 - 1 = x^2 or y^2 - 1 = -x^2.", "y^2 - x^2 = 1 is a hyperbola; x^2 + y^2 = 1 is a circle."],
  "(0, 1) lies on both, which fits the equation: 1 + 1 = 0 + 2.",
  "Taking only the positive square root.",
  ["two intersecting parabolas", "two nonintersecting parabolas", "two intersecting circles", "a circle and a hyperbola", "a circle and two parabolas"])

q(A + "9", "A strictly increasing arithmetic sequence of positive integers has 2^(a7) = 2^27 x a7. What is the smallest possible a2?",
  "(B) 12",
  "a7 must be a power of 2.",
  ["a7 = 2^k gives 2^k = 27 + k, so k = 5 and a7 = 32.", "a7 = a0 + 7d with a0 >= 1, so d <= 4.", "a2 = 32 - 5d is smallest at d = 4: a2 = 12."],
  "Sequence 4, 8, 12, ..., 32: a0 = 4 is positive.",
  "Letting a0 be 0 or negative to get a smaller a2.",
  ["8", "12", "16", "17", "22"])

q(A + "10", "Regular hexagon ABCDEF has side 2. G is the midpoint of AB and H the midpoint of DE. What is the perimeter of GCHF?",
  "(D) 4 sqrt 7",
  "By symmetry all four sides are equal; find one.",
  ["Centre the hexagon at the origin: A = (2, 0), B = (1, sqrt 3), C = (-1, sqrt 3).", "G = (3/2, sqrt 3/2), so GC^2 = (5/2)^2 + 3/4 = 7.", "Perimeter 4 sqrt 7."],
  "A half-turn about the centre swaps G with H and C with F, so opposite sides are equal; a mirror gives the rest.",
  "Treating G and C as one side apart.",
  ["4 sqrt 3", "8", "4 sqrt 5", "4 sqrt 7", "12"])

q(A + "11", "Let f(n) = w^n + wbar^n with w = (-1 + i sqrt 3)/2. What is f(2022)?",
  "(E) 2",
  "w is a cube root of 1.",
  ["w^3 = 1 and 2022 = 3 x 674, so w^2022 = 1.", "The conjugate behaves the same, so f(2022) = 1 + 1 = 2."],
  "f(3) = 2 as well; f(1) = -1.",
  "Reducing 2022 modulo 2 instead of 3.",
  ["-2", "-1", "0", "sqrt 3", "2"])

q(A + "12", "Four dice are rolled. What is the probability that at least one shows more than 4 and at least two show more than 2?",
  "(D) 61/81",
  "Count the failures and subtract.",
  ["No die above 4: (2/3)^4 = 16/81. At most one die above 2: 1/81 + 8/81 = 9/81.", "Both happen when all are at most 2 or exactly one is a 3 or 4: 1/81 + 4/81 = 5/81.", "Failures 16 + 9 - 5 = 20 out of 81, so success 61/81."],
  "Checking all 1296 rolls by computer gives 61/81.",
  "Adding the two failure cases without removing the overlap.",
  ["2/3", "19/27", "59/81", "61/81", "7/9"])

q(A + "14", "y = x^2 + 2x - 15 meets the x-axis at A and C and the y-axis at B. What is tan(angle ABC)?",
  "(E) 4/7",
  "Find the points, then split the angle at the y-axis.",
  ["x^2 + 2x - 15 = (x + 5)(x - 3): A = (-5, 0), C = (3, 0). B = (0, -15).", "The angle splits into parts with tangents 5/15 = 1/3 and 3/15 = 1/5.", "tan of the sum = (1/3 + 1/5)/(1 - 1/15) = 4/7."],
  "Vectors BA = (-5, 15), BC = (3, 15): cross 120 over dot 210 = 4/7.",
  "Using the angle at the origin instead of at B.",
  ["1/7", "1/4", "3/7", "1/2", "4/7"])

q(A + "15", "Which of 2^606 - 1, 2^606 + 1, 2^607 - 1, 2^607 + 1, 2^607 + 3^607 has no prime factor below 10?",
  "(C) 2^607 - 1",
  "Check 3, 5 and 7 using repeating patterns of powers of 2.",
  ["2^606 - 1: even exponent, so divisible by 3. 2^606 + 1: 2^606 ends like 4 mod 5, so divisible by 5.", "2^607 + 1: odd exponent, divisible by 3. 2^607 + 3^607: odd exponent, divisible by 2 + 3 = 5.", "2^607 - 1 is odd and leaves 1 mod 3, 2 mod 5 and 1 mod 7, so it has none."],
  "607 = 3 x 202 + 1, so 2^607 is 2 mod 7 and 2^607 - 1 is 1 mod 7.",
  "Forgetting that 2^n - 1 is never even.",
  ["2^606 - 1", "2^606 + 1", "2^607 - 1", "2^607 + 1", "2^607 + 3^607"])

q(A + "16", "Positive x, y satisfy x^y = 2^64 and (log2 x)^(log2 y) = 2^7. What is the largest possible log2 y?",
  "(C) 3 + sqrt 2",
  "Let a = log2 x and b = log2 y.",
  ["x^y = 2^64 gives a x 2^b = 64, so log2 a = 6 - b.", "a^b = 2^7 gives b log2 a = 7, so b(6 - b) = 7.", "b^2 - 6b + 7 = 0: b = 3 +/- sqrt 2. Largest 3 + sqrt 2."],
  "b(6 - b) with b = 3 + sqrt 2: (3 + sqrt 2)(3 - sqrt 2) = 7.",
  "Writing y = log2 y in the first equation.",
  ["3", "4", "3 + sqrt 2", "4 + sqrt 3", "7"])

q(A + "17", "How many 4 by 4 arrays of 0s and 1s have row sums 1, 2, 3, 4 in some order and column sums 1, 2, 3, 4 in some order?",
  "(D) 576",
  "The full row and full column force most of the array.",
  ["Pick the row with sum 4 and the row with sum 1: 4 x 3 ways. Same for columns: 4 x 3.", "The sum-1 row's only 1 is in the full column; the sum-1 column's only 1 is in the full row. The sum-3 row then has 1s in both remaining columns.", "The sum-2 row needs one more 1 in one of those two columns: 2 ways, and which row has sum 2 or 3 gives 2 ways. 12 x 12 x 2 x 2 = 576."],
  "Checking all 2^16 arrays by computer gives 576.",
  "Forgetting that the rows with sums 2 and 3 can swap.",
  ["144", "240", "336", "576", "624"])

q(A + "19", "In triangle ABC, medians AD and BE meet at G, and triangle AGE is equilateral. cos C = m sqrt p/n in simplest form. What is m + n + p?",
  "(A) 44",
  "Place E at the origin with A and C on the x-axis.",
  ["E is the midpoint of AC: A = (-1, 0), C = (1, 0). Equilateral AGE gives G = (-1/2, sqrt 3/2).", "G is one third of the way from E to B, so B = 3G = (-3/2, 3 sqrt 3/2).", "CA = (-2, 0), CB = (-5/2, 3 sqrt 3/2) with length sqrt 13. cos C = 5/(2 sqrt 13) = 5 sqrt 13/26, so 5 + 13 + 26 = 44."],
  "cos C is about 0.69, an acute angle, consistent with the picture.",
  "Putting G halfway along BE instead of a third of the way.",
  ["44", "48", "52", "56", "60"])

q(A + "20", "P(x) has rational coefficients, leaves remainder x + 2 when divided by x^2 + x + 1 and remainder 2x + 1 when divided by x^2 + 1. For the unique P of least degree, what is the sum of the squares of its coefficients?",
  "(E) 23",
  "Four conditions allow a cubic: write P = (x^2 + 1)(ax + b) + 2x + 1.",
  ["Modulo x^2 + x + 1, x^2 + 1 is -x, so (x^2 + 1)(ax + b) leaves (a - b)x + a.", "Adding 2x + 1 must give x + 2: a + 1 = 2 and a - b + 2 = 1, so a = 1 and b = 2.", "P = (x^2 + 1)(x + 2) + 2x + 1 = x^3 + 2x^2 + 3x + 3; 1 + 4 + 9 + 9 = 23."],
  "P(i) = -i - 2 + 3i + 3 = 1 + 2i, matching 2x + 1 at x = i.",
  "Mixing up which remainder goes with which divisor.",
  ["10", "13", "19", "20", "23"])

q(A + "21", "How many circles touch all three of x^2 + y^2 = 4, x^2 + y^2 = 64 and (x - 5)^2 + y^2 = 3, and what is the sum of their areas?",
  "(E) 136 pi",
  "A circle touching both concentric circles has radius 3 (centre at distance 5) or 5 (centre at distance 3).",
  ["Radius 3, centre on the circle of radius 5: its distance to (5, 0) must be 3 + sqrt 3 or 3 - sqrt 3; each gives 2 centres. 4 circles.", "Radius 5, centre on the circle of radius 3: distance 5 + sqrt 3 or 5 - sqrt 3 to (5, 0), both between 2 and 8; 2 centres each. 4 circles.", "Total area 4(9 pi) + 4(25 pi) = 136 pi."],
  "All four needed distances are reachable, so no case drops out.",
  "Forgetting the circles of radius 5 that wrap around the small circle.",
  ["48 pi", "68 pi", "96 pi", "102 pi", "136 pi"])

q(A + "23", "Digits x_k (0 or 1) satisfy 7 S_n = 1 modulo 2^n for all n, where S_n = x_0 + 2x_1 + ... + 2^(n-1) x_(n-1). What is x_2019 + 2x_2020 + 4x_2021 + 8x_2022?",
  "(A) 6",
  "The digits are the binary expansion of 1/7 in 2-adic numbers.",
  ["-1/7 = 1/(1 - 8) = 1 + 8 + 64 + ..., binary ...001001001.", "So 1/7 = -(...001001) = ...110110111: x_0 = x_1 = x_2 = 1, and from k = 3 on, x_k = 0 when k is a multiple of 3 and 1 otherwise.", "2019 and 2022 are multiples of 3: 0 + 2 + 4 + 0 = 6."],
  "Check n = 3: S_3 = 7 and 7 x 7 = 49 = 1 mod 8.",
  "Using the ordinary decimal expansion of 1/7.",
  ["6", "7", "12", "14", "15"])

q(A + "24", "A regular 7-gon is inscribed in a unit circle. What is the sum of the 4th powers of the lengths of all 21 sides and diagonals?",
  "(C) 147",
  "Use 7th roots of unity: distances from 1 to w^k.",
  ["|1 - w^k|^2 = 2 - w^k - w^(-k).", "Squaring: 6 - 4(w^k + w^(-k)) + (w^(2k) + w^(-2k)). Summed over k = 1..6: 36 + 8 - 2 = 42.", "Each vertex sees 42; 7 vertices count every segment twice: 7 x 42/2 = 147."],
  "Direct numerical summation gives 147.",
  "Forgetting to halve for the double count.",
  ["49", "98", "147", "168", "196"])
