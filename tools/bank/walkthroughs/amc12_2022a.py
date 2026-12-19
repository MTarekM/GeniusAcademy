"""AMC 12A 2022: our own restatements and step-by-step solutions (answers checked by code). Problems 3, 7, 9, 19, 24 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2022-Q"

q(A + "1", "What is 3 + 1/(3 + 1/(3 + 1/3))?",
  "(D) 109/33",
  "Work from the innermost fraction outwards.",
  ["3 + 1/3 = 10/3.", "3 + 3/10 = 33/10.", "3 + 10/33 = 109/33."],
  "109/33 is about 3.30, just above 3 as expected.",
  "Flipping the wrong fraction at one of the steps.",
  ["31/10", "49/15", "33/10", "109/33", "15/4"])

q(A + "2", "Three numbers add to 96. The first is 6 times the third, and the third is 40 less than the second. What is the positive difference between the first and second?",
  "(E) 5",
  "Write all three in terms of the third number c.",
  ["First = 6c, second = c + 40.", "6c + c + 40 + c = 96 gives c = 7.", "First 42, second 47: difference 5."],
  "42 + 47 + 7 = 96.",
  "Reading 'the third is 40 less than the second' as second = c - 40.",
  ["1", "2", "3", "4", "5"])

q(A + "4", "lcm(n, 18) = 180 and gcd(n, 45) = 15. What is the digit sum of n?",
  "(B) 6",
  "Read off the prime powers of n.",
  ["gcd(n, 45) = 15 means n has exactly one 3 and at least one 5.", "lcm with 18 = 2 x 3^2 is 180 = 2^2 x 3^2 x 5, so n has 2^2 and 5^1 and nothing else.", "n = 4 x 3 x 5 = 60, digit sum 6."],
  "lcm(60, 18) = 180 and gcd(60, 45) = 15.",
  "Allowing n to contain 3^2, which would make the gcd 45.",
  ["3", "6", "8", "9", "12"])

q(A + "5", "How many integer points P have taxicab distance |x| + |y| at most 20 from the origin?",
  "(C) 841",
  "Count lattice points in the diamond |x| + |y| <= 20.",
  ["For x from -20 to 20, y ranges over 2(20 - |x|) + 1 values.", "Total = 41 + 2(39 + 37 + ... + 1) = 41 + 2 x 400 = 841.", "In general the count is 2n^2 + 2n + 1."],
  "n = 1 gives 5 points (the centre and its 4 neighbours), matching the formula.",
  "Counting the square |x|, |y| <= 20 (1681 points).",
  ["441", "761", "841", "921", "924"])

q(A + "6", "The data set 1, 7, 5, 2, 5, X (X a positive integer) has a mean equal to one of its values. What is the sum of all possible X?",
  "(D) 36",
  "The mean is (20 + X)/6; set it equal to each possible value.",
  ["Mean = X: 20 + X = 6X gives X = 4.", "Mean 5: X = 10. Mean 7: X = 22. Means 1 or 2 need X <= 0.", "4 + 10 + 22 = 36."],
  "X = 22: total 42, mean 7, and 7 is in the set.",
  "Forgetting that the mean can equal X itself.",
  ["10", "26", "32", "36", "40"])

q(A + "8", "What is the infinite product 10^(1/3) x 10^(1/9) x 10^(1/27) x ...?",
  "(A) sqrt 10",
  "Multiplying powers of 10 adds the exponents.",
  ["Exponent sum 1/3 + 1/9 + 1/27 + ... is a geometric series.", "It equals (1/3)/(1 - 1/3) = 1/2, so the product is 10^(1/2)."],
  "Partial sums 1/3, 4/9, 13/27 approach 1/2.",
  "Summing the series as 1 and answering 10.",
  ["sqrt 10", "cube root of 100", "fourth root of 1000", "10", "10 cube root of 10"])

q(A + "10", "In how many ways can 1 to 14 be split into 7 pairs so that in each pair the larger is at least twice the smaller?",
  "(E) 144",
  "Numbers 8 to 14 can never be the smaller one (twice them exceeds 14).",
  ["So 8 to 14 are the larger numbers and 1 to 7 the smaller ones.", "Pick partners from 7 down: 7 needs 14 (1 way); 6 needs 12 to 14 (2 left); 5 needs 10 to 14 (3 left); 4 needs 8 to 14 (4 left).", "3, 2, 1 can take any remaining: 3, 2, 1 ways. Total 1 x 2 x 3 x 4 x 3 x 2 x 1 = 144."],
  "A computer count of all pairings gives 144.",
  "Pairing in increasing order of the small number, which makes the counting depend on earlier picks.",
  ["108", "120", "126", "132", "144"])

q(A + "11", "Find the product of all x for which the distance between log6 x and log6 9 is twice the distance between log6 10 and 1.",
  "(E) 81",
  "1 = log6 6, so the second distance is log6(10/6) = log6(5/3).",
  ["log6 x = log6 9 +/- 2 log6(5/3).", "x = 9 x 25/9 = 25 or x = 9 x 9/25 = 81/25.", "Product 81."],
  "The two x values are 9 times and 9 divided by the same factor, so the product is 81 without solving.",
  "Treating the distance as log6 10 - 1 without turning 1 into log6 6.",
  ["10", "18", "25", "36", "81"])

q(A + "12", "M is the midpoint of edge AB of regular tetrahedron ABCD. What is cos(angle CMD)?",
  "(B) 1/3",
  "Use edge length 2 and the law of cosines in triangle CMD.",
  ["CM and DM are heights of equilateral faces of side 2: sqrt 3 each.", "CD = 2.", "cos = (3 + 3 - 4)/(2 x 3) = 1/3."],
  "This is the angle between two faces of the tetrahedron, about 70.5 degrees.",
  "Using 60 degrees because the faces are equilateral.",
  ["1/4", "1/3", "2/5", "1/2", "sqrt 3/2"])

q(A + "13", "Region R is all z1 + z2 with z1 on the segment from 3 to 4i and |z2| <= 1. Which integer is closest to its area?",
  "(A) 13",
  "R is the segment thickened by a disc of radius 1.",
  ["The segment has length 5.", "The shape is a 5 by 2 rectangle plus two half discs: 10 + pi.", "About 13.14, so 13."],
  "The two end caps together make one full unit disc.",
  "Forgetting the rounded ends and answering 10.",
  ["13", "14", "15", "16", "17"])

q(A + "14", "Find (log 5)^3 + (log 20)^3 + (log 8)(log 0.25), with base-10 logs.",
  "(C) 2",
  "Write everything with x = log 2.",
  ["log 5 = 1 - x, log 20 = 1 + x, log 8 = 3x, log 0.25 = -2x.", "(1 - x)^3 + (1 + x)^3 = 2 + 6x^2.", "Adding (3x)(-2x) = -6x^2 leaves 2."],
  "Numerically 0.0904 + 2.1561 - 0.2465 = 2.000.",
  "Writing log 0.25 as +2 log 2.",
  ["3/2", "7/4", "2", "9/4", "3"])

q(A + "15", "The roots of 10x^3 - 39x^2 + 29x - 6 are a box's dimensions. Each edge grows by 2. What is the new volume?",
  "(D) 30",
  "The new volume is (h + 2)(l + 2)(w + 2), which a value of the polynomial gives directly.",
  ["p(x) = 10(x - h)(x - l)(x - w), so p(-2) = -10(h + 2)(l + 2)(w + 2).", "p(-2) = -80 - 156 - 58 - 6 = -300.", "New volume = 300/10 = 30."],
  "The roots are 3, 1/2, 2/5: new box 5 x 5/2 x 12/5 = 30.",
  "Forgetting the leading coefficient 10.",
  ["24/5", "42/5", "81/5", "30", "48"])

q(A + "16", "The triangular numbers 1, 36 and 1225 are perfect squares. What is the digit sum of the next triangular number that is a perfect square?",
  "(D) 18",
  "n(n + 1)/2 = m^2 is the same as (2n + 1)^2 - 8m^2 = 1.",
  ["Solutions (2n + 1, m): (3, 1), (17, 6), (99, 35), and each comes from the last by (x, y) -> (3x + 8y, x + 3y).", "Next: (577, 204), so n = 288 and the number is 204^2 = 41616.", "Digit sum 4 + 1 + 6 + 1 + 6 = 18."],
  "288 x 289/2 = 41616 = 204^2.",
  "Guessing a pattern in the n values (1, 8, 49) instead of using the equation.",
  ["6", "9", "12", "18", "27"])

q(A + "17", "For which a does a(sin x + sin 2x) = sin 3x have more than one solution in (0, pi)? The set is (p, q) U (q, r). Find p + q + r.",
  "(A) -4",
  "Divide by sin x and work with c = cos x.",
  ["sin 3x = sin x (4c^2 - 1) and sin 2x = 2 sin x c, so a(1 + 2c) = (2c - 1)(2c + 1).", "c = -1/2 (x = 2pi/3) always works. Other solutions need a = 2c - 1, i.e. c = (a + 1)/2 in (-1, 1) and not -1/2.", "So a is in (-3, 1) with a not -2: p + q + r = -3 - 2 + 1 = -4."],
  "a = -2 gives c = -1/2 again, the same solution, so it is excluded.",
  "Dividing by (1 + 2c) and losing x = 2pi/3.",
  ["-4", "-1", "0", "1", "4"])

q(A + "18", "T_k rotates the plane k degrees counterclockwise about the origin, then reflects in the y-axis. What is the least n such that doing T_1, T_2, ..., T_n in order returns (1, 0) to itself?",
  "(A) 359",
  "Track the point's angle: T_k sends angle t to 180 - (t + k).",
  ["Two steps T_k then T_(k+1): t -> 180 - t - k -> t - 1. Each pair lowers the angle by 1.", "After 2m steps the angle is -m: back home needs m = 360, n = 720.", "After 2m + 1 steps the angle is 180 - (-m) - (2m + 1) = 179 - m: zero at m = 179, n = 359."],
  "359 < 720, so the odd case wins.",
  "Only checking even n.",
  ["359", "360", "719", "720", "721"])

q(A + "20", "Isosceles trapezoid ABCD has AD parallel to BC, BC < AD, AB = CD. A point P has PA = 1, PB = 2, PC = 3, PD = 4. What is BC/AD?",
  "(B) 1/3",
  "Put the axis of symmetry on the y-axis.",
  ["A = (-a, 0), D = (a, 0), B = (-b, h), C = (b, h), P = (x, y).", "PD^2 - PA^2 = -4ax = 15 and PC^2 - PB^2 = -4bx = 5.", "Divide: b/a = 5/15, so BC/AD = 1/3."],
  "The height h and P's y never matter.",
  "Trying to locate P exactly first.",
  ["1/4", "1/3", "1/2", "2/3", "3/4"])

q(A + "21", "Which polynomial divides x^2022 + x^1011 + 1?",
  "(E) x^6 + x^3 + 1",
  "With y = x^1011 the polynomial is y^2 + y + 1, which vanishes when y is a non-real cube root of 1.",
  ["Roots of x^6 + x^3 + 1 have x^3 a non-real cube root of 1, so x^9 = 1.", "1011 = 9 x 112 + 3, so x^1011 = x^3, a non-real cube root of 1. Every root works.", "The others fail: e.g. a root of x^2 + x + 1 makes x^1011 = 1, giving 3."],
  "Numerically P vanishes at all six roots of choice E.",
  "Choosing x^2 + x + 1 by matching the pattern y^2 + y + 1.",
  ["x^2 - x + 1", "x^2 + x + 1", "x^4 + 1", "x^6 - x^3 + 1", "x^6 + x^3 + 1"])

q(A + "22", "For real c, z1 and z2 solve z^2 - cz + 10 = 0, and z1, z2, 1/z1, 1/z2 form a convex quadrilateral. When its area is largest, c is closest to which value?",
  "(A) 4.5",
  "Non-real roots are sqrt 10 e^(+/- i t); their reciprocals are e^(-/+ i t)/sqrt 10.",
  ["The shape is a trapezoid with vertical sides 2 sqrt 10 sin t and (2/sqrt 10) sin t, a distance (sqrt 10 - 1/sqrt 10) cos t apart.", "Area = (1/2) sin 2t (10 - 1/10), largest at t = 45 degrees.", "c = z1 + z2 = 2 sqrt 10 cos 45 = sqrt 20, about 4.47."],
  "A numerical scan over c finds the peak near 4.47.",
  "Using real roots, which give a flat shape.",
  ["4.5", "5", "5.5", "6", "6.5"])

q(A + "23", "Write 1 + 1/2 + ... + 1/n = h_n/k_n in lowest terms, and let L_n = lcm(1, ..., n). For how many n from 1 to 22 is k_n < L_n?",
  "(D) 8",
  "Cancelling happens only if some prime p divides the numerator over L_n.",
  ["For p with top power p^e <= n, only terms with k a multiple of p^e are not multiples of p; they add to (L_n/p^e) H_m with m = floor(n/p^e). So p cancels when p divides the top of H_m.", "H_2 = 3/2 (p = 3), H_4 = 25/12 (p = 5); H_1 and H_3 = 11/6 give nothing useful here.", "p = 3 with m = 2: n = 6 to 8 or 18 to 26. p = 5 with m = 4: n = 20 to 24. Within 1 to 22: 6, 7, 8, 18, 19, 20, 21, 22, so 8."],
  "Exact fractions by computer give the same 8 values.",
  "Thinking k_n always equals L_n.",
  ["0", "3", "7", "8", "10"])

q(A + "25", "A circle of whole-number radius r has centre (r, r). Exactly 14 distinct segments from (0, a) to (b, 0) are tangent to it, with a, b and length c all positive integers. For the least such r, what is the largest c divided by the smallest c?",
  "(E) 17",
  "Each segment makes a right triangle with the axes; the circle is its incircle or its outer circle.",
  ["Incircle: a + b - c = 2r gives (a - 2r)(b - 2r) = 2r^2. Outer circle: a + b + c = 2r gives (2r - a)(2r - b) = 2r^2.", "Count: one segment per ordered factor pair of 2r^2, plus pairs with both factors under 2r. r = 6 (2r^2 = 72) gives 12 + 2 = 14; smaller r gives fewer.", "Smallest c: factors 8, 9 give a = 4, b = 3, c = 5. Largest: 1 x 72 gives 13, 84, 85. Ratio 17."],
  "A computer search over all small triangles confirms 14 segments at r = 6.",
  "Forgetting the triangles whose hypotenuse lies between the circle and the origin.",
  ["21/5", "85/13", "7", "39/5", "17"])
