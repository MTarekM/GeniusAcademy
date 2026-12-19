"""USAMO 1977-1979: our own restatements and step-by-step solutions (checked against reference solutions; numbers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-USAMO-"

q(A + "1977-P1", "Find all pairs of positive integers (m, n) such that 1 + x^n + x^(2n) + ... + x^(mn) is divisible by 1 + x + x^2 + ... + x^m.",
  "Exactly the pairs with gcd(n, m + 1) = 1",
  "Check the roots of the divisor: the (m + 1)-th roots of unity other than 1.",
  ["1 + x + ... + x^m = (x^(m+1) - 1)/(x - 1) has the m roots w with w^(m+1) = 1, w not 1, each once.", "If w^n is not 1, then 1 + w^n + ... + w^(mn) = (w^(n(m+1)) - 1)/(w^n - 1) = 0. If gcd(n, m + 1) = 1 this holds for every such w, so the division works.", "If d = gcd(n, m + 1) > 1, a root w of order d has w^n = 1, and the sum is m + 1, not 0: no division."],
  "A computer check of all m, n up to 8 agrees with the gcd rule.",
  "Forgetting that the divisor has no repeated roots, which is why checking roots is enough.")

q(A + "1977-P3", "a and b are two roots of x^4 + x^3 - 1 = 0. Prove that ab is a root of x^6 + x^4 + x^3 - x^2 - 1 = 0.",
  "Proof: split the quartic into two quadratic factors and eliminate",
  "Write x^4 + x^3 - 1 = (x^2 - sx + p)(x^2 + (1 + s)x + q) with s = a + b, p = ab.",
  ["Matching coefficients: p + q - s - s^2 = 0, p(1 + s) - sq = 0 and pq = -1.", "Using q = -1/p, the second gives s = -p^2/(p^2 + 1), and the first says p - 1/p = s(1 + s) = -p^2/(p^2 + 1)^2.", "Clearing denominators: (p^2 - 1)(p^2 + 1)^2 + p^3 = 0, which expands to p^6 + p^4 + p^3 - p^2 - 1 = 0."],
  "For all 6 pairs of roots found numerically, the sextic at ab is below 10^(-13).",
  "Trying to find the roots of the quartic explicitly.")

q(A + "1977-P4", "In a skew (non-flat) quadrilateral ABCD, prove that opposite sides are equal (AB = CD, BC = DA) exactly when the line joining the midpoints of the diagonals is perpendicular to both diagonals.",
  "Proof: a vector identity links each dot product to the side lengths",
  "Use position vectors a, b, c, d and the midpoints M of AC, N of BD.",
  ["MN = (b + d - a - c)/2. Expanding gives 4 MN.(c - a) = AB^2 - BC^2 - CD^2 + DA^2.", "In the same way, 4 MN.(d - b) = AB^2 + BC^2 - CD^2 - DA^2 (up to sign).", "Both dot products are 0 exactly when both sums are 0, i.e. AB^2 = CD^2 and BC^2 = DA^2. (M and N differ, since equal midpoints would make a flat parallelogram.)"],
  "A tetrahedron with opposite edges equal, such as corners of a box at (0,0,0), (1,1,0), (1,0,1), (0,1,1), has this property.",
  "Doing it only for one diagonal; the converse needs both.")

q(A + "1977-P5", "a, b, c, d, e lie in [p, q] with p > 0. Prove (a + b + c + d + e)(1/a + 1/b + 1/c + 1/d + 1/e) <= 25 + 6(sqrt(p/q) - sqrt(q/p))^2 and find when equality holds.",
  "Proof; equality when two numbers equal one end and three the other (or p = q)",
  "The expression is largest when every number is at an end.",
  ["With the others fixed, the expression is of the form Ka + L/a + const, which is convex in a, so it is largest at a = p or a = q. The same for each number.", "With k numbers at p and 5 - k at q the value is 25 + k(5 - k)(p/q + q/p - 2) = 25 + k(5 - k)(sqrt(p/q) - sqrt(q/p))^2.", "k(5 - k) is at most 6 (at k = 2 or 3), giving the bound and the equality cases."],
  "p = 1, q = 4, numbers 1, 1, 4, 4, 4: 14 x 2.75 = 38.5, and 25 + 6 x (1/2 - 2)^2 = 38.5.",
  "Putting all the numbers at one end, which gives only 25.")

q(A + "1978-P1", "Real numbers a, b, c, d, e have sum 8 and sum of squares 16. Find the largest possible e.",
  "16/5",
  "Compare the sum and the sum of squares of a, b, c, d.",
  ["a + b + c + d = 8 - e and a^2 + b^2 + c^2 + d^2 = 16 - e^2.", "By Cauchy-Schwarz (or QM-AM), (8 - e)^2 <= 4(16 - e^2), i.e. 5e^2 - 16e <= 0.", "So e <= 16/5, reached with a = b = c = d = 6/5."],
  "4 x 6/5 + 16/5 = 8 and 4 x 36/25 + 256/25 = 400/25 = 16.",
  "Setting a = b = c = d = 0, which breaks the first condition.")

q(A + "1978-P3", "n is good if n = a_1 + ... + a_k with positive integers whose reciprocals add to 1. Given that 33 to 73 are good, prove every n >= 33 is good.",
  "Proof: from good n we get good 2n + 8 and 2n + 9",
  "Double every part and add parts whose reciprocals fill the missing half.",
  ["If n = a_1 + ... + a_k is good, then 2a_1 + ... + 2a_k + 4 + 4 = 2n + 8 works: 1/2 + 1/4 + 1/4 = 1.", "Likewise 2a_1 + ... + 2a_k + 3 + 6 = 2n + 9 works: 1/2 + 1/3 + 1/6 = 1.", "For m >= 74, m = 2n + 8 (m even) or 2n + 9 (m odd) with 33 <= n < m, so strong induction covers every m."],
  "74 = 2 x 33 + 8 and 75 = 2 x 33 + 9, the first two new cases.",
  "Only proving even numbers, forgetting the 3 + 6 trick for odd ones.")

q(A + "1978-P5", "Nine mathematicians: among any three, at least two share a language, and each speaks at most three languages. Prove some language is spoken by at least three of them.",
  "Proof: otherwise we find three who share nothing",
  "If every language has at most two speakers, each person can talk with at most 3 others.",
  ["Suppose no language has three speakers. Then each person shares a language with at most 3 others.", "Pick A: at least 8 - 3 = 5 people cannot talk with A. Pick B among them: B talks with at most 3 people, so among the other 4 of those 5 there is C who cannot talk with B.", "Then no two of A, B, C share a language, which breaks the rule."],
  "With 9 people the counting leaves 5 strangers of A, enough to find B and C; this is why the problem needs nine people.",
  "Assuming people who share a language with A share one with each other.")

q(A + "1979-P1", "Find all non-negative integer solutions of n_1^4 + n_2^4 + ... + n_14^4 = 1599.",
  "None",
  "Fourth powers leave remainder 0 or 1 on division by 16.",
  ["Even numbers have fourth powers divisible by 16; odd numbers have fourth powers 1 more than a multiple of 16.", "So the sum of 14 fourth powers leaves a remainder equal to the number of odd terms, at most 14.", "1599 = 16 x 99 + 15 leaves remainder 15, so no solution exists."],
  "3^4 = 81 = 5 x 16 + 1 and 2^4 = 16, as claimed.",
  "Using remainders mod 10 or mod 5, which do not rule it out.")

q(A + "1979-P3", "From a list of positive integers, three values a, b, c are picked independently and uniformly at random. Show that the probability that a + b + c is divisible by 3 is at least 1/4.",
  "Proof: write the probability with the fractions x, y, z of terms in each remainder class",
  "Let x, y, z be the fractions of the list leaving remainder 0, 1, 2 (x + y + z = 1).",
  ["a + b + c is a multiple of 3 when all three remainders are equal or all different: P = x^3 + y^3 + z^3 + 6xyz.", "Algebra gives P = 1/3 - (1/3)(1 - 3x)(1 - 3y)(1 - 3z). The three numbers u = 1 - 3x etc. add to 0 and are at most 1.", "Their product is largest with one positive u <= 1 and two equal negatives: at most u^3/4 <= 1/4. So P >= 1/3 - 1/12 = 1/4, with equality at x = y = 1/2, z = 0."],
  "The list 3, 1 gives P = 1/8 + 1/8 + 0 + 0 = 1/4 exactly.",
  "Forgetting the 6xyz term (all remainders different).")

q(A + "1979-P4", "P lies inside the angle between rays OA and OB. Find Q on OA and R on OB, on a line through P, making 1/PQ + 1/PR as large as possible.",
  "Take the line through P perpendicular to OP",
  "The law of sines turns the sum into a multiple of sin of one angle.",
  ["Let the angles AOP and POB be a and b, and let the line make angle t with OP at P.", "The law of sines in triangles OPQ and OPR gives 1/PQ = sin(a + t)/(OP sin a) and 1/PR = sin(t - b)/(OP sin b).", "Adding, the cos t parts cancel: the sum is sin t (cot a + cot b)/OP, largest at t = 90 degrees."],
  "For a = b = 45 degrees and OP = 1, the perpendicular line gives PQ = PR = 1 and sum 2 = sin 90 x (1 + 1)/1.",
  "Taking P as the midpoint of QR, which is a different optimum.")
