"""AMC 12B 2017: our own restatements and step-by-step solutions (answers checked by code). Problems 7, 13, 17, 24, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2017-Q"

q(A + "1", "One collection has 30 comics and grows by 2 a month; another has 10 and grows by 6 a month. After how many months is the second twice the first?",
  "(E) 25",
  "Set 10 + 6m = 2(30 + 2m).",
  ["10 + 6m = 60 + 4m.", "2m = 50, so m = 25."],
  "After 25 months: 80 and 160.",
  "Setting the first equal to twice the second gives a negative time.",
  ["1", "4", "5", "20", "25"])

q(A + "2", "0 < x < 1, -1 < y < 0 and 1 < z < 2. Which is always positive: y + x^2, y + xz, y + y^2, y + 2y^2, y + z?",
  "(E) y + z",
  "z is more than 1 and y is more than -1.",
  ["y + z > -1 + 1 = 0.", "The others can be negative, for example y = -0.9 with small x (or y + y^2 is always negative here)."],
  "y = -0.9, z = 1.1: y + z = 0.2 > 0.",
  "Thinking y + y^2 is positive because y^2 is positive.",
  ["y + x^2", "y + xz", "y + y^2", "y + 2y^2", "y + z"])

q(A + "3", "Nonzero x and y satisfy (3x + y)/(x - 3y) = -2. Find (x + 3y)/(3x - y).",
  "(D) 2",
  "Clear the fraction to relate x and y.",
  ["3x + y = -2x + 6y gives 5x = 5y, so x = y.", "(x + 3x)/(3x - x) = 4x/2x = 2."],
  "x = y = 1: (3 + 1)/(1 - 3) = -2 and (1 + 3)/(3 - 1) = 2.",
  "Sign slip when moving -2(x - 3y) across.",
  ["-3", "-1", "1", "2", "3"])

q(A + "4", "A cyclist rides at 17 km/h for half the distance, then walks the rest at 5 km/h; the trip takes 44 minutes. To the nearest tenth, how far did she walk?",
  "(C) 2.8 km",
  "Let each half be h km; the times add to 44/60 hours.",
  ["h/17 + h/5 = 44/60.", "h(22/85) = 11/15, so h = 2.833...", "Walked about 2.8 km."],
  "Ride 10 minutes, walk 34 minutes: total 44.",
  "Giving the whole distance (5.7 km).",
  ["2.0", "2.2", "2.8", "3.4", "4.4"])

q(A + "5", "The data 6, 19, 33, 33, 39, 41, 41, 43, 51, 57 have Q1 = 33 and Q3 = 43. An outlier is more than 1.5 IQR below Q1 or above Q3. How many outliers are there?",
  "(B) 1",
  "IQR = 10, so the fences are 33 - 15 = 18 and 43 + 15 = 58.",
  ["Below 18: only 6.", "Above 58: none (57 is inside).", "1 outlier."],
  "19 is just inside the lower fence.",
  "Counting 19 or 57 as outliers.",
  ["0", "1", "2", "3", "4"])

q(A + "6", "The circle with diameter from (0,0) to (8,6) crosses the x-axis at a second point. Find its x-coordinate.",
  "(D) 8",
  "Centre (4, 3), radius 5.",
  ["On y = 0: (x - 4)^2 + 9 = 25, so x - 4 = +/- 4.", "x = 0 (given) or x = 8."],
  "The angle at (8, 0) subtended by the diameter is 90 degrees, as it must be.",
  "Using radius 10 (the diameter) instead of 5.",
  ["4 sqrt(2)", "6", "5 sqrt(2)", "8", "6 sqrt(2)"])

q(A + "8", "In a rectangle, short side : long side = long side : diagonal. Find (short/long)^2.",
  "(C) (sqrt(5) - 1)/2",
  "Let r = short/long and write the diagonal with Pythagoras.",
  ["Long = 1, short = r, diagonal = sqrt(1 + r^2).", "r = 1/sqrt(1 + r^2), so r^2(1 + r^2) = 1.", "r^2 = (-1 + sqrt 5)/2."],
  "About 0.618, the golden ratio's reciprocal.",
  "Solving for r instead of r^2.",
  ["(sqrt 3 - 1)/2", "1/2", "(sqrt 5 - 1)/2", "sqrt(2)/2", "(sqrt 6 - 1)/2"])

q(A + "9", "Circles centred at (-10,-4) radius 13 and (3,9) radius sqrt(65) meet at two points. The line through them is x + y = c. Find c.",
  "(A) 3",
  "Subtract the circle equations: the squares cancel and leave the common chord's line.",
  ["(x + 10)^2 + (y + 4)^2 - 169 = (x - 3)^2 + (y - 9)^2 - 65.", "Expanding: 20x + 8y - 53 = -6x - 18y + 25, so 26x + 26y = 78.", "x + y = 3."],
  "Both circles pass through (2, 1): 144 + 25 = 169 and 1 + 64 = 65.",
  "Adding the equations instead of subtracting.",
  ["3", "3 sqrt(3)", "4 sqrt(2)", "6", "13/2"])

q(A + "10", "60% of students like dancing. Of those, 80% say so and 20% say they don't. Of the rest, 90% say they don't and 10% say they do. What fraction of those who say they dislike dancing actually like it?",
  "(D) 25%",
  "Use 100 students.",
  ["Likers: 60, of whom 12 say 'dislike'.", "Dislikers: 40, of whom 36 say 'dislike'.", "Of 48 saying 'dislike', 12 like it: 25%."],
  "12/48 = 1/4.",
  "Answering 20% (the share of likers who say dislike).",
  ["10%", "12%", "20%", "25%", "33 1/3%"])

q(A + "11", "A positive number is monotonous if it has one digit or its digits strictly increase or strictly decrease. How many are there?",
  "(B) 1524",
  "Each set of digits gives exactly one increasing and one decreasing number.",
  ["Increasing: any nonempty set from 1 to 9 (0 can't lead): 511.", "Decreasing: any nonempty set from 0 to 9 except {0}: 1022.", "Single digits were counted in both: 511 + 1022 - 9 = 1524."],
  "A code check of numbers built from digit sets gives 1524.",
  "Forgetting decreasing numbers can end in 0.",
  ["1024", "1524", "1533", "1536", "2048"])

q(A + "12", "What is the sum of the roots of z^12 = 64 with positive real part?",
  "(D) 2 sqrt(2) + sqrt(6)",
  "The roots are sqrt(2) times the 12th roots of unity; those with positive real part are at -60 to 60 degrees.",
  ["Angles -60, -30, 0, 30, 60: imaginary parts cancel in pairs.", "Real parts: sqrt(2)(1 + 2 cos 30 + 2 cos 60) = sqrt(2)(2 + sqrt 3).", "= 2 sqrt(2) + sqrt(6)."],
  "Numerically 5.278, matching the sum computed by code.",
  "Including the roots at +/-90 degrees (real part 0).",
  ["2", "4", "sqrt(2) + 2 sqrt(3)", "2 sqrt(2) + sqrt(6)", "(1 + sqrt 3) + (1 + sqrt 3)i"])

q(A + "14", "An ice cream has a frustum cup 4 inches tall with base diameters 2 (bottom) and 4 (top), topped by a cone 4 inches tall on the top base. Find the total volume.",
  "(E) 44 pi/3",
  "Frustum volume (pi h/3)(R^2 + Rr + r^2) plus a cone.",
  ["Frustum: (4 pi/3)(4 + 2 + 1) = 28 pi/3.", "Cone: (1/3) pi (4)(4) = 16 pi/3.", "Total 44 pi/3."],
  "The frustum is a big cone of height 8 minus a small cone of height 4: (32 - 4) pi/3.",
  "Using diameters as radii quadruples the answer.",
  ["8 pi", "28 pi/3", "12 pi", "14 pi", "44 pi/3"])

q(A + "15", "Equilateral triangle ABC: extend AB past B to B' with BB' = 3AB, and likewise BC to C' and CA to A'. Find area A'B'C' / area ABC.",
  "(E) 37",
  "The big triangle is ABC plus three equal outer triangles.",
  ["With side 1, triangle A A' B' has sides AA' = 3 and AB' = 4 with a 120-degree angle between them.", "Its area is (1/2)(3)(4) sin 120 = 3 sqrt 3, which is 12 times ABC's sqrt(3)/4.", "Total 1 + 3 x 12 = 37."],
  "The answer doesn't depend on the side length.",
  "Forgetting the middle triangle ABC itself gives 36.",
  ["9", "16", "25", "36", "37"])

q(A + "16", "A divisor of 21! is chosen at random. What is the probability it is odd?",
  "(B) 1/19",
  "21! = 2^18 x (odd part); the power of 2 in a divisor is equally likely to be any of 0 to 18.",
  ["Twos in 21!: 10 + 5 + 2 + 1 = 18.", "Each divisor picks a power of 2 from 19 choices, the same for every odd part.", "Odd divisors use 2^0: probability 1/19."],
  "No need to count all 60,000+ divisors.",
  "Using 1/2 as if half of all divisors were odd.",
  ["1/21", "1/19", "1/18", "1/2", "11/21"])

q(A + "18", "Diameter AB of a radius-2 circle is extended to D with BD = 3. E has ED = 5 and ED perpendicular to AD. AE meets the circle again at C. Find the area of triangle ABC.",
  "(D) 140/37",
  "Angle ACB is 90 degrees (AB is a diameter), so ABC is similar to AED.",
  ["AD = 7, ED = 5, so AE = sqrt(74).", "Similar right triangles: AC = AB x AD/AE = 28/sqrt 74 and BC = AB x ED/AE = 20/sqrt 74.", "Area = (1/2)(28)(20)/74 = 140/37."],
  "Coordinates computed by code give 3.784 = 140/37.",
  "Using the height ED directly on base AB.",
  ["120/37", "140/39", "145/39", "140/37", "120/31"])

q(A + "19", "N = 123456789101112...4344 (1 to 44 written in a row). Find N mod 45.",
  "(C) 9",
  "Work mod 5 and mod 9.",
  ["Mod 5: N ends in 4, so N is 4 mod 5.", "Mod 9: the digit sum equals (as mod 9) 1 + 2 + ... + 44 = 990, a multiple of 9.", "The number from 0 to 44 that is 0 mod 9 and 4 mod 5 is 9."],
  "A code computation of N mod 45 gives 9.",
  "Taking only the last two digits (44) mod 45.",
  ["1", "4", "9", "18", "44"])

q(A + "20", "x and y are uniform on (0, 1). What is the probability that floor(log2 x) = floor(log2 y)?",
  "(D) 1/3",
  "floor(log2 x) = -k exactly when x is in [2^(-k), 2^(-k+1)), with probability 2^(-k).",
  ["Both land in the same band: (2^(-k))^2 = 4^(-k).", "Sum over k >= 1: 1/4 + 1/16 + ... = 1/3."],
  "The band (1/2, 1) alone gives 1/4.",
  "Answering 1/4 counts only the top band.",
  ["1/8", "1/6", "1/4", "1/3", "1/2"])

q(A + "21", "A student's 7 test scores are different whole numbers from 91 to 100, the running average is always a whole number, and the 7th score was 95. What was the 6th?",
  "(E) 100",
  "Subtract 90: seven different numbers from 1 to 10, the last being 5.",
  ["The total of all seven is a multiple of 7 between 28 and 49; the first six total that minus 5, a multiple of 6.", "Only total 35 works (first six add to 30).", "The first five add to a multiple of 5: 20 or 25, so the 6th is 10 or 5; 5 is taken, so it's 10, i.e. a score of 100."],
  "One valid order: 91, 93, 92, 96, 98, 100, 95.",
  "Forgetting that the scores must all differ.",
  ["92", "94", "96", "98", "100"])

q(A + "22", "Four players start with 4 coins each. In each of 4 rounds a random player gets green and a different one gets red, and green gives red a coin. What is the probability all have 4 coins at the end?",
  "(B) 5/192",
  "Each round is one of 12 equally likely (giver, receiver) pairs; the four transfers must cancel out.",
  ["Possible patterns: two back-and-forth swaps (on the same pair or two different pairs), or a cycle of four players.", "Counting all orders of such transfers among the 12^4 = 20736 sequences gives 540.", "540/20736 = 5/192."],
  "A code tally of all sequences gives 5/192.",
  "Counting only immediate give-backs misses the four-player cycle.",
  ["7/576", "5/192", "1/36", "5/144", "7/48"])

q(A + "23", "A cubic f passes through A(2,4), B(3,9), C(4,16). Lines AB, AC, BC meet the graph again at D, E, F, whose x-coordinates add to 24. Find f(0).",
  "(D) 24/5",
  "A, B, C lie on y = x^2, so f(x) = x^2 + k(x - 2)(x - 3)(x - 4).",
  ["Line AB is y = 5x - 6 and x^2 - 5x + 6 = (x - 2)(x - 3), so f minus the line is (x - 2)(x - 3)(k(x - 4) + 1): D is at x = 4 - 1/k.", "Likewise E at 3 - 1/k and F at 2 - 1/k.", "9 - 3/k = 24 gives k = -1/5. f(0) = k(-2)(-3)(-4) = -24k = 24/5."],
  "With k = -1/5 the three third points are at 9, 8 and 7.",
  "Treating f as x^2 exactly (k = 0) makes D, E, F not exist.",
  ["-2", "0", "2", "24/5", "8"])
