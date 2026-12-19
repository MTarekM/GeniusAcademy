"""AMC 12B 2016: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2016-Q"

q(A + "1", "Evaluate (2a^(-1) + a^(-1)/2)/a at a = 1/2.",
  "(D) 10",
  "a^(-1) = 2 when a = 1/2.",
  ["Top: 2(2) + 2/2 = 5.", "Divide by 1/2: 10."],
  "Dividing by 1/2 doubles.",
  "Multiplying by a instead of dividing gives 5/2.",
  ["1", "2", "5/2", "10", "20"])

q(A + "2", "The harmonic mean of two numbers is twice their product over their sum. Which whole number is closest to the harmonic mean of 1 and 2016?",
  "(A) 2",
  "2 x 2016/2017 is just under 2.",
  ["2 x 1 x 2016/(1 + 2016) = 4032/2017.", "That is about 1.999, closest to 2."],
  "The harmonic mean is pulled towards the smaller number.",
  "Confusing it with the ordinary mean (about 1008).",
  ["2", "45", "504", "1008", "2015"])

q(A + "3", "Let x = -2016. Compute | ||x| - x| - |x| | - x.",
  "(D) 4032",
  "Work from the inside out with |x| = 2016.",
  ["|x| - x = 2016 + 2016 = 4032, whose absolute value is 4032.", "4032 - 2016 = 2016, absolute value 2016.", "2016 - (-2016) = 4032."],
  "Every step is a whole number, so the signs are easy to track.",
  "Dropping the final - x gives 2016.",
  ["-2016", "0", "2016", "4032", "6048"])

q(A + "4", "Two acute angles are in ratio 5 : 4, and the complement of one is twice the complement of the other. Find their sum.",
  "(C) 135",
  "The smaller angle has the bigger complement.",
  ["Angles 5x and 4x: 90 - 4x = 2(90 - 5x).", "6x = 90, x = 15: angles 75 and 60, sum 135."],
  "Complements 15 and 30: one is twice the other.",
  "Doubling the wrong complement gives a negative angle.",
  ["75", "90", "135", "150", "270"])

q(A + "5", "A war began on Thursday, June 18, 1812, and the peace treaty was signed 919 days later. On what weekday?",
  "(B) Saturday",
  "Only the remainder of 919 divided by 7 matters.",
  ["919 = 7 x 131 + 2.", "Two days after Thursday is Saturday."],
  "A calendar library gives Saturday for Dec 24, 1814.",
  "Counting the starting day as day 1.",
  ["Friday", "Saturday", "Sunday", "Monday", "Tuesday"])

q(A + "6", "Triangle ABC has all vertices on y = x^2, A at the origin and BC parallel to the x-axis. Its area is 64. Find BC.",
  "(C) 8",
  "B = (-b, b^2) and C = (b, b^2).",
  ["Area = (1/2)(2b)(b^2) = b^3 = 64.", "b = 4, so BC = 8."],
  "Base 8, height 16: area 64.",
  "Answering b = 4 gives half of BC.",
  ["4", "6", "8", "10", "16"])

q(A + "7", "In the list 1 to 100, cross out the 1st, keep the 2nd, cross out the 3rd, and so on; then repeat on what remains, starting again from the first, until one number is left. What is it?",
  "(D) 64",
  "Each pass keeps the numbers in even positions.",
  ["After pass 1 the multiples of 2 remain, after pass 2 the multiples of 4, and so on.", "The survivor is the largest power of 2 up to 100: 64."],
  "A code simulation leaves 64.",
  "Assuming odd positions survive.",
  ["13", "32", "56", "64", "96"])

q(A + "8", "An equilateral triangle of wood with side 3 weighs 12 ounces. A matching one with side 5 weighs about how much?",
  "(D) 33.3",
  "Same thickness, so weight scales with area: the square of the side.",
  ["Ratio (5/3)^2 = 25/9.", "12 x 25/9 = 33.3 ounces."],
  "Twice the side would be 4 times the weight.",
  "Scaling linearly gives 20.",
  ["14.0", "16.0", "20.0", "33.3", "55.6"])

q(A + "9", "20 fence posts go round a rectangle, 4 yards apart, with posts at the corners. The long side has twice as many posts as the short side (corners included). Find the area.",
  "(B) 336",
  "With n posts on a short side and 2n on a long side, the total is 6n - 4.",
  ["Corners are counted twice: 2n + 2(2n) - 4 = 6n - 4 = 20, so n = 4.", "Short side: 3 gaps = 12 yards. Long side: 7 gaps = 28 yards.", "Area 336."],
  "Posts: 4 + 8 + 4 + 8 - 4 = 20.",
  "Forgetting the shared corners.",
  ["256", "336", "384", "448", "512"])

q(A + "10", "P(a,b), Q(b,a), R(-a,-b), S(-b,-a) with whole numbers a > b > 0 form a quadrilateral of area 16. Find a + b.",
  "(A) 4",
  "Both diagonals pass through the origin and have the same length, so it's a rectangle.",
  ["Sides PQ = sqrt(2)(a - b) and QR = sqrt(2)(a + b).", "Area = 2(a^2 - b^2) = 16, so (a - b)(a + b) = 8.", "a - b = 2, a + b = 4 (same parity): a = 3, b = 1."],
  "Shoelace on (3,1), (1,3), (-3,-1), (-1,-3) gives 16.",
  "Taking a - b = 1, a + b = 8 gives non-whole a, b.",
  ["4", "5", "6", "12", "13"])

q(A + "11", "How many squares with sides parallel to the axes and whole-number corners lie entirely inside the region bounded by y = pi x, y = -0.1 and x = 5.1?",
  "(D) 50",
  "A square fits when its top-left corner is under y = pi x and its right side is at x <= 5.",
  ["Side 1: left edge x = 1 to 4, with floor(pi x) = 3, 6, 9, 12 places: 30.", "Side 2: x = 1 to 3: 2 + 5 + 8 = 15.", "Side 3: x = 1, 2: 1 + 4 = 5. Side 4 doesn't fit.", "Total 50."],
  "A code count of all squares gives 50.",
  "Checking only the bottom-right corner against the line.",
  ["30", "41", "45", "50", "57"])

q(A + "12", "1 to 9 fill a 3 x 3 grid so consecutive numbers share an edge. The corners add to 18. What is in the centre?",
  "(C) 7",
  "Colour the grid like a chessboard: consecutive numbers alternate colours.",
  ["The 4 corners and the centre share a colour (5 squares); the other 4 squares are the other colour.", "Numbers 1 to 9 alternate colours, so the 5-square colour holds the odd numbers 1, 3, 5, 7, 9 (sum 25).", "Centre = 25 - 18 = 7."],
  "Example: rows 1 2 3 / 8 7 4 / 9 6 5 has corners 1 + 3 + 9 + 5 = 18 and 7 in the centre.",
  "Assuming the centre is the middle number 5.",
  ["5", "6", "7", "8", "9"])

q(A + "13", "Two people 10 miles apart: one looks due north and the other due west at the same plane. Its elevation is 30 degrees from the first and 60 from the second. Which is closest to its height: 3.5, 4, 4.5, 5 or 5.5 miles?",
  "(E) 5.5",
  "The plane's ground point is north of one and west of the other, a right angle.",
  ["Ground distances: h sqrt(3) from the first and h/sqrt(3) from the second.", "3h^2 + h^2/3 = 100 gives h^2 = 30.", "h is about 5.48."],
  "sqrt(30) is between 5 and 5.5, closer to 5.5.",
  "Adding the ground distances to 10 instead of using Pythagoras.",
  ["3.5", "4", "4.5", "5", "5.5"])

q(A + "14", "An infinite geometric series has positive sum S and second term 1. Find the smallest S.",
  "(E) 4",
  "With ratio r, the first term is 1/r and S = 1/(r(1 - r)).",
  ["S > 0 needs 0 < r < 1.", "r(1 - r) is at most 1/4, so S >= 4, with r = 1/2.", "2 + 1 + 1/2 + ... = 4."],
  "The series 2, 1, 1/2, ... sums to 4.",
  "Allowing negative r gives a negative sum.",
  ["(1 + sqrt 5)/2", "2", "sqrt(5)", "3", "4"])

q(A + "15", "2, 3, 4, 5, 6, 7 go on the faces of a cube. Each vertex gets the product of its three faces. What is the largest possible sum of the eight products?",
  "(D) 729",
  "The sum factors as (a + b)(c + d)(e + f) over the three pairs of opposite faces.",
  ["The three pair-sums add to 27, so their product is at most 9 x 9 x 9 = 729.", "Pairs 2 + 7, 3 + 6, 4 + 5 achieve it."],
  "Expanding (a+b)(c+d)(e+f) gives exactly the 8 vertex products.",
  "Putting large numbers on adjacent faces without the factoring view.",
  ["312", "343", "625", "729", "1680"])

q(A + "16", "In how many ways is 345 a sum of two or more consecutive positive whole numbers?",
  "(E) 7",
  "k terms starting at m: 2 x 345 = k(2m + k - 1), with the two factors of opposite parity.",
  ["The odd divisors of 345 = 3 x 5 x 23 are 1, 3, 5, 15, 23, 69, 115, 345: 8 of them.", "Each odd divisor gives one way to split 690 into factors of opposite parity, i.e. one run.", "Removing the single-term run (345 itself) leaves 7."],
  "A code check of every k gives 7.",
  "Including the one-term sum gives 8.",
  ["1", "3", "5", "6", "7"])

q(A + "17", "Triangle ABC has AB = 7, BC = 8, CA = 9, altitude AH. The bisectors from B and C meet AH at Q and P. Find PQ.",
  "(D) (8/15) sqrt(5)",
  "In triangles ABH and ACH, each bisector cuts AH in the ratio of the sides.",
  ["BH = (49 - 81 + 64)/16 = 2, so CH = 6 and AH = sqrt(45) = 3 sqrt 5.", "BQ bisects angle B: AQ : QH = 7 : 2, so AQ = (7/9) AH. CP bisects angle C: AP : PH = 9 : 6, so AP = (3/5) AH.", "PQ = AH(7/9 - 3/5) = 3 sqrt(5) x 8/45 = (8/15) sqrt 5."],
  "Coordinates computed by code give PQ about 1.193.",
  "Using the ratio along AC instead of along AH.",
  ["1", "(5/8) sqrt(3)", "(4/5) sqrt(2)", "(8/15) sqrt(5)", "6/5"])

q(A + "18", "Find the area enclosed by x^2 + y^2 = |x| + |y|.",
  "(B) pi + 2",
  "In each quadrant the curve is an arc of a circle of radius sqrt(2)/2 through the origin.",
  ["First quadrant: (x - 1/2)^2 + (y - 1/2)^2 = 1/2, passing through (0,0), (1,0), (0,1).", "The region there is the triangle (0,0), (1,0), (0,1) (area 1/2) plus a half-disc of radius sqrt(2)/2 (area pi/4).", "Four quadrants: 4(1/2 + pi/4) = 2 + pi."],
  "The whole shape looks like four half-discs on the sides of a diamond.",
  "Counting full circles in each quadrant gives 2 pi.",
  ["pi + sqrt(2)", "pi + 2", "pi + 2 sqrt(2)", "2 pi + sqrt(2)", "2 pi + 2 sqrt(2)"])

q(A + "19", "Three people each flip a fair coin until their first head. What is the probability they all flip the same number of times?",
  "(B) 1/7",
  "All three stop at flip k with probability (1/2^k)^3 = 1/8^k.",
  ["Each person needs exactly k flips with probability 1/2^k, so all three together: 1/8^k.", "Sum over k: 1/8 + 1/64 + ... = (1/8)/(1 - 1/8) = 1/7."],
  "k = 1 alone gives 1/8, so the total is a bit more.",
  "Answering 1/8 counts only the first flip.",
  ["1/8", "1/7", "1/6", "1/4", "1/3"])

q(A + "20", "In a round robin every team won 10 and lost 10 games. How many sets of three teams beat each other in a cycle?",
  "(A) 385",
  "There are 21 teams; count non-cyclic triples by their 'top' team.",
  ["Total triples: C(21, 3) = 1330.", "A non-cyclic triple has one team that beat both others: 21 x C(10, 2) = 945.", "Cyclic: 1330 - 945 = 385."],
  "Each team plays 20 games, so 21 teams.",
  "Using 20 teams changes every count.",
  ["385", "665", "945", "1140", "1330"])

q(A + "21", "ABCD is a unit square, Q1 the midpoint of CD. P_i is where AQ_i meets BD, and Q_(i+1) is the foot of the perpendicular from P_i to CD. Find the total area of triangles D Q_i P_i.",
  "(B) 1/4",
  "With D at the origin and CD along the x-axis, Q_i = (1/(i+1), 0) and P_i = (1/(i+2), 1/(i+2)).",
  ["If Q = (q, 0), line AQ meets the diagonal y = x at x = q/(q + 1); starting at q = 1/2 this gives 1/3, 1/4, ...", "Triangle D Q_i P_i has area (1/2)(1/(i+1))(1/(i+2)).", "The sum telescopes: (1/2)(1/2) = 1/4."],
  "A numeric sum of many terms approaches 0.25.",
  "Summing 1/(i+1) alone diverges.",
  ["1/6", "1/4", "1/3", "1/2", "1"])

q(A + "22", "For some n < 1000, 1/n has repeating period 6 and 1/(n + 6) has repeating period 4. In which interval is n?",
  "(B) [201, 400]",
  "Period 6 means n divides 999999 = 3^3 x 7 x 11 x 13 x 37; period 4 means n + 6 divides 9999 = 3^2 x 11 x 101 and needs the factor 101.",
  ["n + 6 is a multiple of 101 that divides 9999: 101, 303, 909, 1111, ...", "n = 95, 297, 903: only 297 = 27 x 11 divides 999999 with period exactly 6.", "So n = 297, in [201, 400]."],
  "A code search finds n = 297 only.",
  "Forgetting that period 4 needs 101 (9999 = 99 x 101).",
  ["[1, 200]", "[201, 400]", "[401, 600]", "[601, 800]", "[801, 999]"])

q(A + "23", "Find the volume of the region where |x| + |y| + |z| <= 1 and |x| + |y| + |z - 1| <= 1.",
  "(A) 1/6",
  "For each height z between 0 and 1, the slice is a diamond |x| + |y| <= min(z, 1 - z).",
  ["A diamond |x| + |y| <= r has area 2r^2.", "Volume = 2 x integral from 0 to 1/2 of 2z^2 dz = 4 x (1/24) = 1/6."],
  "It's two square pyramids of height 1/2 base to base; a grid count by code gives 0.1666.",
  "Using a full octahedron (4/3) without intersecting.",
  ["1/6", "1/4", "1/3", "1/2", "1"])

q(A + "24", "Exactly 77,000 quadruples (a, b, c, d) have gcd 77 and lcm n. Find the smallest n.",
  "(D) 27,720",
  "Prime by prime: if a prime appears in n/77 with exponent t, the exponents of the four numbers range over 0 to t, using both 0 and t.",
  ["Count for exponent t: (t + 1)^4 - 2t^4 + (t - 1)^4: 14 for t = 1, 50 for t = 2, 110 for t = 3.", "77,000 = 14 x 50 x 110, so n/77 has three primes with exponents 1, 2, 3.", "Smallest: 2^3 x 3^2 x 5 = 360, so n = 77 x 360 = 27,720."],
  "Inclusion-exclusion over 'no 0' and 'no t' gives the count formula.",
  "Putting the largest exponent on 5 instead of 2.",
  ["13,860", "20,790", "21,560", "27,720", "41,580"])

q(A + "25", "a0 = 1, a1 = 2^(1/19), and a_n = a_(n-1) a_(n-2)^2. Find the smallest k with a1 a2 ... ak a whole number.",
  "(A) 17",
  "Write a_n = 2^(e_n/19); the exponents follow e_n = e_(n-1) + 2e_(n-2).",
  ["e: 0, 1, 1, 3, 5, 11, 21, ... (e_n = (2^n - (-1)^n)/3).", "We need e_1 + ... + e_k to be a multiple of 19.", "Computing the partial sums mod 19, the first that is 0 is at k = 17."],
  "A code run of the sums mod 19 stops first at k = 17.",
  "Requiring a single term to be whole instead of the product.",
  ["17", "18", "19", "20", "21"])
