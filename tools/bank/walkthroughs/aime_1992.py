"""AIME 1992: our own restatements and step-by-step solutions (answers match the official key and were checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1992-Q"

q(A + "1", "Find the sum of all positive rationals less than 10 that have denominator 30 in lowest terms.",
  "400",
  "They are k/30 with k < 300 and k sharing no factor with 30.",
  ["k and 300 - k are both allowed or both not, and each such pair adds to 300/30 = 10.", "In each block of 30 there are phi(30) = 8 allowed k, so 80 in all, making 40 pairs.", "Total 40 x 10 = 400."],
  "A direct sum of the fractions by computer gives 400.",
  "Including fractions like 15/30 that reduce.")

q(A + "2", "A positive integer is ascending if it has at least two digits and each digit is less than every digit to its right. How many ascending integers are there?",
  "502",
  "An ascending number is just a set of digits written in order.",
  ["0 can never be used (it would have to come first). So choose a subset of {1, ..., 9}.", "Subsets with at least 2 elements: 2^9 - 1 - 9 = 502."],
  "Example: {2, 5, 7} gives 257.",
  "Counting single digits as ascending.")

q(A + "3", "A player's win ratio is exactly 0.500. She then wins 3 of 4 matches and her ratio is above 0.503. What is the most matches she could have won before?",
  "164",
  "With w wins before, she had played 2w matches.",
  ["New ratio (w + 3)/(2w + 4) > 0.503.", "1000w + 3000 > 1006w + 2012 gives 6w < 988, so w < 164.67.", "Largest w = 164."],
  "167/332 is about 0.50301, just above 0.503.",
  "Rounding 164.67 up to 165.")

q(A + "4", "In which row of Pascal's triangle are there three consecutive entries in the ratio 3 : 4 : 5?",
  "62",
  "Ratios of neighbouring entries: C(n, k+1)/C(n, k) = (n - k)/(k + 1).",
  ["C(n, k) : C(n, k + 1) = 3 : 4 gives 7k = 3n - 4.", "C(n, k + 1) : C(n, k + 2) = 4 : 5 gives 9k = 4n - 14.", "Solving: k = 26, n = 62."],
  "C(62, 26), C(62, 27), C(62, 28) are in the ratio 3 : 4 : 5 (checked by computer).",
  "Flipping a ratio and getting a negative n.")

q(A + "5", "S is all rationals 0 < r < 1 with repeating decimal 0.abcabc... (digits not necessarily different). Written in lowest terms, how many different numerators appear?",
  "660",
  "Each r is k/999 for k = 1 to 998, and 999 = 3^3 x 37.",
  ["Every number below 999 sharing no factor with 999 appears as a numerator (k/999 itself): phi(999) = 648.", "Multiples of 3 can still be numerators over the denominator 37 if they are below 37: 3, 6, ..., 36, which is 12 more.", "Multiples of 37 would need a denominator from 27 or less, too small. Total 648 + 12 = 660."],
  "A computer reduction of all k/999 gives 660 numerators.",
  "Counting only the 648 numbers coprime to 999.")

q(A + "6", "For how many pairs of consecutive integers (n, n + 1) in 1000 to 2000 does adding them need no carrying?",
  "156",
  "Write n = 1abc and split by how many 9s end it.",
  ["Last digit c not 9: each of a, b, c is at most 4 (c + c + 1 <= 9 needs c <= 4): 125.", "c = 9 and b not 9: b, a at most 4: 25. b = c = 9, a not 9: a at most 4: 5.", "n = 1999 with 2000 also works: 1. Total 156."],
  "A computer check of all pairs gives 156.",
  "Forgetting the pair 1999 + 2000.")

q(A + "7", "Faces ABC and BCD of a tetrahedron meet at 30 degrees, with areas 120 and 80, and BC = 10. Find the volume.",
  "320",
  "Find D's height above face ABC.",
  ["In face BCD, D is 2 x 80/10 = 16 from line BC.", "Tilted 30 degrees, its height above plane ABC is 16 sin 30 = 8.", "Volume = (1/3)(120)(8) = 320."],
  "Using face BCD as base: A is 24 from BC, height 12, (1/3)(80)(12) = 320.",
  "Using cos 30 instead of sin 30.")

q(A + "8", "All second differences of a sequence a_n equal 1, and a_19 = a_92 = 0. Find a_1.",
  "819",
  "Constant second difference 1 means a_n is a quadratic with leading term n^2/2.",
  ["With roots 19 and 92: a_n = (n - 19)(n - 92)/2.", "a_1 = (-18)(-91)/2 = 819."],
  "Second difference of (n^2)/2 is exactly 1.",
  "Using leading coefficient 1 instead of 1/2.")

q(A + "9", "Trapezoid ABCD has AB = 92, BC = 50, CD = 19, AD = 70, with AB parallel to CD. A circle centred at P on AB touches BC and AD. AP = m/n in lowest terms. Find m + n.",
  "164",
  "P is equally far from lines AD and BC, so it lies on the bisector of the angle where they meet.",
  ["Extend AD and BC to meet at X. XP bisects angle AXB, so AP/PB = XA/XB.", "Since CD is parallel to AB, XA/XB = AD/BC = 70/50 = 7/5.", "AP = 92 x 7/12 = 161/3, so m + n = 164."],
  "PB = 92 x 5/12 = 115/3, and 161/3 + 115/3 = 92.",
  "Assuming P is the midpoint of AB.")

q(A + "10", "Region A is all z such that z/40 and 40/conj(z) both have real and imaginary parts between 0 and 1. Find the integer nearest its area.",
  "572",
  "Turn each condition into a shape.",
  ["z/40 in the unit square: z = x + iy with 0 <= x, y <= 40.", "40/conj(z) = 40z/|z|^2: its parts at most 1 means (x - 20)^2 + y^2 >= 400 and x^2 + (y - 20)^2 >= 400.", "Remove two half-discs (200 pi each) that overlap in a lens of 200 pi - 400: area = 1600 - (200 pi + 400) = 1200 - 200 pi, about 571.7."],
  "A grid count by computer gives about 571.8.",
  "Forgetting the two discs overlap.")

q(A + "11", "Lines l1 and l2 through the origin make angles pi/70 and pi/54 with the x-axis. R reflects a line in l1, then in l2. Starting with y = (19/92)x, find the smallest m > 0 with R applied m times giving the original line back.",
  "945",
  "Two reflections make a rotation by twice the angle between the mirrors.",
  ["R turns every line by 2(pi/54 - pi/70) = 8 pi/945.", "A line returns to itself after turning by a multiple of pi: 8m/945 must be a whole number.", "945 is odd, so m = 945."],
  "The starting line does not matter.",
  "Requiring a full turn of 2 pi, giving 1890.")

q(A + "12", "In Chomp on a 5 by 7 grid, a bite removes a chosen square and every square above and to the right of it. How many different shapes (including the full board and the empty board) can the remaining squares form?",
  "792",
  "What remains is always a staircase.",
  ["Each staircase boundary is a path of 5 up-steps and 7 right-steps from one corner to the opposite.", "Number of paths: C(12, 5) = 792.", "Every such shape can be reached by suitable bites."],
  "A 1 by 1 board gives C(2, 1) = 2 shapes: full and empty.",
  "Counting sequences of bites instead of shapes.")

q(A + "13", "Triangle ABC has AB = 9 and BC : AC = 40 : 41. What is its largest possible area?",
  "820",
  "Use Heron's formula with BC = 40x, AC = 41x.",
  ["16K^2 = ((a + b)^2 - c^2)(c^2 - (a - b)^2) = (6561x^2 - 81)(81 - x^2) = 81(81x^2 - 1)(81 - x^2).", "This is largest when x^2 = 3281/81, where (81x^2 - 1)(81 - x^2) = 3280^2/81.", "Then 16K^2 = 3280^2, so K = 820."],
  "A numerical scan over x tops out at 820.",
  "Assuming a right triangle 9-40-41 (area 180).")

q(A + "14", "Cevians AA', BB', CC' of triangle ABC meet at O, and AO/OA' + BO/OB' + CO/OC' = 92. Find the product of the three ratios.",
  "94",
  "Express each ratio with the areas of triangles BOC, COA, AOB.",
  ["With those areas a, b, c: AO/OA' = (b + c)/a, and similarly for the others.", "Product = (a + b)(b + c)(c + a)/(abc), and expanding shows it equals the sum of the three ratios plus 2.", "92 + 2 = 94."],
  "For the centroid each ratio is 2: sum 6, product 8 = 6 + 2.",
  "Guessing the product is the cube of the average.")

q(A + "15", "n is a factorial tail if some m! ends in exactly n zeros. How many positive integers below 1992 are not factorial tails?",
  "396",
  "Zeros of m! only change when m passes a multiple of 5, sometimes by more than 1.",
  ["The trailing zero counts of 5!, 10!, 15!, ... are all different, and 7975! has 1991 zeros while 7980! has 1992.", "So the tails below 1992 come from m = 5, 10, ..., 7975: 1595 different values.", "Non-tails: 1991 - 1595 = 396."],
  "A computer list of zero counts confirms 396 gaps.",
  "Counting only the jumps at multiples of 25.")
