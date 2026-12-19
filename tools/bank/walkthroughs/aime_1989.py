"""AIME 1989: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 3, 6, 10, 12, 14, 15 are missing from our source and stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1989-Q"

q(A + "1", "Compute sqrt(31 x 30 x 29 x 28 + 1).",
  "869",
  "Pair the outer and inner factors: 31 x 28 = 868 and 30 x 29 = 870.",
  ["The product is (869 - 1)(869 + 1) = 869^2 - 1.", "Adding 1 gives 869^2, so the square root is 869."],
  "In general n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n + 1)^2; with n = 28 that is 869.",
  "Multiplying out the big product by hand.")

q(A + "2", "Ten points are on a circle. How many convex polygons with at least 3 sides use some of them as vertices?",
  "968",
  "Any set of 3 or more points on a circle forms exactly one convex polygon.",
  ["All subsets: 2^10 = 1024.", "Remove sets of size 0, 1, 2: 1 + 10 + 45 = 56.", "1024 - 56 = 968."],
  "Triangles alone: C(10, 3) = 120, a small part of 968.",
  "Counting only triangles and quadrilaterals.")

q(A + "4", "a < b < c < d < e are consecutive positive integers, b + c + d is a perfect square and a + b + c + d + e is a perfect cube. Find the smallest c.",
  "675",
  "b + c + d = 3c and the total is 5c.",
  ["Write c = 3^a 5^b (other primes would only make c bigger).", "3c a square: a odd, b even. 5c a cube: a a multiple of 3, b + 1 a multiple of 3.", "Smallest: a = 3, b = 2: c = 27 x 25 = 675."],
  "3c = 2025 = 45^2 and 5c = 3375 = 15^3.",
  "Forgetting that c itself can carry factors of 3 and 5.")

q(A + "5", "A biased coin flipped 5 times is as likely to show exactly one head as exactly two (and that chance is not 0). The chance of exactly 3 heads is i/j in lowest terms. Find i + j.",
  "283",
  "Set the two binomial probabilities equal.",
  ["5 p q^4 = 10 p^2 q^3 gives q = 2p, so p = 1/3.", "P(3 heads) = 10 (1/3)^3 (2/3)^2 = 40/243.", "i + j = 283."],
  "P(1 head) = 5 x (1/3)(16/81) = 80/243 = P(2 heads).",
  "Assuming the coin is fair.")

q(A + "7", "Adding k to 36, 300 and 596 gives the squares of three consecutive terms of an arithmetic sequence. Find k.",
  "925",
  "Call the terms a - d, a, a + d and subtract the squares.",
  ["a^2 - (a - d)^2 = 2ad - d^2 = 264 and (a + d)^2 - a^2 = 2ad + d^2 = 296.", "So d^2 = 16 and 2ad = 280: d = 4, a = 35.", "k = 35^2 - 300 = 925."],
  "961 = 31^2, 1225 = 35^2, 1521 = 39^2.",
  "Assuming the numbers 36, 300, 596 themselves form an arithmetic sequence.")

q(A + "8", "Seven numbers x_1..x_7 satisfy sum (i^2) x_i = 1, sum ((i+1)^2) x_i = 12, sum ((i+2)^2) x_i = 123. Find sum ((i+3)^2) x_i.",
  "334",
  "Let f(n) = sum of (i + n - 1)^2 x_i. It is a quadratic in n.",
  ["f(1) = 1, f(2) = 12, f(3) = 123.", "A quadratic has constant second differences: 11 and 111 differ by 100.", "f(4) = 123 + 211 = 334."],
  "Differences 11, 111, 211 go up by 100 each time.",
  "Trying to solve for all seven unknowns.")

q(A + "9", "133^5 + 110^5 + 84^5 + 27^5 = n^5 for a positive integer n. Find n.",
  "144",
  "Use the last digit, a remainder test and a size estimate.",
  ["Fifth powers keep their last digit, so n ends in 3 + 0 + 4 + 7 = 14, i.e. 4.", "Modulo 3 the sum is 1 + 2 + 0 + 0 = 0, so n is a multiple of 3.", "The sum is about 1.49 times 133^5, and 1.49^(1/5) is about 1.083, so n is about 144. The only number near there ending in 4 and divisible by 3 is 144."],
  "The fifth root of the sum is exactly 144.",
  "Guessing 134 from the largest term.")

q(A + "11", "121 integers between 1 and 1000 (repeats allowed) have a unique mode. D is the mode minus the mean. Find the largest possible floor(D).",
  "947",
  "Make the mode 1000 and every other number as small as possible.",
  ["If 1000 appears n times, the others may each appear at most n - 1 times, so they are 1, 1, ..., 2, 2, ... with n - 1 copies of each.", "Trying each n, n = 4 is best: 1 to 39 three times each (sum 2340) plus four 1000s.", "Mean = 6340/121, about 52.4, so D is about 947.6 and floor(D) = 947."],
  "A computer search over n confirms 947.",
  "Using only two copies of the mode, which forces too many different small numbers.")

q(A + "13", "S is a subset of {1, ..., 1989} with no two members differing by 4 or 7. What is the largest size of S?",
  "905",
  "Look at blocks of 11 consecutive numbers (4 + 7 = 11).",
  ["Any 11 consecutive numbers hold at most 5 members of S (checked by listing).", "Residues {1, 4, 6, 7, 9} modulo 11 work everywhere: no two differ by 4 or 7 modulo 11.", "1989 = 180 x 11 + 9, and the last 9 numbers still contain all five residues: 180 x 5 + 5 = 905."],
  "A computer count of the residue pattern gives 905.",
  "Assuming the answer is about half, 995.")
