"""AMC 12B 2013: our own restatements and step-by-step solutions (answers checked by code). Problems 11, 13, 16, 18, 21, 23-25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2013-Q"

q(A + "1", "One day's high temperature was 16 degrees above the low, and the average of high and low was 3. Find the low.",
  "(C) -5",
  "The average sits halfway, 8 degrees above the low.",
  ["Low + 8 = 3, so the low is -5.", "The high is 11."],
  "(-5 + 11)/2 = 3.",
  "Answering 11 gives the high.",
  ["-13", "-8", "-5", "-3", "11"])

q(A + "2", "A garden measures 15 by 20 steps, each step 2 feet. It yields half a pound of potatoes per square foot. How many pounds?",
  "(A) 600",
  "Convert steps to feet before finding the area.",
  ["30 ft by 40 ft = 1200 square feet.", "Half a pound each: 600 pounds."],
  "In steps the area is 300 square steps, each 4 square feet: 1200.",
  "Multiplying the area by 2 only once (600 square feet) gives 300.",
  ["600", "800", "1000", "1200", "1400"])

q(A + "3", "Counting up from 3 to 201, 53 is the 51st number. Counting down from 201 to 3, where does 53 come?",
  "(D) 149",
  "There are 199 numbers; position from the end = 199 - 51 + 1.",
  ["From 3 to 201 there are 199 numbers.", "53 is 51st from the start, so it is 199 - 51 + 1 = 149th from the end."],
  "201 - 53 = 148 numbers come before 53 when counting down, so it is 149th.",
  "Forgetting the +1 gives 148.",
  ["146", "147", "148", "149", "150"])

q(A + "4", "One car gets 40 miles per gallon and another 10. Each drives the same distance. What is their combined miles per gallon?",
  "(B) 16",
  "Combine total miles over total gallons, not the two rates.",
  ["Each drives 40 miles: gallons 1 + 4 = 5.", "80 miles / 5 gallons = 16."],
  "It is the harmonic mean: 2/(1/40 + 1/10) = 16.",
  "Averaging 40 and 10 gives 25.",
  ["10", "16", "25", "30", "40"])

q(A + "5", "33 children average 11 years and 55 parents average 33 years. What is the average age of all 88 people?",
  "(C) 24.75",
  "Add the total ages, then divide by 88.",
  ["Children: 33 x 11 = 363. Parents: 55 x 33 = 1815.", "(363 + 1815)/88 = 2178/88 = 24.75."],
  "The answer is closer to 33 than to 11 because there are more parents.",
  "Averaging 11 and 33 gives 22.",
  ["22", "23.25", "24.75", "26.25", "28"])

q(A + "6", "Real x and y satisfy x^2 + y^2 = 10x - 6y - 34. Find x + y.",
  "(B) 2",
  "Move everything to one side and complete the squares.",
  ["(x - 5)^2 + (y + 3)^2 = 25 + 9 - 34 = 0.", "Both squares must be 0: x = 5, y = -3, so x + y = 2."],
  "25 + 9 = 50 - (-18) - 34 = 34.",
  "Getting the sign of y wrong gives 8.",
  ["1", "2", "3", "6", "8"])

q(A + "7", "Two people take turns counting: the first says 1, the next says 1, 2, then 1, 2, 3, and so on. What is the 53rd number said?",
  "(E) 8",
  "The turns have lengths 1, 2, 3, ...; find which turn holds the 53rd number.",
  ["After 9 turns, 1 + 2 + ... + 9 = 45 numbers have been said.", "The 10th turn says 1 to 10, and the 53rd number is its 8th: 8."],
  "Listing confirms: positions 46 to 55 are 1 to 10.",
  "Off by one in the triangular numbers gives 7 or 9.",
  ["2", "3", "5", "6", "8"])

q(A + "8", "Line 3x - 2y = 1 passes A = (-1, -2) and meets y = 1 at B. A line of positive slope through A meets y = 1 at C, and triangle ABC has area 3. Find that slope.",
  "(B) 3/4",
  "The height from A to y = 1 is 3, so BC must be 2.",
  ["B: 3x - 2 = 1 gives B = (1, 1).", "Area 3 with height 3 means BC = 2, so C = (3, 1) or (-1, 1).", "C = (-1, 1) gives a vertical line; C = (3, 1) gives slope 3/4."],
  "(1/2)(2)(3) = 3.",
  "Taking the slope of the first line (3/2) instead of the new one.",
  ["2/3", "3/4", "1", "4/3", "3/2"])

q(A + "9", "Take the largest perfect square dividing 12!, then its square root. What is the sum of the exponents in that root's prime factorisation?",
  "(C) 8",
  "12! = 2^10 x 3^5 x 5^2 x 7 x 11; keep the even part of each exponent.",
  ["Largest square: 2^10 x 3^4 x 5^2.", "Square root: 2^5 x 3^2 x 5.", "5 + 2 + 1 = 8."],
  "Legendre's count: 2s in 12! = 6 + 3 + 1 = 10, 3s = 4 + 1 = 5, 5s = 2.",
  "Keeping 3^5 (odd) in the square breaks it.",
  ["5", "7", "8", "10", "12"])

q(A + "10", "Starting with 75 red and 75 blue tokens, one booth swaps 2 red for 1 silver + 1 blue, another swaps 3 blue for 1 silver + 1 red. Exchanges continue until none is possible. How many silver tokens result?",
  "(E) 103",
  "Count each booth's uses as x and y; at the end there is at most 1 red and at most 2 blue.",
  ["Red: 75 - 2x + y; blue: 75 + x - 3y.", "The end state must be 1 red and 2 blue (fewer is impossible to reach): 2x - y = 74 and x - 3y = -73.", "x = 59, y = 44, silver = 103."],
  "A simulation of the exchanges ends with 103 silver, 1 red, 2 blue.",
  "Assuming the end has 0 red and 0 blue gives no whole-number solution.",
  ["62", "82", "83", "102", "103"])

q(A + "12", "Five cities are joined by roads AB, AD, AE, BC, BD, CD and DE. How many routes from A to B use every road exactly once?",
  "(D) 16",
  "E and C each have just two roads, so A-E-D and B-C-D act as single roads; then count by the first move.",
  ["Think of roads A-B, two A-D roads (direct and via E) and two B-D roads (direct and via C).", "Start A-B: then B-D (2 ways), D-A (2), A-D (1), D-B (1): 4 routes.", "Start A-D (2 ways): from D go back to A then A-B, B-D, D-B (2 ways): 4; or go D-B (2 ways) and then either B-A-D-B or B-D-A-B: 4 + 4.", "Total 4 + 12 = 16."],
  "A computer search through all orders of the 7 roads finds 16.",
  "Treating the two A-D roads as the same undercounts.",
  ["7", "9", "12", "16", "18"])

q(A + "14", "Two non-decreasing sequences of non-negative whole numbers have different first terms; in each, every term from the third is the sum of the two before, and both have 7th term N. Find the smallest N.",
  "(C) 104",
  "The 7th term is 5a + 8b (a, b the first two terms).",
  ["N = 5a + 8b = 5a' + 8b' with a not equal to a' forces a' = a + 8 and b' = b - 5 (or the reverse).", "Non-decreasing needs a + 8 <= b - 5, so b >= a + 13.", "Smallest: a = 0, b = 13, N = 104 (the other sequence starts 8, 8)."],
  "0, 13, 13, 26, 39, 65, 104 and 8, 8, 16, 24, 40, 64, 104.",
  "Allowing the second sequence to decrease gives smaller N that break the rules.",
  ["55", "89", "104", "144", "273"])

q(A + "15", "Write 2013 = (a1! a2! ... am!)/(b1! b2! ... bn!) with a1 >= a2 >= ... and b1 >= b2 >= ..., making a1 + b1 as small as possible. Find |a1 - b1|.",
  "(B) 2",
  "2013 = 3 x 11 x 61, so 61 must appear on top, and the prime 59 must then be cancelled below.",
  ["61 divides 2013, so a1 >= 61; take a1 = 61.", "61! contains the prime 59, which 2013 does not, so some b! must contain 59: b1 >= 59.", "It works: 2013 = (61! x 11! x 3!)/(59! x 10! x 5!). So |a1 - b1| = 2."],
  "61 x 60 x 11 x 6 / 120 = 2013.",
  "Taking b1 = 60 cancels more than needed and isn't required.",
  ["1", "2", "3", "4", "5"])

q(A + "17", "Real a, b, c have a + b + c = 2 and a^2 + b^2 + c^2 = 12. Find the gap between the largest and smallest possible c.",
  "(D) 16/3",
  "For a fixed c, a and b exist only if a^2 + b^2 is at least (a + b)^2/2.",
  ["a + b = 2 - c and a^2 + b^2 = 12 - c^2.", "Need 12 - c^2 >= (2 - c)^2/2, i.e. 3c^2 - 4c - 20 <= 0, i.e. (3c - 10)(c + 2) <= 0.", "So c runs from -2 to 10/3, a gap of 16/3."],
  "c = 10/3 with a = b = -2/3: sum 2, squares 100/9 + 8/9 = 12.",
  "Bounding c by sqrt(12) alone ignores the sum condition.",
  ["2", "10/3", "4", "16/3", "20/3"])

q(A + "19", "Triangle ABC has AB = 13, BC = 14, CA = 15. D on BC has AD perpendicular to BC, E on CA has DE perpendicular to CA, and F (not D) on DE has angle AFB = 90 degrees. DF = m/n in lowest terms. Find m + n.",
  "(B) 21",
  "F and D both see AB at a right angle, so they lie on the circle with diameter AB.",
  ["Chord DF of that circle (diameter 13) is 13 sin(angle DAF).", "Angle ADF = angle C (DE is perpendicular to CA), and angle AFD = 180 - B (F is on the far side of chord AD), so angle DAF = B - C.", "sin B = 12/13, cos B = 5/13, sin C = 4/5, cos C = 3/5: sin(B - C) = 36/65 - 20/65 = 16/65.", "DF = 13 x 16/65 = 16/5, so m + n = 21."],
  "With B = (0,0), C = (14,0), A = (5,12), exact coordinates give DF^2 = 256/25.",
  "Using angle B + C instead of B - C gives DF = 56/5.",
  ["18", "21", "24", "27", "30"])

q(A + "20", "For 135 < x < 180 degrees, the points (cos x, cos^2 x), (cot x, cot^2 x), (sin x, sin^2 x), (tan x, tan^2 x) form a trapezoid. Find sin 2x.",
  "(A) 2 - 2 sqrt(2)",
  "All four points lie on y = t^2, where the slope between points t = p and t = q is p + q; parallel sides need equal sums.",
  ["The pairing that works in this range is cos x + tan x = sin x + cot x.", "Then cos x - sin x = cot x - tan x = (cos x - sin x)(cos x + sin x)/(sin x cos x), so sin x cos x = sin x + cos x.", "Let p = sin x cos x: p^2 = (sin x + cos x)^2 = 1 + 2p, so p = 1 - sqrt(2) (p is negative here).", "sin 2x = 2p = 2 - 2 sqrt(2)."],
  "x is about 152 degrees: cos + tan and sin + cot are both about -1.414.",
  "Pairing cos with sin gives an equation with no solution in this range.",
  ["2 - 2 sqrt(2)", "3 sqrt(3) - 6", "3 sqrt(2) - 5", "-3/4", "1 - sqrt(3)"])

q(A + "22", "Whole numbers m, n > 1 make the product of the solutions of 8(log_n x)(log_m x) - 7 log_n x - 6 log_m x - 2013 = 0 the smallest possible whole number. Find m + n.",
  "(A) 12",
  "Write the equation in L = ln x; the sum of the two L's gives the product of the x's.",
  ["The equation is a quadratic in L with sum of roots (7 ln m + 6 ln n)/8.", "So the product of the solutions is m^(7/8) n^(3/4), which must be a whole number.", "With m = 2^a, n = 2^b: 7a + 6b must be a multiple of 8; the smallest with a, b >= 1 is a = 2, b = 3 (sum 32), giving 2^4 = 16.", "m = 4, n = 8, m + n = 12."],
  "4^(7/8) x 8^(3/4) = 2^(7/4) x 2^(9/4) = 2^4 = 16.",
  "Multiplying the roots' logs instead of adding them.",
  ["12", "20", "24", "48", "272"])
