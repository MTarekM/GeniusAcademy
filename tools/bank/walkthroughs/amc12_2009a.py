"""AMC 12A 2009: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2009-Q"

q(A + "1", "A flight leaves at 10:34 AM and lands at 1:18 PM in the same time zone. It lasted h hours and m minutes with 0 < m < 60. Find h + m.",
  "(A) 46",
  "Count whole hours first, then the leftover minutes.",
  ["10:34 to 12:34 is 2 hours.", "12:34 to 1:18 is 44 minutes.", "h + m = 2 + 44 = 46."],
  "10:34 + 2:44 = 13:18, which is 1:18 PM.",
  "Subtracting 18 - 34 directly gives a negative number of minutes; borrow an hour.",
  ["46", "47", "50", "53", "54"])

q(A + "2", "Simplify 1 + 1/(1 + 1/(1 + 1)).",
  "(C) 5/3",
  "Work from the innermost fraction outward.",
  ["1 + 1 = 2.", "1 + 1/2 = 3/2.", "1/(3/2) = 2/3, so the whole is 1 + 2/3 = 5/3."],
  "5/3 is about 1.67, between 1 and 2 as it must be.",
  "Working left to right instead of from the inside gives 3/2.",
  ["5/4", "3/2", "5/3", "2", "3"])

q(A + "3", "Which number is one third of the way from 1/4 to 3/4?",
  "(B) 5/12",
  "Start at 1/4 and add one third of the distance.",
  ["The distance is 3/4 - 1/4 = 1/2.", "One third of it is 1/6.", "1/4 + 1/6 = 3/12 + 2/12 = 5/12."],
  "5/12 is below the midpoint 1/2, as one third of the way should be.",
  "Taking one third of 3/4 (which is 1/4) forgets to start from 1/4.",
  ["1/3", "5/12", "1/2", "7/12", "2/3"])

q(A + "4", "Four coins are taken from a jar of 1c, 5c, 10c and 25c coins. Which total (in cents) is impossible: 15, 25, 35, 45 or 55?",
  "(A) 15",
  "All the choices are multiples of 5, so the number of 1c coins must be a multiple of 5, which means none.",
  ["With four coins, 1c coins would have to number 0 (5 pennies is too many).",
   "So all four coins are 5c or more, giving at least 20c.",
   "15 is therefore impossible. The others work: 25 = 5+5+5+10, 35 = 5+10+10+10, 45 = 5+5+10+25, 55 = 10+10+10+25."],
  "Each of the other four totals is shown with exactly four coins.",
  "Trying 5 + 5 + 5 and forgetting it uses only three coins.",
  ["15", "25", "35", "45", "55"])

q(A + "5", "A cube's edges are changed: one goes up by 1, one goes down by 1, one stays. The new box has volume 5 less than the cube. What was the cube's volume?",
  "(D) 125",
  "(a + 1)(a - 1)a = a^3 - a, so the volume drops by exactly a.",
  ["New volume = (a^2 - 1)a = a^3 - a.", "The drop is a, so a = 5.", "Cube volume = 125."],
  "6 x 4 x 5 = 120 = 125 - 5.",
  "Answering 5 gives the edge, not the volume.",
  ["8", "27", "64", "125", "216"])

q(A + "6", "Let P = 2^m and Q = 3^n. Which expression equals 12^(mn) for all integers m, n: P^2Q, P^nQ^m, P^nQ^(2m), P^(2m)Q^n, P^(2n)Q^m?",
  "(E) P^(2n) Q^m",
  "Split 12 into 2^2 x 3 and regroup the powers.",
  ["12^(mn) = 2^(2mn) x 3^(mn).", "2^(2mn) = (2^m)^(2n) = P^(2n).", "3^(mn) = (3^n)^m = Q^m."],
  "m = n = 1: 12 = 2^2 x 3 = P^2 Q, matching P^(2n) Q^m.",
  "Swapping which letter carries the 2 gives P^n Q^(2m), which equals 18^(mn).",
  ["P^2 Q", "P^n Q^m", "P^n Q^(2m)", "P^(2m) Q^n", "P^(2n) Q^m"])

q(A + "7", "The first three terms of an arithmetic sequence are 2x - 3, 5x - 11 and 3x + 1. Its nth term is 2009. Find n.",
  "(B) 502",
  "Equal steps between terms give an equation for x.",
  ["(5x - 11) - (2x - 3) = (3x + 1) - (5x - 11), so 3x - 8 = -2x + 12 and x = 4.",
   "The terms are 5, 9, 13, so the step is 4.",
   "5 + 4(n - 1) = 2009 gives n - 1 = 501, so n = 502."],
  "The 502nd term is 5 + 4 x 501 = 2009.",
  "Writing the nth term as 5 + 4n gives 501.",
  ["255", "502", "1004", "1506", "8037"])

q(A + "8", "Four equal rectangles surround a small square to form a big square (a pinwheel). The big square has 4 times the area of the small one. What is the ratio of a rectangle's long side to its short side?",
  "(A) 3",
  "Along one side of the big square you see long + short; the small square's side is long - short.",
  ["Area ratio 4 means side ratio 2: L + S = 2(L - S).", "So L + S = 2L - 2S, giving L = 3S."],
  "Take S = 1, L = 3: big side 4, small side 2, areas 16 and 4.",
  "Using area ratio 4 as a side ratio of 4 gives L + S = 4(L - S) and L/S = 5/3.",
  ["3", "sqrt(10)", "2 + sqrt(2)", "2 sqrt(3)", "4"])

q(A + "9", "f(x + 3) = 3x^2 + 7x + 4 and f(x) = ax^2 + bx + c. Find a + b + c.",
  "(D) 2",
  "a + b + c is just f(1), and f(1) = f(-2 + 3).",
  ["Put x = -2 in the given rule: f(1) = 3(4) + 7(-2) + 4 = 2.", "So a + b + c = 2."],
  "Expanding fully gives f(x) = 3x^2 - 11x + 10, and 3 - 11 + 10 = 2.",
  "Putting x = 1 into the given rule finds f(4), not f(1).",
  ["-1", "0", "1", "2", "3"])

q(A + "10", "Quadrilateral ABCD has AB = 5, BC = 17, CD = 5, DA = 9, and diagonal BD is a whole number. Find BD.",
  "(C) 13",
  "BD is a side of two triangles; use the triangle inequality in both.",
  ["Triangle ABD: BD < 5 + 9 = 14.", "Triangle BCD: BD > 17 - 5 = 12.", "The only whole number with 12 < BD < 14 is 13."],
  "5, 9, 13 and 5, 13, 17 both make real triangles.",
  "Using only one triangle leaves several possible values.",
  ["11", "12", "13", "14", "15"])

q(A + "11", "Figures of diamonds grow like this: F1 has 1, F2 has 5, F3 has 13, F4 has 25. Each new figure surrounds the last with a square having one more diamond per side than before. How many diamonds are in F20?",
  "(E) 761",
  "Going from F(n-1) to F(n) adds a square ring of 4(n - 1) diamonds.",
  ["The jumps are 4, 8, 12, ..., so F(n) = 1 + 4(1 + 2 + ... + (n - 1)).", "That is 1 + 2n(n - 1).", "F20 = 1 + 2 x 20 x 19 = 761."],
  "The formula gives 1, 5, 13, 25 for n = 1 to 4.",
  "Counting the corner diamonds of a ring twice gives jumps that are too big.",
  ["401", "485", "585", "626", "761"])

q(A + "12", "How many positive whole numbers below 1000 equal 6 times the sum of their digits?",
  "(B) 1",
  "The digit sum is at most 27, so the number is at most 162: a short check.",
  ["n = 6 x (digit sum) means n is a multiple of 6 and at most 6 x 27 = 162.",
   "For a two-digit n = 10a + b: 10a + b = 6a + 6b gives 4a = 5b, so a = 5, b = 4: n = 54.",
   "Three-digit cases up to 162 fail (100 to 162 have digit sum at most 13, and 6 x 13 = 78)."],
  "A code search of 1 to 999 finds only 54.",
  "Thinking 0 counts: it is not positive.",
  ["0", "1", "2", "4", "12"])

q(A + "13", "A ship sails 10 miles from A to B, turns through an angle between 45 and 60 degrees, then sails 20 miles to C. Which interval contains AC^2: [400,500], [500,600], [600,700], [700,800] or [800,900]?",
  "(D) [700, 800]",
  "Turning by t degrees makes the angle inside the triangle at B equal 180 - t.",
  ["Law of cosines: AC^2 = 100 + 400 - 2(10)(20)cos(180 - t) = 500 + 400 cos t.",
   "For t from 45 to 60, cos t runs from about 0.707 to 0.5.",
   "So AC^2 runs from 700 to about 783, inside [700, 800]."],
  "A straight-on course (t = 0) would give 900 = 30^2, the largest possible.",
  "Using the turn angle itself as the angle at B gives 500 - 400 cos t, in [200, 300].",
  ["[400, 500]", "[500, 600]", "[600, 700]", "[700, 800]", "[800, 900]"])

q(A + "14", "A triangle has vertices (0,0), (1,1) and (6m,0). The line y = mx cuts it into two triangles of equal area. What is the sum of all possible m?",
  "(B) -1/6",
  "The line through (0,0) halves the area exactly when it passes through the midpoint of the opposite side.",
  ["The opposite side joins (1,1) and (6m,0); its midpoint is ((1 + 6m)/2, 1/2).",
   "This lies on y = mx when 1/2 = m(1 + 6m)/2, i.e. 6m^2 + m - 1 = 0.",
   "The roots are 1/3 and -1/2, adding to -1/6."],
  "Both roots give real triangles, and the sum of roots is -(1/6) by the quadratic's coefficients.",
  "Discarding the negative root gives 1/3.",
  ["-1/3", "-1/6", "1/6", "1/3", "1/2"])

q(A + "15", "For which n does i + 2i^2 + 3i^3 + ... + n i^n = 48 + 49i?",
  "(D) 97",
  "Group terms in blocks of four: each block adds 2 - 2i.",
  ["Terms 4k+1 to 4k+4 give (4k+1)i - (4k+2) - (4k+3)i + (4k+4) = 2 - 2i.",
   "After 24 blocks (96 terms) the sum is 48 - 48i.",
   "The 97th term is 97 i^97 = 97i, giving 48 + 49i."],
  "A code loop over n confirms the first match is n = 97.",
  "Stopping at 96 or 98 terms changes the imaginary part.",
  ["24", "48", "49", "97", "98"])

q(A + "16", "A circle with centre C touches the positive x- and y-axes and touches, from outside, the circle of radius 1 centred at (3, 0). What is the sum of all possible radii of circle C?",
  "(D) 8",
  "Touching both axes puts the centre at (r, r); outside tangency means the centres are r + 1 apart.",
  ["(r - 3)^2 + r^2 = (r + 1)^2.", "This simplifies to r^2 - 8r + 8 = 0.", "The sum of the two roots is 8."],
  "Roots 4 +/- 2 sqrt(2), both positive.",
  "Using r - 1 (inside tangency) gives a different quadratic.",
  ["3", "4", "6", "8", "9"])

q(A + "17", "Two different infinite geometric series of positive terms both start with a. The first has ratio r1 and sum r1; the second has ratio r2 and sum r2. Find r1 + r2.",
  "(C) 1",
  "Both ratios solve the same equation a/(1 - r) = r.",
  ["a/(1 - r) = r gives r^2 - r + a = 0.", "r1 and r2 are the two different roots, so r1 + r2 = 1."],
  "For a = 0.2, the roots are about 0.276 and 0.724; both give sums equal to themselves.",
  "Thinking the product (which is a) is asked.",
  ["0", "1/2", "1", "(1 + sqrt(5))/2", "2"])

q(A + "18", "For k > 0, I_k is the number 10...064 with k zeros between the 1 and the 6. N(k) is the number of factors of 2 in I_k. What is the largest N(k)?",
  "(B) 7",
  "I_k = 10^(k+2) + 64 = 2^(k+2) 5^(k+2) + 2^6; compare the powers of 2.",
  ["If k + 2 < 6, the 2^(k+2) part is the smaller power, giving exactly k + 2 factors of 2 (at most 5).",
   "If k + 2 > 6, factor out 2^6: what is left is 2^(k-4) 5^(k+2) + 1, an even number plus 1, which is odd, so there are exactly 6.",
   "If k = 4: I_4 = 2^6(5^6 + 1) = 2^6 x 15626, and 15626 = 2 x 7813, giving 7."],
  "A code check of k = 1 to 60 gives 3, 4, 5, 7, 6, 6, ... with maximum 7.",
  "Stopping at 6 misses the extra factor from 5^6 + 1 being even.",
  ["6", "7", "8", "9", "10"])

q(A + "19", "Regular pentagon and regular heptagon, each with side 2. For each, A or B is the area between its inscribed and circumscribed circles. Compare A and B.",
  "(C) A = B",
  "The gap R^2 - r^2 equals half the side squared, whatever the number of sides.",
  ["From the centre, the apothem r, half side 1 and circumradius R form a right triangle.",
   "So R^2 - r^2 = 1, and the ring area is pi(R^2 - r^2) = pi.",
   "Both shapes give pi, so A = B."],
  "The same holds for a square of side 2: R^2 = 2, r^2 = 1, ring area pi.",
  "Expecting the heptagon's ring to be bigger because the shape is bigger.",
  ["A = (25/49)B", "A = (5/7)B", "A = B", "A = (7/5)B", "A = (49/25)B"])

q(A + "20", "Convex quadrilateral ABCD has AB = 9, CD = 12. Diagonals AC and BD meet at E, AC = 14, and triangles AED and BEC have equal areas. Find AE.",
  "(E) 6",
  "Equal areas force AB parallel to CD, and then the diagonals divide in the ratio 9 : 12.",
  ["Add triangle AEB to both equal areas: triangles ABD and ABC have equal area.",
   "They share base AB, so C and D are the same distance from AB: AB is parallel to CD.",
   "Triangles ABE and CDE are then similar with ratio 9 : 12 = 3 : 4, so AE : EC = 3 : 4.",
   "AE = 14 x 3/7 = 6."],
  "EC = 8, and 6 : 8 = 9 : 12.",
  "Splitting AC in half (7) ignores the different lengths of AB and CD.",
  ["9/2", "50/11", "21/4", "17/3", "6"])

q(A + "21", "p(x) = x^3 + ax^2 + bx + c has zeros 2009 + 9002 pi i, 2009 and 9002. How many nonreal zeros does x^12 + ax^8 + bx^4 + c have?",
  "(C) 8",
  "The new polynomial is p(x^4), so its zeros are the fourth roots of p's zeros.",
  ["x^4 = 2009 has 2 real and 2 nonreal solutions.",
   "x^4 = 9002 also has 2 real and 2 nonreal.",
   "x^4 = 2009 + 9002 pi i has 4 solutions, none real (a real x gives a real x^4).",
   "Total nonreal: 2 + 2 + 4 = 8."],
  "All 12 zeros are accounted for: 4 real, 8 nonreal.",
  "Assuming every fourth root of a positive number is nonreal gives 12.",
  ["4", "6", "8", "10", "12"])

q(A + "22", "A regular octahedron of edge 1 is cut by a plane parallel to two opposite faces into two congruent pieces. The cut has area a sqrt(b)/c in lowest form. Find a + b + c.",
  "(E) 14",
  "The halfway cut is a regular hexagon whose sides are half an edge.",
  ["Halfway between two opposite faces, the plane crosses six edges at their midpoints.",
   "Those midpoints form a regular hexagon with side 1/2.",
   "Area = 6 x (sqrt(3)/4)(1/2)^2 = 3 sqrt(3)/8, so a + b + c = 3 + 3 + 8 = 14."],
  "The hexagon's area is more than a face (sqrt(3)/4, about 0.43): 0.65.",
  "Expecting a triangle or a square section; only the square cut goes through vertices.",
  ["10", "11", "12", "13", "14"])

q(A + "23", "Quadratics f and g satisfy g(x) = -f(100 - x), and g passes through the vertex of f. The four x-intercepts of the two graphs, in order, are x1 < x2 < x3 < x4, with x3 - x2 = 150. Then x4 - x1 = m + n sqrt(p). Find m + n + p.",
  "(D) 752",
  "g is f turned half a turn about the point (50, 0); move that point to the origin.",
  ["Shift x by 50 so g(x) = -f(-x). Let f's vertex be (v, k): f(x) = a(x - v)^2 + k.",
   "g passes through (v, k): -f(-v) = k gives 4av^2 + k = -k, so k = -2av^2.",
   "f's roots are v +/- v sqrt(2); g's roots are their negatives. In order (v > 0): -v(1 + sqrt 2), -v(sqrt 2 - 1), v(sqrt 2 - 1), v(1 + sqrt 2).",
   "x3 - x2 = 2v(sqrt 2 - 1) = 150 gives v = 75(sqrt 2 + 1).",
   "x4 - x1 = 2v(1 + sqrt 2) = 150(1 + sqrt 2)^2 = 450 + 300 sqrt(2), so m + n + p = 752."],
  "A numeric solve gives x4 - x1 = 874.26, and 450 + 300 x 1.4142 = 874.26.",
  "Taking x3 - x2 as the gap between f's own roots mixes up which graph each intercept belongs to.",
  ["602", "652", "702", "752", "802"])

q(A + "24", "Define T(1) = 2 and T(n + 1) = 2^T(n). Let A = T(2009)^T(2009) and B = T(2009)^A. What is the largest k for which applying log2 k times to B is defined?",
  "(E) 2013",
  "Each log2 peels one layer off the tower; watch the last few layers, where values drop below 1.",
  ["log2 B = A x T(2008), and log2 of that is T(2009)T(2008) + T(2007).",
   "The third log2 is a little above T(2008) + T(2007), and the fourth a little above T(2007).",
   "Each further log2 drops one level, so after 2010 logs the value is a little above T(1) = 2, and after 2011 a little above 1.",
   "The 2012th log2 is a small positive number, and the 2013th is negative but defined. A 2014th would need the log of a negative number."],
  "The small 'a little above' extras never push a value past the next whole level, because each tower level is huge compared with them.",
  "Stopping at the first value below 1 instead of the first value that is not positive gives 2012.",
  ["2009", "2010", "2011", "2012", "2013"])

q(A + "25", "a1 = 1, a2 = 1/sqrt(3), and a(n+2) = (a(n) + a(n+1))/(1 - a(n)a(n+1)). Find |a2009|.",
  "(A) 0",
  "The rule is the tangent addition formula: write a(n) = tan(t(n)).",
  ["a1 = tan 45 degrees and a2 = tan 30 degrees, and t(n+2) = t(n) + t(n+1).",
   "Measure angles in units of 15 degrees and work mod 12 (tangent repeats every 180 degrees): 3, 2, 5, 7, 0, 7, 7, 2, ...",
   "These follow Fibonacci-like steps mod 12, which repeat with period 24; 2009 = 24 x 83 + 17, and the 17th value is 0.",
   "So t(2009) is a multiple of 180 degrees and a2009 = tan 0 = 0."],
  "A code run of the angle rule mod 12 up to n = 2009 gives 0.",
  "Computing the fractions directly runs into a division by zero when an angle reaches 90 degrees; the tangent view avoids it.",
  ["0", "2 - sqrt(3)", "1/sqrt(3)", "1", "2 + sqrt(3)"])
