"""AIME 1987: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 6 and 15 need their figures, and 13 is missing from our source; they stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1987-Q"

q(A + "1", "A pair (m, n) of non-negative integers is simple if adding m + n needs no carrying. How many simple pairs add to 1492?",
  "300",
  "With no carrying, each digit of 1492 is split on its own.",
  ["A digit d can be split as (0, d), (1, d - 1), ..., (d, 0): d + 1 ways.", "Digits 1, 4, 9, 2 give 2 x 5 x 10 x 3.", "300 pairs."],
  "A computer check of m from 0 to 1492 gives 300.",
  "Using d ways per digit instead of d + 1.")

q(A + "2", "One point is on the sphere of radius 19 centred (-2, -10, 5), another on the sphere of radius 87 centred (12, 8, -16). What is the greatest possible distance between them?",
  "137",
  "The farthest points lie on the line through the centres, on the outer sides.",
  ["Centre distance: sqrt(14^2 + 18^2 + 21^2) = sqrt 961 = 31.", "Add both radii: 31 + 19 + 87 = 137."],
  "The triangle inequality says no pair can be farther.",
  "Subtracting the radii.")

q(A + "3", "A number greater than 1 is nice if it equals the product of its distinct proper divisors (divisors other than 1 and itself). Find the sum of the first ten nice numbers.",
  "182",
  "Proper divisors pair up to multiply to n, so we need exactly one such pair.",
  ["n must have exactly 4 divisors: n = pq (two different primes) or n = p^3.", "The first ten: 6, 8, 10, 14, 15, 21, 22, 26, 27, 33.", "Sum 182."],
  "8: proper divisors 2 and 4, product 8.",
  "Missing the cubes like 8 and 27.")

q(A + "4", "Find the area enclosed by |x - 60| + |y| = |x/4|.",
  "480",
  "Solve for |y| and see where it is non-negative.",
  ["|y| = x/4 - |x - 60| needs 48 <= x <= 80.", "The height is largest at x = 60: |y| = 15.", "The shape is a kite with diagonals 32 and 30: area 480."],
  "At x = 48 and x = 80 the height is 0, as the kite shape says.",
  "Forgetting the region is symmetric above and below the x-axis.")

q(A + "5", "Integers x and y satisfy y^2 + 3x^2 y^2 = 30x^2 + 517. Find 3x^2 y^2.",
  "588",
  "Factor by moving 30x^2 across.",
  ["(3x^2 + 1)(y^2 - 10) = 507 = 3 x 13^2.", "3x^2 + 1 must be a divisor of the form 3x^2 + 1: 13, giving x^2 = 4. Then y^2 - 10 = 39, y^2 = 49.", "3x^2 y^2 = 3 x 4 x 49 = 588."],
  "49 + 588 = 637 = 120 + 517.",
  "Trying to solve for x and y by trial without factoring.")

q(A + "7", "How many ordered triples (a, b, c) of positive integers have lcm(a, b) = 1000, lcm(b, c) = 2000 and lcm(c, a) = 2000?",
  "70",
  "Handle the powers of 2 and 5 separately.",
  ["Powers of 2: lcm(a, b) has 2^3 but the others have 2^4, so c has 2^4 and max(a, b) exponent is 3: 4 x 4 - 3 x 3 = 7 ways.", "Powers of 5: every lcm has 5^3, so at least two of a, b, c have 5^3: 1 + 3 x 3 = 10 ways.", "7 x 10 = 70."],
  "A computer check over divisors of 2000 gives 70.",
  "Giving c only 5^3 without counting the cases where c has less.")

q(A + "8", "What is the largest n for which exactly one integer k satisfies 8/15 < n/(n + k) < 7/13?",
  "112",
  "Flip the fractions to isolate k.",
  ["15/8 > (n + k)/n > 13/7 gives 6/7 < k/n < 7/8, i.e. 48n < 56k < 49n.", "So k is strictly between 6n/7 and 7n/8, an interval of length n/56. For n > 112 it is longer than 2 and holds at least two integers.", "n = 112: 96 < k < 98, so only k = 97. Largest n = 112."],
  "112/209 lies between 8/15 and 7/13.",
  "Using closed intervals and counting end points.")

q(A + "9", "Triangle ABC has a right angle at B, and a point P inside has PA = 10, PB = 6 and angle APB = angle BPC = angle CPA. Find PC.",
  "33",
  "Equal angles around P are each 120 degrees.",
  ["AB^2 = 100 + 36 + 60 = 196. With PC = x: BC^2 = 36 + x^2 + 6x and AC^2 = 100 + x^2 + 10x.", "The right angle at B gives AB^2 + BC^2 = AC^2.", "232 + x^2 + 6x = 100 + x^2 + 10x, so x = 33."],
  "AB = 14, BC^2 = 36 + 1089 + 198 = 1323, AC^2 = 1519 = 196 + 1323.",
  "Using cos 120 = +1/2.")

q(A + "10", "Al walks down an up-moving escalator and counts 150 steps; Bob walks up it and counts 75. Al walks 3 times as fast as Bob. How many steps are visible?",
  "120",
  "Let N be the visible steps, v Bob's speed, e the escalator speed.",
  ["Al takes 150/(3v) time, while the escalator brings e x 50/v steps up: N = 150 - 50e/v.", "Bob takes 75/v time: N = 75 + 75e/v.", "So 75 = 125e/v, e/v = 3/5, and N = 75 + 45 = 120."],
  "Al: 150 - 30 = 120 as well.",
  "Assuming both see the same number of extra steps.")

q(A + "11", "What is the largest k for which 3^11 is a sum of k consecutive positive integers?",
  "486",
  "k terms starting at a add to k(2a + k - 1)/2.",
  ["k(2a + k - 1) = 2 x 3^11, and k is the smaller factor.", "The largest smaller factor is 2 x 3^5 = 486, with partner 3^6 = 729.", "2a = 729 - 485 = 244, a = 122 > 0, so k = 486 works."],
  "122 + ... + 607 has 486 terms averaging 364.5: total 177147 = 3^11.",
  "Ignoring the condition that the integers are positive.")

q(A + "12", "m is the smallest integer whose cube root is n + r with n a positive integer and 0 < r < 1/1000. Find n.",
  "19",
  "m is at least n^3 + 1, and its cube root is about n + 1/(3n^2).",
  ["(n + r)^3 >= n^3 + 1 needs roughly 3n^2 r >= 1, so r < 1/1000 needs 3n^2 > 1000.", "n = 18: 3 x 324 = 972, too small. n = 19: 1083 works.", "m = 19^3 + 1 = 6860, so n = 19."],
  "6860^(1/3) is about 19.00092.",
  "Solving n^2 > 1000 and forgetting the factor 3.")

q(A + "14", "Compute (10^4 + 324)(22^4 + 324)(34^4 + 324)(46^4 + 324)(58^4 + 324) divided by (4^4 + 324)(16^4 + 324)(28^4 + 324)(40^4 + 324)(52^4 + 324).",
  "373",
  "x^4 + 324 = x^4 + 4 x 3^4 factors (Sophie Germain).",
  ["x^4 + 324 = ((x - 3)^2 + 9)((x + 3)^2 + 9).", "The factors use the numbers 1, 7, 13, ..., 61, and almost all cancel between top and bottom.", "Left over: (61^2 + 9)/(1^2 + 9) = 3730/10 = 373."],
  "Exact computation of both products gives 373.",
  "Trying to compute the huge products by hand.")
