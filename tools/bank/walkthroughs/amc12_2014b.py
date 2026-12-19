"""AMC 12B 2014: our own restatements and step-by-step solutions (answers checked by code). Problems 5, 21, 22, 24, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2014-Q"

q(A + "1", "Someone has 13 pennies and nickels. With one more nickel there would be equally many of each. How many cents are the coins worth?",
  "(C) 37",
  "One more nickel makes 14 coins split evenly: 7 and 7.",
  ["So there are 7 pennies and 6 nickels now.", "Value: 7 + 30 = 37 cents."],
  "7 + 6 = 13 coins.",
  "Using 7 nickels gives 42 cents.",
  ["33", "35", "37", "39", "41"])

q(A + "2", "Someone has exactly enough money for 30 balloons. In a sale, each second balloon is 1/3 off. What is the most balloons they can buy?",
  "(C) 36",
  "A pair now costs 1 + 2/3 = 5/3 of a regular price.",
  ["Money = 30 regular prices.", "30 / (5/3) = 18 pairs = 36 balloons."],
  "18 pairs x 5/3 = 30 exactly.",
  "Taking 1/3 off every balloon gives 45.",
  ["33", "34", "36", "38", "39"])

q(A + "3", "A trip is one third gravel, then 20 miles of pavement, then the last fifth on dirt. How long is the trip?",
  "(E) 300/7 miles",
  "The 20 miles are what's left after 1/3 and 1/5.",
  ["1 - 1/3 - 1/5 = 7/15 of the trip is 20 miles.", "Trip = 20 x 15/7 = 300/7."],
  "300/7 is about 42.9: 14.3 + 20 + 8.6.",
  "Adding the fractions wrongly (1/3 + 1/5 = 2/8).",
  ["30", "400/11", "75/2", "40", "300/7"])

q(A + "4", "4 muffins and 3 bananas cost half as much as 2 muffins and 16 bananas. How many times as expensive is a muffin as a banana?",
  "(B) 5/3",
  "Write 2(4m + 3b) = 2m + 16b.",
  ["8m + 6b = 2m + 16b gives 6m = 10b.", "m/b = 5/3."],
  "m = 5, b = 3: 20 + 9 = 29 and 10 + 48 = 58 = 2 x 29.",
  "Setting the first total twice the second reverses the ratio.",
  ["3/2", "5/3", "7/4", "2", "13/4"])

q(A + "6", "Ed gets a regular lemonade; Ann gets one 50% larger. Both drink 3/4 of theirs, then Ann gives Ed a third of what she has left plus 2 ounces. In the end they drank the same amount. How many ounces did they drink together?",
  "(D) 40",
  "Let the regular size be x; Ann's is 1.5x.",
  ["Ann has 3x/8 left and gives Ed x/8 + 2.", "Ed drinks x + x/8 + 2; Ann drinks 1.5x - x/8 - 2.", "Equal: x/4 = 4, so x = 16, and together they drank 16 + 24 = 40."],
  "Each drank 20 ounces.",
  "Answering 20 gives one person's amount.",
  ["30", "32", "36", "40", "50"])

q(A + "7", "For how many positive whole numbers n is n/(30 - n) a positive whole number?",
  "(D) 7",
  "Let d = 30 - n; then n/d = 30/d - 1, so d must divide 30.",
  ["d is a positive divisor of 30 below 30: 1, 2, 3, 5, 6, 10, 15.", "That gives 7 values of n (29, 28, 27, 25, 24, 20, 15)."],
  "n = 20: 20/10 = 2.",
  "Including d = 30 gives n = 0, which isn't positive.",
  ["4", "5", "6", "7", "8"])

q(A + "8", "In ABBCB + BCADA = DBDDD, A, B, C, D are different digits. How many values can D take?",
  "(C) 7",
  "Read the columns from the right.",
  ["Units: B + A ends in D. Tens: C + D ends in D, so C = 0 and there's no carry; so A + B = D exactly.", "The other columns repeat these facts.", "D = A + B with A, B different and nonzero, and D different from both: D can be 3 to 9, 7 values."],
  "Example: 12202 + 20121 = 32323 has D = 3.",
  "Allowing C = 10 with a carry.",
  ["2", "4", "7", "8", "9"])

q(A + "9", "Quadrilateral ABCD has AB = 3, BC = 4, CD = 13, AD = 12 and a right angle at B. Find its area.",
  "(B) 36",
  "Diagonal AC splits it into two right triangles.",
  ["AC = 5 (3-4-5).", "5, 12, 13 is also right-angled, at A.", "Area = 6 + 30 = 36."],
  "Both pieces are familiar Pythagorean triangles.",
  "Treating ABCD as a trapezoid.",
  ["30", "36", "40", "48", "58.5"])

q(A + "10", "A trip of a whole number of hours at 55 mph changes the odometer from abc to cba (a >= 1, a + b + c <= 7). Find a^2 + b^2 + c^2.",
  "(D) 37",
  "cba - abc = 99(c - a) must be a multiple of 55.",
  ["99(c - a) divisible by 55 means c - a is a multiple of 5, so c = a + 5.", "a + b + c <= 7 gives 2a + 5 + b <= 7: a = 1, b = 0, c = 6.", "1 + 0 + 36 = 37."],
  "106 to 601 is 495 miles = 9 hours at 55 mph.",
  "Forgetting the trip must increase the reading.",
  ["26", "27", "36", "37", "41"])

q(A + "11", "11 positive whole numbers have mean 10, median 9 and a unique mode 8. What is the largest number possible in the list?",
  "(E) 35",
  "The list sums to 110; make the other ten as small as the rules allow.",
  ["Sorted, the 6th number is 9; 8 must appear more often than any other number.", "With three 8s: 1, 1, 8, 8, 8, 9, 9, 10, 10, 11 add to 75, leaving 35.", "With two 8s the others must all differ (sum 77, leaving 33); with four 8s the bigger values may repeat more and the leftover drops to 30."],
  "1 + 1 + 24 + 9 + 9 + 10 + 10 + 11 + 35 = 110.",
  "Using three 1s ties the mode with 8.",
  ["24", "30", "31", "33", "35"])

q(A + "12", "How many triangles with whole-number sides less than 5 can be chosen so that no two are similar?",
  "(B) 9",
  "List triangles with sides from 1 to 4 and drop the ones that are scaled copies.",
  ["Equilateral: 1 shape.", "Others in lowest terms: (1,2,2), (1,3,3), (1,4,4), (2,2,3), (2,3,3), (2,3,4), (3,3,4), (3,4,4).", "Copies such as (2,4,4) or (2,2,2) add nothing new. Total 9."],
  "A code list of all valid triangles reduced by their gcd gives 9.",
  "Counting (2,4,4) separately from (1,2,2).",
  ["8", "9", "10", "11", "12"])

q(A + "13", "1 < a < b, and neither 1, a, b nor 1/b, 1/a, 1 can be the sides of a triangle. Find the smallest b.",
  "(C) (3 + sqrt(5))/2",
  "Failing triangles: 1 + a <= b and 1/a + 1/b <= 1.",
  ["To keep b small take a = b - 1.", "Then 1/(b - 1) + 1/b <= 1, i.e. b^2 - 3b + 1 >= 0.", "So b >= (3 + sqrt 5)/2."],
  "b is about 2.618 and a about 1.618: 1/1.618 + 1/2.618 = 1.",
  "Using only one of the two conditions gives b = 2 or nothing useful.",
  ["(3 + sqrt 3)/2", "5/2", "(3 + sqrt 5)/2", "(3 + sqrt 6)/2", "3"])

q(A + "14", "A box has surface area 94 and its 12 edges add to 48. Find the sum of the lengths of its 4 space diagonals.",
  "(D) 20 sqrt(2)",
  "a^2 + b^2 + c^2 = (a + b + c)^2 - 2(ab + bc + ca).",
  ["a + b + c = 12 and 2(ab + bc + ca) = 94.", "a^2 + b^2 + c^2 = 144 - 94 = 50, so each diagonal is 5 sqrt 2.", "Four diagonals: 20 sqrt(2)."],
  "A 3 x 4 x 5 box fits: edges 48, area 94, diagonal sqrt 50.",
  "Counting only one diagonal gives 5 sqrt 2, not an option.",
  ["8 sqrt(3)", "10 sqrt(2)", "16 sqrt(3)", "20 sqrt(2)", "40 sqrt(2)"])

q(A + "15", "p = 1 ln 1 + 2 ln 2 + ... + 6 ln 6. What is the largest power of 2 dividing e^p?",
  "(C) 2^16",
  "e^p = 1^1 x 2^2 x 3^3 x 4^4 x 5^5 x 6^6.",
  ["Twos: 2^2 gives 2, 4^4 gives 8, 6^6 gives 6.", "Total 16."],
  "A code factorisation of the product gives exactly 2^16.",
  "Forgetting that 6^6 contains 2^6.",
  ["2^12", "2^14", "2^16", "2^18", "2^20"])

q(A + "16", "A cubic P has P(0) = k, P(1) = 2k, P(-1) = 3k. Find P(2) + P(-2).",
  "(E) 14k",
  "Odd powers cancel when adding P(x) and P(-x).",
  ["P(x) = ax^3 + bx^2 + cx + k, so P(1) + P(-1) = 2b + 2k = 5k and b = 3k/2.", "P(2) + P(-2) = 8b + 2k = 12k + 2k = 14k."],
  "The x and x^3 terms never matter for this sum.",
  "Forgetting the constant k in each value.",
  ["0", "k", "6k", "7k", "14k"])

q(A + "17", "Q = (20, 14). The line through Q with slope m misses y = x^2 exactly when r < m < s. Find r + s.",
  "(E) 80",
  "Set x^2 = m(x - 20) + 14 and require no real roots.",
  ["x^2 - mx + 20m - 14 = 0 has no real roots when m^2 - 80m + 56 < 0.", "r and s are the roots of m^2 - 80m + 56, which add to 80."],
  "Both r and s are real since 80^2 > 4 x 56.",
  "Swapping the sign of 20m gives -80.",
  ["1", "26", "40", "52", "80"])

q(A + "18", "1 to 5 are placed in a circle. An arrangement is bad if some n from 1 to 15 is not a sum of numbers in a consecutive run. Counting rotations and reflections as the same, how many bad arrangements are there?",
  "(B) 2",
  "A run and the rest of the circle add to 15, so only 6 and 7 can be missing.",
  ["Up to rotation and reflection there are 4!/2 = 12 arrangements.", "1 to 5 are single numbers; 8 to 15 come from complements of runs adding to 7 down to 0.", "Checking which arrangements make both 6 and 7 as consecutive sums leaves 2 that fail: 1, 2, 5, 3, 4 and 1, 3, 2, 4, 5 (in circular order)."],
  "A code check of all 120 orders finds exactly these 2 bad ones.",
  "Counting rotations separately gives 10 times as many.",
  ["1", "2", "3", "4", "5"])

q(A + "19", "A sphere is inscribed in a frustum of a cone (touching both bases and the side). The frustum's volume is twice the sphere's. Find the ratio of the bottom radius to the top radius.",
  "(E) (3 + sqrt(5))/2",
  "For a sphere inscribed in a frustum with radii R and r, the sphere's radius is sqrt(Rr).",
  ["The side's tangent lengths give slant = R + r, so the height is 2 sqrt(Rr), and the sphere has radius sqrt(Rr).", "Frustum volume (pi h/3)(R^2 + Rr + r^2) = twice (4/3) pi (Rr)^(3/2) simplifies to R^2 + Rr + r^2 = 4Rr.", "R^2 - 3Rr + r^2 = 0 gives R/r = (3 + sqrt 5)/2."],
  "With r = 1, R = 2.618: the volume ratio comes out 2.",
  "Using the cylinder formula for the frustum.",
  ["3/2", "(1 + sqrt 5)/2", "sqrt(3)", "2", "(3 + sqrt 5)/2"])

q(A + "20", "For how many positive whole numbers x is log10(x - 40) + log10(60 - x) < 2?",
  "(B) 18",
  "The logs need 40 < x < 60, and then the inequality says (x - 40)(60 - x) < 100.",
  ["Write x = 50 + t: (10 + t)(10 - t) = 100 - t^2 < 100 means t is not 0.", "So every whole x from 41 to 59 except 50: 18 values."],
  "x = 50 gives exactly log10(100) = 2, not less than 2.",
  "Forgetting that the logs need positive inputs gives infinitely many.",
  ["10", "18", "19", "20", "infinitely many"])

q(A + "23", "2017 is prime. Find the remainder of C(2014, 0) + C(2014, 1) + ... + C(2014, 62) when divided by 2017.",
  "(C) 1024",
  "Modulo 2017, 2014 acts like -3, so C(2014, k) = (-1)^k C(k + 2, 2).",
  ["C(2014, k) = 2014 x 2013 x ... / k!, and each factor 2014 - j is -(3 + j) mod 2017, giving (-1)^k (k+1)(k+2)/2.", "The sum 1 - 3 + 6 - 10 + ... + (63 x 64/2) of alternating triangular numbers up to an even k = 2m equals (m + 1)^2.", "With 62 = 2 x 31: 32^2 = 1024."],
  "A code computation of the sum mod 2017 gives 1024.",
  "Using C(2014, k) = C(-3, k) without the sign gives a huge sum.",
  ["32", "684", "1024", "1576", "2016"])
