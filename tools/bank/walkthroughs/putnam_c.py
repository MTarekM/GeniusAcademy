"""Putnam 2005-2013: our own restatements and step-by-step solutions for problems with a clear final answer (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-PUTNAM-"

q(A + "2005-A5", "Evaluate the integral of ln(x + 1)/(x^2 + 1) from 0 to 1.",
  "pi ln 2/8",
  "Substitute x = tan t, then use the symmetry t -> pi/4 - t.",
  ["The integral becomes I = integral of ln(1 + tan t) for t from 0 to pi/4.", "1 + tan(pi/4 - t) = 2/(1 + tan t), so the same integral also equals the integral of (ln 2 - ln(1 + tan t)) = (pi/4) ln 2 - I.", "2I = (pi/4) ln 2, so I = pi ln 2/8."],
  "Numerical integration gives 0.272198.",
  "Trying integration by parts, which goes in circles.")

q(A + "2006-A1", "Find the volume of the region (x^2 + y^2 + z^2 + 8)^2 <= 36(x^2 + y^2).",
  "6 pi^2",
  "Use r = sqrt(x^2 + y^2); the region turns out to be a doughnut.",
  ["Taking square roots: r^2 + z^2 + 8 <= 6r, i.e. (r - 3)^2 + z^2 <= 1.", "That is a disc of radius 1 centred 3 from the z-axis, spun around the axis.", "Volume = (area pi) x (distance travelled by its centre 2 pi x 3) = 6 pi^2."],
  "6 pi^2 is about 59.2.",
  "Forgetting that r must be non-negative and squaring wrongly.")

q(A + "2006-A4", "A permutation of 1..n has a local maximum at k if its value there beats its neighbours (only one neighbour at the ends). Find the average number of local maxima over all permutations.",
  "(n + 1)/3",
  "Add up the chance that each position is a local maximum.",
  ["An end position wins against its one neighbour half the time: 1/2 each.", "An inner position is the largest of three values a third of the time: 1/3 each.", "Total 2(1/2) + (n - 2)/3 = (n + 1)/3."],
  "For n = 3 the six permutations have 8 local maxima in total: 8/6 = 4/3.",
  "Using 1/3 for the end positions too.")

q(A + "2006-B5", "Over continuous f on [0, 1], find the largest value of the integral of x^2 f(x) minus the integral of x f(x)^2.",
  "1/16",
  "Maximise the integrand point by point.",
  ["For fixed x > 0, x^2 f - x f^2 is a downward parabola in f, largest at f = x/2.", "Its maximum value there is x^3/4.", "Integral of x^3/4 from 0 to 1 is 1/16, reached by f(x) = x/2."],
  "With f(x) = x/2: 1/8 - 1/16 = 1/16.",
  "Using calculus of variations without noticing the pointwise choice.")

q(A + "2008-B1", "What is the largest number of rational points (both coordinates rational) on a circle whose centre is not a rational point?",
  "2",
  "Three rational points would force a rational centre.",
  ["The centre lies on the perpendicular bisectors of chords between rational points; those lines have rational equations.", "Two such lines meet at a rational point, so three rational points on the circle give a rational centre.", "Two is possible: the circle centred (1/2, sqrt 2) through (0, 0) and (1, 0)."],
  "(1/2)^2 + 2 = 9/4 for both points, so both lie on the circle.",
  "Thinking an irrational centre allows no rational points at all.")

q(A + "2008-B2", "F_0(x) = ln x and F_(n+1)(x) is the integral of F_n from 0 to x. Find the limit of n! F_n(1)/ln n.",
  "-1",
  "Guess and check a formula for F_n.",
  ["By induction, F_n(x) = (x^n/n!)(ln x - H_n), with H_n = 1 + 1/2 + ... + 1/n.", "So n! F_n(1) = -H_n.", "H_n behaves like ln n, so the limit is -1."],
  "Differentiating x^(n+1)(ln x - H_(n+1))/(n+1)! gives x^n(ln x - H_n)/n!, confirming the step.",
  "Dropping the harmonic number H_n.")

q(A + "2009-A3", "d_n is the determinant of the n by n matrix with entries cos 1, cos 2, ..., cos n^2 filled row by row. Find the limit of d_n.",
  "0",
  "Each row is a mix of two fixed rows.",
  ["Row i has entries cos(a + k) for k = 1, ..., n, where a depends on i.", "cos(a + k) = cos a cos k - sin a sin k, so every row is a combination of (cos k) and (sin k).", "So the rank is at most 2 and d_n = 0 for n >= 3; the limit is 0."],
  "Numerically d_3 and d_4 are 0 up to rounding.",
  "Expecting the determinant to shrink slowly instead of being exactly 0.")

q(A + "2010-A1", "What is the largest k for which 1, 2, ..., n can be put into k boxes with equal sums?",
  "ceil(n/2)",
  "The box holding n has sum at least n.",
  ["Total n(n + 1)/2 split into k boxes of sum at least n gives k <= (n + 1)/2, and k is a whole number.", "n even: {1, n}, {2, n - 1}, ..., {n/2, n/2 + 1}: n/2 boxes, each with sum n + 1.", "n odd: {n}, {1, n - 1}, ..., {(n - 1)/2, (n + 1)/2}: (n + 1)/2 boxes, each with sum n. So k = ceil(n/2)."],
  "n = 8: 4 boxes of sum 9, as in {1, 8}, {2, 7}, {3, 6}, {4, 5}.",
  "Assuming k can be n/2 + 1.")

q(A + "2010-B2", "A, B, C are non-collinear integer points with integer distances AB, AC, BC. What is the smallest possible AB?",
  "3",
  "AB = 1 or 2 means AB lies along a grid line.",
  ["AB = 1: |AC - BC| < 1 forces AC = BC, so C is on the line x = 1/2, impossible.", "AB = 2 with A = (0, 0), B = (2, 0): AC = BC puts C on x = 1 and then AC^2 = 1 + y^2 is not a square for y not 0; |AC - BC| = 1 would give AC + BC = AC^2 - BC^2 = 4x - 4, which is even, yet AC + BC = 2BC + 1 is odd, impossible.", "AB = 3 works: (0, 0), (3, 0), (0, 4)."],
  "3-4-5 triangle with whole-number corners.",
  "Overlooking the parity argument for AB = 2.")

q(A + "2011-A3", "Find c and L > 0 with the limit as r -> infinity of r^c (integral of x^r sin x)/(integral of x^r cos x) = L, integrals from 0 to pi/2.",
  "c = -1, L = 2/pi",
  "Integrate the cosine integral by parts.",
  ["The integral of x^r cos x equals (1/(r + 1)) times the integral of x^(r+1) sin x (the boundary terms vanish).", "For large r both sine integrals are dominated by x near pi/2, so the x^(r+1) one is about (pi/2) times the x^r one.", "The ratio is about 2(r + 1)/pi, so r^(-1) times it tends to 2/pi."],
  "Numerically with r = 5000 the scaled ratio is 0.63688; 2/pi = 0.63662.",
  "Guessing c = 0 because both integrals look similar.")

q(A + "2013-B1", "c(1) = 1, c(2n) = c(n) and c(2n + 1) = (-1)^n c(n). Find the sum of c(n) c(n + 2) for n = 1 to 2013.",
  "-1",
  "Pair n = 2m with n = 2m + 1.",
  ["c(2m) c(2m + 2) = c(m) c(m + 1).", "c(2m + 1) c(2m + 3) = (-1)^m c(m) (-1)^(m+1) c(m + 1) = -c(m) c(m + 1).", "So the pairs for m = 1 to 1006 cancel, leaving n = 1: c(1) c(3) = -1."],
  "A direct computer sum gives -1.",
  "Missing the unpaired first term.")
