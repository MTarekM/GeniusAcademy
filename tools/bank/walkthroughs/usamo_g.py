"""USAMO 1995-1998: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1995-P2", "A calculator only has sin, cos, tan and their inverses, works exactly in radians, and shows 0. Show any positive rational q can be reached.",
  "Proof: we can turn sqrt x into 1/sqrt x and into sqrt(x + 1)",
  "Work with square roots of rationals: two moves generate every positive rational.",
  ["Flip: for x > 0, arcsin(cos(arctan x)) = pi/2 - arctan x, so tan of it is 1/x. Pressing tan^-1, cos, sin^-1, tan in that order turns x into 1/x.", "Step up: cos(arctan sqrt x) = 1/sqrt(x + 1); then flip to get sqrt(x + 1).", "From 0 = sqrt 0, the moves r -> r + 1 and r -> 1/r reach every positive rational r (run Euclid's algorithm backwards), so we reach sqrt(q^2) = q."],
  "To reach 2: 0 -> 1 = sqrt 1 -> sqrt 2 -> sqrt 3 -> sqrt 4 = 2.",
  "Trying to reach q directly instead of its square root.")

q(A + "1996-P1", "Prove the average of n sin n (degrees), n = 2, 4, ..., 180, is cot 1.",
  "Proof: multiply by 2 sin 1 and telescope",
  "2 sin 1 sin 2k = cos(2k - 1) - cos(2k + 1).",
  ["Let S = sum over k = 1..90 of 2k sin 2k. Then 2 sin 1 x S = sum of 2k(cos(2k - 1) - cos(2k + 1)).", "Regrouping by each cosine: this equals 2(cos 1 + cos 3 + ... + cos 179) - 180 cos 181 = 0 + 180 cos 1, since cos t + cos(180 - t) = 0 pairs the odd angles off.", "So S = 90 cos 1/sin 1 and the average S/90 is cot 1."],
  "Numerically the average is 57.28996 = cot 1 degree.",
  "Losing the end term -180 cos 181, which is +180 cos 1.")

q(A + "1996-P4", "a_n counts binary strings of length n with no 010; b_n counts those with no 0011 and no 1100. Prove b_(n+1) = 2a_n.",
  "Proof: map each string to its string of 'changes'",
  "Record where neighbouring digits differ.",
  ["For y of length n + 1, let x_i = 1 if y_i and y_(i+1) differ, else 0: a string of length n.", "Each x comes from exactly 2 strings y (choose y_1, the rest follow).", "y contains 0011 or 1100 exactly when x contains 010 (same, change, same). So b_(n+1) = 2a_n."],
  "Computer counts: b_(n+1) and 2a_n agree for n = 1 to 9 (4, 8, 14, 24, 42, ...).",
  "Trying recurrences for both sequences, which is much longer.")

q(A + "1996-P6", "Is there a set X of integers such that every integer n equals a + 2b for exactly one pair a, b in X?",
  "Yes: the integers whose base -4 digits are all 0 or 1",
  "Use base -4, where every integer has exactly one representation with digits 0 to 3.",
  ["Every integer has a unique expansion sum of d_k (-4)^k with digits d_k in {0, 1, 2, 3}.", "Let X be the integers using only digits 0 and 1. Then 2b uses only digits 0 and 2, and a + 2b adds digit by digit with no carrying.", "Each digit 0, 1, 2, 3 splits in exactly one way as (a digit) + 2(b digit), so each n has exactly one pair."],
  "A computer check for n from -200 to 199 finds exactly one pair every time.",
  "Using base 4, which only reaches non-negative numbers.")

q(A + "1997-P5", "Prove 1/(a^3 + b^3 + abc) + 1/(b^3 + c^3 + abc) + 1/(c^3 + a^3 + abc) <= 1/(abc) for positive a, b, c.",
  "Proof: a^3 + b^3 >= ab(a + b)",
  "Bound each denominator below by ab(a + b + c).",
  ["a^3 + b^3 - ab(a + b) = (a + b)(a - b)^2 >= 0.", "So a^3 + b^3 + abc >= ab(a + b + c), and 1/(a^3 + b^3 + abc) <= c/(abc(a + b + c)).", "Adding the three terms gives at most (a + b + c)/(abc(a + b + c)) = 1/(abc)."],
  "a = b = c = 1: each term is 1/3 and the total is exactly 1.",
  "Using AM-GM on a^3 + b^3 + abc, which loses too much.")

q(A + "1998-P1", "{1, ..., 1998} is split into 999 pairs whose differences are each 1 or 6. Prove the sum of the differences ends in 9.",
  "Proof: parity shows an even number of pairs differ by 6",
  "The sum of differences has the same parity as the sum of all numbers.",
  ["If k pairs differ by 6, the total is 999 + 5k.", "|a - b| has the same parity as a + b, so the total has the parity of 1 + 2 + ... + 1998 = 999 x 1999, which is odd.", "So 999 + 5k is odd, k is even, 5k ends in 0, and the total ends in 9."],
  "Pairing (1,2), (3,4), ... gives 999, which ends in 9.",
  "Trying to construct pairings instead of using parity.")

q(A + "1998-P3", "a_0, ..., a_n lie in (0, pi/2) and tan(a_0 - pi/4) + ... + tan(a_n - pi/4) >= n - 1. Prove tan a_0 tan a_1 ... tan a_n >= n^(n+1).",
  "Proof: substitute y_i = tan(a_i - pi/4) and use AM-GM",
  "tan a_i = (1 + y_i)/(1 - y_i), and the condition says 1 + y_i is at least the sum of the other 1 - y_j.",
  ["With y_i in (-1, 1), tan a_i = tan((a_i - pi/4) + pi/4) = (1 + y_i)/(1 - y_i).", "The condition is equivalent to 1 + y_i >= sum over j not i of (1 - y_j) for each i, and by AM-GM that is >= n (product over j not i of (1 - y_j))^(1/n).", "Multiplying over all i, each 1 - y_j appears n times to the power 1/n: product of (1 + y_i) >= n^(n+1) times product of (1 - y_j). Dividing gives the result."],
  "All a_i equal with tan a_i = n: then each y_i = (n - 1)/(n + 1), the sum is exactly n - 1 and the product is n^(n+1).",
  "Applying AM-GM to the tangents directly.")

q(A + "1998-P5", "Prove that for each n >= 2 there is a set S of n integers such that (a - b)^2 divides ab for all distinct a, b in S.",
  "Proof: build the sets one at a time by shifting",
  "From a good set S, add a large multiple L to everything and also include L.",
  ["Start with {1, 2}: (2 - 1)^2 = 1 divides 2.", "Given a good set S of positive integers, let L be the product of all elements of S and all (a - b)^2. Take S' = {L} together with {L + a : a in S}.", "For L + a and L + b: (a - b)^2 divides L^2 + L(a + b) + ab since it divides L and ab. For L and L + a: a^2 divides L^2 + La since a divides L. So S' is good with one more element."],
  "From {1, 2}: L = 2, giving {2, 3, 4}; check (4 - 2)^2 = 4 divides 8, 1 divides 6 and 1 divides 12.",
  "Forgetting to check the pairs that include the new element L.")
