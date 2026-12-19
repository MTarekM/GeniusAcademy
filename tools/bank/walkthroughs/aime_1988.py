"""AIME 1988: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 1, 4, 6, 11 and 12 are missing from our source and stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1988-Q"

q(A + "2", "f_1(k) is the square of the digit sum of k, and f_n(k) = f_1(f_(n-1)(k)). Find f_1988(11).",
  "169",
  "Compute a few values; they soon repeat.",
  ["f_1(11) = 4, f_2 = 16, f_3 = 49, f_4 = 169, f_5 = 256, f_6 = 169, ...", "From n = 4 the values alternate: 169 for even n, 256 for odd n.", "1988 is even, so the answer is 169."],
  "169 has digit sum 16 and 16^2 = 256; 256 has digit sum 13 and 13^2 = 169.",
  "Mixing up which value goes with even n.")

q(A + "3", "log_2(log_8 x) = log_8(log_2 x). Find (log_2 x)^2.",
  "27",
  "Let L = log_2 x; then log_8 x = L/3.",
  ["log_2(L/3) = (1/3) log_2 L, so 3 log_2(L/3) = log_2 L.", "(L/3)^3 = L, so L^2 = 27."],
  "L = 3 sqrt 3: L/3 = sqrt 3, and log_2 sqrt 3 = (1/3) log_2(3 sqrt 3) holds since (sqrt 3)^3 = 3 sqrt 3.",
  "Forgetting to change the outer base 8 into base 2.")

q(A + "5", "A divisor of 10^99 is chosen at random. The probability that it is a multiple of 10^88 is m/n in lowest terms. Find m + n.",
  "634",
  "Divisors are 2^a 5^b with a, b from 0 to 99.",
  ["All divisors: 100 x 100 = 10000.", "Multiples of 10^88 need a, b >= 88: 12 x 12 = 144.", "144/10000 = 9/625, so m + n = 634."],
  "Both exponent ranges have 12 choices, 88 to 99.",
  "Counting 11 choices from 88 to 99.")

q(A + "7", "In triangle ABC, tan(angle A) = 22/7, and the altitude from A splits BC into pieces 3 and 17. Find the area.",
  "110",
  "The altitude splits angle A into two angles with tangents 3/h and 17/h.",
  ["tan A = (20/h)/(1 - 51/h^2) = 22/7.", "This gives 11h^2 - 70h - 561 = 0, so h = 11.", "Area = 20 x 11/2 = 110."],
  "(20/11)/(1 - 51/121) = (20/11)(121/70) = 22/7.",
  "Adding the two tangents directly.")

q(A + "8", "f on pairs of positive integers has f(x, x) = x, f(x, y) = f(y, x) and (x + y) f(x, y) = y f(x, x + y). Find f(14, 52).",
  "364",
  "The rule lets us shrink the larger number like the Euclidean algorithm: f(x, y) = (y/(y - x)) f(x, y - x).",
  ["f(2, 4) = 2 f(2, 2) = 4, f(4, 6) = 3 f(4, 2) = 12, f(4, 10) = (10/6) 12 = 20.", "f(10, 14) = (14/4) 20 = 70, and stepping 14 up to 52 multiplies by 52/10: f(14, 52) = 364.", "In fact f is the lcm, and lcm(14, 52) = 364."],
  "lcm satisfies all three rules: (x + y) lcm(x, y) = y lcm(x, x + y).",
  "Guessing f is the gcd.")

q(A + "9", "Find the smallest positive integer whose cube ends in 888.",
  "192",
  "Fix the last digit, then the last two, then the last three.",
  ["Ending 8 needs n ending in 2.", "Ending 88 needs n ending in 42 or 92; checking further, ending 888 first happens at 192.", "192^3 = 7,077,888."],
  "A computer search finds 192 first.",
  "Stopping at n = 2, whose cube ends only in 8.")

q(A + "10", "A convex polyhedron has 12 square faces, 8 regular hexagons and 6 regular octagons, with one of each meeting at every vertex. How many segments between vertices pass through the interior?",
  "840",
  "Count vertices and edges, then subtract edges and face diagonals from all pairs.",
  ["Vertices: (12 x 4 + 8 x 6 + 6 x 8)/3 = 48. Edges: 48 x 3/2 = 72.", "Face diagonals: squares 12 x 2, hexagons 8 x 9, octagons 6 x 20: 216.", "C(48, 2) - 72 - 216 = 1128 - 288 = 840."],
  "Euler: 48 - 72 + 26 = 2.",
  "Forgetting the diagonals lying in the faces.")

q(A + "13", "Integers a, b make x^2 - x - 1 a factor of a x^17 + b x^16 + 1. Find a.",
  "987",
  "Roots of x^2 - x - 1 satisfy x^n = F_n x + F_(n-1) (Fibonacci numbers).",
  ["Plug a root in: a(F_17 x + F_16) + b(F_16 x + F_15) + 1 = 0 for an irrational x, so both parts vanish.", "a F_17 + b F_16 = 0 and a F_16 + b F_15 = -1, with F_15, F_16, F_17 = 610, 987, 1597.", "a = 987, b = -1597 solves both (987^2 - 1597 x 610 = -1)."],
  "987 x 1597 - 1597 x 987 = 0.",
  "Mixing up which Fibonacci number goes with a.")

q(A + "14", "C is the curve xy = 1, and C* is its mirror image in the line y = 2x, written as 12x^2 + bxy + cy^2 + d = 0. Find bc.",
  "84",
  "Use the reflection map and substitute.",
  ["Reflection in y = 2x sends (x, y) to ((-3x + 4y)/5, (4x + 3y)/5).", "A point is on C* when its reflection is on C: (-3x + 4y)(4x + 3y) = 25.", "Expand: -12x^2 + 7xy + 12y^2 - 25 = 0, i.e. 12x^2 - 7xy - 12y^2 + 25 = 0. bc = (-7)(-12) = 84."],
  "(1, 1) on C reflects to (1/5, 7/5), and 12/25 - 49/25 - 588/25 + 25 = 0.",
  "Using the reflection in y = x by mistake.")

q(A + "15", "A boss hands a secretary letters 1 to 9 in order, always putting each on top of a pile; the secretary types from the top when free. At lunch, the secretary says letter 8 has been typed, nothing more. How many after-lunch typing orders are possible (no letters left counts as one)?",
  "704",
  "Letters 1 to 7 were delivered before 8; letter 9 may or may not have arrived or been typed.",
  ["Any subset of {1, ..., 7} with k letters can still be in the pile, and they must be typed from the top: one order.", "If 9 has not been typed, it can come at any of the k + 1 places in that order; if 9 was typed, there is 1 more option. So k + 2 orders.", "Sum over k of C(7, k)(k + 2) = 7 x 64 + 2 x 128 = 704."],
  "A brute-force simulation of all deliveries and typings gives 704.",
  "Forgetting the case where letter 9 was already typed before lunch.")
