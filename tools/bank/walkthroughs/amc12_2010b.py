"""AMC 12B 2010: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2010-Q"

q(A + "1", "In a 9-hour work day, one meeting lasts 45 minutes and a second lasts twice as long. What percent of the day is spent in meetings?",
  "(C) 25",
  "Put everything in minutes.",
  ["Meetings: 45 + 90 = 135 minutes.", "The day: 9 x 60 = 540 minutes.", "135/540 = 1/4 = 25%."],
  "A quarter of 9 hours is 2 hours 15 minutes = 135 minutes.",
  "Comparing minutes with hours (135 out of 9) gives nonsense.",
  ["15", "20", "25", "30", "35"])

q(A + "2", "An L shape is 8 tall and 2 wide in its upright part, and its foot runs 5 along the bottom and is 2 tall. What is its area?",
  "(A) 22",
  "Split the L into two rectangles that don't overlap.",
  ["Upright bar: 8 x 2 = 16.", "The rest of the foot: (5 - 2) x 2 = 6.", "Total 22."],
  "Big rectangle 8 x 5 = 40 minus the missing 6 x 3 = 18 also gives 22.",
  "Adding 8 x 2 and 5 x 2 counts the 2 x 2 corner twice (gives 26).",
  ["22", "24", "26", "28", "30"])

q(A + "3", "A play ticket costs a whole number x of dollars. One group spends $48 on tickets and another $64. How many values of x are possible?",
  "(E) 5",
  "x must divide both 48 and 64, so it divides their gcd, 16.",
  ["gcd(48, 64) = 16.", "Divisors of 16: 1, 2, 4, 8, 16.", "So 5 values."],
  "x = 16: 3 and 4 tickets.",
  "Counting only common divisors bigger than 1 gives 4.",
  ["1", "2", "3", "4", "5"])

q(A + "4", "A 31-day month has as many Mondays as Wednesdays. How many weekdays could the 1st of the month be?",
  "(B) 3",
  "31 days is 4 full weeks plus 3 extra days at the start; those three weekdays appear 5 times.",
  ["Mondays and Wednesdays match if both or neither are among the first 3 days.", "Both: start on Monday (Mon, Tue, Wed).", "Neither: start Thursday (Thu-Sat) or Friday (Fri-Sun). Every other start catches exactly one of them.", "So 3 possible starting days."],
  "Starting Saturday: Sat, Sun, Mon get 5, so 5 Mondays but 4 Wednesdays.",
  "Forgetting the 'both' case gives 2.",
  ["2", "3", "4", "5", "6"])

q(A + "5", "A student must evaluate a - (b - (c - (d + e))) with a, b, c, d = 1, 2, 3, 4, but ignores every bracket and still gets the right answer. What value was used for e?",
  "(D) 3",
  "Write out both versions and set them equal.",
  ["Correct: a - b + c - d - e = 1 - 2 + 3 - 4 - e = -2 - e.", "Ignoring brackets: a - b - c - d + e = 1 - 2 - 3 - 4 + e = -8 + e.", "-2 - e = -8 + e gives e = 3."],
  "Both give -5 when e = 3.",
  "Opening the brackets wrongly (sign of e) leads to e = 0.",
  ["-5", "-3", "0", "3", "5"])

q(A + "6", "At the start of a year, 50% of a class say they love maths and 50% don't. At the end, 70% say yes and 30% no. x% of students changed their answer. What is the gap between the largest and smallest possible x?",
  "(D) 60",
  "Fewest changes: only the needed 20% switch from no to yes. Most: as many as possible switch both ways.",
  ["Smallest x: 20 of the 50 'no' students switch to 'yes'; x = 20.", "Largest x: all 50 'no' switch to 'yes' and 30 of the 'yes' switch to 'no'; yes = 20 + 50 = 70. x = 80.", "Difference 80 - 20 = 60."],
  "In the largest case the 'no' group at the end is exactly the 30 former 'yes' students.",
  "Assuming nobody switches from yes to no gives a maximum of 20.",
  ["0", "20", "40", "60", "80"])

q(A + "7", "A rider goes 30 mph in sunshine and 20 mph in rain. In 40 minutes she covers 16 miles, first in sun and then in rain. How many minutes were in the rain?",
  "(C) 24",
  "Use speeds in miles per minute: 1/2 and 1/3.",
  ["Let r be rain minutes; sun minutes = 40 - r.", "(40 - r)/2 + r/3 = 16.", "Multiply by 6: 120 - 3r + 2r = 96, so r = 24."],
  "Sun 16 min = 8 miles, rain 24 min = 8 miles: 16 miles in 40 minutes.",
  "Mixing hours and minutes (using 30 and 20 per minute).",
  ["18", "21", "24", "27", "30"])

q(A + "8", "Every school sends 3 students to a contest; all scores differ. One student's score is the median of everyone and the best on her team. Her teammates place 37th and 64th. How many schools are there?",
  "(B) 23",
  "The number of students is 3 times the schools, odd (there is a single median) and at least 64.",
  ["Her rank is (N + 1)/2 and must be better than 37th, so N < 73.", "Someone placed 64th, so N >= 64.", "N is an odd multiple of 3 between 64 and 72: N = 69, so 23 schools (her rank is 35th)."],
  "35th is better than 37th and 64th, as required.",
  "Taking N = 66 ignores that a single median needs an odd total.",
  ["22", "23", "24", "25", "26"])

q(A + "9", "n is the smallest positive whole number divisible by 20 for which n^2 is a perfect cube and n^3 is a perfect square. How many digits does n have?",
  "(E) 7",
  "n^2 a cube and n^3 a square together force n to be a perfect sixth power.",
  ["Each prime exponent e of n has 2e divisible by 3 and 3e divisible by 2, so e is a multiple of 6.", "n must include 2^2 and 5, so the smallest choice is 2^6 x 5^6 = 10^6.", "10^6 has 7 digits."],
  "(10^6)^2 = (10^4)^3 and (10^6)^3 = (10^9)^2.",
  "Stopping at 2^6 x 5^3 (enough for divisibility) breaks the sixth-power rule.",
  ["3", "4", "5", "6", "7"])

q(A + "10", "The average of 1, 2, ..., 99 and x is 100x. Find x.",
  "(B) 50/101",
  "The 100 numbers add to 4950 + x, which must be 100 x 100x.",
  ["1 + ... + 99 = 4950.", "(4950 + x)/100 = 100x gives 4950 + x = 10000x.", "x = 4950/9999 = 50/101."],
  "4950/9999 reduces by 99: 50/101.",
  "Dividing by 99 numbers instead of 100.",
  ["49/101", "50/101", "1/2", "51/101", "50/99"])

q(A + "11", "A four-digit palindrome is chosen at random. What is the probability it is divisible by 7?",
  "(E) 1/5",
  "abba = 1001a + 110b, and 1001 = 7 x 143.",
  ["There are 9 x 10 = 90 such palindromes.", "1001a is always a multiple of 7, so we need 110b to be: 110 leaves remainder 5, so b must be 0 or 7.", "That is 2 of the 10 choices of b: probability 1/5."],
  "7007 = 7 x 1001 and 1771 = 7 x 253.",
  "Assuming one in 7 numbers works gives 1/7.",
  ["1/10", "1/9", "1/7", "1/6", "1/5"])

q(A + "12", "Solve log_(sqrt 2)(sqrt x) + log_2(x) + log_4(x^2) + log_8(x^3) + log_16(x^4) = 40.",
  "(D) 256",
  "Each term equals log_2(x).",
  ["log_(2^k)(x^k) = (k/k) log_2 x = log_2 x; the first term is (1/2)/(1/2) log_2 x, the same.", "So 5 log_2 x = 40, log_2 x = 8.", "x = 256."],
  "Each term is 8 when x = 256; five of them make 40.",
  "Treating log_4(x^2) as 2 log_2 x forgets the base change.",
  ["8", "16", "32", "256", "1024"])

q(A + "13", "In triangle ABC, cos(2A - B) + sin(A + B) = 2 and AB = 4. Find BC.",
  "(C) 2",
  "Each term is at most 1, so both must equal 1.",
  ["sin(A + B) = 1 gives A + B = 90 degrees, so C = 90.", "cos(2A - B) = 1 gives 2A = B, so A = 30 and B = 60.", "AB is the hypotenuse; BC is opposite the 30-degree angle: 4/2 = 2."],
  "2^2 + (2 sqrt 3)^2 = 16 = 4^2.",
  "Putting the right angle at A or B instead of C.",
  ["sqrt 2", "sqrt 3", "2", "2 sqrt 2", "2 sqrt 3"])

q(A + "14", "Positive whole numbers a, b, c, d, e add to 2010. M is the largest of a + b, b + c, c + d, d + e. What is the smallest possible M?",
  "(B) 671",
  "Three of the pair sums cover all five numbers, with d counted twice.",
  ["(a + b) + (c + d) + (d + e) = 2010 + d > 2010, so 3M > 2010 and M >= 671.", "M = 671 works: a, b, c, d, e = 670, 1, 670, 1, 668 gives sums 671, 671, 671, 669."],
  "670 + 1 + 670 + 1 + 668 = 2010.",
  "Forgetting that d is positive gives 670.",
  ["670", "671", "802", "803", "804"])

q(A + "15", "How many triples (x, y, z) of whole numbers from 0 to 19 make the set {i^x, (1 + i)^y, z} have exactly two different elements?",
  "(D) 225",
  "z is a real whole number 0-19, i^x is 1, i, -1 or -i, and (1 + i)^y is real only when y is a multiple of 4.",
  ["i^x = (1 + i)^y only when y = 0 and i^x = 1 (x = 0, 4, 8, 12, 16); then z is not 1: 5 x 19 = 95.", "i^x = z only when both are 1 (5 values of x); then y is not 0: 5 x 19 = 95.", "(1 + i)^y = z: y = 0 gives 1 with i^x not 1 (15 values of x): 15; y = 8 gives 16 with any x: 20.", "Total 95 + 95 + 15 + 20 = 225."],
  "A code check of all 8000 triples gives 225.",
  "Missing (1 + i)^8 = 16 drops 20 triples.",
  ["149", "205", "215", "225", "235"])

q(A + "16", "a, b, c are picked at random (with repeats allowed) from 1 to 2010. What is the probability that abc + ab + a is divisible by 3?",
  "(E) 13/27",
  "Factor out a: a(bc + b + 1). Each remainder mod 3 is equally likely since 2010 is a multiple of 3.",
  ["If a is a multiple of 3 (probability 1/3), it works.", "Otherwise we need b(c + 1) + 1 to be a multiple of 3: (b, c) = (1, 1) or (2, 0) mod 3, probability 2/9.", "Total = 1/3 + (2/3)(2/9) = 9/27 + 4/27 = 13/27."],
  "Checking all 27 remainder triples by code gives 13.",
  "Thinking only a matters gives 1/3.",
  ["1/3", "29/81", "31/81", "11/27", "13/27"])

q(A + "17", "The digits 1 to 9 fill a 3 x 3 grid so that every row and every column increases. How many grids are possible?",
  "(D) 42",
  "1 must be top-left and 9 bottom-right; the hook length formula counts the rest.",
  ["Hook lengths of a 3 x 3 grid: 5, 4, 3 / 4, 3, 2 / 3, 2, 1, with product 8640.", "Count = 9!/8640 = 362880/8640 = 42."],
  "A code check of all 9! orders finds 42.",
  "Fixing 1 and 9 and arranging the other 7 freely ignores the column rule.",
  ["18", "24", "36", "42", "60"])

q(A + "18", "A frog makes 3 jumps of 1 metre in independent random directions. What is the probability it ends at most 1 metre from where it started?",
  "(C) 1/4",
  "After two jumps it is d metres away; the third jump must point into a cone whose width depends on d.",
  ["If after two jumps it is d from the start, the last jump lands within 1 m for a fraction arccos(d/2)/pi of directions.", "d = 2|cos(t/2)| where t is the uniform angle between the first two jumps, so arccos(d/2) is uniform on 0 to pi/2.", "Average fraction = (pi/4)/pi = 1/4."],
  "A random simulation gives about 0.25.",
  "Treating each jump as left/right on a line gives a different (discrete) answer.",
  ["1/6", "1/5", "1/4", "1/3", "1/2"])

q(A + "19", "Two teams tie after quarter 1. One team's quarter scores form an increasing geometric sequence, the other's an increasing arithmetic sequence, the first team wins by 1, and neither scores over 100. What is the total of both teams' first-half points?",
  "(E) 34",
  "Write a, ar, ar^2, ar^3 against a, a + d, a + 2d, a + 3d and try small whole ratios.",
  ["a(1 + r + r^2 + r^3) = 4a + 6d + 1 with both totals at most 100.", "r = 2: 15a = 4a + 6d + 1, so 11a = 6d + 1; a = 5, d = 9 works (75 vs 74).", "Other ratios break the 100 limit or give no whole numbers.", "First half: 5 + 10 + 5 + 14 = 34."],
  "A code search over a, r and d finds only this game.",
  "Adding only the second quarter scores, or one team's half.",
  ["30", "31", "32", "33", "34"])

q(A + "20", "A geometric sequence has a1 = sin x, a2 = cos x, a3 = tan x. For which n is a(n) = 1 + cos x?",
  "(E) 8",
  "The ratio is cot x, and cos^2 x = sin x tan x gives cos^3 x = sin^2 x.",
  ["The ratio is cos x / sin x = cot x, so a4 = tan x cot x = 1.", "cos^3 x = sin^2 x = 1 - cos^2 x, so cos^2 x (1 + cos x) = 1 and 1 + cos x = 1/cos^2 x.", "cot^2 x = cos^2 x / sin^2 x = 1/cos x, so cot^4 x = 1/cos^2 x = 1 + cos x.", "a8 = a4 x cot^4 x = 1 + cos x."],
  "Numerically cos x is about 0.755; 1 + cos x = 1.755 and 1/0.755^2 = 1.755.",
  "Stopping at a4 = 1 and guessing the pattern continues linearly.",
  ["4", "5", "6", "7", "8"])

q(A + "21", "a > 0 and P is a polynomial with whole-number coefficients with P(1) = P(3) = P(5) = P(7) = a and P(2) = P(4) = P(6) = P(8) = -a. What is the smallest possible a?",
  "(B) 315",
  "P(x) - a = (x - 1)(x - 3)(x - 5)(x - 7)R(x) with R having whole-number coefficients.",
  ["At x = 2, 4, 6, 8 the product (x-1)(x-3)(x-5)(x-7) is -15, 9, -15, 105, so R takes the values 2a/15, -2a/9, 2a/15, -2a/105.", "These must be whole numbers, so 2a is a multiple of 15, 9 and 105, i.e. of 315; so a is a multiple of 315.", "a = 315 works: R(2) = 42, R(4) = -70, R(6) = 42, R(8) = -6 is met by R(x) = 42 + (x - 2)(x - 6)(28 - 8(x - 4))."],
  "That R gives -70 at 4 and -6 at 8, with whole-number coefficients.",
  "Requiring only 105 to divide 2a misses the 9 at x = 4.",
  ["105", "315", "945", "7!", "8!"])

q(A + "22", "ABCD is cyclic with distinct whole-number sides below 15 and BC x CD = AB x DA. What is the largest possible BD?",
  "(D) sqrt(425/2)",
  "With equal products, the two cosine-rule formulas for BD add up with the cosines cancelling.",
  ["Angles A and C are supplementary, so BD^2 = AB^2 + DA^2 - 2 AB DA cos A = BC^2 + CD^2 + 2 BC CD cos A.", "Since AB x DA = BC x CD, adding gives 2 BD^2 = AB^2 + BC^2 + CD^2 + DA^2.", "Maximise the sum of squares with two equal products from distinct numbers under 15: 14 x 6 = 12 x 7 = 84 gives 196 + 36 + 144 + 49 = 425.", "BD = sqrt(425/2)."],
  "A code search over all side choices finds 212.5 as the largest BD^2.",
  "Using 13 fails: 13 is prime and can't be matched by another product of numbers below 15.",
  ["sqrt(325/2)", "sqrt(185)", "sqrt(389/2)", "sqrt(425/2)", "sqrt(533/2)"])

q(A + "23", "Monic quadratics P and Q: P(Q(x)) has zeros -23, -21, -17, -15 and Q(P(x)) has zeros -59, -57, -51, -49. Find the sum of the minimum values of P and Q.",
  "(A) -100",
  "The zeros of P(Q(x)) are symmetric about -19, so Q = (x + 19)^2 + m; likewise P = (x + 54)^2 + n.",
  ["Q at the zeros takes the values 16 + m and 4 + m; these are P's two roots, which add to -108 (since P = x^2 + 108x + ...): 20 + 2m = -108, m = -64.", "P at its zeros takes 25 + n and 9 + n; these are Q's roots, adding to -38: 34 + 2n = -38, n = -36.", "Minimums: Q has -64 and P has -36, total -100."],
  "Q(-23) = 16 - 64 = -48 and P(-48) = 36 - 36 = 0, as needed.",
  "Using the average of the zeros as the vertex value instead of finding m and n.",
  ["-100", "-82", "-73", "-64", "0"])

q(A + "24", "The x with 1/(x - 2009) + 1/(x - 2010) + 1/(x - 2011) >= 1 form intervals a < x <= b. What is their total length?",
  "(C) 3",
  "On each piece to the right of a pole, the left side drops from infinity past 1 once; the total length is the root sum minus the poles.",
  ["The solution set is (2009, r1], (2010, r2], (2011, r3] where r1 < r2 < r3 solve the equation with equality.", "Clearing fractions gives a cubic whose roots add to (2009 + 2010 + 2011) + 3 = 6033.", "Total length = 6033 - 6030 = 3."],
  "The 3 comes from the three x^2 terms when multiplying out: the answer would be 3 for any three poles.",
  "Trying to find each root separately is messy and unnecessary.",
  ["1003/335", "1004/335", "3", "403/134", "202/67"])

q(A + "25", "pow(n) is the largest power of the largest prime of n (pow(144) = 3^2). Find the largest m with 2010^m dividing the product of pow(n) for n = 2 to 5300.",
  "(D) 77",
  "2010 = 2 x 3 x 5 x 67; the factor 67 is the scarce one.",
  ["67 shows up when n's largest prime is 67: n = 67k with k up to 79 and k having no prime above 67.", "k = 1 to 79 except 71, 73 and 79 gives 76 values; k = 67 (n = 4489 = 67^2) gives an extra factor, so 77 factors of 67.", "2, 3 and 5 appear far more often (powers of 2 alone give 1 + 2 + ... + 12 = 78), so 67 sets the limit: m = 77."],
  "A code tally of the 67s up to 5300 gives 77.",
  "Forgetting the square 67^2 gives 76.",
  ["74", "75", "76", "77", "78"])
