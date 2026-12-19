"""USAMO 1972-1976: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1972-P1", "For positive integers a, b, c, with (..) the greatest common divisor and [..] the least common multiple, prove that [a,b,c]^2/([a,b][b,c][c,a]) = (a,b,c)^2/((a,b)(b,c)(c,a)).",
  "Proof: every prime appears to the same power on both sides",
  "Compare the power of one prime p on each side.",
  ["Let p appear in a, b, c to the powers x <= y <= z (rename the numbers if needed; both sides are symmetric).", "An lcm takes the largest power and a gcd the smallest. Left side: 2z - (y + z + z) = -y. Right side: 2x - (x + y + x) = -y.", "Every prime has the same power on both sides, so the two fractions are equal."],
  "a = 2, b = 4, c = 6: left 144/(4 x 12 x 6) = 1/2, right 4/(2 x 2 x 2) = 1/2.",
  "Trying to manipulate gcd and lcm formulas directly instead of prime by prime.")

q(A + "1972-P2", "A tetrahedron ABCD has AB = CD, AC = BD and AD = BC. Prove that every face is an acute triangle.",
  "Proof: the three face angles at a vertex are the three angles of one face",
  "All four faces are congruent, and at each corner the three angles meeting there are the three different angles of a face.",
  ["Each face has side lengths AB, AC, AD in some order, so the faces are congruent (side-side-side).", "At corner A the three face angles are the angles of that triangle opposite its three different sides, so they add to 180 degrees.", "In any corner of a solid, each face angle is less than the sum of the other two. So each angle is less than 180 degrees minus itself, i.e. less than 90 degrees."],
  "A flattened 'tetrahedron' with a right angle would have its three angles at a corner lying in one plane, which is not a real solid.",
  "Assuming the faces are equilateral; they are only congruent.")

q(A + "1972-P3", "A machine picks one of 1, 2, ..., 9 at random, equally likely, n times (n > 1). Find the probability that the product is divisible by 10.",
  "1 - (8/9)^n - (5/9)^n + (4/9)^n",
  "Divisible by 10 means at least one 5 and at least one even number; count the opposite.",
  ["No 5 at all: 8 choices each time, probability (8/9)^n. No even number: choices 1, 3, 5, 7, 9, probability (5/9)^n.", "Both fail together (only 1, 3, 7, 9): probability (4/9)^n, which was subtracted twice.", "By inclusion-exclusion the answer is 1 - (8/9)^n - (5/9)^n + (4/9)^n."],
  "n = 2: the formula gives 8/81, and the good ordered pairs are (2,5), (4,5), (6,5), (8,5) and reversed: 8 of 81.",
  "Forgetting to add back the overlap (4/9)^n.")

q(A + "1972-P4", "Find integers a, b, c, d, e, f such that for every rational R >= 0, |(aR^2 + bR + c)/(dR^2 + eR + f) - cuberoot 2| < |R - cuberoot 2|.",
  "For example (a, b, c, d, e, f) = (1, 2, 2, 1, 1, 2), i.e. (R^2 + 2R + 2)/(R^2 + R + 2)",
  "The fraction must send cuberoot 2 to itself; then factor out R - cuberoot 2.",
  ["Write k = cuberoot 2. Making the fraction equal k at R = k forces a = e, b = f, c = 2d; take d = e = 1, f = 2.", "The top minus k times the bottom is (1 - k)R^2 + (2 - k)R + 2(1 - k) = (R - k)((1 - k)R + 2 - k^2).", "So the error is |R - k| times |(1 - k)R + 2 - k^2|/(R^2 + R + 2), and that factor is below 1 for R >= 0 since 0.26R + 0.42 < R^2 + R + 2."],
  "A computer scan of R from 0 to 50 finds the error ratio never above 0.21.",
  "Choosing a fraction that equals k at R = k but whose correction factor can exceed 1.")

q(A + "1972-P5", "A convex pentagon ABCDE has [ABC] = [BCD] = [CDE] = [DEA] = [EAB] = 1. Show all such pentagons have the same area, find it, and show there are infinitely many non-congruent ones.",
  "(5 + sqrt 5)/2",
  "Equal areas on a common base make each diagonal parallel to a side.",
  ["[ABC] = [BCD] gives AD parallel to BC, and so on round the pentagon. Let BD meet CE at P; then ABPE is a parallelogram, so [BPE] = [ABE] = 1.", "Let [CPD] = x, so [BPC] = [DPE] = 1 - x. The ratio BP/PD read from triangles at C is (1 - x)/x, and from triangles at E it is 1/(1 - x); so (1 - x)^2 = x and x = (3 - sqrt 5)/2.", "Area = [ABPE] + [BCD] + [DPE] = 2 + 1 + (1 - x) = (5 + sqrt 5)/2. Any area-keeping shear of one such pentagon gives another, not congruent to it."],
  "A regular pentagon scaled to make each such triangle area 1 has area 3.618; (5 + sqrt 5)/2 = 3.618.",
  "Assuming the pentagon must be regular.")

q(A + "1973-P1", "P and Q lie inside a regular tetrahedron ABCD. Prove that angle PAQ < 60 degrees.",
  "Proof: the largest angle seen from A across the opposite face is 60 degrees, reached only at its corners",
  "Push P and Q out to the face BCD and use that 'angle at most 60 degrees from a fixed ray' is a convex region.",
  ["Extend AP and AQ to meet face BCD at E and F, inside the triangle BCD. The angle PAQ equals EAF.", "For a fixed point X, the points Y with angle XAY <= 60 degrees form a convex cone (60 degrees is below 90). So along any segment, the angle is largest at an end. Applying this twice, the angle between two points of triangle BCD is largest when both are corners, where it is 60 degrees.", "E and F are not both corners (they are inside the face), so angle EAF < 60 degrees."],
  "Two corners B, C give angle BAC = 60 degrees, the extreme case.",
  "Arguing only with distances, which does not control the angle.")

q(A + "1973-P2", "X_0 = X_1 = 1, X_(n+1) = X_n + 2X_(n-1); Y_0 = 1, Y_1 = 7, Y_(n+1) = 2Y_n + 3Y_(n-1). Prove that apart from 1, no number is in both sequences.",
  "Proof: look at both sequences mod 8",
  "The two sequences have different remainders on division by 8.",
  ["X mod 8 runs 1, 1, 3, 5, 3, 5, ...: after the start it alternates 3 and 5 (3 + 2 x 5 = 13 = 5 and 5 + 2 x 3 = 11 = 3).", "Y mod 8 runs 1, 7, 1, 7, ... (2 x 7 + 3 = 17 = 1 and 2 x 1 + 21 = 23 = 7).", "So a common value must come from X_0 or X_1, which are 1, and the only Y equal to 1 is Y_0."],
  "The first 30 terms of each sequence share only the number 1.",
  "Comparing only the first few terms, which proves nothing about later ones.")

q(A + "1973-P3", "Three different corners of a regular polygon with 2n + 1 sides are chosen at random. Find the probability that the centre lies inside their triangle.",
  "(n + 1)/(2(2n - 1))",
  "The centre is outside exactly when the three corners fit among n + 1 neighbouring corners.",
  ["There are C(2n + 1, 3) choices in all.", "Count the bad ones by their first corner going clockwise: 2n + 1 choices, then 2 of the next n corners: (2n + 1) C(n, 2).", "So P = 1 - 3(n - 1)/(2(2n - 1)) = (n + 1)/(2(2n - 1))."],
  "A computer check over all triples gives 1/2, 2/5, 5/14 for n = 2, 3, 4.",
  "Counting a bad triple more than once by not fixing which corner comes first.")

q(A + "1973-P4", "Find all complex solutions of x + y + z = 3, x^2 + y^2 + z^2 = 3, x^3 + y^3 + z^3 = 3.",
  "x = y = z = 1 only",
  "Find the cubic whose roots are x, y, z.",
  ["x + y + z = 3, and xy + yz + zx = ((x + y + z)^2 - (x^2 + y^2 + z^2))/2 = 3.", "x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) gives 3 - 3xyz = 0, so xyz = 1.", "x, y, z are the roots of t^3 - 3t^2 + 3t - 1 = (t - 1)^3, so all equal 1."],
  "(1, 1, 1) satisfies all three equations.",
  "Stopping at the obvious solution without showing it is the only one.")

q(A + "1973-P5", "Prove that the cube roots of three different primes cannot be three terms (not necessarily neighbouring) of one arithmetic progression.",
  "Proof: it would make the cube root of pqr rational",
  "An arithmetic progression gives a whole-number relation between the three cube roots; cube it.",
  ["If q^(1/3) = p^(1/3) + md and r^(1/3) = p^(1/3) + nd with distinct non-zero integers m, n, eliminating d gives a q^(1/3) + b r^(1/3) = c p^(1/3) with a = n, b = -m, c = n - m, all non-zero.", "Cubing: a^3 q + b^3 r + 3ab (qr)^(1/3)(a q^(1/3) + b r^(1/3)) = c^3 p, and the bracket is c p^(1/3). So 3abc (pqr)^(1/3) = c^3 p - a^3 q - b^3 r, a whole number.", "But pqr is not a perfect cube (three different primes), so its cube root is irrational. Contradiction."],
  "With 2, 3, 5: 30^(1/3) = 3.107..., not a whole number, as the argument needs.",
  "Assuming the three terms are neighbouring.")

q(A + "1974-P1", "a, b, c are different integers and P has integer coefficients. Show that P(a) = b, P(b) = c, P(c) = a is impossible.",
  "Proof: x - y always divides P(x) - P(y)",
  "Use that a - b divides P(a) - P(b) for integer polynomials.",
  ["a - b divides P(a) - P(b) = b - c; likewise b - c divides c - a and c - a divides a - b.", "So |a - b| <= |b - c| <= |c - a| <= |a - b|: all three differences have the same size d > 0.", "But (a - b) + (b - c) + (c - a) = 0, and three numbers each equal to d or -d cannot add to 0."],
  "Try a = 0, b = 1, c = 2: we would need 1 to divide 1, 1 to divide -2 and 2 to divide -1, which fails.",
  "Forgetting that the differences are non-zero because a, b, c are different.")

q(A + "1974-P2", "Prove that a^a b^b c^c >= (abc)^((a+b+c)/3) for positive reals a, b, c.",
  "Proof: take logarithms and pair up the terms",
  "In logs it says big numbers carry big weights.",
  ["Taking logs, we need 3(a ln a + b ln b + c ln c) >= (a + b + c)(ln a + ln b + ln c).", "The difference equals (a - b)(ln a - ln b) + (b - c)(ln b - ln c) + (c - a)(ln c - ln a).", "ln is increasing, so each bracket pair has the same sign and each product is >= 0."],
  "a = 1, b = 2, c = 4: left side 1 x 4 x 256 = 1024, right side 8^(7/3) = 128.",
  "Using AM-GM directly, which points the wrong way here.")

q(A + "1974-P3", "Two points on the surface of a ball of radius 1 are joined by a curve inside the ball of length less than 2. Prove the curve lies inside some hemisphere.",
  "Proof: a curve crossing the right central plane would have length at least 2",
  "Use the plane through the centre perpendicular to the direction of the midpoint of the two end points.",
  ["The ends A and B are not opposite (that would need length >= 2). Let M be the midpoint of AB and take the plane through the centre O perpendicular to OM; A and B are on the same side.", "For any point C on that plane, C.(A + B) = 0, which gives CB = distance from C to -A. So AC + CB = AC + C(-A) >= 2.", "So a curve of length less than 2 never reaches the plane and stays in the open half on A's side: a hemisphere."],
  "If C = O, AC + CB = 1 + 1 = 2 exactly, the boundary case.",
  "Choosing the plane perpendicular to AB, which does not work.")

q(A + "1974-P4", "Father, mother and son play a two-player game with no draws. The weakest player (father) picks who plays first; the winner plays the person who sat out; the first to win two games wins. The son is strongest. Prove the father should play the first game against the mother.",
  "Proof: compare the father's chances directly",
  "Sitting out is worse than playing; then compare the two opponents with a formula.",
  ["Sitting out first just gives one of the other two options with the father already one game down, so he should play.", "Let m, s be his chances of beating mother and son, and t the son's chance of beating the mother. Listing the game sequences, playing the mother first gives P_M = ms + m^2(1 - s)(1 - t) + (1 - m) t s m, and playing the son first gives P_S = sm + s^2(1 - m)t + (1 - s)(1 - t)ms.", "P_M - P_S = (m - s)[m(1 - s)(1 - t) + st(1 - m)], positive because m > s."],
  "m = 0.4, s = 0.2, t = 0.7: P_M = 0.152 and P_S = 0.116.",
  "Thinking he should face the son first to 'get him out of the way'.")

q(A + "1975-P2", "A, B, C, D are four points in space. Show AC^2 + BD^2 + AD^2 + BC^2 >= AB^2 + CD^2.",
  "Proof: the difference is a perfect square of a vector",
  "Use position vectors a, b, c, d.",
  ["Expand every squared distance, for example AC^2 = |a - c|^2 = a.a - 2a.c + c.c.", "Left minus right comes to a.a + b.b + c.c + d.d + 2a.b + 2c.d - 2a.c - 2a.d - 2b.c - 2b.d.", "That is exactly |a + b - c - d|^2 >= 0. Equality when a + b = c + d (AB and CD share a midpoint)."],
  "A square ACBD with side 1: left 1 + 1 + 1 + 1 = 4, right 2 + 2 = 4, equality since the diagonals share a midpoint.",
  "Trying to use the triangle inequality, which gives lengths, not squares.")

q(A + "1975-P3", "P has degree n and P(k) = k/(k + 1) for k = 0, 1, ..., n. Find P(n + 1).",
  "1 if n is odd; n/(n + 2) if n is even",
  "(x + 1)P(x) - x vanishes at 0, 1, ..., n.",
  ["Q(x) = (x + 1)P(x) - x has degree n + 1 and roots 0, 1, ..., n, so Q(x) = c x(x - 1)...(x - n).", "At x = -1: Q(-1) = 1 = c(-1)^(n+1)(n + 1)!, so c = (-1)^(n+1)/(n + 1)!.", "Then (n + 2)P(n + 1) = Q(n + 1) + n + 1 = (-1)^(n+1) + n + 1, giving 1 for odd n and n/(n + 2) for even n."],
  "Exact interpolation by computer for n = 1 to 6 gives 1, 1/2, 1, 2/3, 1, 3/4.",
  "Guessing (n + 1)/(n + 2) by continuing the pattern.")

q(A + "1975-P5", "A deck of n cards with three aces is shuffled. Cards are turned up until the second ace appears. Prove the expected number turned up is (n + 1)/2.",
  "Proof: the second ace is the middle ace from either end",
  "Reverse the deck.",
  ["If the second ace from the top is at position X, then from the bottom it is at position n + 1 - X, and it is still the second (middle) ace.", "A reversed shuffle is just as likely as the original, so X and n + 1 - X have the same average.", "E[X] = E[n + 1 - X] gives E[X] = (n + 1)/2."],
  "n = 3 (all aces): the second ace is always card 2 = (3 + 1)/2.",
  "Trying to sum over all positions with binomial coefficients without seeing the symmetry.")

q(A + "1976-P3", "Find all integer solutions of a^2 + b^2 + c^2 = a^2 b^2.",
  "Only a = b = c = 0",
  "Use remainders mod 4 and halve forever.",
  ["Squares are 0 or 1 mod 4. If a or b is odd, check the cases: the left side is 1, 2 or 3 mod 4 while the right side is 0 or 1 and never matches. So a, b are even, and then c is even too.", "Writing a = 2a', b = 2b', c = 2c' gives a'^2 + b'^2 + c'^2 = 4a'^2 b'^2; now the right side is 0 mod 4, which forces all three even again.", "This repeats forever, so all of a, b, c are divisible by every power of 2: they are 0."],
  "(0, 0, 0) works: 0 = 0.",
  "Checking only small numbers instead of using the halving argument.")

q(A + "1976-P4", "PABC has right angles APB, BPC, CPA, and its six edges add up to S. Find its largest volume.",
  "S^3 (5 sqrt 2 - 7)/162, when PA = PB = PC",
  "AM-GM on the edges, with PA = a, PB = b, PC = c.",
  ["S = a + b + c + sqrt(a^2 + b^2) + sqrt(b^2 + c^2) + sqrt(c^2 + a^2).", "a + b + c >= 3t and each sqrt(a^2 + b^2) >= sqrt(2ab), so the three roots add to at least 3 sqrt 2 t, where t = (abc)^(1/3). So t <= S/(3(1 + sqrt 2)).", "Volume = abc/6 <= t^3/6 = S^3/(162(1 + sqrt 2)^3) = S^3(5 sqrt 2 - 7)/162, with equality at a = b = c."],
  "A computer search with S = 1 gives a best volume of 0.00043869, matching the formula.",
  "Using volume abc/3 instead of abc/6.")

q(A + "1976-P5", "P(x^5) + xQ(x^5) + x^2 R(x^5) = (x^4 + x^3 + x^2 + x + 1)S(x) for polynomials P, Q, R, S. Prove x - 1 divides P(x).",
  "Proof: plug in the fifth roots of unity",
  "The right side vanishes at the four non-real fifth roots of unity.",
  ["Let w be any fifth root of unity other than 1; then w^5 = 1 and w^4 + w^3 + w^2 + w + 1 = 0.", "So P(1) + Q(1)w + R(1)w^2 = 0 for all four such w.", "A polynomial of degree at most 2 with 4 roots is zero, so P(1) = 0: x - 1 divides P(x)."],
  "Example: P = x - 1, Q = R = 0, S = x - 1 works since x^5 - 1 = (x - 1)(x^4 + ... + 1).",
  "Plugging in x = 1, which only gives P(1) + Q(1) + R(1) = 5S(1).")
