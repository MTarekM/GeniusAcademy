"""Putnam 2019-2023: our own restatements and step-by-step solutions for problems with a clear final answer (answers checked by code or simulation). Harder proof-only problems stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "2019-A1", "Which values can A^3 + B^3 + C^3 - 3ABC take, where A, B, C are non-negative integers?",
  "Every non-negative integer except those leaving remainder 3 or 6 when divided by 9",
  "Factor: A^3 + B^3 + C^3 - 3ABC = (A + B + C)(A^2 + B^2 + C^2 - AB - BC - CA).",
  ["Small patterns reach many values: (A, A, A + 1) gives 3A + 1, (A, A + 1, A + 1) gives 3A + 2, and (A - 1, A, A + 1) gives 9A.", "If the value is a multiple of 3, then s = A + B + C is a multiple of 3, because the second factor equals s^2 - 3(AB + BC + CA). Then both factors are multiples of 3, so the value is a multiple of 9.", "So the values are exactly the numbers that are not multiples of 3, plus the multiples of 9."],
  "A computer search over small A, B, C misses exactly 3, 6, 12, 15, 21, ... below 50.",
  "Assuming every multiple of 3 is reachable.")

q(A + "2019-A2", "In triangle ABC with centroid G and incentre I, the segment IG is parallel to AB, and angle B = 2 arctan(1/3). Find angle A.",
  "pi/2",
  "IG parallel to AB means I and G are the same height above AB.",
  ["G is at one third of the height from C, and I is at height r. So r = h/3, where h is the height to AB.", "Area = r s = c h/2 with s the half-perimeter, so s = 3c/2, i.e. a + b = 2c.", "tan(A/2) tan(B/2) = (s - c)/s = 1/3, and tan(B/2) = 1/3, so tan(A/2) = 1 and A = pi/2."],
  "Right angle at A with AB = 4, AC = 3, BC = 5: tan B = 3/4, so tan(B/2) = 1/3, and a + b = 5 + 3 = 8 = 2c.",
  "Placing G at half the height instead of one third.")

q(A + "2019-B1", "P_n is the origin together with all integer points (x, y) with x^2 + y^2 = 2^k for some k <= n. How many 4-point subsets of P_n are the corners of a square?",
  "5n + 1",
  "The points sit on circles of radius sqrt(2^k), four on each circle.",
  ["Circle k holds (+/-2^(k/2), 0), (0, +/-2^(k/2)) for even k, or (+/-2^((k-1)/2), +/-2^((k-1)/2)) for odd k. Each circle's four points form a square: n + 1 squares.", "For each k from 1 to n there are 4 more squares with a corner at the origin: two perpendicular points p, q on circle k - 1 and their sum p + q on circle k.", "No other squares fit, giving (n + 1) + 4n = 5n + 1."],
  "A computer count gives 1, 6, 11, 16, 21 for n = 0 to 4.",
  "Missing the squares that have the origin as a corner.")

q(A + "2019-B2", "Let a_n be the sum for k = 1 to n - 1 of sin((2k - 1)pi/(2n)) / (cos^2((k - 1)pi/(2n)) cos^2(k pi/(2n))). Find the limit of a_n/n^3.",
  "8/pi^3",
  "The terms telescope. Write t = pi/(2n).",
  ["cos^2((k - 1)t) - cos^2(kt) = sin((2k - 1)t) sin t.", "So each term is (1/sin t)(1/cos^2(kt) - 1/cos^2((k - 1)t)), and the sum is (1/sin t)(1/cos^2((n - 1)t) - 1).", "cos((n - 1)t) = sin t, so a_n = (1/sin t)(1/sin^2 t - 1), which behaves like 1/t^3 = 8n^3/pi^3."],
  "Computing a_n/n^3 for n = 4000 gives 0.258012, and 8/pi^3 = 0.258012.",
  "Approximating each term separately and losing the telescoping.")

q(A + "2020-A1", "How many positive integers N are multiples of 2020, have at most 2020 digits, and are written as a block of 1s followed by a block of 0s?",
  "508536",
  "N = (11...1 with a ones) x 10^b.",
  ["2020 = 4 x 5 x 101. The 4 and the 5 need b >= 2 (the block of ones is odd).", "101 divides 11...1 (a ones) exactly when a is a multiple of 4, since 100 is -1 modulo 101.", "With a = 4m and 2 <= b <= 2020 - 4m: sum of (2019 - 4m) for m = 1 to 504 = 508536."],
  "A computer count over all (a, b) gives 508536.",
  "Forgetting that 101 must divide the block of ones.")

q(A + "2020-A2", "For a non-negative integer k, evaluate the sum for j = 0 to k of 2^(k - j) C(k + j, j).",
  "4^k",
  "Divide by 2^k and read the sum as a probability.",
  ["Flip a fair coin until either heads or tails reaches k + 1. The game ends after k + 1 + j flips with the winner having k + 1 and the other j, which has probability 2 C(k + j, j)/2^(k + j + 1).", "These probabilities add to 1, so the sum of C(k + j, j)/2^j equals 2^k.", "Multiplying by 2^k gives 4^k."],
  "k = 1: 2 + 2 = 4. k = 2: 4 + 6 + 6 = 16.",
  "Trying to evaluate the binomial sum term by term for general k.")

q(A + "2020-B1", "d(n) is the number of 1s in the binary form of n. Find S = sum for k = 1 to 2020 of (-1)^(d(k)) k^3, modulo 2020.",
  "1990",
  "Over any 16 numbers starting at a multiple of 16, the signed cubes cancel.",
  ["For r from 0 to 15, the sum of (-1)^(d(r)) r^j is 0 for j = 0, 1, 2, 3, and (-1)^(d(16q + r)) = (-1)^(d(q)) (-1)^(d(r)). So every block of 16 adds to 0.", "0 to 2015 is 126 such blocks. Left: 2016 (+), 2017 (-), 2018 (-), 2019 (+), 2020 (-).", "Modulo 2020: (-4)^3 - (-3)^3 - (-2)^3 + (-1)^3 - 0 = -30, which is 1990."],
  "A direct computer sum gives 1990.",
  "Getting the signs of the last five numbers wrong.")

q(A + "2020-B3", "x_0 = 1, and each x_(n+1) is chosen uniformly from [0, x_n]. Z is the first n with x_n < d, where 0 < d < 1. Find the expected value of Z.",
  "1 - ln d",
  "Logs turn the random shrinking into adding exponential steps.",
  ["x_n = U_1 U_2 ... U_n with U_i uniform on [0, 1], and -ln U_i are independent exponential variables with mean 1.", "So -ln x_n is a running total of exponential steps, like the arrival times of a rate-1 Poisson process.", "Z - 1 is the number of arrivals before time -ln d, whose mean is -ln d. So E(Z) = 1 - ln d."],
  "Simulation with d = 0.5 gives 1.695; 1 - ln 0.5 = 1.693.",
  "Forgetting the +1 for the step that crosses below d.")

q(A + "2021-A1", "A grasshopper starts at the origin; every hop has length 5 and lands on integer coordinates. What is the smallest number of hops to reach (2021, 2021)?",
  "578",
  "Each hop raises x + y by at most 7, and changes x + y by an odd number.",
  ["Hops are (+/-5, 0), (0, +/-5), (+/-3, +/-4), (+/-4, +/-3). To reach x + y = 4042 needs at least 4042/7, so at least 578 hops.", "x + y changes by an odd amount each hop, so after an even total like 4042 the number of hops is even: 578 is even.", "288 hops of (3, 4) and 288 of (4, 3) reach (2016, 2016); then (5, 0) and (0, 5) finish. Total 578."],
  "577 x 7 = 4039 < 4042, so 577 hops cannot suffice.",
  "Dividing the straight-line distance by 5 (about 572).")

q(A + "2021-A3", "Find the smallest positive integer N for which the sphere x^2 + y^2 + z^2 = N contains a regular tetrahedron with integer-coordinate corners.",
  "3",
  "For a regular tetrahedron in a sphere of radius sqrt N, the edge squared is 8N/3.",
  ["With integer corners, the edge squared is an integer, so N must be a multiple of 3.", "N = 3 works: (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1) are all at distance squared 8 from each other.", "So the smallest N is 3."],
  "8 x 3/3 = 8, matching the edge squared.",
  "Trying N = 1 or 2 by listing points without the 8N/3 rule.")

q(A + "2021-B1", "A unit square is dropped at random (random position and angle) on a plane tiled by unit squares. What is the probability it covers none of the tiling's corners?",
  "2 - 6/pi",
  "Fix the angle t of the dropped square (0 to 90 degrees) and find where its centre can go.",
  ["Copies of the tilted square centred at the lattice points cover the plane except small squares of side cos t + sin t - 1. The dropped square misses every corner exactly when its centre lies in one of those gaps.", "So for angle t the chance is (cos t + sin t - 1)^2 = 2 + 2 sin t cos t - 2 cos t - 2 sin t.", "Averaging over t from 0 to pi/2: (2/pi)(pi + 1 - 4) = 2 - 6/pi, about 0.090."],
  "Simulation of 400000 drops gives 0.0900.",
  "Ignoring the rotation and answering 0.")

q(A + "2021-B2", "Over all sequences of non-negative reals with a_1 + a_2 + ... = 1, find the largest value of S = sum over n of (n/2^n)(a_1 a_2 ... a_n)^(1/n).",
  "2/3",
  "Use AM-GM on the numbers 4a_1, 16a_2, ..., 4^n a_n.",
  ["Their product is 2^(n(n+1)) a_1 ... a_n, so 2^(n+1) (a_1 ... a_n)^(1/n) <= (4a_1 + 16a_2 + ... + 4^n a_n)/n.", "Then (n/2^n)(a_1 ... a_n)^(1/n) <= (sum of 4^k a_k for k <= n)/2^(2n+1). Summing over n, each 4^k a_k is multiplied by 2^(-2k-1) x 4/3, giving at most (2/3) sum a_k = 2/3.", "Equality holds for a_k = 3/4^k, which adds to 1, so the maximum is 2/3."],
  "With a_k = 3/4^k every 4^k a_k equals 3, so AM-GM is exact.",
  "Choosing all weight on a_1, which gives only 1/2.")

q(A + "2023-A1", "f_n(x) = cos(x) cos(2x) ... cos(nx). Find the smallest n with |f_n''(0)| > 2023.",
  "18",
  "At x = 0, only the terms where one factor is differentiated twice survive.",
  ["Terms with two factors differentiated once each contain sin(0) = 0.", "Differentiating cos(mx) twice gives -m^2 at 0, so |f_n''(0)| = 1^2 + 2^2 + ... + n^2 = n(n + 1)(2n + 1)/6.", "n = 17 gives 1785 and n = 18 gives 2109, so n = 18."],
  "A computer check of the sum of squares confirms 18.",
  "Forgetting that the cross terms vanish.")

q(A + "2023-A2", "n is even and p is a monic real polynomial of degree 2n with p(1/k) = k^2 for k = +/-1, ..., +/-n. Find all other real x with p(1/x) = x^2.",
  "x = +/- 1/n!",
  "Turn the condition into roots of a polynomial in x.",
  ["q(x) = x^(2n+2) - x^(2n) p(1/x) is a polynomial of degree 2n + 2 with leading term x^(2n+2), and p(1/x) = x^2 means q(x) = 0 (x not 0).", "q has roots +/-1, ..., +/-n, so q(x) = (x^2 + ax + b)(x^2 - 1)...(x^2 - n^2).", "Comparing x^(2n+1) coefficients gives a = 0; constant terms give -1 = (n!)^2 b (n even), so b = -1/(n!)^2 and the other roots are +/- 1/n!."],
  "For n = 2: the extra roots are +/- 1/2, not among +/-1, +/-2.",
  "Forgetting to multiply by x^(2n) and getting a rational function.")

q(A + "2023-B1", "An m by n grid has coins on all squares (i, j) with i <= m - 1 and j <= n - 1. A coin may slide diagonally from (i, j) to (i + 1, j + 1) if (i + 1, j), (i, j + 1), (i + 1, j + 1) are empty. How many configurations can be reached?",
  "C(m + n - 2, m - 1)",
  "Track the empty squares: they always form a staircase path.",
  ["At the start the empty squares form a path from (1, n) to (m, 1) with m - 1 steps one way and n - 1 the other, and each move keeps this shape.", "So each reachable configuration gives a different path.", "Every path can be reached (undo moves from any path back to the start), so the count is the number of paths, C(m + n - 2, m - 1)."],
  "For a 2 by 2 grid: one coin, which can stay or slide: C(2, 1) = 2.",
  "Counting sequences of moves instead of configurations.")

q(A + "2023-B2", "k(n) is the number of 1s in the binary form of 2023n. What is the smallest value of k(n)?",
  "3",
  "Rule out 1 and 2, then show 3 is possible.",
  ["2023 = 7 x 17^2 is odd and not a power of 2, so k = 1 is impossible.", "k = 2 would need 1 + 2^c to be a multiple of 7, but powers of 2 are 1, 2 or 4 modulo 7, never 6.", "k = 3 works: 2^77 + 2^16 + 1 is a multiple of 2023 (found by matching remainders mod 7 and mod 289)."],
  "A computer check confirms 2023 divides 2^77 + 2^16 + 1.",
  "Assuming 2 is possible because 7 = 2^3 - 1.")

q(A + "2023-B3", "A sequence is zigzag if consecutive differences are non-zero and alternate in sign (one term counts). For n >= 2 random numbers from [0, 1], let a be the length of the longest zigzag subsequence. Find E(a).",
  "(2n + 2)/3",
  "The longest zigzag uses the turning points of the sequence.",
  ["Split the sequence into rising and falling runs; if there are N runs, the longest zigzag has length N + 1.", "Each interior position i (2 <= i <= n - 1) is a turning point when its neighbours are both higher or both lower, which has chance 2/3.", "N = 1 + (number of turning points), so E(a) = 2 + (2/3)(n - 2) = (2n + 2)/3."],
  "Simulation for n = 5 gives 3.995; the formula gives 4.",
  "Thinking a turning point has chance 1/2.")
