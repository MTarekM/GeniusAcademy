"""AMC 12A 2023: our own restatements and step-by-step solutions (answers checked by code). Problems 9, 15, 21 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2023-Q"

q(A + "1", "Two towns are 45 miles apart. One cyclist leaves the first town at 18 mph and another leaves the second at 12 mph, riding towards each other. How far from the first town do they meet?",
  "(E) 27",
  "Together they close the gap at 30 mph.",
  ["Time to meet: 45/30 = 1.5 hours.", "The first cyclist covers 18 x 1.5 = 27 miles."],
  "The other covers 18 miles; 27 + 18 = 45.",
  "Splitting the distance in half regardless of speed.",
  ["20", "24", "25", "26", "27"])

q(A + "2", "1/3 of a pizza plus 3.5 cups of orange slices weighs the same as 3/4 of the pizza plus 0.5 cups. A cup of orange slices weighs 1/4 pound. What does the pizza weigh?",
  "(A) 1 4/5 pounds",
  "Set up a balance and cancel what is on both sides.",
  ["3 extra cups on the left weigh 3/4 pound.", "That balances the extra 3/4 - 1/3 = 5/12 of a pizza on the right.", "Pizza = (3/4)/(5/12) = 9/5 pounds."],
  "Left: 3/5 + 7/8; right: 27/20 + 1/8. Both equal 59/40.",
  "Forgetting to change cups into pounds.",
  ["1 4/5", "2", "2 2/5", "3", "3 3/5"])

q(A + "3", "How many positive perfect squares below 2023 are divisible by 5?",
  "(A) 8",
  "A square divisible by 5 is a square of a multiple of 5, so it is 25k^2.",
  ["25k^2 < 2023 means k^2 < 80.9.", "k = 1 to 8."],
  "Largest: 40^2 = 1600; next, 45^2 = 2025, is too big.",
  "Counting squares of numbers up to 2023/5.",
  ["8", "9", "10", "11", "12"])

q(A + "4", "How many digits does 8^5 x 5^10 x 15^5 have?",
  "(E) 18",
  "Pair each 2 with a 5 to make powers of 10.",
  ["8^5 = 2^15 and 15^5 = 3^5 x 5^5, so the product is 2^15 x 5^15 x 3^5.", "That is 243 x 10^15: 3 digits followed by 15 zeros, 18 digits."],
  "Exact computation gives a 243 followed by 15 zeros.",
  "Forgetting the 5^5 inside 15^5.",
  ["14", "15", "16", "17", "18"])

q(A + "5", "A die is rolled 4 times with a running total. What is the probability that the running total equals 3 at some point?",
  "(B) 49/216",
  "List the ways to reach exactly 3: they cannot overlap.",
  ["First roll 3: 1/6. Rolls 1 then 2, or 2 then 1: 1/36 each.", "Rolls 1, 1, 1: 1/216.", "Total 36/216 + 12/216 + 1/216 = 49/216."],
  "A computer check of all 1296 sequences agrees.",
  "Forgetting the 1, 1, 1 path.",
  ["2/9", "49/216", "25/108", "17/72", "13/54"])

q(A + "6", "Points A and B on y = log2 x have midpoint (6, 2). What is the difference of their x-coordinates?",
  "(D) 4 sqrt 5",
  "Turn the midpoint facts into a sum and a product.",
  ["x1 + x2 = 12.", "log2 x1 + log2 x2 = 4 gives x1 x2 = 16.", "(x1 - x2)^2 = 144 - 64 = 80, so the difference is 4 sqrt 5."],
  "x = 6 +/- 2 sqrt 5: both positive.",
  "Using the midpoint of the logs as log of the midpoint.",
  ["2 sqrt 11", "4 sqrt 3", "8", "4 sqrt 5", "9"])

q(A + "7", "Dates in 2023 are shown as 8 digits YYYYMMDD. For how many dates does every digit appear an even number of times?",
  "(E) 9",
  "2023 already has two 2s, one 0 and one 3.",
  ["So MMDD needs an odd number of 0s and of 3s and an even number of every other digit: digits {0, 3, d, d} with d not 0 or 3 (the other options give no real dates).", "Valid: 0113, 0131, 0223, 0311, 0322, 1013, 1031, 1103, 1130.", "That is 9 dates."],
  "Scanning all 365 dates by computer gives the same 9.",
  "Forgetting dates like 02/23 where d is 2.",
  ["5", "6", "7", "8", "9"])

q(A + "8", "One more quiz score of 11 would raise a student's mean by 1; three more scores of 11 would raise it by 2. What is the current mean?",
  "(D) 7",
  "Let n be the number of quizzes and m the mean.",
  ["nm + 11 = (n + 1)(m + 1) gives n + m = 10.", "nm + 33 = (n + 3)(m + 2) gives 2n + 3m = 27.", "So m = 7 and n = 3."],
  "Total 21; with 11: 32/4 = 8; with three 11s: 54/6 = 9.",
  "Setting up the new mean without counting the new quizzes.",
  ["4", "5", "6", "7", "8"])

q(A + "10", "Positive x, y satisfy y^3 = x^2 and (y - x)^2 = 4y^2. What is x + y?",
  "(D) 36",
  "Take square roots in the second equation.",
  ["y - x = 2y or -2y. The first gives x = -y (not positive), so x = 3y.", "y^3 = 9y^2 gives y = 9 and x = 27.", "x + y = 36."],
  "9^3 = 729 = 27^2.",
  "Keeping only y - x = 2y.",
  ["12", "18", "24", "36", "42"])

q(A + "11", "What is the acute angle between lines with slopes 2 and 1/3?",
  "(C) 45",
  "tan of the angle = |(m1 - m2)/(1 + m1 m2)|.",
  ["(2 - 1/3)/(1 + 2/3) = (5/3)/(5/3) = 1.", "tan = 1 means 45 degrees."],
  "The lines make about 63.4 and 18.4 degrees with the x-axis: difference 45.",
  "Subtracting the slopes directly.",
  ["30", "37.5", "45", "52.5", "60"])

q(A + "12", "Evaluate 2^3 - 1^3 + 4^3 - 3^3 + ... + 18^3 - 17^3.",
  "(D) 3159",
  "Each pair (2k)^3 - (2k - 1)^3 simplifies to 12k^2 - 6k + 1.",
  ["Sum for k = 1 to 9: 12(285) - 6(45) + 9.", "3420 - 270 + 9 = 3159."],
  "Direct computation gives 3159.",
  "Using the difference of two consecutive cubes as 1.",
  ["2023", "2679", "2941", "3159", "3235"])

q(A + "13", "In a round robin, right-handers outnumber left-handers 2 to 1, but left-handers won 40% more games than right-handers. No ties. How many games were played?",
  "(B) 36",
  "With L left-handers, there are 3L players and 3L(3L - 1)/2 games.",
  ["Left-handers won 7/12 of all games. The most they could win is L(L - 1)/2 + 2L^2.", "Requiring 7/12 x 3L(3L - 1)/2 <= L(L - 1)/2 + 2L^2 simplifies to L <= 3.", "The total must be a multiple of 12: L = 3 gives 9 players and 36 games (21 won by lefties, 15 by righties)."],
  "With L = 3 the lefties must win every game they play: 3 + 18 = 21.",
  "Answering 66 from L = 4, where 7/12 of 66 is not a whole number.",
  ["15", "36", "45", "48", "66"])

q(A + "14", "How many complex z satisfy z^5 = conj(z)?",
  "(E) 7",
  "Compare sizes first.",
  ["|z|^5 = |z|, so z = 0 or |z| = 1.", "If |z| = 1, conj(z) = 1/z, so z^6 = 1: 6 solutions.", "Total 1 + 6 = 7."],
  "z = 1: 1 = 1; z = -1: -1 = -1.",
  "Forgetting z = 0.",
  ["2", "3", "5", "6", "7"])

q(A + "16", "Among complex z with |1 + z + z^2| = 4, the largest imaginary part is sqrt m/n in lowest terms. What is m + n?",
  "(B) 21",
  "Complete the square: 1 + z + z^2 = (z + 1/2)^2 + 3/4.",
  ["Let w = z + 1/2 = u + iy. Then |w^2 + 3/4|^2 = (u^2 - y^2 + 3/4)^2 + 4u^2 y^2.", "As a function of U = u^2, this is U^2 + 2U(3/4 + y^2) + (3/4 - y^2)^2, which grows with U. So y is largest when U = 0.", "(y^2 - 3/4)^2 = 16 gives y^2 = 19/4, y = sqrt 19/2. m + n = 21."],
  "A fine grid search finds the top of the curve near 2.18 = sqrt 19/2.",
  "Assuming the highest point has real part 0 instead of -1/2.",
  ["20", "21", "22", "23", "24"])

q(A + "17", "A frog starts at 0 and jumps right by m (a positive integer) with probability 1/2^m each time. What is the probability it ever lands on 10?",
  "(E) 1/2",
  "Let p(n) be the chance of landing on n; build it up.",
  ["p(0) = 1 and p(n) = sum over m of p(n - m)/2^m.", "p(1) = 1/2, p(2) = 1/4 + 1/4 = 1/2, and by induction p(n) = 1/2 for every n >= 1.", "So p(10) = 1/2."],
  "Exact fractions by computer give 1/2.",
  "Thinking farther points are harder to land on.",
  ["5/512", "45/1024", "127/1024", "511/1024", "1/2"])

q(A + "18", "Circles C1 and C2 have radius 1 and centres 1/2 apart. C3 is the largest circle inside both, touching each. C4 is inside both, touching each, and touches C3 from outside. What is the radius of C4?",
  "(D) 3/28",
  "Put the centres at (-1/4, 0) and (1/4, 0).",
  ["C3 is centred at the origin with radius 1 - 1/4 = 3/4.", "C4 is centred at (0, y) with radius r: y = 3/4 + r and 1/16 + y^2 = (1 - r)^2.", "1/16 + (3/4 + r)^2 = (1 - r)^2 gives 10/16 + 7r/2 = 1, so r = 3/28."],
  "y = 3/4 + 3/28 = 6/7, and 1/16 + 36/49 = 625/784 = (25/28)^2.",
  "Placing C4 on the line through the centres.",
  ["1/14", "1/12", "1/10", "3/28", "1/9"])

q(A + "19", "What is the product of all solutions of log_(7x) 2023 x log_(289x) 2023 = log_(2023x) 2023?",
  "(C) 1",
  "Change all logs to base 2023 and let t = log_2023 x.",
  ["With a = log_2023 7 and b = log_2023 289, a + b = 1 because 7 x 289 = 2023.", "The equation becomes (a + t)(b + t) = 1 + t, i.e. t^2 + ab - 1 = 0.", "The two t values add to 0, so the product of the x values is 2023^0 = 1."],
  "ab < 1, so the two t values are real and opposite.",
  "Multiplying the t values instead of the x values.",
  ["(log_2023 7 x log_2023 289)^2", "log_2023 7 x log_2023 289", "1", "log_7 2023 x log_289 2023", "(log_7 2023 x log_289 2023)^2"])

q(A + "20", "A triangle of numbers starts 1; 1 1; 1 3 1; 1 5 5 1; 1 7 11 7 1. Each row has 1 at each end, and each inner entry is 1 more than the sum of the two above it. What is the units digit of the sum of row 2023?",
  "(C) 5",
  "Find a rule for the row sums S_n.",
  ["S_(n+1) = 2 + (2S_n - 2) + (n - 1) = 2S_n + n - 1.", "Then S_n + n doubles each row, starting at 2, so S_n = 2^n - n.", "2^2023 ends in 8 (2023 = 4 x 505 + 3), so S ends in 8 - 3 = 5."],
  "S_5 = 32 - 5 = 27 = 1 + 7 + 11 + 7 + 1.",
  "Forgetting the +1 added to each inner entry.",
  ["1", "3", "5", "7", "9"])

q(A + "22", "f is defined on positive integers by: the sum over divisors d of n of d f(n/d) equals 1 for every n. What is f(2023)?",
  "(B) 96",
  "f is multiplicative, so find it on prime powers; 2023 = 7 x 17^2.",
  ["n = 1: f(1) = 1. n = p: f(p) + p = 1, so f(p) = 1 - p.", "n = p^2: f(p^2) + p(1 - p) + p^2 = 1, so f(p^2) = 1 - p.", "f(2023) = f(7) f(289) = (-6)(-16) = 96."],
  "Computing f directly from the rule by computer gives 96.",
  "Using f(p^2) = (1 - p)^2.",
  ["-1536", "96", "108", "116", "144"])

q(A + "23", "How many pairs of positive reals (a, b) satisfy (1 + 2a)(2 + 2b)(2a + b) = 32ab?",
  "(B) 1",
  "Let x = 2a and y = b, then use AM-GM.",
  ["The equation becomes (1 + x)(1 + y)(x + y) = 8xy.", "1 + x >= 2 sqrt x, 1 + y >= 2 sqrt y, x + y >= 2 sqrt(xy); their product is at least 8xy.", "Equality needs x = y = 1: a = 1/2, b = 1. Exactly one pair."],
  "(1 + 1)(2 + 2)(1 + 1) = 16 = 32 x 1/2 x 1.",
  "Expecting infinitely many because there are two unknowns and one equation.",
  ["0", "1", "2", "3", "infinitely many"])

q(A + "24", "Count the chains A_1, ..., A_n (n from 1 to 10) of subsets of {1, ..., 10} with each A_(i-1) inside A_i. What is the count's remainder mod 10?",
  "(C) 5",
  "For fixed n, each element picks when it first appears, or never.",
  ["Each of the 10 elements has n + 1 choices, so there are (n + 1)^10 chains of length n.", "Total K = 2^10 + 3^10 + ... + 11^10.", "Units digits: 4, 9, 6, 5, 6, 9, 4, 1, 0, 1, adding to 45. Remainder 5."],
  "A direct sum by computer also ends in 5.",
  "Using n choices instead of n + 1.",
  ["1", "3", "5", "7", "9"])

q(A + "25", "Integers a_1, ..., a_2023 satisfy tan 2023x = (a_1 t + a_3 t^3 + ... + a_2023 t^2023)/(1 + a_2 t^2 + ... + a_2022 t^2022), with t = tan x. What is a_2023?",
  "(C) -1",
  "tan(nx) = Im(1 + it)^n / Re(1 + it)^n.",
  ["(cos x + i sin x)^n = cos^n x (1 + it)^n, and the cos^n x cancels in the ratio.", "The real part starts with 1, matching the denominator.", "The top power t^2023 in the imaginary part has coefficient Im(i^2023) = Im(-i) = -1."],
  "n = 3: tan 3x = (3t - t^3)/(1 - 3t^2), top coefficient -1 = Im(i^3).",
  "Guessing 2023 from the first coefficient a_1.",
  ["-2023", "-2022", "-1", "1", "2023"])
