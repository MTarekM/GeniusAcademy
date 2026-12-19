"""AMC 12B 2015: our own restatements and step-by-step solutions (answers checked by code). Problems 15, 21, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2015-Q"

q(A + "1", "Compute 2 - (-2)^(-2).",
  "(C) 7/4",
  "(-2)^(-2) = 1/(-2)^2 = 1/4.",
  ["(-2)^2 = 4, so (-2)^(-2) = 1/4.", "2 - 1/4 = 7/4."],
  "A negative base squared is positive.",
  "Reading (-2)^(-2) as -1/4 gives 9/4.",
  ["-2", "1/16", "7/4", "9/4", "6"])

q(A + "2", "Three equally long tasks are done back to back starting at 1:00 PM. The second ends at 2:40 PM. When does the third end?",
  "(B) 3:30 PM",
  "Two tasks took 100 minutes, so each takes 50.",
  ["1:00 to 2:40 is 100 minutes for two tasks: 50 minutes each.", "The third ends at 2:40 + 0:50 = 3:30 PM."],
  "Three tasks of 50 minutes from 1:00 end at 3:30.",
  "Taking 100 minutes per task gives 4:20, not offered.",
  ["3:10 PM", "3:30 PM", "4:00 PM", "4:10 PM", "4:30 PM"])

q(A + "3", "One whole number is written twice and another three times; the five add to 100, and one of the numbers is 28. What is the other?",
  "(A) 8",
  "Try 28 as the twice-written number and as the thrice-written one.",
  ["If 28 appears twice: 3y = 44, not whole.", "If 28 appears three times: 2x = 16, x = 8."],
  "8 + 8 + 28 + 28 + 28 = 100.",
  "Stopping after the first case.",
  ["8", "11", "14", "15", "18"])

q(A + "4", "In a 12-runner race: N is 6 places ahead of M; Ar is 1 behind Ra; L is 2 behind M; Ra is 2 behind Rh; Rh is 1 behind N; Ar finished 6th. Who was 8th: L, M, Ra, N or Rh?",
  "(B) M",
  "Start from Ar in 6th and follow the chain.",
  ["Ra is 5th, Rh is 3rd, N is 2nd.", "M is 6 places behind N: 8th. (L is 10th.)"],
  "All places are different: 2, 3, 5, 6, 8, 10.",
  "Reading 'ahead' and 'behind' the wrong way round.",
  ["L", "M", "Ra", "N", "Rh"])

q(A + "5", "Team T beat team S in 2 of their first 3 games. After N more games, S had won at least 95% of all games. What is the least N?",
  "(B) 37",
  "Best case: S wins all N extra games.",
  ["(1 + N)/(3 + N) >= 0.95.", "1 + N >= 2.85 + 0.95N gives 0.05N >= 1.85, N >= 37."],
  "N = 37: 38/40 = 95% exactly.",
  "Forgetting the 3 earlier games gives a much smaller N.",
  ["35", "37", "39", "41", "43"])

q(A + "6", "A multiplication table covers 0 x 0 to 12 x 12. To the nearest hundredth, what fraction of the 169 products are odd?",
  "(A) 0.21",
  "A product is odd only when both factors are odd.",
  ["From 0 to 12 there are 6 odd numbers.", "Odd products: 6 x 6 = 36 of 169, about 0.21."],
  "36/169 = 0.213.",
  "Using 12 x 12 = 144 cells forgets the 0 row and column.",
  ["0.21", "0.25", "0.46", "0.50", "0.75"])

q(A + "7", "A regular 15-gon has L lines of symmetry and smallest rotation angle R degrees. Find L + R.",
  "(D) 39",
  "A regular n-gon has n mirror lines and rotates onto itself by 360/n.",
  ["L = 15.", "R = 360/15 = 24.", "L + R = 39."],
  "A square: 4 lines and 90 degrees, same pattern.",
  "Halving L for an odd n.",
  ["24", "27", "32", "39", "54"])

q(A + "8", "Compute (625^(log_5 2015))^(1/4).",
  "(D) 2015",
  "625^(1/4) = 5.",
  ["(625^x)^(1/4) = 5^x with x = log_5 2015.", "5^(log_5 2015) = 2015."],
  "Powers and logs with the same base cancel.",
  "Taking only the fourth root of 2015.",
  ["5", "fourth root of 2015", "625", "2015", "fourth root of 5^2015"])

q(A + "9", "Two players take turns throwing at a bottle; the first to knock it off wins, each throw succeeding with probability 1/2. What is the chance the first thrower wins?",
  "(C) 2/3",
  "The first player wins on throws 1, 3, 5, ...",
  ["The first player wins on throw 1 (1/2), on throw 3 after two misses (1/8), on throw 5 (1/32), and so on.", "P = 1/2 + 1/8 + 1/32 + ... = (1/2)/(1 - 1/4) = 2/3."],
  "The second player then wins with 1/3.",
  "Answering 1/2 ignores the first-mover advantage.",
  ["1/2", "3/5", "2/3", "3/4", "4/5"])

q(A + "10", "How many non-congruent triangles with whole-number sides and perimeter under 15 are scalene and not right-angled?",
  "(C) 5",
  "List scalene triangles a < b < c with a + b > c and a + b + c <= 14.",
  ["Scalene ones: (2,3,4), (2,4,5), (2,5,6), (3,4,5), (3,4,6), (3,5,6).", "Remove the right triangle (3,4,5).", "5 remain."],
  "A code search finds exactly these.",
  "Keeping (3,4,5) gives 6.",
  ["3", "4", "5", "6", "7"])

q(A + "11", "The line 12x + 5y = 60 makes a triangle with the axes. Find the sum of its three altitudes.",
  "(E) 281/13",
  "It's a 5-12-13 right triangle; two altitudes are the legs.",
  ["Intercepts (5, 0) and (0, 12): legs 5 and 12, hypotenuse 13.", "Altitude to the hypotenuse = 5 x 12 / 13 = 60/13.", "Sum = 17 + 60/13 = 281/13."],
  "281/13 is about 21.6.",
  "Forgetting the legs are altitudes too.",
  ["20", "360/17", "107/5", "43/2", "281/13"])

q(A + "12", "a, b, c are different single digits. What is the largest possible sum of the roots of (x - a)(x - b) + (x - b)(x - c) = 0?",
  "(D) 16.5",
  "Factor out (x - b).",
  ["(x - b)(2x - a - c) = 0 has roots b and (a + c)/2.", "Sum b + (a + c)/2 is largest with b = 9, a + c = 8 + 7 = 15.", "9 + 7.5 = 16.5."],
  "A code search over all digit choices confirms 16.5.",
  "Putting 9 into a or c only counts half.",
  ["15", "15.5", "16", "16.5", "17"])

q(A + "13", "ABCD is cyclic with angle BAC = 70, angle ADB = 40, AD = 4 and BC = 6. Find AC.",
  "(B) 6",
  "Angles on the same chord: angle ACB = angle ADB = 40.",
  ["In triangle ABC: angle A = 70, angle C = 40, so angle B = 70.", "Equal angles at A and B make AC = BC = 6."],
  "AD = 4 is not needed.",
  "Trying the law of sines with AD.",
  ["3 + sqrt(5)", "6", "(9/2) sqrt(2)", "8 - sqrt(2)", "7"])

q(A + "14", "A circle of radius 2 is centred at A, a vertex of an equilateral triangle with side 4. Find (area inside the circle but outside the triangle) minus (area inside the triangle but outside the circle).",
  "(D) 4(pi - sqrt(3))",
  "Both regions are the whole shape minus the same overlap, so the overlap cancels.",
  ["Circle area 4 pi, triangle area 4 sqrt(3).", "Difference = (4 pi - overlap) - (4 sqrt 3 - overlap) = 4(pi - sqrt 3)."],
  "The overlap is a 60-degree sector, but we never need it.",
  "Computing the overlap and making an arithmetic slip.",
  ["8 - pi", "pi + 2", "2 pi - sqrt(2)/2", "4(pi - sqrt(3))", "2 pi - sqrt(3)/2"])

q(A + "16", "A regular hexagon of side 6 has an isosceles triangle with two sides of 8 on each side; they fold up into a pyramid. Find its volume.",
  "(C) 36 sqrt(21)",
  "The slant edges (8) run from the apex to the hexagon's corners, which are 6 from the centre.",
  ["Height = sqrt(8^2 - 6^2) = sqrt(28) = 2 sqrt(7).", "Hexagon area = (3 sqrt 3/2) x 36 = 54 sqrt 3.", "Volume = (1/3)(54 sqrt 3)(2 sqrt 7) = 36 sqrt(21)."],
  "Numerically about 165.",
  "Using the apothem (3 sqrt 3) instead of the corner distance.",
  ["18", "162", "36 sqrt(21)", "18 sqrt(138)", "54 sqrt(21)"])

q(A + "17", "A coin shows heads with probability 1/4. In n tosses, exactly 2 heads is as likely as exactly 3. Find n.",
  "(D) 11",
  "Set C(n,2)(1/4)^2(3/4)^(n-2) = C(n,3)(1/4)^3(3/4)^(n-3).",
  ["Divide: 3 C(n,2) = C(n,3).", "C(n,3)/C(n,2) = (n - 2)/3, so n - 2 = 9 and n = 11."],
  "C(11,2) = 55 and C(11,3) = 165 = 3 x 55.",
  "Dropping the 3/4 factor gives n = 5.",
  ["5", "8", "10", "11", "13"])

q(A + "18", "For composite n, r(n) is the sum of the primes in n's factorisation, with repeats (r(50) = 2 + 5 + 5 = 12). What is the set of values of r?",
  "(D) the integers greater than 3",
  "A composite has at least two prime factors, so r(n) >= 4, and every larger value can be reached.",
  ["The smallest is r(4) = 4.", "Even m >= 4: use m/2 copies of 2. Odd m >= 5: use one 3 and (m - 3)/2 copies of 2.", "So every integer from 4 up appears."],
  "r(6) = 5, r(9) = 6, r(12) = 7.",
  "Forgetting odd values like 5.",
  ["the positive integers", "the composite positive integers", "the even positive integers", "the integers greater than 3", "the integers greater than 4"])

q(A + "19", "Triangle ABC has a right angle at C and AB = 12. Squares ABXY and CBWZ are built outward, and X, Y, Z, W lie on one circle. Find the perimeter of ABC.",
  "(C) 12 + 12 sqrt(2)",
  "The circle's centre lies on the perpendicular bisectors of XY and WZ, which are those of AB and BC; they meet at the midpoint M of AB.",
  ["Place C = (0,0), B = (a,0), A = (0,b), with W = (a,-a), Z = (0,-a) and M = (a/2, b/2).", "MX^2 = 6^2 + 12^2 = 180. MW^2 = a^2/4 + (b/2 + a)^2 = 36 + ab + a^2.", "36 + ab + a^2 = 180 with a^2 + b^2 = 144 gives ab = b^2, so a = b = 6 sqrt 2.", "Perimeter 12 + 12 sqrt(2)."],
  "An isosceles right triangle makes the whole picture symmetric.",
  "Assuming a 30-60-90 triangle.",
  ["12 + 9 sqrt(3)", "18 + 6 sqrt(3)", "12 + 12 sqrt(2)", "30", "32"])

q(A + "20", "f(0, j) = (j + 1) mod 5; f(i, 0) = f(i - 1, 1); f(i, j) = f(i - 1, f(i, j - 1)) for j from 1 to 4. Find f(2015, 2).",
  "(B) 1",
  "Build the table row by row; it settles quickly.",
  ["Row 0: 1, 2, 3, 4, 0. Row 1: 2, 3, 4, 0, 1. Row 2: 3, 0, 2, 4, 1.", "Row 3: 0, 3, 4, 1, 0. Row 4: 3, 1, 3, 1, 3. Row 5: 1, 1, 1, 1, 1.", "Once a row is all 1s, the next row is all f(i - 1, 1) = 1, so every later row is all 1s.", "f(2015, 2) = 1."],
  "A code run of the recursion gives the same rows.",
  "Assuming the rows cycle with period 5 like row 0.",
  ["0", "1", "2", "3", "4"])

q(A + "22", "Six people sit at six evenly spaced chairs around a table. Each moves to a chair that is neither their own nor next to it. In how many ways can they reseat?",
  "(D) 20",
  "Each person moves 2, 3 or 4 seats clockwise; count the arrangements where everyone ends in a different chair.",
  ["Every person's shift is 2, 3 or 4 places around the table.", "If everyone shifts 3 (swapping with the opposite seat) that's 1 way; other patterns mix shifts so no chair is used twice.", "Checking all reseatings (by code, over the 720 orders) gives 20."],
  "A code count of all 720 permutations finds 20 valid ones.",
  "Counting only the uniform shifts (2, 3 or 4 for everyone) gives 3.",
  ["14", "16", "18", "20", "24"])

q(A + "23", "A box a x b x c has whole-number sides 1 <= a <= b <= c, and its volume equals its surface area. How many triples are there?",
  "(B) 10",
  "abc = 2(ab + bc + ca) means 1/a + 1/b + 1/c = 1/2.",
  ["a is at least 3 (else 1/a >= 1/2) and at most 6 (else three fractions are too small).", "a = 3: 1/b + 1/c = 1/6 gives (7,42), (8,24), (9,18), (10,15), (12,12).", "a = 4: 1/b + 1/c = 1/4 gives (5,20), (6,12), (8,8). a = 5: (5,10). a = 6: (6,6).", "Total 10."],
  "6 x 6 x 6: volume 216 and area 216.",
  "Missing the cases with b = c.",
  ["4", "10", "12", "21", "26"])

q(A + "24", "Four circles (no two equal) with centres A, B, C, D all pass through P and Q, with PQ = 48. A's radius is 5/8 of B's, C's is 5/8 of D's, and AB = CD = 39. R is the midpoint of PQ. Find AR + BR + CR + DR.",
  "(D) 192",
  "All centres lie on the perpendicular bisector of PQ, and a centre at distance x from R has radius^2 = x^2 + 24^2.",
  ["Let A's radius be 5k and B's 8k: 64k^2 - 25k^2 = xB^2 - xA^2 = 39k^2.", "With xB - xA = 39 (signed), xA + xB = k^2, so xA = (k^2 - 39)/2.", "25k^2 = xA^2 + 576 gives k^4 - 178k^2 + 3825 = 0, so k^2 = 153 or 25: the two pairs.", "k^2 = 153: distances 57 and 96 (sum 153). k^2 = 25: xA = -7, so distances 7 and 32 (sum 39). Total 153 + 39 = 192."],
  "Radii check: 5 x 5 = 25 = sqrt(49 + 576), and 8 x 5 = 40 = sqrt(1024 + 576).",
  "Adding 153 + 25 (signed values) gives 178.",
  ["180", "184", "188", "192", "196"])
