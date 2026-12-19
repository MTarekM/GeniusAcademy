"""USAMO 1980-1983: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1980-P2", "Find the largest possible number of three-term arithmetic progressions among n distinct real numbers listed in increasing order.",
  "floor((n - 1)^2/4)",
  "Count progressions by their middle term.",
  ["If the middle term is the j-th number, the first term is one of the j - 1 smaller numbers and then the third term is fixed; it must also be one of the n - j larger numbers.", "So at most min(j - 1, n - j) progressions have the j-th number in the middle.", "Adding over j gives floor((n - 1)^2/4), and the list 1, 2, ..., n reaches it."],
  "A computer count for 1, 2, ..., n gives 1, 2, 4, 6, 9, 12, 16 for n = 3 to 9.",
  "Counting each progression twice, once from each end.")

q(A + "1980-P3", "A + B + C is a whole multiple of pi, and x sin A + y sin B + z sin C = x^2 sin 2A + y^2 sin 2B + z^2 sin 2C = 0. Show x^n sin nA + y^n sin nB + z^n sin nC = 0 for every positive integer n.",
  "Proof: the three numbers x e^(iA), y e^(iB), z e^(iC) are roots of a real cubic",
  "Turn sines into imaginary parts of complex numbers.",
  ["Let u = x e^(iA), v = y e^(iB), w = z e^(iC). The conditions say u + v + w and u^2 + v^2 + w^2 are real.", "Then uv + vw + wu = ((u + v + w)^2 - (u^2 + v^2 + w^2))/2 is real, and uvw = xyz e^(i(A+B+C)) is real because A + B + C is a multiple of pi.", "So u, v, w are roots of a cubic with real coefficients, and by Newton's sums every u^n + v^n + w^n is real: its imaginary part, x^n sin nA + y^n sin nB + z^n sin nC, is 0."],
  "With A = B = pi/2, C = 0 and x = 1, y = -1: both conditions hold and sin 2A = sin 2B = 0, and indeed x^n sin(n pi/2) + y^n sin(n pi/2) = (1 + (-1)^n) sin(n pi/2) = 0 for all n.",
  "Trying to expand sin nA by multiple-angle formulas.")

q(A + "1980-P5", "For 0 <= x, y, z <= 1, show x/(y + z + 1) + y/(z + x + 1) + z/(x + y + 1) <= 1 - (1 - x)(1 - y)(1 - z).",
  "Proof: bound every denominator by the one with the largest variable left out",
  "Let x be the largest; then every denominator is at least y + z + 1.",
  ["With x the largest, each denominator is >= y + z + 1, so the left side is at most (x + y + z)/(y + z + 1) = 1 - (1 - x)/(y + z + 1).", "So it is enough that (1 - x)(1 - y)(1 - z) <= (1 - x)/(1 + y + z), i.e. (1 - y)(1 - z)(1 + y + z) <= 1 (when x < 1; x = 1 is immediate).", "(1 - y)(1 - z)(1 + y + z) <= (1 - y)(1 + y)(1 - z)(1 + z) = (1 - y^2)(1 - z^2) <= 1."],
  "A million random triples never break the inequality (largest left-minus-right is negative).",
  "Bounding each fraction separately by its own variable, which is too weak.")

q(A + "1982-P1", "At a party of 1982 people, in any group of four someone knows the other three. What is the smallest possible number of people who know everyone?",
  "1979",
  "Show at most 3 people can fail to know everyone, and find an example with 3.",
  ["Suppose A and B do not know each other. Any two others C, D must know each other, otherwise in the group A, B, C, D nobody knows the other three.", "So anyone else who fails to know everyone is a stranger to A or B. Two such people C, D would again spoil the group A, B, C, D. So at most 3 people (A, B and one more) fail to know everyone.", "Example: three people who are pairwise strangers and know everyone else; every group of four still has someone who knows the rest. So the minimum is 1982 - 3 = 1979."],
  "In the example, a group made of the three strangers plus one other person works because that person knows all three.",
  "Assuming 'knowing' is not mutual; here it is.")

q(A + "1982-P4", "Prove there is a positive integer k such that k 2^n + 1 is composite for every positive integer n.",
  "Proof: k = 78557 works, using the primes 3, 5, 7, 13, 19, 37, 73",
  "Choose k so that for every n one of a fixed set of small primes divides k 2^n + 1.",
  ["Powers of 2 repeat their remainders mod 3, 5, 7, 13, 19, 37, 73 with periods 2, 4, 3, 12, 18, 36, 9, all dividing 36.", "k = 78557 is chosen so that for each n mod 36 one of these primes divides k 2^n + 1 (a 'covering' of all remainders).", "Since k 2^n + 1 is bigger than 73, it has a smaller prime factor and is composite for every n."],
  "A computer check for n = 0 to 199 finds one of the seven primes dividing 78557 x 2^n + 1 every time.",
  "Using a single prime, which can only cover some n.")

q(A + "1983-P1", "Six points A to F are placed at random on a circle. Find the probability that triangles ABC and DEF do not meet.",
  "3/10",
  "The triangles are apart exactly when A, B, C are next to each other around the circle.",
  ["Two triangles on a circle are disjoint exactly when their corners do not alternate, i.e. A, B, C come consecutively.", "Fix A's place; the other 5 points can be in 5! = 120 orders. For a block of three including A, A can be first, middle or last (3 ways), B and C order 2 ways, D, E, F order 6 ways: 36 orders.", "Probability = 36/120 = 3/10."],
  "A simulation with a million random sets gives 0.2992.",
  "Counting only the case where A is first in the block.")

q(A + "1983-P2", "Prove that x^5 + ax^4 + bx^3 + cx^2 + dx + e = 0 cannot have all real roots if 2a^2 < 5b.",
  "Proof: real roots force 2a^2 >= 5b",
  "Write the sum of squared differences of the roots with a and b.",
  ["If the roots are r_1, ..., r_5 then sum r_i = -a and sum over pairs r_i r_j = b, so sum r_i^2 = a^2 - 2b.", "The sum over all pairs of (r_i - r_j)^2 equals 4 sum r_i^2 - 2 sum r_i r_j = 4a^2 - 10b.", "For real roots this is >= 0, so 2a^2 >= 5b. If 2a^2 < 5b, some root is not real."],
  "x^5 with all roots 0 gives a = b = 0 and equality 0 = 0.",
  "Using only sum r_i^2 >= 0, which gives a^2 >= 2b, a weaker condition.")

q(A + "1983-P5", "Prove that an open interval of length 1/n contains at most (n + 1)/2 fractions p/q in lowest terms with 1 <= q <= n.",
  "Proof: group denominators into chains m, 2m, 4m, ... with m odd",
  "Two different fractions whose denominators divide one another are at least 1/n apart.",
  ["If q divides q' (both <= n), then a/q - b/q' = (a q'/q - b)/q' has a non-zero whole number on top, so the gap is at least 1/q' >= 1/n.", "The interval is open with length 1/n, so it holds at most one fraction from each chain m, 2m, 4m, ... (m odd), since any two denominators in a chain divide one another.", "There are as many chains as odd numbers m <= n, which is at most (n + 1)/2."],
  "n = 4: in (0.3, 0.55) the fractions are 1/3 and 1/2: 2 <= 2.5.",
  "Forgetting fractions with the same denominator, which are also 1/q apart.")
