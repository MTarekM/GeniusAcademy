"""AMC 12A 2002: our own restatements and student-friendly solutions.

21 of 25 problems (5, 8, 19 and 25 depend on the official pictures and stay as links).
Answers match the official key; searches were rechecked by code on 2026-12-15.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2002-Q"

q(A + "1", "Find the sum of all roots of (2x + 3)(x − 4) + (2x + 3)(x − 6) = 0.", "(A) 7/2",
  "Both terms share the factor (2x + 3), so factor it out before expanding anything.",
  ["(2x + 3)[(x − 4) + (x − 6)] = (2x + 3)(2x − 10) = 0.", "The roots are −3/2 and 5, which add to 7/2."],
  "Expanding gives 4x² − 14x − 30; the sum of roots is 14/4 = 7/2.",
  "Cancelling (2x + 3) from both sides as if it could not be zero loses the root −3/2.",
  ["7/2", "4", "5", "7", "13"])

q(A + "2", "Cindy should have subtracted 3 from a number and divided by 9. Instead she subtracted 9 and divided by 3, getting 43. What is the right answer?",
  "(A) 15",
  "Undo her wrong steps to find the original number, then do the right steps.",
  ["(x − 9)/3 = 43 gives x = 138.", "(138 − 3)/9 = 135/9 = 15."],
  "(138 − 9)/3 = 43, as stated.",
  "Answering 138, the starting number, instead of the requested result.",
  ["15", "34", "43", "51", "138"])

q(A + "3", "Usually 2^2^2^2 means 2^(2^(2^2)) = 65536. If the powers are grouped in other ways, how many other values can appear?",
  "(B) 1",
  "List the five ways to group four 2s and compute each.",
  ["2^(2^(2^2)) = 2¹⁶ and 2^((2^2)^2) = 2¹⁶: both 65536.",
   "((2^2)^2)^2, (2^(2^2))^2 and (2^2)^(2^2) all equal 256.",
   "So the only other value is 256."],
  "Five groupings give the values 65536, 65536, 256, 256, 256.",
  "Counting groupings instead of different values.",
  ["0", "1", "2", "3", "4"])

q(A + "4", "An angle's complement is 25% of its supplement. Find the angle.", "(B) 60°",
  "Write both in terms of the angle x and set up one equation.",
  ["90 − x = (180 − x)/4.", "360 − 4x = 180 − x, so x = 60."],
  "Complement 30, supplement 120, and 30 is a quarter of 120.",
  "Mixing up complement (to 90°) and supplement (to 180°).",
  ["48", "60", "75", "120", "150"])

q(A + "6", "For how many positive integers m is there at least one positive integer n with mn ≤ m + n?", "(E) infinitely many",
  "Try the smallest n first.",
  ["With n = 1 the inequality says m ≤ m + 1, which is always true.", "So every positive m works."],
  "In general mn ≤ m + n is (m − 1)(n − 1) ≤ 1, and n = 1 makes the left side 0.",
  "Looking for n bigger than 1 and concluding only small m work.",
  ["4", "6", "9", "12", "infinitely many"])

q(A + "7", "A 45° arc of circle A has the same length as a 30° arc of circle B. Find the ratio of A's area to B's.", "(A) 4/9",
  "Arc length is (angle/360) times circumference, so equal arcs link the two radii.",
  ["45 · r_A = 30 · r_B, so r_A/r_B = 2/3.", "Areas go with the square of the radius: 4/9."],
  "Circle A must be the smaller one (it needs a bigger angle for the same length), and 4/9 < 1.",
  "Forgetting to square the ratio and answering 2/3.",
  ["4/9", "2/3", "5/6", "3/2", "9/4"])

q(A + "9", "30 files must go on disks of 1.44 MB each, without splitting a file: 3 files of 0.8 MB, 12 of 0.7 MB and 15 of 0.4 MB. What is the fewest disks needed?",
  "(B) 13",
  "Show a packing with 13 disks, then show 12 cannot work by counting how many files a disk can hold.",
  ["Packing: three disks with 0.8 + 0.4, six disks with 0.7 + 0.7, four disks with 0.4 + 0.4 + 0.4 (12 files). That is 13.",
   "Why not fewer: a disk with an 0.8 file holds at most one more file, and an 0.8 cannot share with an 0.7. So the three 0.8 files use 3 disks holding at most 6 files.",
   "Any disk with an 0.7 file holds at most 2 files, and any disk holds at most 3. The other 24 files need disks k with an 0.7 (k ≥ 6) and the rest; 2k + 3(rest) ≥ 24 forces at least 10 more disks.",
   "So at least 13 disks."],
  "Total size 16.8 MB needs at least 12 disks by space alone, so the file-count argument is what rules out 12.",
  "Dividing total size by 1.44 and stopping at 12.",
  ["12", "13", "14", "15", "16"])

q(A + "10", "Cup 1 has 4 oz of coffee and cup 2 has 4 oz of cream. Half the coffee is poured into cup 2 and stirred, then half of cup 2 is poured back. What fraction of cup 1 is now cream?",
  "(D) 2/5",
  "Keep a small table of coffee and cream in each cup after each pour.",
  ["After pour 1: cup 1 has 2 coffee; cup 2 has 2 coffee and 4 cream.",
   "Half of cup 2 is 1 coffee and 2 cream, poured into cup 1.",
   "Cup 1 now has 3 coffee and 2 cream: cream is 2/5."],
  "Total liquid is still 8 oz: cup 1 holds 5, cup 2 holds 3.",
  "Assuming the cream returned is half of the original 4 oz, without the coffee mixed in.",
  ["1/4", "1/3", "3/8", "2/5", "1/2"])

q(A + "11", "Driving at 40 mph Mr. Bird is 3 minutes late; at 60 mph he is 3 minutes early. What speed gets him there on time?",
  "(B) 48",
  "The two times differ by 6 minutes; that fixes the distance.",
  ["d/40 − d/60 = 6 minutes = 1/10 hour, so d/120 = 1/10 and d = 12 miles.",
   "At 40 mph the trip takes 18 minutes, so the on-time trip takes 15 minutes.",
   "12 miles in 1/4 hour is 48 mph."],
  "At 60 mph: 12 minutes, which is 3 early. Good.",
  "Averaging 40 and 60 to get 50; equal times, not equal distances, would be needed for that.",
  ["45", "48", "50", "55", "58"])

q(A + "12", "Both roots of x² − 63x + k = 0 are prime. How many values can k have?", "(B) 1",
  "The roots add to 63, an odd number, so one root is even.",
  ["The only even prime is 2, so the roots are 2 and 61.", "k is their product, 122. One value."],
  "61 is prime, and 2 + 61 = 63.",
  "Searching all prime pairs; parity settles it at once.",
  ["0", "1", "2", "4", "more than 4"])

q(A + "13", "Two different positive numbers a and b each differ from their reciprocal by 1. Find a + b.", "(C) √5",
  "'Differs by 1' allows either x − 1/x = 1 or 1/x − x = 1; each gives one positive number.",
  ["x − 1/x = 1 gives x² − x − 1 = 0, positive root (1 + √5)/2.",
   "1/x − x = 1 gives x² + x − 1 = 0, positive root (√5 − 1)/2.",
   "Their sum is √5."],
  "(1 + √5)/2 ≈ 1.618 and its reciprocal 0.618 differ by 1.",
  "Using only one equation and finding just one positive number.",
  ["1", "2", "√5", "√6", "3"])

q(A + "14", "Let f(n) = log base 2002 of n². What is f(11) + f(13) + f(14)?", "(D) N = 2",
  "Adding logs multiplies their insides, and 11 · 13 · 14 = 2002.",
  ["f(11) + f(13) + f(14) = log₂₀₀₂ (11 · 13 · 14)².", "That is log₂₀₀₂ 2002² = 2."],
  "2002 = 2 · 7 · 11 · 13 and 14 = 2 · 7.",
  "Forgetting the square and answering 1.",
  ["N < 1", "N = 1", "1 < N < 2", "N = 2", "N > 2"])

q(A + "15", "Eight integers have mean, median, unique mode and range all equal to 8. How large can the largest one be?",
  "(D) 14",
  "The largest is the smallest plus 8, so make the smallest as large as the other rules allow.",
  ["The sum is 64. The middle two average to 8 and 8 must appear more often than anything else.",
   "Try smallest 6, largest 14: 6, 6, 6, 8, 8, 8, 8, 14 adds to 64, has median 8 and 8 appears four times.",
   "Largest 15 would make the smallest 7. Then every number is at least 7, the middle two add to 16 and the two after them are at least 8, so the sum is at least 7 + 7 + 7 + 16 + 8 + 8 + 15 = 68, more than 64."],
  "A computer search over all lists confirms 14 is the best.",
  "Ignoring that the mode must be unique, which limits how many small equal numbers you may use.",
  ["11", "12", "13", "14", "15"])

q(A + "16", "Tina picks two different numbers from 1 to 5. Sergio picks one number from 1 to 10. What is the chance Sergio's number is bigger than Tina's sum?",
  "(A) 2/5",
  "For a fixed sum s, Sergio wins with chance (10 − s)/10. Average this over Tina's 10 pairs.",
  ["Tina's 10 sums are 3, 4, 5, 5, 6, 6, 7, 7, 8, 9, which add to 60.",
   "Average of (10 − s)/10: (100 − 60)/100 = 2/5."],
  "Each number 1 to 5 appears in 4 pairs, so the sums add to 4 · 15 = 60.",
  "Counting 'at least as big' instead of 'bigger'.",
  ["2/5", "9/20", "1/2", "11/20", "24/25"])

q(A + "17", "Some sets of primes use each of the digits 1 to 9 exactly once, like {7, 83, 421, 659}. What is the smallest possible sum?",
  "(B) 207",
  "A prime bigger than 2 cannot end in 4, 6 or 8, so those digits must sit in tens places or higher.",
  ["Put 4, 6, 8 in tens places: they contribute at least 40 + 60 + 80 = 180.",
   "The other digits 1, 2, 3, 5, 7, 9 add 27 if all are in units places. Minimum 207.",
   "It is reached: {2, 3, 5, 41, 67, 89}."],
  "41, 67 and 89 are prime, and 2 + 3 + 5 + 41 + 67 + 89 = 207.",
  "Treating 2 like 4, 6 and 8; 2 is prime by itself.",
  ["193", "207", "225", "252", "447"])

q(A + "18", "Circles (x − 10)² + y² = 36 and (x + 15)² + y² = 81 are given. Find the shortest segment that touches the first circle at P and the second at Q.",
  "(C) 20",
  "The shortest common tangent is an inner one, crossing between the circles. Use the right triangle formed with the line of centres.",
  ["The centres are 25 apart; the radii are 6 and 9.",
   "For an inner tangent, slide one radius across: the triangle has hypotenuse 25 and one leg 6 + 9 = 15.",
   "PQ = √(625 − 225) = 20."],
  "The outer tangent is √(625 − 9) ≈ 24.8, longer, so the inner one is the shortest.",
  "Using the difference of the radii (outer tangent) when the question asks for the shortest.",
  ["15", "18", "20", "21", "24"])

q(A + "20", "a and b are digits, not both 9 and not both 0. The repeating decimal 0.ababab… is written in lowest terms. How many different denominators are possible?",
  "(C) 5",
  "0.ababab… = (10a + b)/99, so the denominator divides 99.",
  ["99 = 3² · 11 has divisors 1, 3, 9, 11, 33, 99.",
   "Denominator 1 would need the number to be 0 or 1, which the rules exclude.",
   "The others all occur (for example 33/99 = 1/3, 11/99 = 1/9, 9/99 = 1/11, 3/99 = 1/33, 1/99), so there are 5."],
  "Each of 3, 9, 11, 33, 99 has an example above.",
  "Counting 1 as a denominator.",
  ["3", "4", "5", "8", "9"])

q(A + "21", "The sequence 4, 7, 1, 8, 9, 7, 6, … continues with each term the units digit of the sum of the two before it. When does the running total first pass 10,000?",
  "(B) 1999",
  "Units digits of a two-term rule must repeat. Find the period and the sum of one period.",
  ["The terms repeat every 12: 4, 7, 1, 8, 9, 7, 6, 3, 9, 2, 1, 3, then 4, 7 again. One period adds to 60.",
   "166 periods = 1992 terms with total 9960.",
   "Adding 4, 7, 1, 8, 9, 7, 6 gives 9964, 9971, 9972, 9980, 9989, 9996, 10002. So term 1999."],
  "A direct computer run of the sequence also stops at term 1999.",
  "Dividing 10000 by 60 and multiplying back by 12 without finishing the last partial period.",
  ["1992", "1999", "2001", "2002", "2004"])

q(A + "22", "Triangle ABC has a right angle at C, angle B = 60° and AB = 10. P is a random point inside, and BP is extended to meet AC at D. What is the chance BD > 5√2?",
  "(C) (3 − √3)/3",
  "BD depends only on where D lands on AC, and D lands in a part of AC with chance equal to that part's share of AC.",
  ["BC = 5 and AC = 5√3. BD² = 25 + CD², so BD > 5√2 means CD > 5.",
   "Points P with CD > 5 fill the triangle from B over the part of AC beyond 5 from C.",
   "That triangle has the same height from B, so the chance is (5√3 − 5)/(5√3) = (3 − √3)/3."],
  "(3 − √3)/3 ≈ 0.42, a little under half, as the long part of AC is the far end.",
  "Treating the angle of BP as uniform; the point P is uniform, not the angle.",
  ["(2 − √2)/2", "1/3", "(3 − √3)/3", "1/2", "(5 − √5)/5"])

q(A + "23", "In triangle ABC, side AC meets the perpendicular bisector of BC at D, and BD bisects angle B. AD = 9 and DC = 7. Find the area of triangle ABD.",
  "(D) 14√5",
  "D on the perpendicular bisector of BC means DB = DC. Combined with the bisector, this gives similar triangles.",
  ["DB = DC = 7, so angle DBC = angle DCB. The bisector makes angle ABD equal to those too.",
   "Triangles ABD and ACB share angle A and have angle ABD = angle ACB, so they are similar: AB/AC = AD/AB.",
   "AB² = 9 · 16 = 144, so AB = 12.",
   "Triangle ABD has sides 12, 9, 7. Heron: s = 14, area = √(14 · 2 · 5 · 7) = √980 = 14√5."],
  "12² = 144 = 9 · 16 confirms the similarity ratio 3 : 4.",
  "Using the angle bisector theorem alone; it needs BC, which we do not have.",
  ["14", "21", "28", "14√5", "28√5"])

q(A + "24", "How many ordered pairs of real numbers (a, b) satisfy (a + bi)²⁰⁰² = a − bi?", "(E) 2004",
  "Write z = a + bi. The equation is z²⁰⁰² = z̄. Look at sizes first, then angles.",
  ["Taking sizes: |z|²⁰⁰² = |z|, so |z| = 0 or |z| = 1.",
   "z = 0 works.", "If |z| = 1 then z̄ = 1/z, so z²⁰⁰³ = 1, which has 2003 solutions.",
   "Total 2004."],
  "z = 1 works: 1²⁰⁰² = 1 = 1̄.",
  "Forgetting z = 0, and answering 2003, which is not even offered.",
  ["1001", "1002", "2001", "2002", "2004"])
