"""AMC 12B 2020: our own restatements and step-by-step solutions (answers checked by code). Problems 11, 14, 18, 19, 24 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2020-Q"

q(A + "1", "Simplify sqrt(1) + sqrt(1 + 3) + sqrt(1 + 3 + 5) + sqrt(1 + 3 + 5 + 7).",
  "(C) 10",
  "The sum of the first k odd numbers is k^2.",
  ["The four sums are 1, 4, 9, 16.", "Square roots: 1 + 2 + 3 + 4 = 10."],
  "1 + 3 + 5 + 7 = 16 = 4^2.",
  "Taking square roots of each odd number separately.",
  ["5", "4 + sqrt 7 + sqrt 10", "10", "15", "4 + 3 sqrt 3 + 2 sqrt 5 + sqrt 7"])

q(A + "2", "Evaluate ((100^2 - 7^2)/(70^2 - 11^2)) x ((70 - 11)(70 + 11))/((100 - 7)(100 + 7)).",
  "(A) 1",
  "Difference of squares: a^2 - b^2 = (a - b)(a + b).",
  ["100^2 - 7^2 = (100 - 7)(100 + 7) and 70^2 - 11^2 = (70 - 11)(70 + 11).", "Every factor appears once on top and once on the bottom, so the value is 1."],
  "No arithmetic with big numbers is needed.",
  "Multiplying everything out and making an arithmetic slip.",
  ["1", "9951/9950", "4780/4779", "108/107", "81/80"])

q(A + "3", "w : x = 4 : 3, y : z = 3 : 2 and z : x = 1 : 6. What is w : y?",
  "(E) 16 : 3",
  "Pick a convenient value for x and find the rest.",
  ["Let x = 6. Then w = 8 and z = 1.", "y = 1.5 z = 1.5.", "w : y = 8 : 1.5 = 16 : 3."],
  "Check: y : z = 1.5 : 1 = 3 : 2.",
  "Reading z : x = 1 : 6 backwards as x : z.",
  ["4 : 3", "3 : 2", "8 : 3", "4 : 1", "16 : 3"])

q(A + "4", "A right triangle's acute angles are a and b degrees, a > b, both prime. What is the smallest possible b?",
  "(D) 7",
  "a + b = 90, so try small primes for b.",
  ["b = 2, 3, 5 give a = 88, 87, 85, none prime (87 = 3 x 29).", "b = 7 gives a = 83, which is prime."],
  "7 + 83 = 90 and 83 > 7.",
  "Accepting 87 as prime.",
  ["2", "3", "5", "7", "11"])

q(A + "5", "Team A has won 2/3 of its games and team B 5/8 of its games. B has 7 more wins and 7 more losses than A. How many games has A played?",
  "(C) 42",
  "Let A have 2k wins and k losses.",
  ["B has 2k + 7 wins out of 3k + 14 games.", "(2k + 7)/(3k + 14) = 5/8 gives 16k + 56 = 15k + 70, so k = 14.", "A played 3k = 42 games."],
  "B: 35 wins out of 56 games is 5/8.",
  "Adding only 7 games to B instead of 14.",
  ["21", "27", "42", "48", "63"])

q(A + "6", "For every integer n >= 9, ((n + 2)! - (n + 1)!)/n! is always which of these?",
  "(D) a perfect square",
  "Factor out (n + 1)!.",
  ["(n + 2)! - (n + 1)! = (n + 1)! (n + 2 - 1) = (n + 1)! (n + 1).", "Divide by n!: (n + 1)(n + 1) = (n + 1)^2."],
  "n = 9 gives 100 = 10^2.",
  "Seeing 100 for n = 9 and choosing 'a multiple of 10'; n = 10 gives 121.",
  ["a multiple of 4", "a multiple of 10", "a prime number", "a perfect square", "a perfect cube"])

q(A + "7", "Two slanted lines meet at 45 degrees, and one slope is 6 times the other. What is the largest possible product of the slopes?",
  "(C) 3/2",
  "The angle between slopes m1, m2 has tan = |(m1 - m2)/(1 + m1 m2)|.",
  ["With slopes m and 6m: |5m|/(1 + 6m^2) = 1.", "6m^2 - 5|m| + 1 = 0 gives |m| = 1/2 or 1/3.", "Product 6m^2 is 3/2 or 2/3. Largest 3/2."],
  "Slopes 1/2 and 3: tan of the angle is (3 - 1/2)/(1 + 3/2) = 1.",
  "Forgetting the absolute value and losing a solution.",
  ["1/6", "2/3", "3/2", "3", "6"])

q(A + "8", "How many integer pairs (x, y) satisfy x^2020 + y^2 = 2y?",
  "(D) 4",
  "Complete the square in y.",
  ["x^2020 + (y - 1)^2 = 1, so x^2020 is 0 or 1.", "x = 0: y - 1 = +/-1, so y = 0 or 2. x = 1 or -1: y = 1.", "Total 4 pairs."],
  "(1, 1): 1 + 1 = 2 = 2 x 1.",
  "Forgetting x = -1 (an even power).",
  ["1", "2", "3", "4", "infinitely many"])

q(A + "9", "A three-quarter sector of a circle of radius 4 is rolled into a cone by joining its two straight edges. What is the cone's volume?",
  "(C) 3 pi sqrt 7",
  "The arc becomes the base circle; the radius becomes the slant height.",
  ["Arc length = (3/4)(2 pi)(4) = 6 pi, so the base radius is 3.", "Slant 4, so height = sqrt(16 - 9) = sqrt 7.", "Volume = (1/3) pi (9) sqrt 7 = 3 pi sqrt 7."],
  "The base radius 3 is less than the slant 4, as it must be.",
  "Using 4 as the base radius.",
  ["3 pi sqrt 5", "4 pi sqrt 3", "3 pi sqrt 7", "6 pi sqrt 3", "6 pi sqrt 7"])

q(A + "10", "In unit square ABCD, the inscribed circle touches CD at M. Segment AM meets the circle again at P. What is AP?",
  "(B) sqrt 5/10",
  "Use the power of point A.",
  ["The circle touches AB at its midpoint, so the tangent from A has length 1/2 and A's power is 1/4.", "AM = sqrt(1 + 1/4) = sqrt 5/2.", "AP x AM = 1/4 gives AP = 1/(2 sqrt 5) = sqrt 5/10."],
  "AP is about 0.22, a small part of AM, about 1.12.",
  "Using AM - diameter instead of the power of the point.",
  ["sqrt 5/12", "sqrt 5/10", "sqrt 5/9", "sqrt 5/8", "2 sqrt 5/15"])

q(A + "12", "AB is a diameter of a circle of radius 5 sqrt 2. Chord CD meets AB at E with BE = 2 sqrt 5 and angle AEC = 45 degrees. What is CE^2 + DE^2?",
  "(E) 100",
  "Drop a perpendicular from the centre O to the chord, with foot F.",
  ["Because the angle is 45 degrees, OF = FE.", "CE^2 + DE^2 = (CF + FE)^2 + (CF - FE)^2 = 2CF^2 + 2FE^2.", "CF^2 = R^2 - OF^2 and FE = OF, so the total is 2R^2 = 100."],
  "A coordinate check gives 100 too. BE turns out not to matter.",
  "Trying to find CE and DE separately.",
  ["96", "98", "44 sqrt 5", "70 sqrt 2", "100"])

q(A + "13", "Which of these equals sqrt(log2 6 + log3 6)?",
  "(D) sqrt(log2 3) + sqrt(log3 2)",
  "Write log2 6 = 1 + log2 3 and log3 6 = 1 + log3 2.",
  ["The sum is log2 3 + log3 2 + 2.", "log2 3 x log3 2 = 1, so this is (sqrt(log2 3) + sqrt(log3 2))^2."],
  "Numerically both sides are about 2.04.",
  "Splitting a square root over a sum, as in choice E.",
  ["1", "sqrt(log5 6)", "2", "sqrt(log2 3) + sqrt(log3 2)", "sqrt(log2 6) + sqrt(log3 6)"])

q(A + "15", "Ten people stand evenly around a circle. Each knows only the two neighbours and the person directly opposite. How many ways can they form 5 pairs of people who know each other?",
  "(C) 13",
  "Sort by how many opposite pairs are used.",
  ["No opposite pairs: the circle splits into neighbour pairs in 2 ways. All 5 opposite: 1 way.", "Exactly 1 opposite pair: the two arcs of 4 each pair up in one way: 5 ways. Exactly 3: the two missing people on each side must be neighbours: 5 ways.", "2 or 4 opposite pairs leave an odd arc or force the fifth pair, so they are impossible. Total 2 + 1 + 5 + 5 = 13."],
  "A computer count of all pairings gives 13.",
  "Forgetting the matchings that use three opposite pairs.",
  ["11", "12", "13", "14", "15"])

q(A + "16", "An urn has 1 red and 1 blue ball. Four times, a ball is drawn and returned with an extra ball of the same colour. What is the probability of ending with 3 of each colour?",
  "(B) 1/5",
  "This urn makes every final count of added reds equally likely.",
  ["Any order with 2 reds and 2 blues added has probability (1 x 2 x 1 x 2)/(2 x 3 x 4 x 5) = 4/120.", "There are C(4,2) = 6 orders: 24/120 = 1/5.", "In fact each number of added reds from 0 to 4 has probability 1/5."],
  "All reds: (1 x 2 x 3 x 4)/120 = 1/5 as well.",
  "Treating each draw as a fair coin, giving 6/16.",
  ["1/6", "1/5", "1/4", "1/3", "1/2"])

q(A + "17", "How many polynomials x^5 + ax^4 + bx^3 + cx^2 + dx + 2020 with real a, b, c, d have the property that whenever r is a root, so is w r, where w = (-1 + i sqrt 3)/2?",
  "(C) 2",
  "Roots come in groups {r, wr, w^2 r}; 0 is not a root.",
  ["Two groups would need 6 distinct roots, so the roots are one group, with repeats adding to 5. Real coefficients mean one root r is real and the other two are conjugates with equal repeats.", "Repeats (1, 2, 2) or (3, 1, 1).", "In each case the product condition gives r^5 = -2020, one real r. So 2 polynomials."],
  "Both polynomials have real coefficients because the complex roots pair with their conjugates.",
  "Thinking 5 is not a multiple of 3 so no polynomial works.",
  ["0", "1", "2", "3", "4"])

q(A + "20", "Two cubes have each face painted black or white at random. What is the probability they can be turned to look the same?",
  "(D) 147/1024",
  "Group the 64 colourings into classes that match under turning, then add (class size)^2.",
  ["Classes by number of black faces: 0: 1; 1: 6; 2: adjacent 12, opposite 3; 3: corner 8, strip 12; 4: 12 and 3; 5: 6; 6: 1.", "Sum of squares: 1 + 36 + 144 + 9 + 64 + 144 + 144 + 9 + 36 + 1 = 588.", "588/4096 = 147/1024."],
  "The classes add to 64.",
  "Counting the 10 patterns as equally likely.",
  ["9/64", "289/2048", "73/512", "147/1024", "589/4096"])

q(A + "21", "How many positive integers n satisfy (n + 1000)/70 = floor(sqrt n)?",
  "(C) 6",
  "Let k = floor(sqrt n); then n = 70k - 1000.",
  ["We need k^2 <= 70k - 1000 < (k + 1)^2.", "Left part: k^2 - 70k + 1000 <= 0, i.e. (k - 20)(k - 50) <= 0, so 20 <= k <= 50.", "Right part: k^2 - 68k + 1001 > 0, whose roots are about 21.5 and 46.5, so k <= 21 or k >= 47. That leaves k = 20, 21, 47, 48, 49, 50: six values."],
  "k = 20 gives n = 400 = 20^2: (1400)/70 = 20.",
  "Forgetting that n must lie below (k + 1)^2.",
  ["2", "4", "6", "30", "32"])

q(A + "22", "What is the largest value of (2^t - 3t) t / 4^t for real t?",
  "(C) 1/12",
  "Let u = t/2^t.",
  ["The expression is t/2^t - 3t^2/4^t = u - 3u^2.", "u - 3u^2 is largest at u = 1/6, giving 1/12.", "u = 1/6 is reachable, since t/2^t goes up to about 0.53 for positive t."],
  "u - 3u^2 = 1/12 - 3(u - 1/6)^2.",
  "Maximising over t directly with messy calculus.",
  ["1/16", "1/15", "1/12", "1/10", "1/9"])

q(A + "23", "For how many n >= 2 is it true that any n unit complex numbers summing to 0 must be equally spaced on the circle?",
  "(B) 2",
  "Check small n, then build counterexamples.",
  ["n = 2: z1 = -z2, opposite points: equally spaced. n = 3: three unit vectors adding to 0 form an equilateral triangle.", "n = 4: z, -z, w, -w with w not at right angles to z is a counterexample.", "Larger n: use opposite pairs, plus one equilateral triple when n is odd. So only n = 2 and 3."],
  "n = 5 example: three cube roots of 1 plus i and -i.",
  "Thinking n = 4 always gives a square.",
  ["1", "2", "3", "4", "5"])

q(A + "25", "For 0 <= a <= 1, x is random in [0, a] and y random in [0, 1]. Let P(a) be the probability that sin^2(pi x) + sin^2(pi y) > 1. What is the largest P(a)?",
  "(B) 2 - sqrt 2",
  "The condition means |sin(pi y)| > |cos(pi x)|.",
  ["For fixed x, the chance over y is 2x for x <= 1/2 and 2 - 2x for x >= 1/2.", "For a <= 1/2, P(a) = a. For a >= 1/2, P(a) = (1/a)(2a - a^2 - 1/2) = 2 - a - 1/(2a).", "This is largest at a = 1/sqrt 2: P = 2 - sqrt 2, about 0.586."],
  "2 - sqrt 2 is above P(1/2) = 1/2 and P(1) = 1/2.",
  "Assuming the best a is 1/2.",
  ["7/12", "2 - sqrt 2", "(1 + sqrt 2)/4", "(sqrt 5 - 1)/2", "5/8"])
