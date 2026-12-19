"""USAMO 1992-1994: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1992-P1", "Find the digit sum of 9 x 99 x 9999 x ... x (10^(2^n) - 1), where each factor has twice as many digits as the one before.",
  "9 x 2^n",
  "Multiplying by 10^k - 1 writes P - 1 followed by the k-digit 'complement' of P - 1.",
  ["Let P be the product before the last factor 10^k - 1, with k = 2^n. P has fewer than k digits and ends in 9.", "P(10^k - 1) = (P - 1) 10^k + (10^k - P), and 10^k - P = (10^k - 1) - (P - 1): its k digits are 9 minus the digits of P - 1 (padded with zeros).", "So the digits of P - 1 and of 10^k - P together add to 9k = 9 x 2^n."],
  "Computer check: n = 0 to 5 give 9, 18, 36, 72, 144, 288.",
  "Assuming the digit sum of a product is the product of digit sums.")

q(A + "1992-P2", "Prove that 1/(cos 0 cos 1) + 1/(cos 1 cos 2) + ... + 1/(cos 88 cos 89) = cos 1/sin^2 1 (angles in degrees).",
  "Proof: each term is a difference of tangents",
  "tan(k + 1) - tan k = sin 1/(cos k cos(k + 1)).",
  ["sin((k + 1) - k) = sin(k + 1) cos k - cos(k + 1) sin k; dividing by cos k cos(k + 1) gives tan(k + 1) - tan k = sin 1/(cos k cos(k + 1)).", "So the sum equals (tan 89 - tan 0)/sin 1, since the middle terms cancel.", "tan 89 = cot 1 = cos 1/sin 1, giving cos 1/sin^2 1."],
  "Numerically both sides are 3282.64.",
  "Using tan(k + 1) - tan k without the factor sin 1.")

q(A + "1992-P3", "A = {a_1 < a_2 < ... < a_11} are positive integers, and every n from 1 to 1500 is the sum of some subset of A. What is the smallest possible a_10?",
  "248",
  "Each a_k can be at most 1 more than the sum of the smaller ones.",
  ["Let s_k = a_1 + ... + a_k. To reach s_(k-1) + 1 we need a_k <= s_(k-1) + 1, so s_k <= 2^k - 1; in particular s_8 <= 255.", "s_11 >= 1500 and a_11 <= s_10 + 1 give s_10 >= 750. Also s_9 = s_8 + a_9 <= 255 + (a_10 - 1), so 750 <= s_10 <= 254 + 2a_10 and a_10 >= 248.", "1, 2, 4, 8, 16, 32, 64, 128, 247, 248, 750 reaches every number up to 1500, so 248 is possible."],
  "In that example s_8 = 255, s_9 = 502, s_10 = 750, s_11 = 1500, and each term is at most 1 more than the sum before it.",
  "Stopping at 750 - 511 = 239 without using a_9 < a_10.")

q(A + "1993-P1", "For n >= 2, positive a and b satisfy a^n = a + 1 and b^(2n) = b + 3a. Which is larger?",
  "a",
  "Assume b >= a and compare b^(2n) - b with a^(2n) - a.",
  ["a^n = a + 1 > 1 forces a > 1, and a^(2n) = (a + 1)^2.", "If b >= a > 1, then since x^(2n) - x increases for x > 1, 3a = b^(2n) - b >= a^(2n) - a = a^2 + a + 1.", "That says (a - 1)^2 <= 0, impossible since a > 1. So b < a (also clear if b <= 1)."],
  "n = 2: a = 1.6180 and b = 1.5935.",
  "Trying to solve for a and b exactly.")

q(A + "1993-P4", "a and b are odd. f_1 = a, f_2 = b, and f_n is the largest odd divisor of f_(n-1) + f_(n-2). Show f_n is eventually constant and find the value.",
  "gcd(a, b)",
  "The larger of two neighbouring terms never grows and the gcd never changes.",
  ["All terms are odd. If f_(n-1) and f_n differ, f_(n+1) <= (f_(n-1) + f_n)/2 < the larger of the two, so the maximum of a neighbouring pair keeps dropping until two neighbours are equal; from then on the sequence is constant.", "gcd(f_n, f_(n+1)) = gcd(f_(n-1), f_n): f_(n+1) is f_(n-1) + f_n divided by a power of 2, and the gcd is odd.", "So the constant c satisfies c = gcd(c, c) = gcd(a, b)."],
  "Computer check: for all odd a, b below 60 the sequence settles at gcd(a, b).",
  "Thinking the terms decrease every step; they can go up, but the pair maximum cannot.")

q(A + "1994-P1", "k_1 < k_2 < ... are positive integers with no two consecutive, and s_m = k_1 + ... + k_m. Prove every interval [s_n, s_(n+1)) contains a perfect square.",
  "Proof: show the interval is longer than the gap to the next square",
  "It is enough that k_(n+1) >= 2 sqrt(s_n) + 1.",
  ["If m^2 <= s_n < (m + 1)^2, the next square is at most s_n + 2 sqrt(s_n) + 1, so k_(n+1) >= 2 sqrt(s_n) + 1 is enough (if s_n is a square we are done at once).", "No two k's are consecutive, so k_i <= k_(n+1) - 2(n + 1 - i) and s_n <= n k_(n+1) - n(n + 1), with k = k_(n+1).", "Then (k - 1)^2 - 4s_n >= k^2 - 2k + 1 - 4nk + 4n^2 + 4n = (k - 2n - 1)^2 >= 0, so 2 sqrt(s_n) + 1 <= k."],
  "k = 1, 3, 5, ...: s_n = n^2, and every interval [n^2, (n + 1)^2) starts with a square.",
  "Forgetting the interval is half-open, which is why the strict inequality matters.")

q(A + "1994-P4", "Positive a_1, a_2, ... satisfy a_1 + ... + a_n >= sqrt n for every n. Prove a_1^2 + ... + a_n^2 > (1 + 1/2 + ... + 1/n)/4.",
  "Proof: compare with b_j = sqrt j - sqrt(j - 1)",
  "The b_j have partial sums exactly sqrt n and decrease, so the a's beat them.",
  ["b_j = sqrt j - sqrt(j - 1) is decreasing and b_1 + ... + b_n = sqrt n <= a_1 + ... + a_n for every n.", "By summation by parts (Abel), sum a_j b_j >= sum b_j^2. With Cauchy-Schwarz, sum a_j^2 >= (sum a_j b_j)^2/sum b_j^2 >= sum b_j^2.", "b_j = 1/(sqrt j + sqrt(j - 1)) > 1/(2 sqrt j), so b_j^2 > 1/(4j), and the result follows."],
  "a_j = b_j itself: the sum of squares for n = 2 is 1 + 0.1716 = 1.1716 > 0.375.",
  "Using only a_n >= something term by term, which the condition does not give.")
