"""AIME 1991: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 3, 6, 7 and 15 are missing from our source and stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1991-Q"

q(A + "1", "Positive integers x, y satisfy xy + x + y = 71 and x^2 y + x y^2 = 880. Find x^2 + y^2.",
  "146",
  "Let s = x + y and p = xy.",
  ["s + p = 71 and sp = 880, so s and p are 16 and 55 in some order.", "s = 16, p = 55 gives x, y = 5, 11 (s = 55, p = 16 has no integer solution).", "x^2 + y^2 = 25 + 121 = 146."],
  "5 x 11 + 5 + 11 = 71 and 55 x 16 = 880.",
  "Trying to guess x and y directly from 880.")

q(A + "2", "Rectangle ABCD has AB = 4 and BC = 3. AB and CB are each split into 168 equal parts by points P_0 = A, ..., P_168 = B and Q_0 = C, ..., Q_168 = B, and segments P_k Q_k (k = 1 to 167) are drawn. The same is done on sides AD and CD, and the diagonal AC is drawn. Find the total length of the 335 parallel segments.",
  "840",
  "Each segment P_k Q_k is parallel to AC and shrinks it by a fixed factor.",
  ["P_k Q_k has length 5(168 - k)/168, since AC = 5.", "On one side the lengths add to (5/168)(1 + 2 + ... + 167) = (5/168)(167 x 168/2) = 417.5.", "Two sides plus the diagonal: 2 x 417.5 + 5 = 840."],
  "The average segment is 2.5, half the diagonal, and 334 x 2.5 + 5 = 840.",
  "Forgetting the diagonal itself.")

q(A + "4", "How many real x satisfy (1/5) log_2 x = sin(5 pi x)?",
  "159",
  "The left side must be between -1 and 1, so x lies between 1/32 and 32.",
  ["Between 1 and 32 the left side is in (0, 1], and each upward arch of the sine (from x = 6/5 to 31.8, 77 of them) is crossed twice: 154.", "Between 1/32 and 1 the left side is negative; the two downward arches on (1/5, 2/5) and (3/5, 4/5) are crossed twice each: 4.", "x = 1 is also a solution. Total 154 + 4 + 1 = 159."],
  "A fine numerical scan finds 159 sign changes.",
  "Counting two crossings per arch everywhere, including arches the log never meets.")

q(A + "5", "For how many rationals between 0 and 1, written in lowest terms a/b, is a x b = 20!?",
  "128",
  "Each prime power of 20! goes entirely to a or to b.",
  ["20! has 8 different primes (2, 3, 5, 7, 11, 13, 17, 19).", "Splitting them between a and b: 2^8 = 256 ways, each giving coprime a, b with ab = 20!.", "Half have a < b: 128."],
  "a = b is impossible, since 20! is not a perfect square.",
  "Splitting individual factors instead of whole prime powers.")

q(A + "8", "For how many real a does x^2 + ax + 6a = 0 have only integer roots?",
  "10",
  "With roots r, s: r + s = -a and rs = 6a.",
  ["rs = -6(r + s), so (r + 6)(s + 6) = 36.", "Factor pairs of 36 (positive and negative, unordered) give r, s.", "They give 10 different values of a: -25, -8, -3, -1, 0, 24, 25, 27, 32, 49."],
  "a = 0: x^2 = 0 has the integer root 0.",
  "Counting ordered pairs and double-counting a.")

q(A + "9", "sec x + tan x = 22/7 and csc x + cot x = m/n in lowest terms. Find m + n.",
  "44",
  "Use t = tan(x/2).",
  ["sec x + tan x = (1 + t)/(1 - t) = 22/7 gives t = 15/29.", "csc x + cot x = 1/t = 29/15.", "m + n = 44."],
  "(1 + 15/29)/(1 - 15/29) = 44/14 = 22/7.",
  "Squaring and picking the wrong sign.")

q(A + "10", "Strings aaa and bbb are sent letter by letter; each letter independently is flipped (a <-> b) with chance 1/3. Let S_a and S_b be the received strings. p is the probability that S_a comes before S_b in alphabetical order. Find the numerator of p in lowest terms.",
  "532",
  "Compare the strings letter by letter.",
  ["At each position, S_a has a with chance 2/3, S_b has b with chance 2/3. The first position where they differ decides the order.", "Chance a position decides 'S_a first': 4/9; decides 'S_b first': 1/9; ties: 4/9.", "p = (4/9)(1 + 4/9 + 16/81) = (4/9)(133/81) = 532/729."],
  "Summing over all 64 received pairs by computer gives 532/729.",
  "Ignoring ties at the first letter.")

q(A + "11", "Twelve equal disks, each touching its two neighbours and not overlapping, cover a circle of radius 1. Their total area is pi(a - b sqrt c). Find a + b + c.",
  "135",
  "Neighbouring disks touch at points on the circle, 30 degrees apart around the centre.",
  ["Two neighbouring centres are mirror images in the line from O to their touching point T, so the segment between them is perpendicular to OT at T. A centre is r from T and 15 degrees from OT as seen from O, so r = tan 15 = 2 - sqrt 3.", "r^2 = 7 - 4 sqrt 3.", "Total 12 pi r^2 = pi(84 - 48 sqrt 3): a + b + c = 135."],
  "12 r^2 is about 0.862, less than the 3.14 area of the unit disc, as it should be.",
  "Using sin 15 instead of tan 15.")

q(A + "12", "Rhombus PQRS has P, Q, R, S on sides AB, BC, CD, DA of rectangle ABCD, with PB = 15, BQ = 20, PR = 30, QS = 40. The perimeter of ABCD is m/n in lowest terms. Find m + n.",
  "677",
  "The rhombus and the rectangle share their centre O.",
  ["Place B = (0, 0), P = (15, 0), Q = (0, 20). OP = 15 and OQ = 20 with a right angle at O, matching BP and BQ, so O is B reflected in line PQ.", "Line PQ is 4x + 3y = 60, 12 from B, so O = 24 x (4/5, 3/5) = (19.2, 14.4).", "The rectangle is 38.4 by 28.8: perimeter 134.4 = 672/5, so m + n = 677."],
  "PQ = 25 = sqrt(15^2 + 20^2), the rhombus side.",
  "Assuming the rhombus vertices are midpoints of the sides.")

q(A + "13", "A drawer has at most 1991 socks, red and blue. Two drawn at random match with probability exactly 1/2. What is the largest possible number of red socks?",
  "990",
  "Turn the probability condition into a perfect square.",
  ["With r red, b blue, n = r + b: r(r - 1) + b(b - 1) = n(n - 1)/2 simplifies to (r - b)^2 = n.", "So n is a square at most 1991: the largest is 44^2 = 1936, with r - b = 44.", "r = (1936 + 44)/2 = 990."],
  "990 x 989 + 946 x 945 = 1,873,080 = 1936 x 1935/2.",
  "Forgetting that n must be a perfect square.")

q(A + "14", "A hexagon in a circle has five sides of length 81 and one side AB of length 31. Find the sum of the three diagonals from A.",
  "384",
  "Use Ptolemy's theorem on quadrilaterals made of hexagon vertices.",
  ["The diagonal across two 81 sides, x, satisfies Ptolemy with three 81 sides; the diagonals from A cross the 31 side or not.", "Solving the Ptolemy equations gives the diagonals from A: 105 (across 31 and 81), 144 (across 31, 81, 81) and 135 (across 81, 81).", "Sum 384."],
  "Ptolemy on A, B, C, D: 105 x 135 = 31 x 81 + 81 x 144.",
  "Assuming the hexagon is regular.")
