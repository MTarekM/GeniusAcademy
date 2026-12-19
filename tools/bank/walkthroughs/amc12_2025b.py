"""AMC 12B 2025: our own restatements and step-by-step solutions (answers checked by code). Problems 11, 12, 15, 17, 19, 20 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2025-Q"

q(A + "1", "A 350 g bag of coffee beans; each large mug needs 20 g. How many full mugs can be made?",
  "(B) 17",
  "Divide and round down.",
  ["350/20 = 17.5.", "Only whole mugs count, so 17."],
  "17 mugs use 340 g, leaving 10 g, not enough for another.",
  "Rounding 17.5 up to 18.",
  ["16", "17", "18", "19", "20"])

q(A + "2", "The units digits of the first 2025 squares are 1, 4, 9, 6, 5, 6, ... What is their sum?",
  "(D) 9115",
  "Units digits of squares repeat every 10 numbers.",
  ["One block: 1, 4, 9, 6, 5, 6, 9, 4, 1, 0, summing to 45.", "2025 = 202 blocks of 10 plus 5 more.", "202 x 45 + (1 + 4 + 9 + 6 + 5) = 9090 + 25 = 9115."],
  "A direct computer sum gives 9115.",
  "Forgetting the last partial block.",
  ["9025", "9070", "9090", "9115", "9160"])

q(A + "3", "What is i(i - 1)(i - 2)(i - 3)?",
  "(D) -10",
  "Pair the outer and inner factors.",
  ["i(i - 3) = -1 - 3i and (i - 1)(i - 2) = 1 - 3i.", "(-1 - 3i)(1 - 3i) = -1 + 9i^2 = -10."],
  "The answer is real because the two pairs are conjugates up to sign.",
  "Treating i^2 as +1.",
  ["6 - 5i", "-10i", "10i", "-10", "10"])

q(A + "4", "The two-digit number ab in base 7 equals ba in base 9. What is a + b?",
  "(A) 7",
  "Write both values out.",
  ["7a + b = 9b + a gives 6a = 8b, so 3a = 4b.", "Digits must be below 7: a = 4, b = 3."],
  "43 in base 7 = 31 and 34 in base 9 = 31.",
  "Allowing digits like 8 that base 7 does not have.",
  ["7", "9", "10", "11", "14"])

q(A + "5", "Positive integers x, y satisfy 57x + 22y = 400. What is the smallest x + y?",
  "(E) 15",
  "Test the few possible x values (57x < 400 means x <= 6).",
  ["400 - 57x must be a multiple of 22.", "x = 2: 400 - 114 = 286 = 22 x 13. No other x from 1 to 6 works.", "So x + y = 2 + 13 = 15."],
  "114 + 286 = 400.",
  "Assuming several solutions and minimising without checking.",
  ["10", "11", "13", "14", "15"])

q(A + "6", "36 sweatshirts cost a total of $ABB.BA (digits A, B, with A not 0). What is A + B?",
  "(C) 11",
  "In cents the total ABBBA must be divisible by 36 = 4 x 9.",
  ["Divisible by 4: the two-digit ending BA is a multiple of 4. Divisible by 9: 2A + 3B is a multiple of 9.", "Checking pairs, only A = 6, B = 5 works: $655.56.", "Each shirt costs $18.21, and A + B = 11."],
  "36 x 18.21 = 655.56.",
  "Checking only divisibility by 9.",
  ["7", "8", "11", "14", "15"])

q(A + "7", "Evaluate the sum for n = 2 to 255 of log2(1 + 1/n)/(log2 n x log2(n + 1)).",
  "(C) 7/8",
  "The numerator is log2(n + 1) - log2 n.",
  ["Each term is 1/log2 n - 1/log2(n + 1).", "The sum telescopes to 1/log2 2 - 1/log2 256 = 1 - 1/8 = 7/8."],
  "A numerical sum gives 0.875.",
  "Stopping the telescope at 255 instead of 256.",
  ["3/4", "1 - 1/log2 255", "7/8", "15/16", "1"])

q(A + "8", "x^3 - 5x^2 + ax + b with integers a, b has 4 + sqrt 5 as a root. What is a + b?",
  "(C) 20",
  "With integer coefficients, 4 - sqrt 5 is a root too.",
  ["The roots add to 5, so the third root is 5 - 8 = -3.", "The pair gives x^2 - 8x + 11, so the cubic is (x^2 - 8x + 11)(x + 3) = x^3 - 5x^2 - 13x + 33.", "a + b = -13 + 33 = 20."],
  "Plugging x = -3: -27 - 45 + 39 + 33 = 0.",
  "Forgetting the conjugate root.",
  ["13", "17", "20", "30", "68"])

q(A + "9", "What is the tens digit of 6^(6^6)?",
  "(C) 5",
  "Find the pattern of powers of 6 modulo 100.",
  ["6^2, 6^3, ... mod 100 run 36, 16, 96, 76, 56, then repeat every 5.", "6^6 = 46656, and 46656 - 2 leaves remainder 4 when divided by 5, so we take the 5th value: 56.", "Tens digit 5."],
  "Fast modular power by computer gives 56.",
  "Using the cycle of units digits only.",
  ["1", "3", "5", "7", "9"])

q(A + "10", "In a 30-60-90 triangle, the altitude to the hypotenuse is cut into parts x < y by the median to the shortest side. What is x/(x + y)?",
  "(A) 3/7",
  "Use coordinates: C = (0, 0) right angle, A = (sqrt 3, 0), B = (0, 1).",
  ["The altitude goes from C to H on AB; the median goes from A to the midpoint (0, 1/2) of BC.", "Intersecting the two lines splits the altitude into parts in the ratio 3 : 4.", "So x/(x + y) = 3/7."],
  "A numerical computation gives 0.4286.",
  "Using the median to the hypotenuse instead.",
  ["3/7", "sqrt 3/4", "4/9", "5/11", "4 sqrt 3/15"])

q(A + "13", "A circle is cut into 6 sectors of different sizes. Two are painted red, two green, two blue, with no two neighbours the same colour. How many colourings are there?",
  "(D) 24",
  "Count arrangements of RRGGBB around 6 labelled places, using inclusion-exclusion on equal neighbours.",
  ["All arrangements: 6!/(2!2!2!) = 90. Two given colours adjacent: 6 x 6 = 36 for one colour.", "Two colours each adjacent: 6 x 3 = 18. All three: 12.", "90 - 3(36) + 3(18) - 12 = 24."],
  "Listing all 90 arrangements by computer gives 24.",
  "Dividing by 6 for rotations, though the sectors are all different.",
  ["12", "16", "18", "24", "28"])

q(A + "14", "A decreasing sequence of positive integers has its first 3 terms averaging 2025, and each later average is 1 less than the one before. What is the largest possible length n?",
  "(B) 1014",
  "Find each term from the averages.",
  ["The average of the first k terms is 2025 - (k - 3). Then x_k = k(2028 - k) - (k - 1)(2029 - k) = 2029 - 2k for k >= 4.", "x_k > 0 needs k <= 1014.", "The start works, e.g. 2026, 2025, 2024, then 2021, 2019, ..., 1. So n = 1014."],
  "x_1014 = 1, the last positive term.",
  "Forgetting that the terms must stay positive.",
  ["1013", "1014", "1016", "2016", "2025"])

q(A + "16", "A clock starts at midnight and runs 2025 minutes. What is the tangent of the acute angle between its hands when it stops?",
  "(B) sqrt 2 - 1",
  "2025 minutes is 33 hours 45 minutes, so the clock reads 9:45.",
  ["Minute hand at 270 degrees. Hour hand at 9.75 x 30 = 292.5 degrees.", "Angle 22.5 degrees, and tan 22.5 = sqrt 2 - 1."],
  "Half-angle: tan 22.5 = (1 - cos 45)/sin 45 = sqrt 2 - 1.",
  "Forgetting the hour hand moves during the 45 minutes.",
  ["0", "sqrt 2 - 1", "2 - sqrt 2", "sqrt 2/2", "3 - sqrt 2"])

q(A + "18", "Each game is won with probability 1/3, independently. What is the expected number of games until there has been at least one win and one loss?",
  "(D) 7/2",
  "After the first game, wait for the other result.",
  ["If the first is a win (1/3), the wait for a loss averages 1/(2/3) = 3/2 games.", "If the first is a loss (2/3), the wait for a win averages 3 games.", "1 + (1/3)(3/2) + (2/3)(3) = 7/2."],
  "Expected value is between 2 and 4, as it should be.",
  "Treating wins and losses as equally likely.",
  ["5/2", "3", "16/5", "7/2", "15/4"])

q(A + "21", "Two non-congruent triangles with equal area both have sides 8 and 9 and an integer third side. What is the sum of the two third sides?",
  "(C) 24",
  "Equal area means the angles between 8 and 9 are supplementary.",
  ["Third sides: c^2 = 145 - 144 cos t and c'^2 = 145 + 144 cos t, so c^2 + c'^2 = 290.", "290 = 11^2 + 13^2 (the other split, 1 + 289, breaks the triangle rule).", "11 + 13 = 24."],
  "Heron's formula gives area about 35.50 for both.",
  "Assuming equal area forces congruent triangles.",
  ["20", "22", "24", "26", "28"])

q(A + "22", "What is the largest area of the triangle with corners 2z, (1 + i)z, (1 - i)z, where |4z - 2| = 1?",
  "(C) 9/16",
  "Multiplying by z scales areas by |z|^2.",
  ["Triangle 2, 1 + i, 1 - i has area (1/2)|(-1)(-1) - (1)(-1)| = 1, so the area is |z|^2.", "|4z - 2| = 1 means z is on the circle centred 1/2 with radius 1/4.", "Largest |z| = 3/4, so the area is 9/16."],
  "Numerical scan over the circle gives 0.5625.",
  "Using the smallest |z|, 1/4.",
  ["1/4", "1/2", "9/16", "3/4", "1"])

q(A + "23", "S is the set of z > 1 for which the remainders of 2025x mod z strictly increase as x goes from 0 to z - 1. What is the sum of S?",
  "(E) 4319",
  "z remainders that strictly increase and lie between 0 and z - 1 must be exactly 0, 1, ..., z - 1.",
  ["So 2025 x 1 must leave remainder 1: z divides 2024. Conversely, then 2025x leaves remainder x.", "2024 = 2^3 x 11 x 23, whose divisors add to 15 x 12 x 24 = 4320.", "Excluding 1: 4319."],
  "A computer check up to 5000 lists exactly the divisors of 2024.",
  "Including z = 1, which the question excludes.",
  ["3041", "3542", "3750", "4044", "4319"])

q(A + "24", "How many real x satisfy sin(20 pi x) = log20 x?",
  "(D) 399",
  "The log must lie between -1 and 1, so x is between 1/20 and 20.",
  ["Let f = sin(20 pi x) - log20 x. At each peak of the sine (value 1) f > 0, and at each trough (value -1) f < 0, inside that range.", "Peaks and troughs sit at x = m/40 with m odd, 3 <= m <= 799: 399 of them, alternating, starting with a trough, ending with a trough.", "f(1/20) > 0 gives one crossing before the first trough, and one between each consecutive pair: 1 + 398 = 399."],
  "A fine numerical scan finds 399 sign changes.",
  "Counting two crossings per full period and getting 400.",
  ["199", "200", "398", "399", "400"])

q(A + "25", "Three circles with common centre have radii 1, 2, 3. An equilateral triangle of side s has one corner on each. What is s^2?",
  "(E) 7",
  "Use the relation for a point at distances a, b, c from the corners of an equilateral triangle of side s: 3(a^4 + b^4 + c^4 + s^4) = (a^2 + b^2 + c^2 + s^2)^2.",
  ["Here the centre is at distances 1, 2, 3: 3(98 + s^4) = (14 + s^2)^2.", "Simplify: s^4 - 14s^2 + 49 = 0, i.e. (s^2 - 7)^2 = 0.", "s^2 = 7."],
  "A numerical search for the triangle gives s^2 near 7.000.",
  "Guessing s = 2, the middle radius.",
  ["6", "25/4", "13/2", "27/4", "7"])
