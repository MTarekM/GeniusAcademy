"""AMC 12A 2014: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2014-Q"

q(A + "1", "Compute 10 x (1/2 + 1/5 + 1/10)^(-1).",
  "(C) 25/2",
  "Add the fractions first, then flip.",
  ["1/2 + 1/5 + 1/10 = 5/10 + 2/10 + 1/10 = 4/5.", "Its reciprocal is 5/4, and 10 x 5/4 = 25/2."],
  "25/2 x 4/5 = 10.",
  "Flipping each fraction separately (2 + 5 + 10 = 17) gives 170.",
  ["3", "8", "25/2", "170/3", "170"])

q(A + "2", "Children pay half price. 5 adult and 4 child tickets cost $24.50. What do 8 adult and 6 child tickets cost?",
  "(B) $38.50",
  "Count child tickets as half an adult ticket.",
  ["5 + 4/2 = 7 adult-ticket equivalents cost 24.50, so an adult ticket is $3.50.", "8 + 6/2 = 11 equivalents: 11 x 3.50 = $38.50."],
  "Adult 3.50, child 1.75: 5(3.50) + 4(1.75) = 24.50.",
  "Pricing child tickets the same as adults.",
  ["$35", "$38.50", "$40", "$42", "$42.50"])

q(A + "3", "Four houses in a row are orange, red, blue and yellow. Orange comes before red, blue before yellow, and blue is not next to yellow. How many orders are possible?",
  "(B) 3",
  "Blue before yellow with a gap: blue-yellow in positions (1,3), (1,4) or (2,4).",
  ["(1,3): orange and red fill 2 and 4 in that order: 1 way.", "(1,4): orange, red fill 2, 3: 1 way.", "(2,4): orange, red fill 1, 3: 1 way.", "Total 3."],
  "A code check of all 24 orders finds 3.",
  "Forgetting that orange must come before red doubles the count.",
  ["2", "3", "4", "5", "6"])

q(A + "4", "a cows give b gallons in c days. At this rate, how many gallons do d cows give in e days?",
  "(A) bde/(ac)",
  "Find the rate per cow per day first.",
  ["One cow gives b/(ac) gallons per day.", "d cows for e days: bde/(ac)."],
  "With a = d and c = e the answer is b, as it should be.",
  "Putting a or c on top gives a quantity that grows with more cows needed.",
  ["bde/(ac)", "ac/(bde)", "abde/c", "bcde/a", "abc/(de)"])

q(A + "5", "On a quiz, 10% scored 70, 35% scored 80, 30% scored 90 and the rest 100. What is the difference between the mean and the median?",
  "(C) 3",
  "Use 100 students.",
  ["Mean: (10 x 70 + 35 x 80 + 30 x 90 + 25 x 100)/100 = 87.", "Sorted, students 46 to 75 scored 90, so the median is 90.", "Difference 3."],
  "The median student (50th and 51st) both scored 90.",
  "Taking 80 as the median because 35% is the largest group.",
  ["1", "2", "3", "4", "5"])

q(A + "6", "A two-digit number minus its reverse equals 5 times its digit sum. What is the number plus its reverse?",
  "(D) 99",
  "(10a + b) - (10b + a) = 9(a - b).",
  ["9(a - b) = 5(a + b) gives 4a = 14b, so 2a = 7b: a = 7, b = 2.", "72 + 27 = 99."],
  "72 - 27 = 45 = 5 x 9.",
  "Any number plus its reverse is 11(a + b); here a + b = 9 gives 99.",
  ["44", "55", "77", "99", "110"])

q(A + "7", "A geometric progression starts sqrt(3), cube root of 3, sixth root of 3. What is the fourth term?",
  "(A) 1",
  "Write the terms as powers of 3: 1/2, 1/3, 1/6.",
  ["The exponents drop by 1/6 each step (multiplying by 3^(-1/6)).", "The next exponent is 0, so the term is 3^0 = 1."],
  "1/2, 1/3, 1/6, 0 is an arithmetic sequence of exponents.",
  "Continuing the root pattern to a 'ninth root' ignores the arithmetic of the exponents.",
  ["1", "7th root of 3", "8th root of 3", "9th root of 3", "10th root of 3"])

q(A + "8", "Coupons (use one): 10% off if the price is at least $50; $20 off if at least $100; 18% off the amount above $100. For which price does the first coupon save the most: $179.95, $199.95, $219.95, $239.95 or $259.95?",
  "(C) $219.95",
  "Coupon 1 beats coupon 2 when 0.1p > 20, and beats coupon 3 when 0.1p > 0.18(p - 100).",
  ["0.1p > 20 means p > 200.", "0.1p > 0.18p - 18 means p < 225.", "Only $219.95 lies between 200 and 225."],
  "At 219.95: coupon 1 saves 22.00, coupon 2 saves 20, coupon 3 saves 21.59.",
  "Checking only coupon 2 points to the most expensive item.",
  ["$179.95", "$199.95", "$219.95", "$239.95", "$259.95"])

q(A + "9", "Five consecutive whole numbers starting at a have average b. What is the average of the five consecutive numbers starting at b?",
  "(B) a + 4",
  "The average of five consecutive numbers is the middle one.",
  ["b = a + 2.", "The new average is b + 2 = a + 4."],
  "a = 1: 1 to 5 average 3; 3 to 7 average 5 = 1 + 4.",
  "Answering a + 2 stops after the first step.",
  ["a + 3", "a + 4", "a + 5", "a + 6", "a + 7"])

q(A + "10", "Three equal isosceles triangles have their bases on the three sides of an equilateral triangle of side 1, and together their area equals the big triangle's. Find the length of one of the equal sides.",
  "(B) sqrt(3)/3",
  "Each base is a full side (length 1) and each triangle has a third of the big area.",
  ["Big area sqrt(3)/4, so each small one has sqrt(3)/12.", "With base 1, the height is sqrt(3)/6.", "Equal side = sqrt((1/2)^2 + (sqrt 3/6)^2) = sqrt(1/4 + 1/12) = sqrt(1/3) = sqrt(3)/3."],
  "These are the triangles from the centre to each side, so the equal sides reach the centre: the circumradius sqrt(3)/3.",
  "Using the full height sqrt(3)/2 makes each triangle as big as the whole.",
  ["sqrt(3)/4", "sqrt(3)/3", "2/3", "sqrt(2)/2", "sqrt(3)/2"])

q(A + "11", "Driving 35 miles in the first hour, a driver would be 1 hour late at that speed. Instead he drives the rest at 50 mph and arrives 30 minutes early. How far is the airport?",
  "(C) 210 miles",
  "The rest of the trip takes 1.5 hours less at 50 mph than at 35 mph.",
  ["Let d be the remaining distance: d/35 - d/50 = 1.5.", "d(50 - 35)/1750 = 1.5 gives d = 175.", "Total 35 + 175 = 210 miles."],
  "At 35 mph the rest takes 5 hours; at 50 mph it takes 3.5 hours: 1.5 hours saved.",
  "Using a 30-minute gap instead of 1.5 hours.",
  ["140", "175", "210", "245", "280"])

q(A + "12", "Two circles meet at A and B. The minor arc AB is 30 degrees on one and 60 degrees on the other. What is the ratio of the larger circle's area to the smaller's?",
  "(D) 2 + sqrt(3)",
  "The common chord AB = 2R sin(half the arc) in each circle.",
  ["2R1 sin 15 = 2R2 sin 30, so R1/R2 = sin 30 / sin 15.", "Area ratio = sin^2 30 / sin^2 15 = (1/4)/((1 - cos 30)/2) = 1/(2 - sqrt 3).", "= 2 + sqrt(3)."],
  "Numerically (0.5/0.2588)^2 is about 3.73.",
  "Comparing the arcs directly (ratio 2 or 4) ignores that the radii differ.",
  ["2", "1 + sqrt(3)", "3", "2 + sqrt(3)", "4"])

q(A + "13", "5 friends are put into 5 distinct rooms, at most 2 per room (rooms may be empty). How many assignments are there?",
  "(B) 2220",
  "Count all 5^5 assignments and remove those with 3 or more in a room.",
  ["All: 3125.", "Exactly 3 in one room: 5 rooms x C(5,3) x 4 x 4 = 800. Exactly 4: 5 x 5 x 4 = 100. All 5: 5.", "3125 - 905 = 2220."],
  "A code count of all 3125 assignments gives 2220.",
  "Requiring every room to be used gives 120.",
  ["2100", "2220", "3000", "3120", "3125"])

q(A + "14", "Whole numbers a < b < c form an arithmetic progression a, b, c, and a, c, b is a geometric progression. Find the smallest c.",
  "(C) 2",
  "Write a = b - d, c = b + d with d > 0.",
  ["c^2 = ab gives (b + d)^2 = b(b - d), so 3bd + d^2 = 0 and d = -3b.", "b is negative: b = -t, d = 3t, a = -4t, c = 2t.", "Smallest with t = 1: (-4, -1, 2), so c = 2."],
  "-4, 2, -1 has ratio -1/2.",
  "Assuming all terms are positive (no solution then).",
  ["-2", "1", "2", "4", "6"])

q(A + "15", "S is the sum of all five-digit palindromes abcba. What is the digit sum of S?",
  "(B) 18",
  "Pair each palindrome with its 'complement' or use the average.",
  ["There are 9 x 10 x 10 = 900 palindromes.", "Average digits: a = 5, b = c = 4.5, so the average palindrome is 5(10001) + 4.5(1010) + 4.5(100) = 55000.", "S = 900 x 55000 = 49,500,000, digit sum 18."],
  "A code sum of all 900 gives 49,500,000.",
  "Using 4.5 as the average of a (a can't be 0).",
  ["9", "18", "27", "36", "45"])

q(A + "16", "8 x 888...8 (the second factor has k eights) has digit sum 1000. Find k.",
  "(D) 991",
  "Spot the pattern: 8 x 88 = 704, 8 x 888 = 7104, 8 x 8888 = 71104.",
  ["8 x (k eights) = 7, then k - 2 ones, then 0, then 4.", "Digit sum = 7 + (k - 2) + 4 = k + 9.", "k + 9 = 1000 gives k = 991."],
  "A code check of k = 991 gives digit sum 1000.",
  "Missing the leading 7 gives k = 998.",
  ["901", "911", "919", "991", "999"])

q(A + "17", "A 4 x 4 x h box holds a sphere of radius 2 and eight spheres of radius 1, each small one touching three faces of the box, and the big one touching all eight. Find h.",
  "(A) 2 + 2 sqrt(7)",
  "Small centres are at the corners like (1,1,1); the big centre is (2, 2, h/2), and the distance is 3.",
  ["Distance from (2,2,h/2) to (1,1,1): sqrt(1 + 1 + (h/2 - 1)^2) = 2 + 1 = 3.", "(h/2 - 1)^2 = 7, so h = 2 + 2 sqrt(7)."],
  "h is about 7.29, room for two layers of small spheres and the big one between.",
  "Using the box's side (4) instead of the centre offsets.",
  ["2 + 2 sqrt(7)", "3 + 2 sqrt(5)", "4 + 2 sqrt(7)", "4 sqrt(5)", "4 sqrt(7)"])

q(A + "18", "The domain of f(x) = log_(1/2)(log_4(log_(1/4)(log_16(log_(1/16) x)))) is an interval of length m/n in lowest terms. Find m + n.",
  "(C) 271",
  "Peel the logs from the outside in; each must be defined and the outer ones need a positive inside.",
  ["log_(1/2) needs log_4(...) > 0, so log_(1/4)(...) > 1, so log_16(L) < 1/4 with L = log_(1/16) x, i.e. L < 2.", "log_(1/4) needs log_16(L) > 0, so L > 1.", "1 < log_(1/16) x < 2 means 1/256 < x < 1/16.", "Length 15/256, so m + n = 271."],
  "x = 1/64: L = 1.5, log16 1.5 is about 0.146, everything stays positive.",
  "Forgetting that a base below 1 flips the inequality.",
  ["19", "31", "271", "319", "511"])

q(A + "19", "How many rational k with |k| < 200 make 5x^2 + kx + 12 = 0 have a whole-number solution?",
  "(E) 78",
  "If x is a whole-number root, then k = -(5x + 12/x).",
  ["Each nonzero whole number x gives one k, and different x give different k.", "|5x + 12/x| < 200 holds for 1 <= |x| <= 39 (x = 40 gives 200.3).", "That is 2 x 39 = 78 values."],
  "x = 39: |k| = 195.3, inside; x = 40 is outside.",
  "Requiring k to be a whole number leaves only divisors of 12.",
  ["6", "12", "24", "48", "78"])

q(A + "20", "Triangle BAC has angle A = 40 degrees, AB = 10, AC = 6. D on AB and E on AC. Find the least value of BE + ED + DC.",
  "(D) 14",
  "Reflect to straighten the zig-zag path.",
  ["Reflect B over line AC to B' and C over line AB to C'. Then BE = B'E and CD = C'D.", "The path becomes a broken line from B' to C', at least the straight distance B'C'.", "Angle B'AC' = 3 x 40 = 120 degrees, so B'C'^2 = 100 + 36 + 60 = 196, B'C' = 14."],
  "The straight line from B' to C' crosses both sides, so the bound is reached.",
  "Reflecting only once gives a longer, non-optimal path.",
  ["6 sqrt(3) + 3", "27/2", "8 sqrt(3)", "14", "3 sqrt(3) + 9"])

q(A + "21", "f(x) = floor(x)(2014^(x - floor x) - 1). The x with 1 <= x < 2014 and f(x) <= 1 form intervals. What is their total length?",
  "(A) 1",
  "On [n, n + 1), the fractional part t must satisfy 2014^t <= 1 + 1/n.",
  ["t <= log_2014((n + 1)/n), so the good part of [n, n+1) has that length.", "Summing over n = 1 to 2013 telescopes: log_2014(2014/1) = 1."],
  "A numeric sum of the 2013 pieces gives 1.000.",
  "Summing log_2014(1 + n) instead of the ratio.",
  ["1", "log 2015 / log 2014", "log 2014 / log 2013", "2014/2013", "2014^(1/2014)"])

q(A + "22", "5^867 lies between 2^2013 and 2^2014. How many pairs (m, n) with 1 <= m <= 2012 have 5^n < 2^m < 2^(m+2) < 5^(n+1)?",
  "(B) 279",
  "Between consecutive powers of 5 lie either 2 or 3 powers of 2; we count the gaps with 3.",
  ["The gaps between 5^0, 5^1, ..., 5^867 are 867, and they hold the 2013 powers 2^1 to 2^2013.", "If x gaps hold 2 and y hold 3: x + y = 867 and 2x + 3y = 2013, so y = 279.", "Each gap with 3 powers gives exactly one pair (m, n), and m stays below 2013."],
  "A code count over all m and n finds 279.",
  "Counting gaps with 2 powers gives 588.",
  ["278", "279", "280", "281", "282"])

q(A + "23", "1/99^2 = 0.(b_(n-1) ... b_0) repeating with period n. Find the sum of the digits in one period.",
  "(B) 883",
  "1/9801 = 0.000102030405...9799 repeating: two-digit blocks 00 to 99, skipping 98.",
  ["The period has 198 digits: the blocks 00, 01, ..., 97, 99.", "Digits of 00 to 99 sum to 900; removing 98 (9 + 8 = 17) leaves 883."],
  "Long division by code gives period 198 with digit sum 883.",
  "Including 98 gives 900.",
  ["874", "883", "887", "891", "892"])

q(A + "24", "f0(x) = x + |x - 100| - |x + 100| and f_n(x) = |f_(n-1)(x)| - 1. For how many x is f_100(x) = 0?",
  "(C) 301",
  "f_100(x) = 0 exactly when f0(x) is an even number from -100 to 100.",
  ["Each step subtracts 1 from the absolute value, so starting from y we reach 0 after 100 steps iff |y| <= 100 and y is even.", "f0 is x + 200 for x <= -100, -x between -100 and 100, and x - 200 for x >= 100.", "Each y strictly between -100 and 100 has 3 preimages; y = +/-100 have 2 each.", "99 x 3 + 2 x 2 = 301."],
  "A code check over whole x finds 301.",
  "Counting 101 values of y once each.",
  ["299", "300", "301", "302", "303"])

q(A + "25", "A parabola has focus (0,0) and passes through (4,3) and (-4,-3). How many lattice points (x, y) on it have |4x + 3y| <= 1000?",
  "(B) 40",
  "Use rotated coordinates u = 4x + 3y and v = 4y - 3x; the directrix is parallel to the line through the two points.",
  ["Both points are 5 from the focus and symmetric, so the directrix is v = 25 (or -25); the parabola is u^2 = 625 - 50v.", "x = (4u - 3v)/25 and y = (3u + 4v)/25 must be whole numbers.", "Working through divisibility, this happens exactly when u is 25 more than a multiple of 50.", "u = -975, -925, ..., 975 within |u| <= 1000: 40 values."],
  "A code count over all u from -1000 to 1000 gives 40 lattice points.",
  "Counting every u with u^2 = 625 mod 50 includes points with fractional coordinates.",
  ["38", "40", "42", "44", "46"])
