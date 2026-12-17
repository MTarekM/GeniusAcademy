"""AMC 12B 2009: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2009-Q"

q(A + "1", "On each of 5 workdays a worker buys a 50-cent muffin or a 75-cent bagel. The week's total is a whole number of dollars. How many bagels were bought?",
  "(B) 2",
  "Start from 5 muffins (250 cents); each swap to a bagel adds 25 cents.",
  ["With b bagels the total is 250 + 25b cents.", "This must be a multiple of 100, and b is between 0 and 5.", "Only b = 2 works: 300 cents = $3."],
  "2 bagels + 3 muffins = 150 + 150 = 300 cents.",
  "Stopping at a total that is a whole number of quarters, not dollars, gives other answers.",
  ["1", "2", "3", "4", "5"])

q(A + "2", "A painter had just enough paint for 30 equal rooms. Three cans fell off the truck, leaving enough for 25 rooms. How many cans were used for the 25 rooms?",
  "(C) 15",
  "Three cans were worth 5 rooms.",
  ["30 - 25 = 5 rooms lost with 3 cans, so 1 room needs 3/5 of a can.", "25 rooms need 25 x 3/5 = 15 cans."],
  "30 rooms would need 18 cans, and 18 - 3 = 15.",
  "Answering 18 gives the cans before the loss.",
  ["10", "12", "15", "18", "25"])

q(A + "3", "Twenty percent less than 60 is one third more than what number?",
  "(D) 36",
  "Find 20% less than 60, then undo 'one third more' by dividing by 4/3.",
  ["20% less than 60 is 0.8 x 60 = 48.", "(4/3)x = 48, so x = 36."],
  "36 plus a third of 36 (12) is 48.",
  "Subtracting a third of 48 gives 32, which is not the number that grows to 48.",
  ["16", "30", "32", "36", "48"])

q(A + "4", "A 25 m by 5 m rectangular yard has two equal isosceles right-triangle flower beds at its ends; the rest is a trapezoid with parallel sides 15 m and 25 m. What fraction of the yard is flower beds?",
  "(C) 1/5",
  "The 10 m difference is split between the two triangles, so each has legs 5.",
  ["Each triangle's leg is (25 - 15)/2 = 5 m, so its area is (1/2)(5)(5) = 12.5.", "Two beds: 25 m^2. The yard is 25 x 5 = 125 m^2.", "Fraction = 25/125 = 1/5."],
  "The trapezoid's area (15 + 25)/2 x 5 = 100 plus 25 makes 125.",
  "Using legs of 10 m gives beds bigger than half the yard.",
  ["1/8", "1/6", "1/5", "1/4", "1/3"])

q(A + "5", "A child has two older twin brothers. The product of the three ages is 128. What is the sum of the ages?",
  "(D) 18",
  "128 = 2^7; the twins' age squared must divide it and be bigger than the child's age.",
  ["Twin age t and child age k with t^2 k = 128 and k < t.", "t = 2 (k = 32), t = 4 (k = 8) and t = 8 (k = 2) are the options; only t = 8 has the twins older.", "Sum = 8 + 8 + 2 = 18."],
  "8 x 8 x 2 = 128 and 8 > 2.",
  "Taking t = 4, k = 8 ignores that the brothers are older.",
  ["10", "12", "16", "18", "24"])

q(A + "6", "By inserting brackets into 2 x 3 + 4 x 5, how many different values can be made?",
  "(C) 4",
  "List where the addition can happen relative to the two multiplications.",
  ["No change: 6 + 20 = 26.", "(2 x 3 + 4) x 5 = 50.", "2 x (3 + 4) x 5 = 70.", "2 x (3 + 4 x 5) = 46.", "Every other bracketing repeats one of these, so there are 4 values."],
  "A code check of all bracketings finds exactly 26, 46, 50 and 70.",
  "Counting bracketings rather than distinct values gives more than 4.",
  ["2", "3", "4", "5", "6"])

q(A + "7", "A price rises 20%, falls 20%, rises 25%, then falls x% and ends where it began. To the nearest whole number, what is x?",
  "(B) 17",
  "Multiply the factors: 1.2 x 0.8 x 1.25.",
  ["1.2 x 0.8 = 0.96 and 0.96 x 1.25 = 1.2.", "To return to 1 the last step must multiply by 1/1.2 = 5/6.", "That is a fall of 1/6, about 16.7%, so x = 17."],
  "1.2 x (1 - 0.1667) = 1.",
  "Assuming up 20% then down 20% cancels, which gives 20.",
  ["12", "17", "20", "25", "35"])

q(A + "8", "A bucket two-thirds full of water weighs a kg; half full it weighs b kg. What does it weigh when full?",
  "(E) 3a - 2b",
  "The difference a - b is the weight of one sixth of the water.",
  ["2/3 - 1/2 = 1/6, so a full load of water weighs 6(a - b).", "Half-full weight b = bucket + 3(a - b), so the bucket is b - 3(a - b) = 4b - 3a.", "Full: (4b - 3a) + 6(a - b) = 3a - 2b."],
  "Try bucket 1 kg, water 6 kg: a = 5, b = 4, and 3a - 2b = 7.",
  "Treating a and b as water only and forgetting the bucket.",
  ["(2/3)a + (1/3)b", "(3/2)a - (1/2)b", "(3/2)a + b", "(3/2)a + 2b", "3a - 2b"])

q(A + "9", "Triangle ABC has A = (3,0), B = (0,3), and C somewhere on the line x + y = 7. Find its area.",
  "(A) 6",
  "AB lies on x + y = 3, parallel to x + y = 7, so the height is the same wherever C is.",
  ["The distance between the lines x + y = 3 and x + y = 7 is 4/sqrt(2) = 2 sqrt(2).", "AB = 3 sqrt(2).", "Area = (1/2)(3 sqrt 2)(2 sqrt 2) = 6."],
  "Take C = (7, 0): base from (3,0) to (7,0) is 4, height 3, area 6.",
  "Using the vertical gap (4) as the height overstates the area.",
  ["6", "8", "10", "12", "14"])

q(A + "10", "A 12-hour clock shows a 9 wherever it should show a 1 (so 1:16 appears as 9:96). For what fraction of the day is the display correct?",
  "(A) 1/2",
  "The time shows correctly only if neither the hour nor the minutes contain a 1; the two parts are independent.",
  ["Hours 1, 10, 11 and 12 contain a 1, so 8 of 12 hours are fine: 2/3.", "Minutes: the tens digit must avoid 1 (5 of 6 choices) and the units digit must avoid 1 (9 of 10): 45 of 60 = 3/4.", "Fraction = 2/3 x 3/4 = 1/2."],
  "Over 12 hours, 8 x 45 = 360 good minutes out of 720.",
  "Forgetting that 12 contains a 1 gives 3/4 for the hours.",
  ["1/2", "5/8", "3/4", "5/6", "9/10"])

q(A + "11", "Each day starting Monday, a quart of seed mix that is 25% millet goes into a feeder. Each day the birds eat 25% of the millet and all the other seed. On which day, right after filling, is more than half the seed millet?",
  "(D) Friday",
  "Other seed is always just the fresh 3/4 quart, so we need more than 3/4 quart of millet.",
  ["Millet just after filling on day n: M(n) = 0.75 M(n - 1) + 0.25 with M(1) = 0.25, so M(n) = 1 - 0.75^n.", "Need 1 - 0.75^n > 0.75, i.e. 0.75^n < 0.25.", "0.75^4 = 0.316 and 0.75^5 = 0.237, so n = 5: Friday."],
  "Day 5: millet 0.763 quart against 0.75 quart of other seed.",
  "Counting Monday as day 0 shifts the answer to Saturday.",
  ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"])

q(A + "12", "The 5th and 8th terms of a geometric sequence of real numbers are 7! and 8!. Find the first term.",
  "(E) 315",
  "Three steps from term 5 to term 8 multiply by 8, so the ratio is 2.",
  ["r^3 = 8!/7! = 8, so r = 2 (the only real cube root).", "Term 1 = 7!/r^4 = 5040/16 = 315."],
  "315 x 2^4 = 5040 = 7!.",
  "Dividing by r^5 instead of r^4 counts one step too many.",
  ["60", "75", "120", "225", "315"])

q(A + "13", "Triangle ABC has AB = 13, AC = 15 and altitude 12 to BC. Find the sum of the two possible lengths of BC.",
  "(D) 18",
  "The foot of the altitude splits off two right triangles: 5-12-13 and 9-12-15.",
  ["From B to the foot: sqrt(13^2 - 12^2) = 5. From C to the foot: sqrt(15^2 - 12^2) = 9.", "If the foot lies between B and C, BC = 14; if outside, BC = 9 - 5 = 4.", "Sum = 14 + 4 = 18."],
  "Both triangles are real: one acute, one with an obtuse angle at B.",
  "Missing the obtuse case gives 14 alone.",
  ["15", "16", "17", "18", "19"])

q(A + "14", "Five unit squares form a staircase: squares at [0,1]x[0,1] and [1,2]x[0,1], then [1,2]x[1,2] and [2,3]x[1,2], then [2,3]x[2,3]. A line from (c, 0) to (3, 3) splits the shape into two equal areas. Find c.",
  "(C) 2/3",
  "The part to the right of the line is the triangle under it minus the missing square at [2,3]x[0,1].",
  ["The triangle with corners (c,0), (3,0), (3,3) has area 3(3 - c)/2.", "Of that, the square [2,3]x[0,1] is not part of the shape, so the shape's area to the right is 3(3 - c)/2 - 1.", "Set this to half of 5: 3(3 - c)/2 - 1 = 5/2 gives 3 - c = 7/3, so c = 2/3."],
  "Row by row the right-hand areas are 17/18, 21/18 and 7/18, adding to 45/18 = 5/2.",
  "Forgetting to subtract the missing square gives c = 4/3.",
  ["1/2", "3/5", "2/3", "3/4", "4/5"])

q(A + "15", "For 0 < r < 3, which equation has the largest solution x: 3(1 + r)^x = 7, 3(1 + r/10)^x = 7, 3(1 + 2r)^x = 7, 3(1 + sqrt r)^x = 7, 3(1 + 1/r)^x = 7?",
  "(B) 3(1 + r/10)^x = 7",
  "All say base^x = 7/3; the smallest base needs the biggest power.",
  ["x = log(7/3)/log(base), and every base is bigger than 1, so smaller base means larger x.", "r/10 is less than r, less than 2r, and less than sqrt r (for r < 1 sqrt r > r; for 1 <= r < 3 sqrt r >= 1 > r/10).", "r/10 < 1/r because r^2 < 10. So 1 + r/10 is the smallest base."],
  "With r = 1: bases 2, 1.1, 3, 2, 2, and 1.1 is smallest.",
  "Picking the biggest base gives the smallest x.",
  ["3(1 + r)^x = 7", "3(1 + r/10)^x = 7", "3(1 + 2r)^x = 7", "3(1 + sqrt r)^x = 7", "3(1 + 1/r)^x = 7"])

q(A + "16", "Trapezoid ABCD has AD parallel to BC, BD = 1, angle DBA = 23 degrees, angle BDC = 46 degrees and BC : AD = 9 : 5. Find CD.",
  "(B) 4/5",
  "Extend BA and CD to meet at E: the 23 and 46 degree angles make triangle BDE isosceles.",
  ["Since AD is shorter, lines BA and CD meet at a point E beyond A and D.", "Angle BDE = 180 - 46 = 134 and angle DBE = 23, so angle BED = 23 too, giving DE = DB = 1.", "Triangles EAD and EBC are similar (AD parallel to BC) with ratio 5 : 9, so ED : EC = 5 : 9 and EC = 9/5.", "CD = EC - ED = 9/5 - 1 = 4/5."],
  "The 5 : 9 ratio also matches EA : EB, consistent with the similar triangles.",
  "Missing the isosceles triangle and trying the law of sines with 23 and 46 degree values by hand is slow and error-prone.",
  ["7/9", "4/5", "13/15", "8/9", "14/15"])

q(A + "17", "Each face of a cube gets a stripe joining the midpoints of one pair of opposite edges, chosen at random and independently. What is the probability that some stripe runs all the way round the cube?",
  "(B) 3/16",
  "A loop goes round one of three axes and uses the four faces around that axis.",
  ["There are 2^6 = 64 equally likely patterns.", "For a loop round a given axis, the 4 side faces each need the one matching direction; the top and bottom are free: 4 patterns.", "Two different loops would need some face striped both ways, so they never overlap: 3 x 4 = 12 patterns.", "Probability = 12/64 = 3/16."],
  "Each axis's 4 patterns are distinct, and 3 x 4 = 12.",
  "Counting 3 x 1 and forgetting the free top and bottom faces gives 3/64.",
  ["1/8", "3/16", "1/4", "3/8", "1/2"])

q(A + "18", "Two runners start together on a circular track: one goes anticlockwise with 90-second laps, the other clockwise with 80-second laps. At a random moment between 10 and 11 minutes, a photo shows the quarter of the track centred on the start. What is the probability both runners are in the photo?",
  "(C) 3/16",
  "A runner is in the photo within 1/8 of a lap of the start, i.e. within 1/8 of a lap-time of finishing a lap.",
  ["First runner: within 90/8 = 11.25 s of a multiple of 90. Between 600 and 660 s the nearest is 630, so 618.75 to 641.25.", "Second runner: within 80/8 = 10 s of a multiple of 80. The nearest is 640, so 630 to 650.", "Both: 630 to 641.25, which is 11.25 seconds of the 60.", "Probability = 11.25/60 = 3/16."],
  "A fine time-step simulation gives 0.1875.",
  "Measuring from the 0 mark instead of the 10-minute mark lines up the wrong laps.",
  ["1/16", "1/8", "3/16", "1/4", "5/16"])

q(A + "19", "For positive whole n, f(n) = n^4 - 360n^2 + 400. Find the sum of all values of f(n) that are prime.",
  "(E) 802",
  "Complete the square to factor: (n^2 + 20)^2 - (20n)^2.",
  ["f(n) = (n^2 - 20n + 20)(n^2 + 20n + 20).", "For a prime, the smaller factor must be 1: n^2 - 20n + 20 = 1 gives n = 1 or 19.", "f(1) = 41 and f(19) = 761, both prime. Sum = 802."],
  "A code search over n up to 40 finds only these two primes.",
  "Allowing the factor -1 gives negative values, which are not primes.",
  ["794", "796", "798", "800", "802"])

q(A + "20", "A convex polyhedron with n vertices has 100 edges. Near each vertex a plane cuts off a small pyramid, cutting only the edges at that vertex, and no two planes meet on or inside the solid. How many edges does the new solid have?",
  "(C) 300",
  "Each old edge survives (shorter), and each cut adds as many edges as the vertex had.",
  ["The 100 original edges remain, just trimmed.", "Cutting a vertex of degree d adds a d-sided face, so d new edges.", "The degrees add to twice the edges: 200 new edges. Total 300."],
  "For a cube (12 edges, 8 vertices of degree 3), truncation gives 12 + 24 = 36 edges, three times 12.",
  "Answering 200 forgets the original edges.",
  ["200", "2n", "300", "400", "4n"])

q(A + "21", "Ten people sit in a row of 10 seats, stand up, and sit again, each in their old seat or a next-door one. How many seatings are possible?",
  "(A) 89",
  "Look at the person at one end: either they stay, or they swap with their neighbour.",
  ["Let w(n) be the count for n seats. The end person stays (w(n - 1) ways) or swaps with the neighbour (w(n - 2) ways).", "w(1) = 1, w(2) = 2, so w(n) = w(n - 1) + w(n - 2): 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.", "w(10) = 89."],
  "For 3 seats the 3 seatings are: nobody moves, swap 1-2, swap 2-3.",
  "Thinking three people can rotate; a rotation moves someone two seats.",
  ["89", "90", "120", "2^10", "2^2 3^8"])

q(A + "22", "Parallelogram ABCD has area 1,000,000, A = (0,0), and its other vertices in the first quadrant. B is a lattice point on y = x and D a lattice point on y = kx for a whole number k > 1. How many such parallelograms are there?",
  "(C) 784",
  "Write B = (b, b) and D = (d, kd); the area is bd(k - 1).",
  ["Area = |b(kd) - b(d)| = bd(k - 1) = 10^6, with b, d, k - 1 positive whole numbers.", "So we count ordered triples with product 2^6 5^6.", "Share the six 2s among three numbers: C(8,2) = 28 ways; same for the 5s.", "Total 28 x 28 = 784."],
  "A code sum over the divisors of 10^6 gives 784.",
  "Counting unordered triples undercounts.",
  ["49", "720", "784", "2009", "2048"])

q(A + "23", "S is the square of complex numbers x + iy with -1 <= x, y <= 1. A point z is picked at random in S. What is the probability that (3/4 + 3i/4) z is also in S?",
  "(D) 7/9",
  "Undoing the multiplication turns S into a diamond |x| + |y| <= 4/3; find how much of S lies inside it.",
  ["Multiplying by 3/4 + 3i/4 rotates by 45 degrees and scales by 3 sqrt(2)/4.", "So z must lie in the diamond |x| + |y| <= 4/3.", "The square sticks out at its four corners in triangles with legs 2/3, each of area 2/9, total 8/9.", "Probability = (4 - 8/9)/4 = 7/9."],
  "z = 1 + i gives 3i/2, outside S, and indeed |1| + |1| = 2 > 4/3.",
  "Forgetting the 45-degree turn and only scaling gives probability 1.",
  ["1/2", "2/3", "3/4", "7/9", "7/8"])

q(A + "24", "How many x in [0, pi] satisfy arcsin(sin 6x) = arccos(cos x)?",
  "(B) 4",
  "On [0, pi] the right side is just x, and the left side is at most pi/2, so x <= pi/2; then unfold arcsin piece by piece.",
  ["arcsin(sin y) equals y, pi - y, y - 2pi or 3pi - y as y = 6x runs through [0, 3pi].", "Solve each against x: 6x = x gives 0; pi - 6x = x gives pi/7; 6x - 2pi = x gives 2pi/5; 3pi - 6x = x gives 3pi/7.", "Each solution lands in the right piece, so there are 4."],
  "A fine numeric scan of [0, pi] finds sign changes at 0, 0.449, 1.257 and 1.346.",
  "Writing arcsin(sin 6x) = 6x everywhere gives only x = 0.",
  ["3", "4", "5", "6", "7"])

q(A + "25", "G is the set of lattice points (x, y) with 3 <= |x| <= 7 and 3 <= |y| <= 7 (four 5-by-5 blocks). How many squares with side at least 6 have all four corners in G?",
  "(E) 225",
  "Any two corners are at least 6 apart, more than a block's diagonal, so the square has one corner in each block.",
  ["Name the corner in the lower-left block V and the side from V to the lower-right block (10 + a, b).", "The four corners must each fit in a 5-wide range; in x the four constraints are shifts of each other by 0, b, -a and b - a, leaving 5 - |a| - |b| choices. The same holds in y.", "So each side vector gives (5 - |a| - |b|)^2 squares, for |a| + |b| <= 4.", "Sum: 25 + 4(16) + 8(9) + 12(4) + 16(1) = 225."],
  "A code search over all pairs of points finds 225 squares, every one with a corner in each block.",
  "Counting only squares with sides parallel to the axes gives 25.",
  ["125", "150", "175", "200", "225"])
