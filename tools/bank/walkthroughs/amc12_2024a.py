"""AMC 12A 2024: our own restatements and step-by-step solutions (answers checked by code). Problems 2, 18, 20, 22 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2024-Q"

q(A + "1", "What is 9901 x 101 - 99 x 10101?",
  "(A) 2",
  "Both products are close to a million.",
  ["9901 x 101 = 990100 + 9901 = 1000001.", "99 x 10101 = 1010100 - 10101 = 999999.", "Difference: 2."],
  "Last digits: 1 - 9 needs a borrow, giving ...2.",
  "Multiplying carelessly and choosing 202 or 20.",
  ["2", "20", "200", "202", "2020"])

q(A + "3", "2024 is written as a sum of two-digit numbers (repeats allowed). What is the fewest numbers needed?",
  "(B) 21",
  "Each number is at most 99.",
  ["20 numbers give at most 1980 < 2024.", "21 numbers work: 20 x 99 + 44 = 2024."],
  "2024/99 is about 20.4, so 21.",
  "Rounding 20.4 down to 20.",
  ["20", "21", "22", "23", "24"])

q(A + "4", "What is the smallest n with n! a multiple of 2024?",
  "(D) 23",
  "Factor 2024.",
  ["2024 = 8 x 11 x 23.", "The prime 23 first appears in 23!, which also contains 8 and 11."],
  "22! has no factor 23, so it fails.",
  "Using the largest factor as 11.",
  ["11", "21", "22", "23", "253"])

q(A + "5", "20 numbers, some equal to 6, have mean 45. Removing all the 6s leaves a mean of 66. How many 6s were there?",
  "(D) 7",
  "Compare totals.",
  ["Total = 20 x 45 = 900. With k sixes removed: 900 - 6k = 66(20 - k).", "60k = 420, so k = 7."],
  "13 numbers averaging 66 total 858; plus 42 from the sixes gives 900.",
  "Forgetting that the count of numbers also drops.",
  ["4", "5", "6", "7", "8"])

q(A + "6", "Three integers multiply to 60. What is the smallest positive value of their sum?",
  "(B) 3",
  "Negative numbers help, but there must be zero or two of them.",
  ["All positive: the sum is at least 3 + 4 + 5 = 12.", "Two negatives, -x, -y, z with xyz = 60: -1, -6, 10 gives 3.", "Checking the remaining factorizations, sums of 1 and 2 never occur."],
  "(-1)(-6)(10) = 60.",
  "Allowing only positive integers.",
  ["2", "3", "5", "6", "13"])

q(A + "7", "Right isosceles triangle ABC has BA = BC = sqrt 2. Points P_1, ..., P_2024 split the hypotenuse AC into 2025 equal parts. What is the length of BP_1 + BP_2 + ... + BP_2024 (as vectors)?",
  "(D) 2024",
  "The points pair up symmetrically about the midpoint M of AC.",
  ["BP_k + BP_(2025-k) = 2 BM, so the whole sum is 2024 BM.", "AC = 2, and BM is half the hypotenuse: 1.", "Length 2024."],
  "Coordinates give the same 2024.",
  "Adding the lengths instead of the vectors.",
  ["1011", "1012", "2023", "2024", "2025"])

q(A + "8", "How many theta from 0 to 2 pi satisfy log(sin 3 theta) + log(cos 2 theta) = 0?",
  "(A) 0",
  "The sum of logs is 0 when the product is 1.",
  ["sin 3 theta x cos 2 theta = 1 with each at most 1 means both equal 1.", "cos 2 theta = 1 gives theta = 0, pi, 2 pi, where sin 3 theta = 0.", "No solutions."],
  "A numerical scan shows the product only touches 1 where a log is undefined.",
  "Forgetting that logs need positive inputs.",
  ["0", "1", "2", "3", "4"])

q(A + "9", "M is the largest integer with M + 1213 and M + 3773 both perfect squares. What is M's units digit?",
  "(E) 8",
  "The squares differ by 2560.",
  ["y^2 - x^2 = 2560, so (y - x)(y + x) = 2560 with both factors even.", "x is largest when y - x = 2 and y + x = 1280: x = 639.", "M = 639^2 - 1213 = 407108, units digit 8."],
  "407108 + 3773 = 410881 = 641^2.",
  "Using y - x = 1, which needs factors of different parity.",
  ["1", "2", "3", "6", "8"])

q(A + "10", "alpha is the smallest angle of a 3-4-5 triangle and beta the smallest angle of a 7-24-25 triangle (radians). Express beta in terms of alpha.",
  "(C) pi/2 - 2 alpha",
  "Compare tangents.",
  ["tan alpha = 3/4, so tan 2 alpha = (3/2)/(1 - 9/16) = 24/7.", "tan beta = 7/24, the reciprocal, so beta = pi/2 - 2 alpha."],
  "Numerically both are 0.2838.",
  "Guessing alpha/2 because beta is smaller.",
  ["alpha/3", "alpha - pi/8", "pi/2 - 2 alpha", "alpha/2", "pi - 4 alpha"])

q(A + "11", "For how many bases b from 5 to 2024 is 2024 (read in base b) divisible by 16? Give the digit sum of that count K.",
  "(D) 20",
  "2024 in base b is 2b^3 + 2b + 4.",
  ["Divisible by 16 means b^3 + b + 2 is divisible by 8.", "Testing b mod 8: only 3, 6, 7 work.", "From 1 to 2024 that is 3 x 253 = 759; removing b = 3 leaves K = 758, digit sum 20."],
  "b = 6: 432 + 12 + 4 = 448 = 16 x 28.",
  "Forgetting to drop b = 3, which is below 5.",
  ["16", "17", "18", "20", "21"])

q(A + "12", "Integers a, 720, b form a geometric sequence with a < 720 < b. What is the digit sum of the smallest possible b?",
  "(E) 21",
  "ab = 720^2, so b is a divisor of 720^2 just above 720.",
  ["720^2 = 2^8 x 3^4 x 5^2.", "Check numbers above 720: 729 needs 3^6, 750 needs 5^3, and 768 = 2^8 x 3 works.", "b = 768, a = 675; digit sum 21."],
  "675 x 768 = 518400 = 720^2.",
  "Requiring a whole-number ratio, which rules out this answer.",
  ["9", "12", "16", "18", "21"])

q(A + "13", "The graph of y = e^(x+1) + e^(-x) - 2 has a vertical axis of symmetry. Reflect (-1, 1/2) in it.",
  "(D) (0, 1/2)",
  "Find where the two exponentials balance.",
  ["With x = -1/2 + u, y = e^(1/2) (e^u + e^(-u)) - 2, which is the same for u and -u.", "So the axis is x = -1/2, and (-1, 1/2) reflects to (0, 1/2)."],
  "The point (0, 1/2) is the same distance from x = -1/2 as (-1, 1/2).",
  "Reflecting in the y-axis.",
  ["(-1, -3/2)", "(-1, 0)", "(-1, 1/2)", "(0, 1/2)", "(3, 1/2)"])

q(A + "14", "Every row and column of a 5 by 5 array is an arithmetic sequence. Entries (5,5), (2,4), (4,3), (3,1) are 0, 48, 16, 12. What is entry (1,2)?",
  "(C) 29",
  "Such an array always has the form p + qi + rj + sij.",
  ["Four entries give four equations in p, q, r, s.", "Solving: p = -10, q = 5, r = 22, s = -5.", "Entry (1,2) = -10 + 5 + 44 - 10 = 29."],
  "Entry (2,4) = -10 + 10 + 88 - 40 = 48, as given.",
  "Assuming the array has a single common difference everywhere.",
  ["19", "24", "29", "34", "39"])

q(A + "15", "p, q, r are the roots of x^3 + 2x^2 - x + 3. What is (p^2 + 4)(q^2 + 4)(r^2 + 4)?",
  "(D) 125",
  "p^2 + 4 = (p - 2i)(p + 2i).",
  ["With f(x) = (x - p)(x - q)(x - r), the product equals f(2i) f(-2i) = |f(2i)|^2.", "f(2i) = -8i - 8 - 2i + 3 = -5 - 10i.", "|f(2i)|^2 = 25 + 100 = 125."],
  "Numerical roots give 125 as well.",
  "Using p^2 + 4 = (p + 2)^2.",
  ["64", "75", "100", "125", "144"])

q(A + "16", "12 tokens (3 red, 2 white, 1 blue, 6 black) are dealt 4 each to 3 players. The probability that one player gets all reds, another all whites, and the third the blue is m/n in lowest terms. What is m + n?",
  "(C) 389",
  "Treat the tokens as distinct and count deals.",
  ["All deals: 12!/(4! 4! 4!) = 34650.", "Assign the red, white and blue roles: 6 ways. Red player adds 1 black (6 ways); white player adds 2 of the other 5 blacks (10 ways); the blue player gets the rest.", "360/34650 = 4/385, so m + n = 389."],
  "Brute force over all deals gives 4/385.",
  "Forgetting the 3! ways to assign the roles.",
  ["387", "388", "389", "390", "391"])

q(A + "17", "Integers a, b, c satisfy ab + c = 100, bc + a = 87, ca + b = 60. What is ab + bc + ca?",
  "(D) 276",
  "Subtract equations in pairs to factor.",
  ["(ab + c) - (bc + a) = (a - c)(b - 1) = 13 and (bc + a) - (ca + b) = (b - a)(c - 1) = 27.", "b - 1 is a factor of 13; trying each case, only b = -12 with a - c = -1 leads to integers: a = -9, c = -8.", "ab + bc + ca = 108 + 96 + 72 = 276."],
  "Check: 108 - 8 = 100, 96 - 9 = 87, 72 - 12 = 60.",
  "Assuming the numbers are positive.",
  ["212", "247", "258", "276", "284"])

q(A + "19", "Cyclic quadrilateral ABCD has BC = CD = 3, DA = 5 and angle CDA = 120 degrees. What is the shorter diagonal?",
  "(D) 39/7",
  "Find AC, then AB, then use Ptolemy.",
  ["AC^2 = 9 + 25 + 15 = 49, so AC = 7.", "Opposite angle ABC = 60: 49 = AB^2 + 9 - 3AB gives AB = 8.", "Ptolemy: AC x BD = AB x CD + BC x DA = 24 + 15, so BD = 39/7, shorter than 7."],
  "39/7 is about 5.57.",
  "Using cos 120 = +1/2.",
  ["31/7", "33/7", "5", "39/7", "41/7"])

q(A + "21", "a_1 = 2 and (a_n - 1)/(n - 1) = (a_(n-1) + 1)/n for n >= 2. What is the floor of a_1^2 + ... + a_100^2?",
  "(B) 338,551",
  "Compute a few terms and spot the pattern.",
  ["a_2 = 5/2, a_3 = 10/3, a_4 = 17/4: a_n = n + 1/n, which fits the recurrence.", "a_n^2 = n^2 + 2 + 1/n^2.", "Sum = 338350 + 200 + (about 1.63), floor 338551."],
  "Exact fractions by computer give the same floor.",
  "Forgetting the small 1/n^2 part or the +2 per term.",
  ["338,550", "338,551", "338,552", "338,553", "338,554"])

q(A + "23", "Evaluate t1 t3 + t1 t5 + t3 t7 + t5 t7, where t_k = tan^2(k pi/16).",
  "(B) 68",
  "Group the sum as (t1 + t7)(t3 + t5).",
  ["t7 = 1/t1 and t5 = 1/t3 (complementary angles).", "tan^2 x + cot^2 x = 4/sin^2(2x) - 2. For x = pi/16: 16/(2 - sqrt 2) - 2 = 14 + 8 sqrt 2. For x = 3pi/16: 14 - 8 sqrt 2.", "Product: 196 - 128 = 68."],
  "Numerical evaluation gives 68.000.",
  "Missing the grouping and trying each tangent separately.",
  ["28", "68", "70", "72", "84"])

q(A + "24", "A disphenoid is a tetrahedron with four congruent faces. What is the least surface area of one whose faces are scalene triangles with integer sides?",
  "(D) 15 sqrt 7",
  "A disphenoid exists exactly when the face triangle is acute.",
  ["Scalene integer triangles with longest side at most 5 are (2,3,4), (2,4,5), (3,4,5): none acute.", "(4,5,6) is acute (16 + 25 > 36) and has the smallest area of the acute ones: Heron gives 15 sqrt 7/4.", "Four faces: 15 sqrt 7."],
  "Area check: s = 7.5, s(s-4)(s-5)(s-6) = 7.5 x 3.5 x 2.5 x 1.5 = 1575/16.",
  "Using the right triangle 3-4-5, which folds flat.",
  ["sqrt 3", "3 sqrt 15", "15", "15 sqrt 7", "24 sqrt 6"])

q(A + "25", "For how many integer quadruples (a, b, c, d) with |a|, |b|, |c|, |d| <= 5 and (c, d) not both 0 is the graph of y = (ax + b)/(cx + d) symmetric about y = x?",
  "(B) 1292",
  "Symmetric about y = x means the function is its own inverse (or is y = x).",
  ["A non-constant fraction is its own inverse when d = -a, as long as ad - bc is not 0. Constant graphs fail.", "d = -a: 11 x 11 x 11 = 1331 choices, minus those with bc = -a^2: 21 for a = 0, then 4, 12, 4, 4, 4 for |a| = 1 to 5. That leaves 1331 - 49 = 1282.", "Add y = x itself: a = d not 0, b = c = 0, 10 more. Total 1292."],
  "A computer check of all quadruples gives 1292.",
  "Forgetting the identity cases with a = d.",
  ["1282", "1292", "1310", "1320", "1330"])
