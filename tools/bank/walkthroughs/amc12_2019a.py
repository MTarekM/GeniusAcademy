"""AMC 12A 2019: our own restatements and step-by-step solutions (answers checked by code). Problems 6, 10, 20, 21, 22 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2019-Q"

q(A + "1", "A pizza of radius 4 inches has an area N percent bigger than a pizza of radius 3 inches. Which integer is closest to N?",
  "(E) 78",
  "Area grows with the square of the radius.",
  ["Area ratio is 16/9.", "16/9 - 1 = 7/9, which is about 77.8%."],
  "16/9 is about 1.78, so the bigger pizza is about 78% larger.",
  "Comparing radii (4/3) instead of areas gives 33.",
  ["25", "33", "44", "66", "78"])

q(A + "2", "If a is 150% of b, then 3b is what percent of a?",
  "(D) 200",
  "Write a in terms of b.",
  ["a = 1.5b.", "3b / 1.5b = 2, which is 200%."],
  "Try b = 2: a = 3 and 3b = 6, which is twice a.",
  "Computing a as a percent of 3b instead (50%).",
  ["50", "66 2/3", "150", "200", "450"])

q(A + "3", "A box holds 28 red, 20 green, 19 yellow, 13 blue, 11 white and 9 black balls. How many must you draw, without looking, to be sure of at least 15 of one colour?",
  "(B) 76",
  "Find the worst case: the most balls you can draw with no colour reaching 15.",
  ["Take all 13 blue, 11 white and 9 black: 33 balls.", "Take 14 each of red, green and yellow: 42 balls. Total 75 with no colour at 15.", "The next ball must make some colour reach 15, so 76."],
  "75 draws can fail, 76 cannot.",
  "Using 14 balls of the small colours too, though they only have 13, 11 and 9.",
  ["75", "76", "79", "84", "91"])

q(A + "4", "What is the greatest number of consecutive integers (negatives allowed) whose sum is 45?",
  "(D) 90",
  "Negative numbers can cancel positive ones.",
  ["The integers -44, -43, ..., 44 sum to 0.", "Add 45: the run -44 to 45 sums to 45 and has 90 terms.", "Any run's sum is L times its middle value m, and m is a whole or half number. 45 = L x m needs m > 0, so m >= 1/2 and L <= 90."],
  "90 terms with average 0.5 give 45.",
  "Allowing only positive integers (answer 9).",
  ["9", "25", "45", "90", "120"])

q(A + "5", "Two lines with slopes 1/2 and 2 meet at (2, 2). What is the area of the triangle they form with the line x + y = 10?",
  "(C) 6",
  "Find the two points where the lines cross x + y = 10.",
  ["Slope 1/2: y = x/2 + 1. With x + y = 10 this gives (6, 4).", "Slope 2: y = 2x - 2. This gives (4, 6).", "Vectors from (2, 2): (4, 2) and (2, 4). Area = |4*4 - 2*2| / 2 = 6."],
  "The triangle is symmetric about y = x, which fits the two points.",
  "Forgetting the 1/2 in the cross-product area formula gives 12.",
  ["4", "4 sqrt 2", "6", "8", "6 sqrt 2"])

q(A + "7", "The 365 dates of 2019 form a data set: twelve each of 1 to 28, eleven each of 29 and 30, and seven 31s. Let mu be the mean, M the median, and d the median of the modes. Which is true?",
  "(E) d < mu < M",
  "Compute each of the three numbers.",
  ["The modes are 1 to 28 (each appears 12 times), so d = 14.5.", "Median is the 183rd value. Values 1 to 15 fill 180 places, so M = 16.", "Sum = 12(406) + 11(59) + 7(31) = 5738, so mu = 5738/365, about 15.72."],
  "14.5 < 15.72 < 16.",
  "Taking d as the median of all values instead of the modes.",
  ["mu < d < M", "M < d < mu", "d = M = mu", "d < M < mu", "d < mu < M"])

q(A + "8", "Four distinct lines lie in a plane. Let N be the number of points that lie on two or more of the lines. What is the sum of all possible values of N?",
  "(D) 19",
  "List the configurations: parallel families and common points.",
  ["All parallel: 0. All through one point: 1. Three parallel plus one crossing: 3. Two pairs of parallels: 4. Three through one point plus one general line: 4. Two parallel plus two others: 5. General position: 6.", "N = 2 is impossible: two crossing points force at least three.", "Possible values 0, 1, 3, 4, 5, 6 sum to 19."],
  "The maximum C(4,2) = 6 is in the list.",
  "Including 2 gives 21.",
  ["14", "16", "18", "19", "21"])

q(A + "9", "a1 = 1, a2 = 3/7, and a_n = a_(n-2) a_(n-1) / (2a_(n-2) - a_(n-1)) for n >= 3. If a_2019 = p/q in lowest terms, what is p + q?",
  "(E) 8078",
  "Take reciprocals: the formula becomes a straight line.",
  ["1/a_n = (2a_(n-2) - a_(n-1)) / (a_(n-2) a_(n-1)) = 2/a_(n-1) - 1/a_(n-2).", "So the reciprocals go up by a fixed step: 1, 7/3, ... with step 4/3.", "1/a_n = (4n - 1)/3, so a_2019 = 3/8075 and p + q = 8078."],
  "n = 3: 1/a3 = 11/3, and the formula gives a3 = 3/11 directly.",
  "Forgetting to check 3 and 8075 share no factor (8075 = 5^2 x 17 x 19).",
  ["2020", "4039", "6057", "6061", "8078"])

q(A + "11", "In base k, the fraction 7/51 is written 0.232323... What is k?",
  "(D) 16",
  "A two-digit repeat ab in base k equals (ak + b)/(k^2 - 1).",
  ["0.(23) in base k = (2k + 3)/(k^2 - 1).", "Set equal to 7/51: 7k^2 - 102k - 160 = 0.", "Factor: (7k + 10)(k - 16) = 0, so k = 16."],
  "35/255 = 7/51.",
  "Dividing by k^2 instead of k^2 - 1.",
  ["13", "14", "15", "16", "17"])

q(A + "12", "Positive reals x, y (not 1) satisfy log2 x = log_y 16 and xy = 64. What is (log2(x/y))^2?",
  "(B) 20",
  "Let a = log2 x and b = log2 y.",
  ["log_y 16 = 4/b, so a = 4/b, i.e. ab = 4.", "xy = 64 gives a + b = 6.", "(a - b)^2 = (a + b)^2 - 4ab = 36 - 16 = 20."],
  "a, b = 3 +/- sqrt 5 are real, so this works.",
  "Writing log_y 16 as 4b instead of 4/b.",
  ["25/2", "20", "45/2", "25", "32"])

q(A + "13", "Each of 2, 3, ..., 9 is painted red, green or blue so that no number shares a colour with any of its proper divisors (other than 1). How many ways?",
  "(E) 432",
  "Colour the divisor chains first, then the free numbers.",
  ["2, 4, 8 must all differ: 6 ways. 3 and 9 differ: then 6 must differ from 2 and 3.", "Case 3 same colour as 2: 3 has 1 choice, 9 has 2, 6 has 2. Case 3 differs from 2: 3 has 2 choices, 9 has 2, 6 has 1. Each case gives 4, total 6 x 8 = 48.", "5 and 7 have no divisors in the list: 3 x 3 = 9. Total 48 x 9 = 432."],
  "A computer check of all 3^8 colourings gives 432.",
  "Forgetting that 6 must differ from both 2 and 3.",
  ["144", "216", "256", "384", "432"])

q(A + "14", "For a complex number c, P(x) = (x^2 - 2x + 2)(x^2 - cx + 4)(x^2 - 4x + 8) has exactly 4 distinct roots. What is |c|?",
  "(E) sqrt 10",
  "The middle factor's roots must repeat roots of the other two.",
  ["First factor: 1 + i and 1 - i. Last factor: 2 + 2i and 2 - 2i.", "The middle factor's roots multiply to 4 and must come from those four. (1 + i)(2 - 2i) = 4 works, using one root from each.", "Then c = (1 + i) + (2 - 2i) = 3 - i, and |c| = sqrt 10."],
  "Two from one factor would give product 2 or 8, not 4, so this is the only kind of choice.",
  "Using a pair like (1 + i)(1 - i), which multiplies to 2.",
  ["2", "sqrt 6", "2 sqrt 2", "3", "sqrt 10"])

q(A + "15", "Positive reals a, b satisfy sqrt(log a) + sqrt(log b) + log sqrt a + log sqrt b = 100 (base 10), and all four terms are positive integers. What is ab?",
  "(D) 10^164",
  "Let p = sqrt(log a) and q = sqrt(log b).",
  ["Then log sqrt a = p^2/2. Since it is an integer, p is even; same for q.", "p + q + (p^2 + q^2)/2 = 100 becomes (p + 1)^2 + (q + 1)^2 = 202.", "202 = 81 + 121, so p, q = 8, 10. log(ab) = 64 + 100 = 164."],
  "8 + 10 + 32 + 50 = 100.",
  "Missing that p and q must be even.",
  ["10^52", "10^100", "10^144", "10^164", "10^200"])

q(A + "16", "The numbers 1 to 9 are placed at random in a 3 x 3 grid. What is the probability that every row and every column has an odd sum?",
  "(B) 1/14",
  "Only the pattern of odd and even cells matters.",
  ["There are 5 odd and 4 even numbers. Each row must have 1 or 3 odd cells, so with 5 odd cells the rows have 3, 1, 1; same for columns.", "So one full row and one full column are odd, crossing at one cell, and nothing else is odd: 3 x 3 = 9 patterns.", "All patterns: C(9,5) = 126. Probability 9/126 = 1/14."],
  "Checking all 9! placements by computer gives 1/14.",
  "Counting placements of numbers on top of patterns, without dividing the same factor out of the total.",
  ["1/21", "1/14", "5/63", "2/21", "1/7"])

q(A + "17", "Let s_k be the sum of the kth powers of the roots of x^3 - 5x^2 + 8x - 13. If s_(k+1) = a s_k + b s_(k-1) + c s_(k-2) for k >= 2, what is a + b + c?",
  "(D) 10",
  "Each root r satisfies r^3 = 5r^2 - 8r + 13.",
  ["Multiply by r^(k-2): r^(k+1) = 5r^k - 8r^(k-1) + 13r^(k-2).", "Add over the three roots: s_(k+1) = 5s_k - 8s_(k-1) + 13s_(k-2).", "a + b + c = 5 - 8 + 13 = 10."],
  "Numerical check with the actual roots confirms the rule for several k.",
  "Using the signs as they appear in the polynomial (5, 8, 13 with flipped signs).",
  ["-6", "0", "6", "10", "26"])

q(A + "18", "A sphere of radius 6 touches all three sides of a triangle with sides 15, 15, 24. How far is the sphere's centre from the triangle's plane?",
  "(D) 2 sqrt 5",
  "The sphere meets the plane in the triangle's incircle.",
  ["Area: height to the 24 side is sqrt(225 - 144) = 9, so area 108. Half-perimeter 27, inradius 108/27 = 4.", "The centre sits above the incentre: distance^2 + 4^2 = 6^2.", "Distance = sqrt 20 = 2 sqrt 5."],
  "2 sqrt 5 is about 4.47, less than 6, as it must be.",
  "Using the circumradius instead of the inradius.",
  ["2 sqrt 3", "4", "3 sqrt 2", "2 sqrt 5", "5"])

q(A + "19", "A triangle with whole-number sides has cos A = 11/16, cos B = 7/8, cos C = -1/4. What is the smallest possible perimeter?",
  "(A) 9",
  "Sides are in the ratio of the sines (law of sines).",
  ["sin A = sqrt(1 - 121/256) = 3 sqrt 15/16.", "sin B = sqrt 15/8 = 2 sqrt 15/16 and sin C = sqrt 15/4 = 4 sqrt 15/16.", "Ratio 3 : 2 : 4, so the smallest is sides 3, 2, 4 with perimeter 9."],
  "Law of cosines: cos C = (9 + 4 - 16)/12 = -1/4.",
  "Using the cosines as the ratio of sides.",
  ["9", "12", "23", "27", "44"])

q(A + "23", "Define a <> b = a^(log7 b) and a ## b = a^(1/log7 b). Let a3 = 3 ## 2 and a_n = (n ## (n-1)) <> a_(n-1) for n >= 4. To the nearest integer, what is log7(a_2019)?",
  "(D) 11",
  "Track L_n = log7(a_n).",
  ["log7(n ## (n-1)) = log7 n / log7(n-1).", "a_n = x^(log7 a_(n-1)) with x = n ## (n-1), so L_n = L_(n-1) x log7 n / log7(n-1). So L_n / log7 n stays the same.", "L_3 = log7 3 / log7 2, so L_n = log7 n / log7 2 = log2 n. log2 2019 is about 10.98."],
  "2^11 = 2048 is just above 2019.",
  "Mixing up which operation divides by the log.",
  ["8", "9", "10", "11", "12"])

q(A + "24", "For how many n from 1 to 50 is (n^2 - 1)! / (n!)^n an integer?",
  "(D) 34",
  "Compare with (n^2)!/(n!)^(n+1), which is always an integer (ways to split n^2 items into n groups of n, times n!).",
  ["(n^2 - 1)!/(n!)^n = [(n^2)!/(n!)^(n+1)] x n!/n^2 = [integer] x (n - 1)!/n.", "If n is composite and not 4, n divides (n - 1)!, so it works. If n = p is prime, p divides (p^2 - 1)! only p - 1 times (p, 2p, ..., (p-1)p) but divides (p!)^p p times, so it fails.", "n = 4 fails, n = 1 works. Primes up to 50: 15. So 50 - 15 - 1 = 34."],
  "Direct computer check of all 50 cases gives 34.",
  "Forgetting that n = 4 fails even though 4 is composite.",
  ["31", "32", "33", "34", "35"])

q(A + "25", "A triangle has angles 59.999, 60 and 60.001 degrees. Each new triangle is formed by the feet of the altitudes of the previous one. What is the first n at which the triangle is obtuse?",
  "(E) 15",
  "For an acute triangle, the feet of the altitudes form a triangle with angles 180 - 2A, 180 - 2B, 180 - 2C.",
  ["Write each angle as 60 + x. Then 180 - 2(60 + x) = 60 - 2x: each gap from 60 doubles and flips sign.", "After n steps the largest gap is 0.001 x 2^n. Obtuse means a gap over 30.", "2^14 x 0.001 = 16.4, 2^15 x 0.001 = 32.8. So n = 15."],
  "The triangle stays acute until then, so the angle rule keeps applying.",
  "Stopping when the gap passes 60 instead of 30.",
  ["10", "11", "13", "14", "15"])
