"""AIME 1985: our own restatements and step-by-step solutions (answers match the official key and were checked by code). Problems 4, 6 and 15 need their figures and stay as links."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AIME-1985-Q"

q(A + "1", "x_1 = 97 and x_n = n/x_(n-1) for n > 1. Find x_1 x_2 ... x_8.",
  "384",
  "Neighbouring terms multiply to something simple.",
  ["x_(n-1) x_n = n, so x_1 x_2 = 2, x_3 x_4 = 4, x_5 x_6 = 6, x_7 x_8 = 8.", "Product: 2 x 4 x 6 x 8 = 384."],
  "The 97 cancels, as it must for the answer to be a whole number.",
  "Computing each term with fractions and losing track.")

q(A + "2", "A right triangle spun about one leg makes a cone of volume 800 pi; spun about the other leg, 1920 pi. Find the hypotenuse.",
  "26",
  "With legs a and b, the volumes are (1/3) pi a^2 b and (1/3) pi a b^2.",
  ["a^2 b = 2400 and a b^2 = 5760, so b/a = 2.4.", "a^3 x 2.4 = 2400 gives a = 10 and b = 24.", "Hypotenuse sqrt(100 + 576) = 26."],
  "(1/3) pi 100 x 24 = 800 pi.",
  "Mixing up which leg is the radius.")

q(A + "3", "Positive integers a, b, c satisfy c = (a + bi)^3 - 107i. Find c.",
  "198",
  "The imaginary part must vanish.",
  ["(a + bi)^3 = (a^3 - 3ab^2) + (3a^2 b - b^3) i.", "b(3a^2 - b^2) = 107, a prime, so b = 1 and 3a^2 = 108: a = 6.", "c = 216 - 18 = 198."],
  "(6 + i)^3 = 198 + 107i.",
  "Trying b = 107, which makes 3a^2 - b^2 negative.")

q(A + "5", "Integers satisfy a_n = a_(n-1) - a_(n-2) for n >= 3. The first 1492 terms add to 1985 and the first 1985 terms add to 1492. Find the sum of the first 2001 terms.",
  "986",
  "The sequence repeats every 6 terms, and each block of 6 adds to 0.",
  ["With a_1 = a, a_2 = b the terms are a, b, b - a, -a, -b, a - b.", "1492 leaves remainder 4 by 6: sum 2b - a = 1985. 1985 leaves remainder 5: sum b - a = 1492. So b = 493.", "2001 leaves remainder 3: sum 2b = 986."],
  "a = -999: then 2b - a = 986 + 999 = 1985.",
  "Assuming the period is 3.")

q(A + "7", "Positive integers satisfy a^5 = b^4, c^3 = d^2 and c - a = 19. Find d - b.",
  "757",
  "a is a fourth power and c is a square.",
  ["a = t^4, b = t^5, c = s^2, d = s^3.", "s^2 - t^4 = 19 factors as (s - t^2)(s + t^2) = 19, so s - t^2 = 1 and s + t^2 = 19: s = 10, t = 3.", "d - b = 1000 - 243 = 757."],
  "c - a = 100 - 81 = 19.",
  "Guessing small numbers without using the factoring.")

q(A + "8", "Seven numbers 2.56, 2.61, 2.65, 2.71, 2.79, 2.82, 2.86 add to 19. Replace each by an integer so the integers also add to 19, making the largest error M as small as possible. Find 100M.",
  "61",
  "The integers must be two 2s and five 3s.",
  ["Using 2s for the smallest numbers keeps errors small: 2.56 and 2.61 become 2, errors 0.56 and 0.61.", "The others become 3, with errors at most 0.35.", "M = 0.61, so 100M = 61."],
  "Any other pair rounded down has an error above 0.61.",
  "Rounding each number to the nearest integer, which sums to 21.")

q(A + "9", "Parallel chords of length 2, 3 and 4 in a circle subtend central angles alpha, beta and alpha + beta (with alpha + beta < pi). cos alpha is a rational m/n in lowest terms. Find m + n.",
  "49",
  "Chords of length 2, 3, 4 fit together as a triangle inscribed in the same circle.",
  ["In that triangle, the angle opposite the side 2 is half its central angle: alpha/2.", "Law of cosines: cos(alpha/2) = (9 + 16 - 4)/(2 x 3 x 4) = 7/8.", "cos alpha = 2(49/64) - 1 = 17/32, so m + n = 49."],
  "Solving for the radius numerically gives cos alpha = 0.53125.",
  "Using the law of cosines for the full angle alpha.")

q(A + "10", "How many of 1 to 1000 can be written as floor(2x) + floor(4x) + floor(6x) + floor(8x) for some real x?",
  "600",
  "Adding 1/2 to x adds exactly 10 to the expression.",
  ["For x from 0 up to 1/2 the expression jumps at x = 1/8, 1/6, 1/4, 1/3, 3/8 and takes the values 0, 1, 2, 4, 5, 6.", "So in each block of 10 integers, 6 are reached (those ending in 1, 2, 4, 5, 6 and the block's top, 10).", "1000 has 100 blocks: 600."],
  "The values 3, 7, 8, 9 are skipped in the first block.",
  "Thinking every integer is reached because the function only increases.")

q(A + "11", "An ellipse has foci (9, 20) and (49, 55) and touches the x-axis. Find its major axis.",
  "85",
  "At the touching point, the sum of distances to the foci is the major axis, and that point is where the reflection trick is shortest.",
  ["Reflect (9, 20) in the x-axis to (9, -20).", "The major axis equals the distance from (9, -20) to (49, 55).", "sqrt(40^2 + 75^2) = 85."],
  "Any other point on the x-axis has a larger distance sum, so the ellipse just touches.",
  "Using the distance between the foci (sqrt 2825) as the axis.")

q(A + "12", "A bug walks on the edges of a regular tetrahedron with edge 1, choosing one of the three edges at each corner at random. Starting at A, the probability it is at A after 7 metres is n/729. Find n.",
  "182",
  "Track p_k, the chance of being at A after k moves.",
  ["To be at A, the bug must be elsewhere and pick the edge to A: p_k = (1 - p_(k-1))/3.", "p_0 = 1, p_1 = 0, p_2 = 1/3, p_3 = 2/9, p_4 = 7/27, p_5 = 20/81, p_6 = 61/243.", "p_7 = 182/729."],
  "The values approach 1/4, as expected.",
  "Forgetting the bug cannot stay put.")

q(A + "13", "a_n = 100 + n^2 and d_n = gcd(a_n, a_(n+1)). Find the largest d_n.",
  "401",
  "d divides the difference 2n + 1.",
  ["d divides a_(n+1) - a_n = 2n + 1.", "d also divides 4(100 + n^2) - (2n + 1)(2n - 1) = 401.", "401 is prime and n = 200 reaches it: 40100 = 401 x 100."],
  "a_201 = 40501 = 401 x 101.",
  "Stopping at d dividing 2n + 1 and thinking d can grow without limit.")

q(A + "14", "In a round robin (win 1, tie 1/2 each), every player earned exactly half their points against the ten lowest scorers. How many players were there?",
  "25",
  "Count points among the bottom ten and among the rest.",
  ["The bottom ten play 45 games among themselves, so they earn 45 there and 45 against the others: 90 points.", "With m other players: their games among themselves give m(m - 1)/2, which must equal their points against the bottom ten, 10m - 45.", "m^2 - 21m + 90 = 0 gives m = 6 or 15. With 6 the top players would average less than the bottom ten, so m = 15 and there are 25 players."],
  "With m = 15 the top players average 14 points and the bottom ten average 9.",
  "Keeping m = 6 without checking which group scores more.")
