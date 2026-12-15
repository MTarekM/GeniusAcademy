"""AMC 12B 2004: our own restatements and student-friendly solutions.

All 25 problems (the pictures for 10, 14 and 24 are fully described in words).
Answers match the official key; the sequence, cube colourings, magic square, root count and leading digits were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2004-Q"

q(A + "1", "At each practice Jenny made twice as many free throws as at the one before. At the fifth practice she made 48. How many did she make at the first?", "(A) 3",
  "Go backwards: each step back halves the number.",
  ["From the 5th back to the 1st is 4 halvings.", "48 → 24 → 12 → 6 → 3."],
  "3 × 2⁴ = 48.",
  "Halving 5 times because there are 5 practices.",
  ["3", "6", "9", "12", "15"])

q(A + "2", "In c · aᵇ − d the letters a, b, c, d are 0, 1, 2, 3 in some order. What is the largest possible value?", "(D) 9",
  "Make d = 0 so nothing is taken away, then share 1, 2, 3 between a, b, c.",
  ["With d = 0, the options for c · aᵇ are 1·3² = 9, 1·2³ = 8, 2·3 = 6, 3·2 = 6 and smaller ones with a = 1.",
   "The best is 9, and using 0 anywhere else only makes things worse (a = 0 or c = 0 gives 0)."],
  "1 · 3² − 0 = 9.",
  "Putting 3 in the exponent with a = 2 and stopping at 8.",
  ["5", "6", "8", "9", "10"])

q(A + "3", "x and y are positive whole numbers with 2ˣ · 3ʸ = 1296. Find x + y.", "(A) 8",
  "Factor 1296 into primes.",
  ["1296 = 36² = 6⁴ = 2⁴ · 3⁴.", "So x = y = 4 and x + y = 8."],
  "16 × 81 = 1296.",
  "Stopping at 1296 = 36² and guessing.",
  ["8", "9", "10", "11", "12"])

q(A + "4", "A whole number from 10 to 99 is picked at random. What is the probability that at least one of its digits is 7?", "(B) 1/5",
  "Count numbers with a 7 in the tens place, add those with a 7 in the units place, and take away the overlap.",
  ["Tens digit 7: 70 to 79, 10 numbers.", "Units digit 7: 17, 27, …, 97, 9 numbers.", "77 is in both, so 10 + 9 − 1 = 18 out of 90, which is 1/5."],
  "Without a 7: 8 choices for the tens and 9 for the units, 72 numbers, and 90 − 72 = 18.",
  "Counting 77 twice and answering 19/90.",
  ["1/9", "1/5", "19/90", "2/9", "1/3"])

q(A + "5", "Isabella changed d US dollars into Canadian dollars at 10 Canadian for every 7 US. After spending 60 Canadian she had d Canadian left. What is the sum of the digits of d?", "(A) 5",
  "Write what she had after the exchange and after spending, then solve.",
  ["She received 10d/7 Canadian.", "10d/7 − 60 = d, so 3d/7 = 60 and d = 140.", "1 + 4 + 0 = 5."],
  "140 US → 200 Canadian, minus 60 leaves 140.",
  "Answering d = 140 instead of its digit sum.",
  ["5", "6", "7", "8", "9"])

q(A + "6", "An airport is 8 miles south-west of one city centre and 10 miles south-east of another. About how far apart are the two centres?", "(A) 13",
  "South-west and south-east are at right angles, so the three places make a right triangle.",
  ["The distance is √(8² + 10²) = √164.", "√164 is about 12.8, closest to 13."],
  "13² = 169 is close to 164, while 12² = 144 is further away.",
  "Adding 8 + 10 as if the trips were in a straight line.",
  ["13", "14", "15", "16", "17"])

q(A + "7", "A square has side 10 and a circle of radius 10 is centred at one of its corners. What is the area of the region covered by the square or the circle?", "(B) 100 + 75π",
  "Add the two areas and remove the overlap once. The overlap is the quarter of the circle inside the square.",
  ["Square 100, circle 100π.", "Overlap: a quarter circle, 25π.", "100 + 100π − 25π = 100 + 75π."],
  "The square's far corner is 10√2 > 10 away, so the quarter circle really fits inside the square.",
  "Adding the areas without removing the overlap.",
  ["200 + 25π", "100 + 75π", "75 + 100π", "100 + 100π", "100 + 125π"])

q(A + "8", "A stack of cans has 1 can on top and each row has 2 more than the row above. There are 100 cans. How many rows?", "(D) 10",
  "The sum of the first n odd numbers is n².",
  ["Rows hold 1, 3, 5, …, (2n − 1) cans, totalling n².", "n² = 100 gives n = 10."],
  "1 + 3 + 5 + 7 + 9 + 11 + 13 + 15 + 17 + 19 = 100.",
  "Dividing 100 by 2 or guessing from the last row.",
  ["5", "8", "9", "10", "11"])

q(A + "9", "The point (−3, 2) is turned 90° clockwise about the origin to B, then B is reflected in the line y = x to C. Find C.", "(E) (3, 2)",
  "A clockwise quarter turn sends (x, y) to (y, −x). Reflecting in y = x swaps the coordinates.",
  ["Turning: (−3, 2) → (2, 3).", "Reflecting: (2, 3) → (3, 2)."],
  "(−3, 2) is up and to the left; a clockwise quarter turn brings it up and to the right, as (2, 3) is.",
  "Turning anticlockwise instead, which gives (−2, −3) and then (−3, −2).",
  ["(−3, −2)", "(−2, −3)", "(2, −3)", "(2, 3)", "(3, 2)"])

q(A + "10", "Two circles share centre O, with radii b (outer) and c (inner). OX is a radius of the outer circle. XZ touches the inner circle at Z, and the outer radius OY passes through Z. Let a = XZ, d = YZ and e = XY. Which gives the area of the ring between the circles?", "(A) πa²",
  "The ring's area is πb² − πc², and a tangent meets the radius at a right angle.",
  ["Triangle OZX has a right angle at Z, with OX = b and OZ = c.", "So a² = b² − c².", "Ring area = π(b² − c²) = πa²."],
  "With b = 5, c = 3: a = 4 and the ring has area 25π − 9π = 16π = π · 4².",
  "Picking πd², using the piece YZ = b − c instead of the tangent.",
  ["πa²", "πb²", "πc²", "πd²", "πe²"])

q(A + "11", "Everyone in a class scored at least 60 out of 100 on a test. Five students scored 100 and the average was 76. What is the smallest possible class size?", "(D) 13",
  "Each perfect score is 24 above the average; that surplus must be balanced by others being at most 16 below it.",
  ["The five 100s are 5 × 24 = 120 above the average.", "Each other student is at most 76 − 60 = 16 below it.",
   "So at least 120 ÷ 16 = 7.5, that is 8, other students: 13 in all."],
  "13 students: total 988 = 500 + 488, and 8 others averaging 61 is possible.",
  "Rounding 7.5 down to 7, which gives 12 students and too low a possible total.",
  ["10", "11", "12", "13", "14"])

q(A + "12", "A sequence starts 2001, 2002, 2003. Each later term is the sum of the two terms before the previous one, minus the previous one. (So the fourth is 2001 + 2002 − 2003 = 2000.) Find the 2004th term.", "(C) 0",
  "Write out a few terms and look at every other one.",
  ["Terms: 2001, 2002, 2003, 2000, 2005, 1998, 2007, 1996, …",
   "The even-numbered terms are 2002, 2000, 1998, 1996, …, dropping by 2 each time, so term 2k = 2004 − 2k.",
   "Term 2004 = 2004 − 2004 = 0."],
  "Running the rule in code up to the 2004th term gives 0.",
  "Guessing a pattern from the odd-numbered terms, which rise instead.",
  ["−2004", "−2", "0", "4003", "6007"])

q(A + "13", "f(x) = ax + b and its inverse is f⁻¹(x) = bx + a, with a, b real. Find a + b.", "(A) −2",
  "f(f⁻¹(x)) must equal x for every x; compare the coefficients.",
  ["f(f⁻¹(x)) = a(bx + a) + b = abx + a² + b.", "So ab = 1 and a² + b = 0.",
   "Then b = −a², so −a³ = 1, a = −1, b = −1. a + b = −2."],
  "f(x) = −x − 1 is its own inverse: f(f(x)) = x.",
  "Setting a = b = 1, which fails because x + 1 undone is x − 1.",
  ["−2", "−1", "0", "1", "2"])

q(A + "14", "Triangle ABC has AB = 13, AC = 5, BC = 12 (right angle at C). M is on AC and N on BC with CM = CN = 4. J and K are on AB with MJ and NK perpendicular to AB. Find the area of pentagon CMJKN.", "(D) 240/13",
  "The pentagon is the big triangle with two small corner triangles cut off, and those are similar to the big one.",
  ["Area ABC = ½ · 5 · 12 = 30.",
   "Triangle AMJ has hypotenuse AM = 1, compared with AB = 13, so its area is 30 · (1/13)² = 30/169.",
   "Triangle BNK has hypotenuse BN = 8, so its area is 30 · (8/13)² = 1920/169.",
   "Pentagon = 30 − 1950/169 = 30 − 150/13 = 240/13."],
  "240/13 ≈ 18.5, a bit more than half of 30, which fits the picture.",
  "Matching the wrong sides when scaling, e.g. 1 with 5 instead of 1 with 13.",
  ["15", "81/5", "205/12", "240/13", "20"])

q(A + "15", "Jack's age is Bill's age with its two digits reversed. In five years Jack will be twice as old as Bill. What is the difference in their ages now?", "(B) 18",
  "Write Jack as 10a + b and Bill as 10b + a and use the condition.",
  ["10a + b + 5 = 2(10b + a + 5) gives 8a = 19b + 5.",
   "Try digits b: b = 1 gives a = 3 (Jack 31, Bill 13); no other b gives a digit a.", "Difference 31 − 13 = 18."],
  "In five years: 36 and 18, and 36 = 2 × 18.",
  "Doubling today's ages instead of the ages in five years.",
  ["9", "18", "27", "36", "45"])

q(A + "16", "f(z) = i · z̄ (i times the conjugate). How many complex z have |z| = 5 and f(z) = z?", "(C) 2",
  "Write z = x + iy and compare real and imaginary parts.",
  ["i(x − iy) = y + ix.", "Setting y + ix = x + iy gives x = y.", "On the circle |z| = 5 the line y = x meets 2 points."],
  "z = (5/√2)(1 + i): conjugate times i is (5/√2)(i + 1) = z.",
  "Forgetting that i · i = −1 when multiplying out.",
  ["0", "1", "2", "4", "8"])

q(A + "17", "8x³ + 4ax² + 2bx + a = 0 has three different positive roots, and the sum of their base-2 logarithms is 5. Find a.", "(A) −256",
  "The sum of the logs is the log of the product, and the product of roots comes straight from the coefficients.",
  ["log₂(r₁r₂r₃) = 5, so the product is 32.", "For 8x³ + … + a, the product of the roots is −a/8.", "−a/8 = 32 gives a = −256."],
  "The signs agree: a positive product needs a negative constant term over a positive leading term.",
  "Forgetting the minus sign in the product of roots and answering 256.",
  ["−256", "−64", "−8", "64", "256"])

q(A + "18", "A and B lie on y = 4x² + 7x − 1 and the origin is the midpoint of AB. How long is AB?", "(E) 5√2",
  "If the origin is the midpoint, B is −A: both (t, y) and (−t, −y) are on the curve.",
  ["y = 4t² + 7t − 1 and −y = 4t² − 7t − 1. Adding: 8t² − 2 = 0, so t = ½.", "Then y = 1 + 3.5 − 1 = 3.5, so A = (½, 7/2) and B = (−½, −7/2).",
   "AB = 2√(¼ + 49/4) = 2√(50/4) = 5√2."],
  "(−½, −7/2): 4·¼ − 7/2 − 1 = −7/2 ✓.",
  "Using only half the segment (from the origin to A).",
  ["2√5", "5 + √2/2", "5 + √2", "7", "5√2"])

q(A + "19", "A cone with its top cut off has flat circular ends of radius 18 and 2. A ball touches the top, the bottom and the slanted side. What is its radius?", "(A) 6",
  "Cut straight down through the middle: a trapezoid with a circle touching all four sides. For such a shape, the two slanted sides add up to the two parallel sides.",
  ["The trapezoid has parallel sides 36 and 4, so the two slanted sides total 40: each is 20.",
   "Each slanted side spans (36 − 4)/2 = 16 sideways, so the height is √(20² − 16²) = 12.",
   "The ball touches top and bottom, so its diameter is 12 and its radius 6."],
  "The radius is also √(18 · 2) = 6, the geometric mean of the end radii, as it is for any such ball.",
  "Taking the slanted side to be 16 (the sideways spread) instead of 20.",
  ["6", "4√5", "9", "10", "6√3"])

q(A + "20", "Each face of a cube is painted red or blue at random, half and half, independently. What is the probability that the cube can be set down so that its four side faces all have the same colour?", "(B) 5/16",
  "Count the colourings that work out of 2⁶ = 64, by how many faces have the main colour.",
  ["All six the same: 2 ways, fine.", "Five of one colour: 2 × 6 = 12 ways; put the odd face on top.",
   "Four of one colour: it works only when the two other faces are opposite (top and bottom): 3 pairs × 2 colours = 6 ways.",
   "Three or fewer of each colour cannot work. Total 20/64 = 5/16."],
  "Checking all 64 colourings by computer gives 20 that work.",
  "Counting every four-and-two colouring, even when the two odd faces are next to each other.",
  ["1/4", "5/16", "3/8", "7/16", "1/2"])

q(A + "21", "The curve 2x² + xy + 3y² − 11x − 20y + 40 = 0 is an ellipse. Let a and b be the largest and smallest values of y/x on it. Find a + b.", "(C) 7/2",
  "y/x = k is a line through the origin. The extreme k are where that line just touches the ellipse.",
  ["Put y = kx: (3k² + k + 2)x² − (20k + 11)x + 40 = 0.",
   "Touching means one repeated x, so the discriminant is 0: (20k + 11)² − 160(3k² + k + 2) = 0.",
   "That simplifies to 80k² − 280k + 199 = 0. Its two roots are a and b, which add to 280/80 = 7/2."],
  "The discriminant 280² − 4·80·199 = 14720 > 0, so there really are two touching lines.",
  "Trying to find a and b separately; the sum of roots gives a + b at once.",
  ["3", "√10", "7/2", "9/2", "2√14"])

q(A + "22", "A 3 × 3 square of positive whole numbers has 50 in the top-left corner and 2 in the bottom-right corner, and every row, column and diagonal has the same product. What is the sum of all possible values of the bottom-left entry g?", "(C) 35",
  "In a magic square for products, the centre cubed equals the common product, and opposite cells multiply to the centre squared.",
  ["Multiply the middle row, middle column and both diagonals: the centre e appears 4 times and every other cell once, so P⁴ = P³ · e³ and P = e³.",
   "The diagonal 50 · e · 2 = e³ gives e = 10 and P = 1000. Opposite cells then multiply to 100.",
   "From g: top-right c = 100/g, bottom-middle h = 500/g, top-middle b = g/5, middle-left d = 20/g, middle-right f = 5g.",
   "All whole numbers needs 5 | g and g | 20: g = 5, 10 or 20. Sum 35."],
  "g = 5 gives rows 50·1·20, 4·10·25, 5·100·2, all 1000, and the columns and diagonals check too.",
  "Thinking the square must hold different numbers in a fixed pattern and stopping at one value of g.",
  ["10", "25", "35", "62", "136"])

q(A + "23", "x³ − 2004x² + mx + n has whole-number coefficients and three different positive roots. Exactly one root is a whole number, and it equals the sum of the other two. How many values can n take?", "(C) 250,500",
  "The roots add to 2004 and one is the sum of the other two, so it is 1002. Then everything depends on the product q of the other two.",
  ["The whole-number root is 1002 and the other two add to 1002. Write the rest as x² − 1002x + q with q a whole number; then n = −1002q.",
   "The other roots are 501 ± √(501² − q). They must be positive and different, so 0 < q < 501² = 251001: 251000 choices.",
   "They must not be whole numbers, so 501² − q must not be a perfect square k². k = 1 to 500 rules out 500 values.",
   "251000 − 500 = 250,500."],
  "A computer count over q from 1 to 251000 gives 250,500.",
  "Forgetting to remove the q that make the other roots whole numbers.",
  ["250,000", "250,250", "250,500", "250,750", "251,000"])

q(A + "24", "In triangle ABC, AB = BC and BD is the altitude to AC. E is on line AC beyond C, with BE = 10. tan∠CBE, tan∠DBE, tan∠ABE form a geometric sequence, and cot∠DBE, cot∠CBE, cot∠DBC form an arithmetic sequence. Find the area of ABC.", "(B) 50/3",
  "Call ∠DBE = α and ∠DBC = ∠DBA = β. Then ∠CBE = α − β and ∠ABE = α + β, and the two conditions pin down α and β.",
  ["Geometric: tan(α − β) tan(α + β) = tan²α. Writing it out gives tan²β (tan⁴α − 1) = 0, so tan α = 1 and α = 45°.",
   "Then triangle BDE is a right isosceles triangle, so BD = 10/√2 = 5√2.",
   "Arithmetic: 2 cot(45° − β) = 1 + cot β. With t = tan β this is 2(1 + t)/(1 − t) = (1 + t)/t, so t = 1/3.",
   "DC = BD · t = 5√2/3, and area ABC = BD · DC = 50/3."],
  "tan β = 1/3 gives tan(α − β) = 1/2 and tan(α + β) = 2: 1/2, 1, 2 is geometric, and 1, 2, 3 is arithmetic.",
  "Trying to find lengths first; the angle conditions are much quicker.",
  ["16", "50/3", "10√3", "8√5", "18"])

q(A + "25", "2²⁰⁰⁴ has 604 digits and begins with 1. How many of 2⁰, 2¹, …, 2²⁰⁰³ begin with 4?", "(B) 195",
  "Group the powers by how many digits they have. Each group starts with a 1 and holds 3 or 4 powers; only the groups of 4 contain one starting with 4.",
  ["The first power with a new number of digits starts with 1. Doubling, the group's leading parts go 1…, then 2… or 3…, then 4… to 9…, and maybe one more.",
   "A group has 4 members exactly when it starts below 1.25: then it runs 1, 2, 4, 8. A group of 3 starts at 1.25 or more and runs 1, 2–3, 5–7, with no 4.",
   "2⁰ to 2²⁰⁰³ fill digit lengths 1 to 603, so there are 603 groups and 2004 powers: if y groups have 4, then 3·603 + y = 2004, so y = 195."],
  "Checking the first digit of every 2ᵏ by computer gives 195.",
  "Trying to count with logarithms by hand; the grouping avoids all estimates.",
  ["194", "195", "196", "197", "198"])
