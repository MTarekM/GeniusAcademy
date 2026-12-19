"""AMC 12A 2013: our own restatements and step-by-step solutions (answers checked by code). Problem 23 stays as a link for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2013-Q"

q(A + "1", "Square ABCD has side 10. E is on BC and triangle ABE has area 40. Find BE.",
  "(E) 8",
  "ABE is a right triangle with legs AB and BE.",
  ["Area = (1/2)(10)(BE) = 40.", "BE = 8."],
  "(1/2)(10)(8) = 40.",
  "Forgetting the 1/2 gives 4.",
  ["4", "5", "6", "7", "8"])

q(A + "2", "A team scores 1, 2, ..., 10 runs in ten games. It loses by one run in exactly five games and in the others scores twice its opponent's runs. How many runs did the opponents score in total?",
  "(C) 45",
  "'Twice the opponent' needs an even score, so the wins are the even games.",
  ["Wins at 2, 4, 6, 8, 10: opponents scored 1, 2, 3, 4, 5 = 15.", "Losses by one at 1, 3, 5, 7, 9: opponents scored 2, 4, 6, 8, 10 = 30.", "Total 45."],
  "Exactly five games of each type, as stated.",
  "Assuming the opponents won the even games mixes up the two kinds.",
  ["35", "40", "45", "50", "55"])

q(A + "3", "A bouquet has pink and red roses and carnations. 1/3 of the pink flowers are roses, 3/4 of the red flowers are carnations, and 6/10 of all flowers are pink. What percent are carnations?",
  "(E) 70",
  "Use 10 flowers: 6 pink and 4 red.",
  ["Pink carnations: 2/3 of 6 = 4.", "Red carnations: 3/4 of 4 = 3.", "Carnations 7 of 10 = 70%."],
  "Roses: 2 pink + 1 red = 3, and 3 + 7 = 10.",
  "Adding 2/3 and 3/4 directly ignores the different group sizes.",
  ["15", "30", "40", "60", "70"])

q(A + "4", "Compute (2^2014 + 2^2012)/(2^2014 - 2^2012).",
  "(C) 5/3",
  "Factor out 2^2012 from top and bottom.",
  ["Top: 2^2012(4 + 1). Bottom: 2^2012(4 - 1).", "Ratio 5/3."],
  "The same works with small powers: (16 + 4)/(16 - 4) = 20/12 = 5/3.",
  "Subtracting exponents (2014 - 2012) as if dividing powers.",
  ["-1", "1", "5/3", "2013", "2^4024"])

q(A + "5", "Three friends share costs equally. They paid $105, $125 and $175. The first gives t dollars and the second d dollars to the third so all are even. Find t - d.",
  "(B) 20",
  "Each should pay a third of the total.",
  ["Total 405, so each owes 135.", "t = 135 - 105 = 30 and d = 135 - 125 = 10.", "t - d = 20."],
  "The third gets 40 and ends at 175 - 40 = 135.",
  "Splitting the third person's overpayment of 40 equally (20 each) gives t - d = 0, ignoring that the first paid less.",
  ["15", "20", "25", "30", "35"])

q(A + "6", "A player takes 30 shots, all 3-pointers or 2-pointers, making 20% of the 3-pointers and 30% of the 2-pointers. How many points?",
  "(B) 18",
  "Each attempt of either kind is worth 0.6 points on average.",
  ["A 3-point try gives 0.2 x 3 = 0.6 points on average; a 2-point try gives 0.3 x 2 = 0.6.", "30 tries x 0.6 = 18 points, whatever the split."],
  "If all were 3-pointers: 6 makes = 18 points.",
  "Thinking you need the split first.",
  ["12", "18", "24", "30", "36"])

q(A + "7", "In S1, ..., S10, each term from the third on is the sum of the previous two. S9 = 110 and S7 = 42. Find S4.",
  "(C) 10",
  "Work backwards using S(n-2) = S(n) - S(n-1).",
  ["S8 = S9 - S7 = 68.", "S6 = S8 - S7 = 26, S5 = S7 - S6 = 16, S4 = S6 - S5 = 10."],
  "Forward: 10, 16, 26, 42, 68, 110.",
  "Subtracting in the wrong order gives negative terms.",
  ["4", "6", "10", "12", "16"])

q(A + "8", "x and y are different nonzero numbers with x + 2/x = y + 2/y. Find xy.",
  "(D) 2",
  "Move terms: x - y = 2/y - 2/x = 2(x - y)/(xy).",
  ["Since x and y differ, divide by x - y: 1 = 2/(xy).", "xy = 2."],
  "x = 1, y = 2: 1 + 2 = 3 and 2 + 1 = 3.",
  "Dividing by x - y without noticing it needs x and y to differ.",
  ["1/4", "1/2", "1", "2", "4"])

q(A + "9", "Triangle ABC has AB = AC = 28 and BC = 20. D on AB, E on BC, F on AC make ADEF a parallelogram (DE parallel to AC, EF parallel to AB). Find its perimeter.",
  "(C) 56",
  "The small triangles cut off are isosceles like ABC, so DE = DB and EF = FC.",
  ["Triangle DBE has the same angles as ABC, so DE = DB.", "Perimeter = 2(AD + DE) = 2(AD + DB) = 2 x 28 = 56."],
  "If E is the midpoint, the parallelogram has sides 14 and 14: perimeter 56.",
  "Adding BC into the perimeter.",
  ["48", "52", "56", "60", "72"])

q(A + "10", "S is the set of positive whole numbers n for which 1/n = 0.ababab... with a and b different digits. Find the sum of S.",
  "(D) 143",
  "0.(ab) repeating = (10a + b)/99, so n must divide 99.",
  ["n divides 99: 1, 3, 9, 11, 33, 99.", "1/3 = 0.333..., 1/9 = 0.111... have equal digits; 1 is not a repeating decimal of this form.", "1/11 = 0.0909..., 1/33 = 0.0303..., 1/99 = 0.0101... work: 11 + 33 + 99 = 143."],
  "Each of 1/11, 1/33, 1/99 has two different repeating digits.",
  "Forgetting 0 can be a digit drops 11 and 33 and 99.",
  ["11", "44", "110", "143", "155"])

q(A + "11", "Equilateral triangle ABC has side 1. D, F on AB and E, G on AC make DE and FG parallel to BC, and triangle ADE and trapezoids DFGE, FBCG have equal perimeters. Find DE + FG.",
  "(C) 21/13",
  "Let AD = DE = x and AF = FG = y (small equilateral triangles).",
  ["Perimeters: ADE = 3x; DFGE = 2(y - x) + x + y = 3y - x; FBCG = 2(1 - y) + 1 + y = 3 - y.", "3x = 3y - x gives y = 4x/3; 3x = 3 - y gives 13x/3 = 3, x = 9/13.", "y = 12/13, so DE + FG = 21/13."],
  "All three perimeters equal 27/13.",
  "Counting the trapezoid's top and bottom as the same length.",
  ["1", "3/2", "21/13", "13/8", "5/3"])

q(A + "12", "A triangle's angles are in arithmetic progression and its sides are 4, 5 and x. The sum of possible x is a + sqrt(b) + sqrt(c). Find a + b + c.",
  "(A) 36",
  "Angles in arithmetic progression means one angle is 60 degrees; try it opposite each side.",
  ["60 opposite x: x^2 = 16 + 25 - 20 = 21, x = sqrt(21).", "60 opposite 5: 25 = 16 + x^2 - 4x, x = 2 + sqrt(13).", "60 opposite 4: x^2 - 5x + 9 = 0 has no real root.", "Sum 2 + sqrt(13) + sqrt(21): 2 + 13 + 21 = 36."],
  "Both triangles satisfy the triangle inequality.",
  "Assuming the 60-degree angle is always between 4 and 5.",
  ["36", "38", "40", "42", "44"])

q(A + "13", "A = (0,0), B = (1,2), C = (3,3), D = (4,0). A line through A cuts ABCD in half and meets CD at (p/q, r/s) in lowest terms. Find p + q + r + s.",
  "(B) 58",
  "Area of ABC plus a slice of triangle ACD must be half of 7.5.",
  ["Total area (shoelace) = 7.5; half is 3.75.", "Triangle ABC has area 3/2. A point X = (3 + t, 3 - 3t) on CD gives triangle ACX area 6t.", "3/2 + 6t = 15/4 gives t = 3/8, so X = (27/8, 15/8).", "27 + 8 + 15 + 8 = 58."],
  "X lies on CD, which joins (3,3) to (4,0).",
  "Halving along CD's midpoint gives a different point.",
  ["54", "58", "62", "70", "75"])

q(A + "14", "log12(162), log12(x), log12(y), log12(z), log12(1250) form an arithmetic sequence. Find x.",
  "(B) 270",
  "Logs in arithmetic sequence means the numbers form a geometric sequence.",
  ["162, x, y, z, 1250 is geometric with ratio r and r^4 = 1250/162 = 625/81.", "r = 5/3, so x = 162 x 5/3 = 270."],
  "Continuing: 450, 750, 1250.",
  "Treating 162, x, ..., 1250 as arithmetic gives 434.",
  ["125 sqrt(3)", "270", "162 sqrt(5)", "434", "225 sqrt(6)"])

q(A + "15", "Two parent rabbits and three young go to 4 pet stores (stores may be empty) so that no store gets both a parent and a young rabbit. How many ways?",
  "(D) 204",
  "Split by whether the parents share a store.",
  ["Parents together: 4 choices, then each young rabbit has 3 stores: 4 x 27 = 108.", "Parents apart: 4 x 3 = 12 choices, then each young rabbit has 2 stores: 12 x 8 = 96.", "Total 204."],
  "A code count over all 4^5 placements gives 204.",
  "Treating the parents as a single unit misses the case of separate stores.",
  ["96", "108", "156", "204", "372"])

q(A + "16", "Piles A, B, C of rocks: A's mean is 40, B's 50, A and B together 43, and A and C together 44. What is the largest whole-number value the mean of B and C together can have?",
  "(E) 59",
  "Find A : B in count from the 43, then write the B-and-C mean as 44 plus a shrinking extra.",
  ["40a + 50b = 43(a + b) gives a : b = 7 : 3; let a = 7k, b = 3k.", "A and C mean 44 gives C's total = 44c + 28k.", "Mean of B and C = (150k + 44c + 28k)/(3k + c) = 44 + 46k/(3k + c).", "This is below 44 + 46/3 = 59.33 and can get close to it, so the largest whole value is 59."],
  "k = 100, c = 1: mean about 59.27.",
  "Taking c = 0 is not allowed (C is a pile with rocks), so 59.33 itself is never reached.",
  ["55", "56", "57", "58", "59"])

q(A + "17", "12 pirates take turns; the kth takes k/12 of the coins left. The chest starts with the smallest number that gives every pirate a whole number. How many coins does the 12th pirate get?",
  "(D) 1925",
  "After pirate k, the remaining coins are multiplied by (12 - k)/12; the last pirate takes the rest.",
  ["The 12th pirate gets N x (11 x 10 x ... x 1)/12^11 = N x 11!/12^11.", "11! = 2^8 x 3^4 x 5^2 x 7 x 11, while 12^11 = 2^22 x 3^11, so N must supply 2^14 x 3^7.", "The smallest N = 2^14 x 3^7, and the 12th pirate gets 5^2 x 7 x 11 = 1925."],
  "A code run with N = 35,831,808 gives whole numbers at every step and 1925 at the end.",
  "Choosing N = 12^11 works but is not the smallest, and gives the 12th pirate 11! coins.",
  ["720", "1296", "1728", "1925", "3850"])

q(A + "18", "Six unit spheres are centred at the corners of a regular hexagon of side 2 and touch, from inside, a big sphere centred at the hexagon's centre. An eighth sphere touches all six from outside and the big sphere from inside. Find its radius.",
  "(B) 3/2",
  "The big sphere has radius 3; put the eighth sphere's centre on the axis at height h.",
  ["The hexagon's corners are 2 from the centre, so the big sphere has radius 2 + 1 = 3.", "Touching the big sphere: h + r = 3. Touching a small one: sqrt(4 + h^2) = 1 + r.", "With h = 3 - r: 4 + (3 - r)^2 = (1 + r)^2 gives 12 = 8r, r = 3/2."],
  "h = 3/2: sqrt(4 + 9/4) = 5/2 = 1 + 3/2.",
  "Putting the eighth sphere at the centre (h = 0) gives r = 1, which doesn't touch the big sphere.",
  ["sqrt(2)", "3/2", "5/3", "sqrt(3)", "2"])

q(A + "19", "Triangle ABC has AB = 86 and AC = 97. The circle centred at A through B meets BC again at X, and BX and CX are whole numbers. Find BC.",
  "(D) 61",
  "Power of the point C: CX x CB = AC^2 - AB^2.",
  ["CX x CB = 97^2 - 86^2 = 2013 = 3 x 11 x 61.", "BC must be less than 86 + 97 = 183 and more than CX; the factor pairs (CX, CB) are (1, 2013), (3, 671), (11, 183), (33, 61).", "Only (33, 61) gives a real triangle: BC = 61, BX = 28."],
  "BX = 28 is shorter than the diameter 172, so X can lie on the circle.",
  "Picking BC = 183 makes A, B, C lie on one line.",
  ["11", "28", "33", "61", "72"])

q(A + "20", "On {1, ..., 19}, a > b means a is 1 to 9 steps ahead of b going round a circle of 19. How many ordered triples (x, y, z) have x > y, y > z and z > x?",
  "(B) 855",
  "Each pair is ordered exactly one way, and each number beats exactly 9 others; count cyclic triangles.",
  ["Total triples of numbers: C(19, 3) = 969.", "A triple is not cyclic exactly when one number beats both others; that number can be any of 19 and the two others any 2 of its 9: 19 x 36 = 684.", "Cyclic sets: 969 - 684 = 285; each gives 3 ordered triples: 855."],
  "A code count over all 19^3 triples finds 855.",
  "Forgetting that each cyclic set gives 3 orderings gives 285.",
  ["810", "855", "900", "950", "988"])

q(A + "21", "A = log(2013 + log(2012 + log(2011 + ... + log(3 + log 2)...))) with base-10 logs. Which interval holds A?",
  "(A) (log 2016, log 2017)",
  "The inner nest is only about log 2012, which is about 3.3.",
  ["Every inner layer log(n + ...) for large n is about log n, roughly 3.3.", "So A = log(2013 + 3.30...) = log(2016.3...).", "That is between log 2016 and log 2017."],
  "A code evaluation gives A = 3.30456, between log 2016 = 3.30449 and log 2017 = 3.30471.",
  "Thinking the inner logs add up to something large.",
  ["(log 2016, log 2017)", "(log 2017, log 2018)", "(log 2018, log 2019)", "(log 2019, log 2020)", "(log 2020, log 2021)"])

q(A + "22", "A 6-digit palindrome n is chosen at random. What is the probability that n/11 is also a palindrome?",
  "(E) 11/30",
  "Every 6-digit palindrome is a multiple of 11; n/11 is a palindrome when 11 times a 5-digit palindrome xyzyx makes no carries.",
  ["11 x (xyzyx) has digits x, x + y, y + z, z + y, y + x, x when nothing carries, a 6-digit palindrome.", "No carries needs x + y <= 9 and y + z <= 9 (x from 1).", "For each y: (9 - y) choices of x and (10 - y) of z; the sum over y = 0 to 8 is 330.", "Probability 330/900 = 11/30."],
  "A code check of all 900 palindromes finds 330 with palindromic quotients.",
  "Counting all multiples of 11 gives probability 1.",
  ["8/25", "33/100", "7/20", "9/25", "11/30"])

q(A + "24", "Three different segments are chosen at random from the 66 segments joining vertices of a regular 12-gon. What is the probability their lengths form a triangle with positive area?",
  "(E) 223/286",
  "The segments have 6 possible lengths (12 each, and 6 diameters); count the triples that fail the triangle inequality.",
  ["Chord lengths are 2 sin(k x 15 degrees) for k = 1 to 6.", "A triple fails when the two shorter lengths add to no more than the longest.", "Listing all C(66, 3) = 45760 triples by length type, 10080 fail (computed by code), leaving 35680.", "35680/45760 = 223/286."],
  "A code check of every triple gives 223/286.",
  "Treating the 6 lengths as equally common forgets there are only 6 diameters.",
  ["553/715", "443/572", "111/143", "81/104", "223/286"])

q(A + "25", "f(z) = z^2 + iz + 1. How many z with positive imaginary part make both the real and imaginary parts of f(z) whole numbers between -10 and 10?",
  "(A) 399",
  "Complete the square: f(z) = (z + i/2)^2 + 5/4, so each value a + bi has exactly one z above the axis when a condition holds.",
  ["z = -i/2 + s where s^2 = w = (a - 5/4) + bi.", "Take the root s with Im s >= 0; Im z > 0 needs Im s > 1/2, which works out to b^2 > a - 1.", "Of the 441 pairs (a, b), the failing ones have a >= b^2 + 1: 10 for b = 0, 9 each for b = +/-1, 6 each for b = +/-2, 1 each for b = +/-3: 42.", "441 - 42 = 399."],
  "A code count of all 441 pairs gives 399.",
  "Counting both square roots gives about twice as many, but only one has Im z > 0.",
  ["399", "401", "413", "431", "441"])
