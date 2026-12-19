"""AIME 1986: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problem 4 is missing from our source and stays as a link."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1986-Q"

q(A + "1", "Find the sum of the solutions of x^(1/4) = 12/(7 - x^(1/4)).",
  "337",
  "Let t be the fourth root of x.",
  ["t(7 - t) = 12 gives t^2 - 7t + 12 = 0, so t = 3 or 4.", "x = 3^4 = 81 or 4^4 = 256.", "Sum 337."],
  "t = 3: 12/(7 - 3) = 3.",
  "Adding the t values (7) instead of the x values.")

q(A + "2", "Evaluate (sqrt 5 + sqrt 6 + sqrt 7)(sqrt 5 + sqrt 6 - sqrt 7)(sqrt 5 - sqrt 6 + sqrt 7)(-sqrt 5 + sqrt 6 + sqrt 7).",
  "104",
  "Pair the factors to use the difference of squares.",
  ["First pair: (sqrt 5 + sqrt 6)^2 - 7 = 4 + 2 sqrt 30.", "Second pair: 7 - (sqrt 5 - sqrt 6)^2 = 2 sqrt 30 - 4.", "Product: 120 - 16 = 104."],
  "This is 16 times the squared area of a triangle with sides sqrt 5, sqrt 6, sqrt 7, a whole number as expected.",
  "Expanding all four brackets at once.")

q(A + "3", "tan x + tan y = 25 and cot x + cot y = 30. Find tan(x + y).",
  "150",
  "cot x + cot y = (tan x + tan y)/(tan x tan y).",
  ["So tan x tan y = 25/30 = 5/6.", "tan(x + y) = 25/(1 - 5/6) = 150."],
  "The product 5/6 is less than 1, so the formula's denominator is positive.",
  "Using cot(x + y) by mistake.")

q(A + "5", "What is the largest positive integer n for which n + 10 divides n^3 + 100?",
  "890",
  "Replace n by -10 to find the remainder.",
  ["n^3 + 100 leaves remainder (-10)^3 + 100 = -900 when divided by n + 10.", "So n + 10 must divide 900; the largest choice is n + 10 = 900.", "n = 890."],
  "890 + 10 = 900, and 890^3 + 100 = 704,969,100 = 900 x 783,299.",
  "Stopping at a small divisor like 90.")

q(A + "6", "Pages 1 to n of a book were added, but one page number was added twice, giving 1986. Which page was doubled?",
  "33",
  "The true sum n(n + 1)/2 must be just below 1986.",
  ["n = 62 gives 1953; n = 63 gives 2016, too big.", "The extra is 1986 - 1953 = 33."],
  "33 is between 1 and 62, so it is a real page.",
  "Picking n = 63 and getting a negative difference.")

q(A + "7", "The increasing list 1, 3, 4, 9, 10, 12, 13, ... contains all sums of distinct powers of 3. Find its 100th term.",
  "981",
  "Write the position in binary and read those digits in base 3.",
  ["Each term matches a choice of which powers of 3 to use, just like binary digits.", "100 in binary is 1100100.", "Read in base 3: 729 + 243 + 9 = 981."],
  "The 4th term: 4 = 100 in binary gives 9, matching the list.",
  "Converting 100 straight into base 3.")

q(A + "8", "S is the sum of the base 10 logs of all proper divisors of 1,000,000 (all divisors except the number itself). Find the integer nearest S.",
  "141",
  "Divisors pair up to multiply to 10^6.",
  ["10^6 = 2^6 5^6 has 49 divisors, whose product is (10^6)^(49/2).", "The log sum over all divisors is 6 x 49/2 = 147.", "Removing log 10^6 = 6 leaves 141."],
  "The answer happens to be a whole number.",
  "Also removing the divisor 1, whose log is 0 anyway.")

q(A + "9", "Triangle ABC has sides 425, 450 and 510. Through an interior point P, segments parallel to the sides are drawn, all of the same length d. Find d.",
  "306",
  "Each parallel segment cuts a scaled copy, and the scales add up nicely.",
  ["A segment of length d parallel to a side of length a is a fraction d/a of that side; the three fractions satisfy d/a + d/b + d/c = 2.", "1/425 + 1/450 + 1/510 = 1/153.", "d = 2 x 153 = 306."],
  "For an equilateral triangle of side a this gives d = 2a/3, which is right.",
  "Using d/a + d/b + d/c = 1.")

q(A + "10", "Someone picks a three-digit number abc, forms acb, bca, bac, cab, cba, and adds those five to get N = 3194. Find abc.",
  "358",
  "Adding abc to N gives all six arrangements, which total 222(a + b + c).",
  ["3194 + abc = 222S, where S = a + b + c.", "abc between 100 and 999 means S is 15, 16, 17 or 18, giving abc = 136, 358, 580 or 802.", "Only 358 has digit sum 16 matching S."],
  "358 + 3194 = 3552 = 222 x 16.",
  "Dividing 3194 by 222 directly.")

q(A + "11", "1 - x + x^2 - ... + x^16 - x^17 is rewritten in powers of y = x + 1. Find the coefficient of y^2.",
  "816",
  "The polynomial is (1 - x^18)/(1 + x).",
  ["With x = y - 1 this is (1 - (y - 1)^18)/y.", "The y^2 coefficient comes from the y^3 term of -(y - 1)^18, which is -C(18, 3)(-1)^15 = C(18, 3).", "C(18, 3) = 816."],
  "The same method gives the y^0 term 18, matching the value at x = -1.",
  "Forgetting the alternating sign and getting -816.")

q(A + "12", "S is a set of positive integers at most 15, and no two disjoint subsets of S have equal sums. What is the largest possible sum of S?",
  "61",
  "Limit the size of S, then build it from the top.",
  ["Six elements are too many: the subsets of size 1 to 4 number 56, but their sums lie between 1 and 54, so two share a sum (and removing common elements makes them disjoint).", "Choosing large numbers greedily: 15, 14, 13 work; 12 fails (12 + 15 = 13 + 14), 11 works; 10 and 9 fail; 8 works.", "{8, 11, 13, 14, 15} sums to 61, and a computer search shows no allowed set does better."],
  "All 32 subset sums of {8, 11, 13, 14, 15} are different.",
  "Taking the six largest numbers without checking for equal sums.")

q(A + "13", "How many sequences of 15 coin tosses contain exactly 2 HH, 3 HT, 4 TH and 5 TT pairs?",
  "560",
  "Think of the sequence as alternating runs of tails and heads.",
  ["TH is one more than HT, so the sequence starts with T and ends with H: 4 runs of T and 4 runs of H.", "Tails: 5 TT pairs + 4 runs = 9 tails; heads: 2 + 4 = 6 heads.", "Split 9 tails into 4 nonempty runs: C(8, 3) = 56; 6 heads into 4: C(5, 3) = 10. Total 560."],
  "The 15 tosses give 14 pairs, and 2 + 3 + 4 + 5 = 14.",
  "Forgetting that the order of runs is forced.")

q(A + "14", "The shortest distances from a space diagonal of a box to the three edges it does not meet are 2 sqrt 5, 30/sqrt 13 and 15/sqrt 10. Find the volume.",
  "750",
  "For a box a by b by c, the distance from the diagonal to an edge parallel to c is ab/sqrt(a^2 + b^2).",
  ["So ab/sqrt(a^2 + b^2) = 2 sqrt 5, bc/sqrt(b^2 + c^2) = 30/sqrt 13, ca/sqrt(c^2 + a^2) = 15/sqrt 10.", "Squaring and inverting gives 1/a^2 + 1/b^2 = 1/20, 1/b^2 + 1/c^2 = 13/900, 1/c^2 + 1/a^2 = 10/225, so a = 5, b = 10, c = 15.", "Volume 5 x 10 x 15 = 750."],
  "a = 5, b = 10: 50/sqrt 125 = 2 sqrt 5.",
  "Using the face diagonal instead of the distance formula.")

q(A + "15", "Right triangle ABC has its right angle at C and hypotenuse AB = 60. The medians from A and B lie on y = x + 3 and y = 2x + 4. Find the area.",
  "400",
  "Put the centroid at the origin: the medians meet at (-1, 2).",
  ["Then A = (a, a) and B = (b, 2b) (relative to the centroid), and C = -A - B.", "The right angle at C gives (2A + B).(A + 2B) = 0, i.e. 4a^2 + 15ab + 10b^2 = 0. AB = 60 gives 2a^2 - 6ab + 5b^2 = 3600.", "Combining: -13.5ab = 3600, so ab = -800/3. Area = 3 x area(GAB) = (3/2)|ab| = 400."],
  "The answer does not depend on where the centroid is, only the median slopes and AB.",
  "Forgetting the triangle is 3 times the area of triangle GAB.")
