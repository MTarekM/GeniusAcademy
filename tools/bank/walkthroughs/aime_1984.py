"""AIME 1984: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problem 15 is missing from our source and stays as a link."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1984-Q"

q(A + "1", "a_1, a_2, ... is an arithmetic sequence with common difference 1, and a_1 + ... + a_98 = 137. Find a_2 + a_4 + ... + a_98.",
  "93",
  "Each even term is 1 more than the odd term before it.",
  ["There are 49 odd terms and 49 even terms, so (even sum) = (odd sum) + 49.", "Odd sum + even sum = 137, so 2 x (even sum) - 49 = 137.", "Even sum = 93."],
  "Odd sum = 44, and 44 + 93 = 137.",
  "Halving 137 as if both halves were equal.")

q(A + "2", "n is the smallest positive multiple of 15 whose digits are all 8 or 0. Find n/15.",
  "592",
  "Divisible by 15 means divisible by 5 and by 3.",
  ["By 5: the last digit is 0.", "By 3: the digit sum is a multiple of 3, so the number of 8s is a multiple of 3; at least three.", "Smallest: 8880, and 8880/15 = 592."],
  "15 x 592 = 8880.",
  "Trying 880 or 8080, whose digit sums are not multiples of 3.")

q(A + "3", "Lines through a point P inside triangle ABC, parallel to the sides, form three small triangles with a corner at P with areas 4, 9 and 49. Find the area of ABC.",
  "144",
  "The small triangles are similar to ABC, and their matching sides add up to a full side.",
  ["Their sides are in the ratio sqrt 4 : sqrt 9 : sqrt 49 = 2 : 3 : 7.", "Along one side of ABC the three matching pieces add up to the whole side: 2 + 3 + 7 = 12 parts.", "Area of ABC = 12^2 = 144 (in the units where a 2-part triangle has area 4)."],
  "Scale check: the side ratio 12/2 = 6 gives area 4 x 36 = 144.",
  "Adding the areas 4 + 9 + 49 and forgetting the parallelograms.")

q(A + "4", "A list of positive integers contains 68 and has mean 56. Removing the 68 lowers the mean to 55. What is the largest number that can be in the list?",
  "649",
  "Find the length of the list first.",
  ["With n numbers: 56n - 68 = 55(n - 1), so n = 13 and the total is 728.", "The other 12 numbers add to 660.", "Make 11 of them 1: the largest is 660 - 11 = 649."],
  "1 x 11 + 649 + 68 = 728 = 13 x 56.",
  "Forgetting that the other numbers must be at least 1, not 0.")

q(A + "5", "log_8 a + log_4 b^2 = 5 and log_8 b + log_4 a^2 = 7. Find ab.",
  "512",
  "Rewrite everything in base 2.",
  ["log_8 a = (log_2 a)/3 and log_4 b^2 = log_2 b.", "So (log a)/3 + log b = 5 and (log b)/3 + log a = 7.", "Adding: (4/3) log_2(ab) = 12, so log_2(ab) = 9 and ab = 512."],
  "Solving fully gives log a = 6 and log b = 3: a = 64, b = 8.",
  "Treating log_4 b^2 as 2 log_4 b and then forgetting the base change.")

q(A + "6", "Three circles of radius 3 have centres (14, 92), (17, 76), (19, 84). A line through (17, 76) splits the total circle area into two equal halves. Find the absolute value of its slope.",
  "24",
  "The line already halves the circle it passes through the centre of.",
  ["It must halve the other two circles together, which happens when it passes through the midpoint of their centres.", "Midpoint of (14, 92) and (19, 84): (16.5, 88).", "Slope from (17, 76): 12/(-0.5) = -24, absolute value 24."],
  "By symmetry about that midpoint, the line cuts equal amounts from the two circles.",
  "Using the midpoint of all three centres.")

q(A + "7", "f(n) = n - 3 if n >= 1000, and f(n) = f(f(n + 5)) if n < 1000. Find f(84).",
  "997",
  "Work out f just below 1000 to see a pattern.",
  ["f(999) = f(f(1004)) = f(1001) = 998, f(998) = f(f(1003)) = f(1000) = 997, f(997) = f(f(1002)) = f(999) = 998.", "Below 1000, f alternates: 997 for even n, 998 for odd n.", "84 is even, so f(84) = 997."],
  "A recursive computer evaluation gives 997.",
  "Trying to unwind f(84) step by step without spotting the pattern.")

q(A + "8", "z^6 + z^3 + 1 = 0 has a root with argument between 90 and 180 degrees. Find that argument in degrees.",
  "160",
  "Solve for w = z^3 first.",
  ["w^2 + w + 1 = 0 gives w with argument 120 or 240 degrees.", "Cube roots: arguments 40, 160, 280 and 80, 200, 320 degrees.", "Only 160 lies between 90 and 180."],
  "|z| = 1 for all six roots, since |w| = 1.",
  "Dividing 120 by 3 and stopping at 40.")

q(A + "9", "In tetrahedron ABCD, AB = 3, face ABC has area 15, face ABD has area 12, and the faces meet at 30 degrees. Find the volume.",
  "20",
  "Find D's height above plane ABC.",
  ["The height of D above line AB within face ABD is 2 x 12/3 = 8.", "Tilted 30 degrees from plane ABC, its height above that plane is 8 sin 30 = 4.", "Volume = (1/3)(15)(4) = 20."],
  "Using face ABD as the base gives the same: C's height is 10 sin 30 = 5, (1/3)(12)(5) = 20.",
  "Using cos 30 instead of sin 30.")

q(A + "10", "On a 30-question test the score is 30 + 4c - w (c right, w wrong, c + w <= 30). Knowing Mary's score (over 80) let John work out c, but no lower score over 80 would have. What was her score?",
  "119",
  "The same score also comes from (c + 1, w + 4) or (c - 1, w - 4) when those are allowed.",
  ["A score fixes c only if neither swap works: w <= 3 and c + w >= 26.", "The smallest such score takes c = 23, w = 3: 30 + 92 - 3 = 119.", "Every lower score above 80 can be made two ways."],
  "A computer search of all (c, w) confirms 119.",
  "Taking w = 0, which gives the larger 122.")

q(A + "11", "3 maples, 4 oaks and 5 birches are planted in a random row. The probability that no two birches are adjacent is m/n in lowest terms. Find m + n.",
  "106",
  "Only birch versus non-birch matters.",
  ["Place the 7 non-birches; birches go into the 8 gaps, one per gap: C(8, 5) = 56 patterns.", "All patterns: C(12, 5) = 792.", "56/792 = 7/99, so m + n = 106."],
  "The tree types other than birch do not affect the chance.",
  "Counting the 7 non-birches as making only 6 gaps.")

q(A + "12", "f satisfies f(2 + x) = f(2 - x) and f(7 + x) = f(7 - x) for all x, and f(0) = 0. What is the least number of roots f must have in [-1000, 1000]?",
  "401",
  "Two mirror symmetries combine into a shift of 10.",
  ["Reflecting in 2 then 7 shows f(x + 10) = f(x).", "Root 0 reflects in 2 to root 4. So roots fill every x = 0 or 4 modulo 10.", "x = 0 mod 10 in range: 201 values; x = 4 mod 10: 200 values (-996 to 994). Total 401, and a suitable f has no others."],
  "Reflecting 4 in 7 gives 10, consistent with the period.",
  "Counting only the multiples of 10.")

q(A + "13", "Find 10 cot(arccot 3 + arccot 7 + arccot 13 + arccot 21).",
  "15",
  "cot(a + b) = (cot a cot b - 1)/(cot a + cot b).",
  ["arccot 3 + arccot 7 has cot (21 - 1)/10 = 2.", "arccot 13 + arccot 21 has cot (273 - 1)/34 = 8.", "Combine: (16 - 1)/(2 + 8) = 3/2, so the answer is 15."],
  "All angles are small and acute, so the formula never crosses a branch.",
  "Using the tangent addition formula without flipping.")

q(A + "14", "What is the largest even number that is not a sum of two odd composite numbers?",
  "38",
  "Use odd multiples of 3 and of 5.",
  ["For even n >= 40, among n - 9, n - 15, n - 21, n - 27, n - 33 one is a multiple of 5; it is odd and at least 7, so at least 15 and composite. That gives a valid sum.", "38: the splits 9 + 29, 15 + 23, 21 + 17, 25 + 13, 27 + 11, 33 + 5, 35 + 3 all use a prime.", "So 38 is the largest."],
  "40 = 15 + 25 works.",
  "Forgetting that 1 is neither prime nor composite.")
