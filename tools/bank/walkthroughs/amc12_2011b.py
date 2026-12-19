"""AMC 12B 2011: our own restatements and step-by-step solutions (answers checked by code). Problem 12 needs its picture and is left as a link."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2011-Q"

q(A + "1", "Compute (2 + 4 + 6)/(1 + 3 + 5) - (1 + 3 + 5)/(2 + 4 + 6).",
  "(C) 7/12",
  "Add each group first: 12 and 9.",
  ["12/9 = 4/3 and 9/12 = 3/4.", "4/3 - 3/4 = 16/12 - 9/12 = 7/12."],
  "4/3 is about 1.33 and 3/4 is 0.75; the difference 0.58 matches 7/12.",
  "Simplifying term by term (2/1 + 4/3 + ...) is not allowed in a fraction of sums.",
  ["-1", "5/36", "7/12", "147/60", "43/3"])

q(A + "2", "A student's test scores are 90, 80, 70, 60 and 85. What is the lowest score on the next test that raises the average by at least 3 points?",
  "(E) 95",
  "Work with totals, not averages.",
  ["Current total 385, average 77.", "Target average 80 over 6 tests: total 480.", "Next score needed: 480 - 385 = 95."],
  "Six scores averaging 80: (385 + 95)/6 = 80.",
  "Answering 80 forgets that the new score must pull up the earlier ones too.",
  ["80", "82", "85", "90", "95"])

q(A + "3", "Two friends share trip costs equally. One paid A dollars and the other B dollars, with A < B. How much should the first give the second?",
  "(C) (B - A)/2",
  "Each should pay half of A + B.",
  ["Fair share: (A + B)/2.", "The first is short by (A + B)/2 - A = (B - A)/2, which goes to the second."],
  "If A = 100 and B = 300, each owes 200, so 100 changes hands = (300 - 100)/2.",
  "Paying the whole difference B - A makes the first pay more than the second.",
  ["(A + B)/2", "(A - B)/2", "(B - A)/2", "B - A", "A + B"])

q(A + "4", "Multiplying a two-digit number a by b, someone reversed the digits of a and got 161. What is the correct product?",
  "(E) 224",
  "161 = 7 x 23, so the reversed number is 23.",
  ["The only two-digit factor of 161 is 23, so reversed a = 23 and b = 7.", "So a = 32 and the true product is 32 x 7 = 224."],
  "23 x 7 = 161 and 32 x 7 = 224.",
  "Answering 161 or 23 x 7 forgets to reverse back.",
  ["116", "161", "204", "214", "224"])

q(A + "5", "N is the second smallest positive whole number divisible by every positive whole number below 7. What is its digit sum?",
  "(A) 3",
  "The smallest is lcm(1, ..., 6) = 60; the second smallest is 120.",
  ["lcm(1, 2, 3, 4, 5, 6) = 60.", "Common multiples are 60, 120, ...; the second is 120, with digit sum 3."],
  "120 is divisible by 1 to 6.",
  "Using 6! = 720 is a common multiple but not the second smallest.",
  ["3", "4", "5", "6", "9"])

q(A + "6", "Tangents from A touch a circle at B and C, which split the circle into arcs in the ratio 2 : 3. Find angle BAC.",
  "(C) 36 degrees",
  "The angle between two tangents is 180 minus the smaller arc between the touch points.",
  ["The arcs are 144 and 216 degrees.", "Quadrilateral ABOC has right angles at B and C, so angle BAC = 180 - 144 = 36."],
  "The two tangent angles and the central angle add up correctly: 36 + 90 + 90 + 144 = 360.",
  "Using the larger arc gives a negative angle.",
  ["24", "30", "36", "48", "60"])

q(A + "7", "Two-digit numbers x and y have average 60. What is the largest possible x/y?",
  "(B) 33/7",
  "x + y = 120; make x as big and y as small as allowed.",
  ["x is at most 99, so y is at least 21.", "x/y = 99/21 = 33/7."],
  "Both 99 and 21 are two-digit and add to 120.",
  "Taking y = 10 forgets that x = 110 is not two-digit.",
  ["3", "33/7", "39/7", "9", "99/10"])

q(A + "8", "A track 6 m wide has straight sides and semicircular ends. Walking the outer edge takes 36 seconds longer than the inner edge at the same speed. Find the speed.",
  "(A) pi/3 m/s",
  "The straights are the same length; only the two semicircles (one full circle) differ.",
  ["Outer circle radius is 6 more, so its length is 2 pi x 6 = 12 pi longer.", "Speed = 12 pi / 36 = pi/3."],
  "The answer doesn't depend on the track's size, only its width.",
  "Using the diameter change (12) instead of the radius change doubles the answer.",
  ["pi/3", "2 pi/3", "pi", "4 pi/3", "5 pi/3"])

q(A + "9", "Two numbers are chosen at random from [-20, 10]. What is the probability their product is positive?",
  "(D) 5/9",
  "Positive product means both negative or both positive.",
  ["P(negative) = 20/30 = 2/3, P(positive) = 1/3.", "Both negative: 4/9. Both positive: 1/9.", "Total 5/9."],
  "The two cases use complementary signs and add to 5/9 < 1.",
  "Using 1/2 for each sign ignores the uneven interval.",
  ["1/9", "1/3", "4/9", "5/9", "2/3"])

q(A + "10", "Rectangle ABCD has AB = 6 and BC = 3. M on AB makes angle AMD = angle CMD. Find angle AMD.",
  "(E) 75 degrees",
  "Parallel lines make angle AMD equal angle MDC, so triangle CMD is isosceles.",
  ["AB parallel to DC gives angle AMD = angle MDC, so angle CMD = angle MDC and CM = CD = 6.", "In right triangle MBC, hypotenuse CM = 6 and BC = 3, so angle BMC = 30.", "Angle AMC = 150, split equally: angle AMD = 75."],
  "Angles at M: 75 + 75 + 30 = 180 along AB.",
  "Assuming M is the midpoint of AB gives 45.",
  ["15", "30", "45", "60", "75"])

q(A + "11", "A frog jumps between lattice points with every jump exactly 5 long. Starting at (0, 0), what is the least number of jumps to reach (1, 0)?",
  "(B) 3",
  "Each jump changes x + y by an odd amount, so the number of jumps must be odd.",
  ["Jumps are (+/-5, 0), (0, +/-5), (+/-3, +/-4), (+/-4, +/-3): each moves x + y by an odd number.", "(1, 0) has odd x + y, so the count is odd; one jump is impossible (distance 1).", "Three work: (3, 4) + (3, -4) + (-5, 0) = (1, 0)."],
  "A computer search from (0,0) also reaches (1,0) first in 3 jumps.",
  "Trying two jumps forever: parity rules it out.",
  ["2", "3", "4", "5", "6"])

q(A + "13", "Four whole numbers w > x > y > z add to 44, and their six pairwise differences are 1, 3, 4, 5, 6 and 9. What is the sum of all possible w?",
  "(B) 31",
  "The biggest difference is w - z = 9; the three consecutive gaps add to 9.",
  ["Let the gaps be a = w - x, b = x - y, c = y - z with a + b + c = 9, and {a, b, c, a + b, b + c} = {1, 3, 4, 5, 6}.", "Only (a, b, c) = (3, 1, 5) or (5, 1, 3) work.", "w + x + y + z = 4w - (3a + 2b + c) = 44: (3,1,5) gives 4w = 60, w = 15; (5,1,3) gives 4w = 64, w = 16.", "Sum 15 + 16 = 31."],
  "15, 12, 11, 6 and 16, 11, 10, 7 both add to 44 with the right differences.",
  "Finding only one ordering of the gaps gives 15 or 16 alone.",
  ["16", "31", "48", "62", "93"])

q(A + "14", "A chord through the focus F of a parabola, perpendicular to the axis, meets the parabola at A and B. V is the vertex. Find cos(angle AVB).",
  "(D) -3/5",
  "Put the parabola as x^2 = 4py: V = (0,0), F = (0,p), A and B = (+/-2p, p).",
  ["VA and VB are (2p, p) and (-2p, p).", "cos = (-4p^2 + p^2)/(4p^2 + p^2) = -3/5."],
  "The angle is obtuse (about 127 degrees): the chord is wide compared with its distance from V.",
  "Using A = (+/-p, p) puts the points off the parabola.",
  ["-3 sqrt(5)/7", "-2 sqrt(5)/5", "-4/5", "-3/5", "-1/2"])

q(A + "15", "How many two-digit numbers divide 2^24 - 1?",
  "(D) 12",
  "Factor with differences of squares: 2^24 - 1 = 3^2 x 5 x 7 x 13 x 17 x 241.",
  ["2^24 - 1 = (2^12 - 1)(2^12 + 1) = 4095 x 4097 = (3^2 x 5 x 7 x 13)(17 x 241).", "Two-digit divisors use only 3, 3, 5, 7, 13, 17: 13, 15, 17, 21, 35, 39, 45, 51, 63, 65, 85, 91.", "That is 12."],
  "A code check of 10 to 99 finds the same 12.",
  "Forgetting the second 3 misses 45 and 63.",
  ["4", "8", "10", "12", "14"])

q(A + "16", "Rhombus ABCD has side 2 and angle B = 120 degrees. Find the area of the points inside it that are closer to B than to A, C or D.",
  "(C) 2 sqrt(3)/3",
  "The short diagonal BD splits the rhombus into two equilateral triangles of side 2.",
  ["Triangles ABD and CBD are equilateral, each of area sqrt(3).", "In an equilateral triangle, the points closest to one vertex make exactly a third of it (lines to the centre cut it into three equal kites).", "So the region is 2 x sqrt(3)/3 = 2 sqrt(3)/3."],
  "A random-point simulation gives about 1.15, matching 2 sqrt(3)/3.",
  "Taking a quarter of the rhombus (by symmetry thinking) gives sqrt(3)/2.",
  ["sqrt(3)/3", "sqrt(3)/2", "2 sqrt(3)/3", "1 + sqrt(3)/3", "2"])

q(A + "17", "f(x) = 10^(10x), g(x) = log10(x/10), h1(x) = g(f(x)) and h_n = h1(h_(n-1)). Find the digit sum of h_2011(1).",
  "(B) 16089",
  "h1(x) = log10(10^(10x)/10) = 10x - 1.",
  ["Starting at 1: 9, 89, 889, 8889, ...", "h_n(1) is (n - 1) eights followed by a 9.", "Digit sum = 8 x 2010 + 9 = 16089."],
  "h_3(1) = 889: 8 + 8 + 9 = 25 = 8 x 2 + 9.",
  "Counting 2011 eights gives 16097.",
  ["16081", "16089", "18089", "18098", "18099"])

q(A + "18", "A pyramid has a unit square base and equilateral triangle sides. A cube sits on the base with its top edges on the sloping faces. Find the cube's volume.",
  "(A) 5 sqrt(2) - 7",
  "At height s, the pyramid's square cross-section must equal the cube's top face.",
  ["The pyramid's height is sqrt(1 - 1/2) = sqrt(2)/2 (slant edge 1, half diagonal sqrt(2)/2).", "At height s the cross-section has side 1 - s sqrt(2).", "s = 1 - s sqrt 2 gives s = sqrt(2) - 1, so the volume is (sqrt 2 - 1)^3 = 5 sqrt 2 - 7."],
  "s is about 0.414; at that height the cross-section side is 1 - 0.586 = 0.414.",
  "Using the slant height of a face instead of the pyramid's height.",
  ["5 sqrt(2) - 7", "7 - 4 sqrt(3)", "2 sqrt(2)/27", "sqrt(2)/9", "sqrt(3)/9"])

q(A + "19", "The line y = mx + 2 misses every lattice point with 0 < x <= 100 for all m with 1/2 < m < a. Find the largest a.",
  "(B) 50/99",
  "The line hits a lattice point at x exactly when m is a fraction with denominator x; find the smallest such fraction above 1/2.",
  ["mx + 2 is a whole number when m = k/x for a whole k.", "For even x the smallest fraction above 1/2 is (x/2 + 1)/x = 1/2 + 1/x; for odd x = 2j + 1 it is (j + 1)/(2j + 1).", "Compare the closest: 51/100 = 0.51 versus 50/99 = 0.50505; the smallest is 50/99, so a = 50/99."],
  "A code search over x up to 100 confirms 50/99.",
  "Allowing x = 101 gives 51/101, but x must be at most 100.",
  ["51/101", "50/99", "51/100", "52/101", "13/25"])

q(A + "20", "Triangle ABC has sides 13, 14, 15. D, E, F are the midpoints of AB, BC, AC. The circles through B, D, E and through C, E, F meet again at X. Find XA + XB + XC.",
  "(C) 195/8",
  "X is the circumcentre O of ABC, so the answer is 3R.",
  ["Angles ODB and OEB are right angles (OD is perpendicular to AB, OE to BC), so D and E lie on the circle with diameter OB. That circle is the one through B, D, E, so O is on it. Likewise O is on the circle through C, E, F.", "So X = O and XA = XB = XC = R.", "For 13-14-15, area 84, R = (13 x 14 x 15)/(4 x 84) = 65/8. Total 3 x 65/8 = 195/8."],
  "R = 8.125 is a bit more than half the longest side, as for an acute triangle.",
  "Using the centroid instead of the circumcentre.",
  ["24", "14 sqrt(3)", "195/8", "129 sqrt(7)/14", "69 sqrt(2)/4"])

q(A + "21", "Two different positive whole numbers x and y have a two-digit average; reversing its digits gives their geometric mean. Find |x - y|.",
  "(D) 66",
  "Let the average be 10a + b and the geometric mean 10b + a; then (x - y)^2/4 = average^2 - GM^2.",
  ["average^2 - GM^2 = 99(a^2 - b^2) = 9 x 11 (a - b)(a + b), and it must be a perfect square.", "11 must divide a + b, so a + b = 11; then 9 x 121 x (a - b) is a square only if a - b = 1.", "a = 6, b = 5: average 65, GM 56, (x - y)/2 = sqrt(99 x 11) = 33, so |x - y| = 66 (x = 98, y = 32)."],
  "98 x 32 = 3136 = 56^2 and (98 + 32)/2 = 65.",
  "Trying to guess x and y directly takes long; the factor 99 is the key.",
  ["24", "48", "54", "66", "70"])

q(A + "22", "T1 has sides 2011, 2012, 2013. Each next triangle has sides equal to the tangent lengths from the vertices to the incircle (AD, BE, CF), as long as such a triangle exists. Find the perimeter of the last triangle.",
  "(D) 1509/128",
  "For sides m - 1, m, m + 1, the tangent lengths are m/2 + 1, m/2, m/2 - 1: the middle halves and the gap stays 1.",
  ["Tangent lengths are s - a, s - b, s - c with s = 3m/2.", "So the triangle (m - 1, m, m + 1) becomes (m/2 - 1, m/2, m/2 + 1).", "Such a triangle exists while m > 2. Starting m = 2012, after k steps m = 2012/2^k; k = 9 gives 3.93 (fine), k = 10 gives 1.96 (fails).", "Last perimeter = 3 x 2012/512 = 1509/128."],
  "A code run of the tangent-length rule stops at the same triangle.",
  "Stopping one step early or late gives 1509/64 or 1509/256.",
  ["1509/8", "1509/32", "1509/64", "1509/128", "1509/256"])

q(A + "23", "A bug moves only along horizontal and vertical lines from A = (-3, 2) to B = (3, -2), along paths of length at most 20. How many lattice points lie on at least one such path?",
  "(C) 195",
  "A point P can be visited exactly when the grid distance A to P plus P to B is at most 20.",
  ["Grid distance |x + 3| + |y - 2| + |x - 3| + |y + 2| <= 20.", "|x + 3| + |x - 3| is 6 for -3 <= x <= 3 and grows by 2 per step beyond; same for y with base 4.", "Count the points row by row (or by code): 195."],
  "A code count over a big grid gives 195.",
  "Counting only points inside the rectangle between A and B gives 35.",
  ["161", "185", "195", "227", "255"])

q(A + "24", "P(z) = z^8 + (4 sqrt 3 + 6) z^4 - (4 sqrt 3 + 7). What is the smallest perimeter of an 8-sided polygon whose vertices are the zeros of P?",
  "(B) 8 sqrt(2)",
  "P is a quadratic in z^4 with roots 1 and -(7 + 4 sqrt 3).",
  ["z^4 = 1 gives 1, i, -1, -i.", "z^4 = -(2 + sqrt 3)^2 gives four points of size sqrt(2 + sqrt 3) at 45, 135, 225, 315 degrees.", "Alternating inner and outer points, each side has length^2 = 1 + (2 + sqrt 3) - sqrt(2) sqrt(2 + sqrt 3) = 3 + sqrt 3 - (sqrt 3 + 1) = 2.", "Eight sides of sqrt(2): perimeter 8 sqrt(2)."],
  "A code check of all orderings of the 8 points finds the minimum 11.31 = 8 sqrt 2.",
  "Connecting the 4 inner and 4 outer points separately is not one 8-sided polygon.",
  ["4 sqrt(3) + 4", "8 sqrt(2)", "3 sqrt(2) + 3 sqrt(6)", "4 sqrt(2) + 4 sqrt(3)", "4 sqrt(3) + 6"])

q(A + "25", "For odd k, [m/k] is the whole number nearest m/k. P(k) is the probability that [n/k] + [(100 - n)/k] = [100/k] for n chosen at random from 1 to 99!. Find the smallest P(k) for odd k from 1 to 99.",
  "(D) 34/67",
  "99! is a multiple of k, so n is equally likely to have each remainder mod k; count the bad remainders.",
  ["Let r be the remainder of 100 divided by k. Checking the rounding, the equation fails for exactly min(r, k - r) of the k remainders.", "So P(k) = 1 - min(r, k - r)/k, smallest when min(r, k - r) is close to k/2.", "For k between 50 and 99, r = 100 - k and min(100 - k, 2k - 100) is largest relative to k near k = 200/3, i.e. k = 67: 33 bad, P = 34/67.", "Smaller k do not get closer to 1/2."],
  "A code check of every odd k finds the minimum 34/67 at k = 67.",
  "Assuming the answer is exactly 1/2 forgets that k is odd and the count is whole.",
  ["1/2", "50/99", "44/87", "34/67", "7/13"])
