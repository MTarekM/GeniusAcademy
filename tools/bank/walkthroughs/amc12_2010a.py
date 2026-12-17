"""AMC 12A 2010: our own restatements and step-by-step solutions (answers checked by code)."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2010-Q"

q(A + "1", "Compute (20 - (2010 - 201)) + (2010 - (201 - 20)).",
  "(C) 40",
  "Open the brackets carefully; the 2010s and the 201s cancel.",
  ["First part: 20 - 2010 + 201.", "Second part: 2010 - 201 + 20.", "Adding: -2010 + 2010 and 201 - 201 cancel, leaving 20 + 20 = 40."],
  "Numerically: -1789 + 1829 = 40.",
  "Dropping a minus sign when opening the inner bracket.",
  ["-4020", "0", "40", "401", "4020"])

q(A + "2", "A ferry leaves every hour from 10 AM to its last trip at 3 PM. The first trip carries 100 tourists and each later trip one fewer. How many tourists go in total?",
  "(A) 585",
  "Count the trips first: 10, 11, 12, 1, 2, 3 is six trips.",
  ["Six trips carry 100, 99, 98, 97, 96, 95.", "Sum = 6 x (100 + 95)/2 = 585."],
  "Average 97.5 per trip times 6 trips.",
  "Counting 5 trips (3 - 10 as 5 hours) misses one.",
  ["585", "594", "672", "679", "694"])

q(A + "3", "A rectangle has half its area inside a square, and that shared part is 20% of the square's area. The rectangle's long side is horizontal and its overlap is a strip running fully across the square. What is the long side divided by the short side?",
  "(E) 10",
  "The overlap is a strip the full width of the square, with height equal to the rectangle's short side.",
  ["Square side s: overlap area 0.2 s^2 is a strip s wide, so the rectangle's short side is s/5.", "The overlap is half the rectangle, so the rectangle has area 0.4 s^2.", "Long side = 0.4 s^2 / (s/5) = 2s. Ratio = 2s / (s/5) = 10."],
  "With s = 25: strip 25 by 5 (area 125 = 20% of 625), rectangle 50 by 5 (area 250, half shared).",
  "Using 50% as the square's share mixes up the two percentages.",
  ["4", "5", "6", "8", "10"])

q(A + "4", "If x < 0, which of these must be positive: x/|x|, -x^2, -2^x, -x^(-1), cube root of x?",
  "(D) -x^(-1)",
  "Check the sign of each for a negative x such as -2.",
  ["x/|x| = -1, negative.", "-x^2 and -2^x are negative (a square and a power of 2 are positive).", "The cube root of a negative is negative.", "-1/x: 1/x is negative, so -1/x is positive."],
  "x = -2: -1/(-2) = 1/2 > 0.",
  "Thinking -2^x means (-2)^x.",
  ["x/|x|", "-x^2", "-2^x", "-x^(-1)", "cube root of x"])

q(A + "5", "In a 100-shot contest, after 50 shots one player leads by 50 points. Scores per shot are 10, 8, 4, 2 or 0, and the leader always scores at least 4. What is the least n such that n bullseyes in the leader's next shots guarantee victory?",
  "(C) 42",
  "Assume the worst: the leader scores 4 on the other shots and the rival scores 10 every time.",
  ["Leader's remaining total: 10n + 4(50 - n) = 200 + 6n.", "Rival's remaining total at most 500.", "Need 50 + 200 + 6n > 500, so 6n > 250 and n >= 42."],
  "n = 41 gives 50 + 446 = 496, short of 500; n = 42 gives 502.",
  "Assuming the leader scores 0 on the other shots ignores the guaranteed 4 points and gives a much bigger n.",
  ["38", "40", "42", "44", "46"])

q(A + "6", "x is a three-digit palindrome and x + 32 is a four-digit palindrome. What is the digit sum of x?",
  "(E) 24",
  "x + 32 is at most 999 + 32 = 1031, and the only four-digit palindrome that low is 1001.",
  ["x + 32 = 1001 gives x = 969, a palindrome.", "Digit sum 9 + 6 + 9 = 24."],
  "969 + 32 = 1001.",
  "Looking for larger four-digit palindromes like 1111, which x + 32 can't reach.",
  ["20", "21", "22", "23", "24"])

q(A + "7", "A real water tower is 40 m tall and its sphere holds 100,000 litres. A model's sphere holds 0.1 litres. How tall should the model be?",
  "(C) 0.4 m",
  "Volumes scale by the cube of the length scale.",
  ["Volume ratio 0.1/100,000 = 1/1,000,000.", "Length ratio is the cube root: 1/100.", "Model height = 40/100 = 0.4 m."],
  "(1/100)^3 = 1/1,000,000.",
  "Using the volume ratio directly gives 0.00004 m.",
  ["0.04", "0.4/pi", "0.4", "4/pi", "4"])

q(A + "8", "Triangle ABC has AB = 2 AC. D is on AB and E is on BC with angle BAE = angle ACD. AE and CD meet at F, and triangle CFE is equilateral. Find angle ACB.",
  "(C) 90 degrees",
  "Angle A splits into two pieces that together equal the two base angles of triangle AFC.",
  ["Angle CFE = 60, so angle AFC = 120 and in triangle AFC, angle FAC + angle FCA = 60.", "Angle BAC = angle BAE + angle EAC = angle ACD + angle FAC = 60.", "A 60-degree angle between sides with AB = 2 AC makes a 30-60-90 triangle, right-angled at C."],
  "In a 30-60-90 triangle the hypotenuse is twice the side next to the 60-degree angle, matching AB = 2 AC.",
  "Assuming the right angle is at A because AB is the longer side.",
  ["60", "75", "90", "105", "120"])

q(A + "9", "From a 3-inch solid cube, a 2-by-2 square hole is cut straight through the centre of each face (three tunnels). What volume remains?",
  "(A) 7",
  "Find the volume of the three crossing tunnels with inclusion-exclusion.",
  ["Each tunnel is 2 x 2 x 3 = 12; three tunnels: 36.", "Each pair overlaps in the central 2 x 2 x 2 cube (8); three pairs: 24.", "All three share that same cube: add back 8. Removed = 36 - 24 + 8 = 20.", "Remaining = 27 - 20 = 7."],
  "What is left is a frame of 12 edge bars, each 1/2 by 1/2 by 3 (area 0.75 each, 9 in total), sharing 8 corner cubes of volume 1/8 that were counted three times: 9 - 8 x 2 x 1/8 = 7.",
  "Subtracting 3 x 12 = 36 overcounts the shared middle and gives a negative volume.",
  ["7", "8", "10", "12", "15"])

q(A + "10", "The first four terms of an arithmetic sequence are p, 9, 3p - q, 3p + q. Find the 2010th term.",
  "(A) 8041",
  "The last two terms differ by 2q, so the common difference is 2q.",
  ["Difference d = 2q, so p = 9 - 2q and 3p - q = 9 + 2q.", "Substituting p: 27 - 6q - q = 9 + 2q gives q = 2, p = 5, d = 4.", "Term 2010 = 5 + 4 x 2009 = 8041."],
  "The sequence 5, 9, 13, 17: and 3p - q = 13, 3p + q = 17.",
  "Using 2010 x 4 instead of 2009 x 4 gives 8045.",
  ["8041", "8043", "8045", "8047", "8049"])

q(A + "11", "The solution of 7^(x + 7) = 8^x can be written x = log_b(7^7). Find b.",
  "(C) 8/7",
  "Divide both sides by 7^x to collect the x's.",
  ["7^(x+7) = 8^x becomes 7^7 = 8^x / 7^x = (8/7)^x.", "So x = log_(8/7)(7^7) and b = 8/7."],
  "Logs: x(ln 8 - ln 7) = 7 ln 7, the same statement.",
  "Writing 7^7 = (7/8)^x flips the base.",
  ["7/15", "7/8", "8/7", "15/8", "15/7"])

q(A + "12", "In a swamp, toads always tell the truth and frogs always lie. Four animals speak. B: 'M and I are different species.' C: 'L is a frog.' L: 'C is a frog.' M: 'At least two of us four are toads.' How many are frogs?",
  "(D) 3",
  "C and L contradict each other, so exactly one of them is a toad.",
  ["If C is a toad, L is a frog, and vice versa: exactly one toad among C and L.", "Suppose M is a toad. B can't be a toad (then 'M and I differ' would be false), and B can't be a frog (his lie would make them the same species, so M a frog). So M is a frog.", "M's claim is false, so at most one toad in total: that is the one from C or L, and B is a frog.", "Frogs: B, M and one of C or L, so 3."],
  "B is a frog lying when he says he differs from M (both frogs). A code check of all 16 cases finds only these answers.",
  "Taking B's statement as true without testing gives two toads.",
  ["0", "1", "2", "3", "4"])

q(A + "13", "For how many whole numbers k do the circle x^2 + y^2 = k^2 and the curve xy = k fail to meet?",
  "(C) 2",
  "x^2 + y^2 is always at least 2|xy|, so the curves meet exactly when k^2 >= 2|k|.",
  ["On xy = k, the smallest x^2 + y^2 is 2|k| (at x = y or x = -y).", "They meet when k^2 >= 2|k|, i.e. k = 0 or |k| >= 2.", "So k = 1 and k = -1 fail: 2 values."],
  "k = 0: both pass through the origin. k = 2: point (sqrt 2, sqrt 2) lies on both.",
  "Forgetting negative k gives 1.",
  ["0", "1", "2", "4", "8"])

q(A + "14", "Triangle ABC has whole-number sides. BD bisects angle B with AD = 3 and DC = 8. What is the smallest possible perimeter?",
  "(B) 33",
  "The angle bisector splits AC in the ratio AB : BC = 3 : 8.",
  ["AC = 11, AB = 3t, BC = 8t for a whole number t (any t making them whole works with the ratio 3 : 8).", "Triangle inequality: 8t < 3t + 11 gives t < 2.2, and 3t + 8t > 11 gives t > 1.", "So t = 2: sides 6, 16, 11, perimeter 33."],
  "6 + 11 = 17 > 16, so it is a real triangle.",
  "Taking t = 1 (sides 3, 8, 11) is flat, not a triangle.",
  ["30", "33", "35", "36", "37"])

q(A + "15", "A biased coin has P(heads) = p < 1/2. In four flips, the chance of exactly two heads is 1/6. Find p.",
  "(D) (3 - sqrt(3))/6",
  "6 p^2 (1 - p)^2 = 1/6 means p(1 - p) = 1/6.",
  ["P(2 heads) = C(4,2) p^2 (1-p)^2 = 6 [p(1-p)]^2 = 1/6, so p(1 - p) = 1/6.", "p^2 - p + 1/6 = 0 gives p = (3 +/- sqrt 3)/6.", "Take the root below 1/2: (3 - sqrt 3)/6."],
  "p is about 0.211; 6(0.211 x 0.789)^2 is about 0.1667.",
  "Taking the larger root ignores p < 1/2.",
  ["(sqrt(15) - 3)/6", "(6 - sqrt(6 sqrt 6 + 2))/12", "(sqrt 2 - 1)/2", "(3 - sqrt 3)/6", "(sqrt 3 - 1)/2"])

q(A + "16", "One player picks 3 different digits from 1-9, another from 1-8; each writes them in decreasing order as a 3-digit number. What is the probability the first number is larger?",
  "(B) 37/56",
  "If the first player picked a 9, they win; otherwise both choose from the same set.",
  ["P(first player picks 9) = 3/9 = 1/3, and then their number starts with 9 and wins.", "Otherwise both are random picks from 1-8: they tie with probability 1/C(8,3) = 1/56, and by symmetry win half the rest: 55/112.", "Total = 1/3 + (2/3)(55/112) = 56/168 + 55/168 = 111/168 = 37/56."],
  "A code check of all 84 x 56 pairs gives 37/56.",
  "Forgetting the tie case gives 1/3 + (2/3)(1/2) = 2/3.",
  ["47/72", "37/56", "2/3", "49/72", "39/56"])

q(A + "17", "An equiangular hexagon has sides 1, r, 1, r, 1, r in order. Triangle ACE has 70% of the hexagon's area. Find the sum of all possible r.",
  "(E) 6",
  "Write both areas in terms of r and solve the 7 : 10 ratio.",
  ["Extending alternate sides makes an equilateral triangle of side 2r + 1 with three corner triangles of side r cut off: hexagon = (sqrt 3/4)(r^2 + 4r + 1).", "AC^2 = 1 + r^2 + r (120-degree angle), so triangle ACE = (sqrt 3/4)(r^2 + r + 1).", "10(r^2 + r + 1) = 7(r^2 + 4r + 1) gives r^2 - 6r + 1 = 0, whose roots add to 6."],
  "Roots 3 +/- 2 sqrt 2 (about 0.17 and 5.83) both give 70% in a coordinate check.",
  "Using a big triangle of side r + 2 (wrong extension) gives a different quadratic.",
  ["4 sqrt(3)/3", "10/3", "4", "17/4", "6"])

q(A + "18", "A path of 16 unit steps, each right or up, goes from (-4, -4) to (4, 4). How many such paths never enter the inside of the square -2 <= x, y <= 2 (the edge is allowed)?",
  "(D) 1698",
  "Every path crosses the line x + y = 0 exactly once, and it may only cross at (2,-2), (3,-3), (4,-4) or their mirror images.",
  ["Crossing at (k, -k) with k = 2, 3, 4: the first half stays at y <= -2 and the second half at x >= 2, so both are safe.", "Paths to (k, -k): C(8, 4 - k); from there to (4,4): also C(8, 4 - k).", "Sum: C(8,2)^2 + C(8,1)^2 + C(8,0)^2 = 784 + 64 + 1 = 849.", "Double for the upper-left side: 1698."],
  "A code count of all safe paths gives 1698.",
  "Forgetting the paths through the corners (4,-4) or (-4,4) gives 1696.",
  ["92", "144", "1568", "1698", "12,800"])

q(A + "19", "Box k (k = 1 to 2010) holds 1 red and k white marbles. Draw one marble from each box in order, stopping at the first red. P(n) is the chance of stopping at box n. Find the least n with P(n) < 1/2010.",
  "(A) 45",
  "Whites from boxes 1 to n - 1 then red from box n telescopes to 1/(n(n+1)).",
  ["P(white from box k) = k/(k+1); the product for k = 1 to n - 1 is 1/n.", "P(red from box n) = 1/(n + 1). So P(n) = 1/(n(n + 1)).", "Need n(n + 1) > 2010: 44 x 45 = 1980 is too small, 45 x 46 = 2070 works."],
  "P(1) = 1/2, P(2) = 1/6: matches 1/(n(n+1)).",
  "Solving n^2 > 2010 gives 45 too, but n(n + 1) is the exact test.",
  ["45", "63", "64", "201", "1005"])

q(A + "20", "Arithmetic sequences a(n) and b(n) of whole numbers start a1 = b1 = 1 with 1 < a2 <= b2, and a(n) b(n) = 2010 for some n. What is the largest such n?",
  "(C) 8",
  "a(n) = 1 + (n-1)d and b(n) = 1 + (n-1)e both leave remainder 1 when divided by n - 1.",
  ["We need 2010 = uv with u <= v, both bigger than 1, and n - 1 dividing both u - 1 and v - 1.", "Factor pairs: 2 x 1005, 3 x 670, 5 x 402, 6 x 335, 10 x 201, 15 x 134, 30 x 67.", "gcd(u - 1, v - 1) is 1 for every pair except 15 x 134, where gcd(14, 133) = 7.", "So n - 1 = 7 and n = 8 (a = 1, 3, 5, ..., 15 and b = 1, 20, 39, ..., 134)."],
  "a8 = 1 + 7 x 2 = 15 and b8 = 1 + 7 x 19 = 134; 15 x 134 = 2010.",
  "Assuming both sequences have the same difference.",
  ["2", "3", "8", "288", "2009"])

q(A + "21", "The graph of y = x^6 - 10x^5 + 29x^4 - 4x^3 + ax^2 lies above the line y = bx + c except at three points where they touch. What is the largest of those three x-values?",
  "(A) 4",
  "Touching at three points from above means the difference is a perfect square: (x - p)^2 (x - q)^2 (x - r)^2.",
  ["So the polynomial minus the line equals (x^3 - s1 x^2 + s2 x - s3)^2 with s1 = p + q + r, etc.", "Match x^5: -2 s1 = -10, so s1 = 5. Match x^4: s1^2 + 2 s2 = 29, so s2 = 2. Match x^3: -2 s3 - 2 s1 s2 = -4, so s3 = -8.", "t^3 - 5t^2 + 2t + 8 = (t + 1)(t - 2)(t - 4): touch points -1, 2, 4. Largest is 4."],
  "(-1) + 2 + 4 = 5 and (-1)(2)(4) = -8, as required.",
  "Treating the three points as simple crossings misses that the graph stays above, so each must be a double root.",
  ["4", "5", "6", "7", "8"])

q(A + "22", "Find the minimum of |x - 1| + |2x - 1| + |3x - 1| + ... + |119x - 1|.",
  "(A) 49",
  "|kx - 1| = k|x - 1/k|: a weighted distance; the minimum is at a weighted middle point.",
  ["The slope of the sum at x is (sum of k with kx > 1) minus (sum of k with kx < 1). All the k add to 7140.", "k from 85 to 119 add to 3570, exactly half, so the slope is 0 between 1/85 and 1/84: the minimum.", "At x = 1/85: terms k <= 84 give 84 - (84 x 85/2)/85 = 42; terms k >= 86 give 3485/85 - 34 = 7.", "Minimum = 42 + 7 = 49."],
  "A code check at every 1/k finds the smallest value 49, at 1/85 (and 1/84).",
  "Taking the plain median of the points 1/k (unweighted) puts x at 1/60, which is not the minimum.",
  ["49", "50", "51", "52", "53"])

q(A + "23", "What are the last two nonzero digits of 90!?",
  "(A) 12",
  "Remove all the factors of 10, then work modulo 4 and modulo 25.",
  ["90! has 18 + 3 = 21 factors of 5, so N = 90!/10^21 still has many 2s: N is a multiple of 4.", "90!/5^21 = Q(90) x Q(18) x 3!, where Q(n) is the product of numbers up to n not divisible by 5.", "Mod 25, each full block of 25 such numbers multiplies to -1, and Q(15) is also -1, so Q(90) = 1 and Q(18) = -1 x 16 x 17 x 18 = 4. Then 90!/5^21 = 1 x 4 x 6 = 24 = -1.", "2^21 = 2 mod 25, so N = -1/2 = 12 mod 25. With N a multiple of 4, N ends in 12."],
  "Computing 90! exactly by code and stripping zeros gives ...12.",
  "Just dropping the zeros of 5 x 2 pairs and multiplying the rest mod 100 loses track of the extra 2s.",
  ["12", "32", "48", "52", "68"])

q(A + "24", "f(x) = log10(sin(pi x) sin(2 pi x) ... sin(8 pi x)). On [0, 1], the domain of f is a union of n disjoint open intervals. Find n.",
  "(B) 12",
  "f is defined where the product is positive; the product can only change sign at the fractions j/k with k <= 8.",
  ["The fractions j/k with k from 1 to 8 cut [0, 1] into 22 small gaps.", "On a gap, sin(k pi x) has sign (-1)^floor(kx); multiply the 8 signs.", "The pattern is symmetric about x = 1/2 (the sign flips cancel), and from 0 to 1/2 the signs are + - + - + + - - + - +: 6 positive gaps.", "So 12 positive gaps in all."],
  "A computer check of the sign on each gap finds 12 positive ones.",
  "Merging two neighbouring positive gaps (as at 1/4, where the sign doesn't change): they are still separate because the product is 0 at 1/4.",
  ["2", "12", "18", "22", "36"])

q(A + "25", "Quadrilaterals count as the same if one can be rotated and moved onto the other. How many different convex cyclic quadrilaterals have whole-number sides and perimeter 32?",
  "(C) 568",
  "For each order of sides with every side under 16 there is exactly one cyclic quadrilateral, so count side sequences up to rotation.",
  ["Ordered sequences (a, b, c, d) of positive whole numbers adding to 32: C(31, 3) = 4495.", "Remove those with a side 16 or more: for each position C(16, 3) = 560, so 4 x 560 = 2240. That leaves 2255.", "Count up to rotation (Burnside): half-turn fixes (a, b, a, b) with a + b = 16: 15 sequences; quarter-turns fix only (8, 8, 8, 8).", "(2255 + 15 + 1 + 1)/4 = 568."],
  "A code list of all sequences reduced by rotation gives 568.",
  "Also treating mirror images as the same (reflections are not allowed here) gives a smaller count.",
  ["560", "564", "568", "1498", "2255"])
