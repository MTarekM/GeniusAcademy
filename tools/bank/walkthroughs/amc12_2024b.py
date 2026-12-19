"""AMC 12B 2024: our own restatements and step-by-step solutions (answers checked by code). Problems 4, 19, 24, 25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2024-Q"

q(A + "1", "In a line of people, the 1013th from the left is also the 1010th from the right. How many people are in the line?",
  "(B) 2022",
  "That person is counted in both counts.",
  ["1012 people stand to their left and 1009 to their right.", "Total 1012 + 1 + 1009 = 2022."],
  "Small check: 2nd from left and 2nd from right in a line of 3.",
  "Adding 1013 + 1010 and counting the person twice.",
  ["2021", "2022", "2023", "2024", "2025"])

q(A + "2", "What is 10! - 7! x 6!?",
  "(B) 0",
  "6! = 720 = 8 x 9 x 10.",
  ["7! x 6! = 7! x 8 x 9 x 10 = 10!.", "So the difference is 0."],
  "Both equal 3,628,800.",
  "Computing the factorials and slipping on the arithmetic.",
  ["-120", "0", "120", "600", "720"])

q(A + "3", "How many integers x satisfy |2x| <= 7 pi?",
  "(E) 21",
  "Divide by 2: |x| <= 3.5 pi, about 10.996.",
  ["x runs from -10 to 10.", "That is 21 integers."],
  "x = 11 gives 22 > 21.99.",
  "Forgetting 0 or the negative values.",
  ["16", "17", "19", "20", "21"])

q(A + "5", "Some plus signs in 1 + 3 + 5 + ... + 99 are changed to minus, making the result negative. What is the fewest signs that must change?",
  "(B) 15",
  "Flipping a set S changes the total 2500 to 2500 - 2 x sum(S).",
  ["Negative needs sum(S) > 1250, so flip the largest numbers first.", "The 14 largest odd numbers (73 to 99) add to 1204, not enough.", "Adding 71 gives 1275 > 1250, so 15 flips."],
  "2500 - 2 x 1275 = -50 < 0.",
  "Requiring sum(S) > 2500 instead of half of it.",
  ["14", "15", "16", "17", "18"])

q(A + "6", "How many digits does 5 x 10^13 have in base 5? (Use log10 5 about 0.7.)",
  "(B) 20",
  "Write the number with powers of 5.",
  ["5 x 10^13 = 5^14 x 2^13.", "log5 2 = 0.3/0.7 = 3/7, so log5 of the number is 14 + 39/7, about 19.6.", "Digits = floor + 1 = 20."],
  "5^19 is below the number and 5^20 above it.",
  "Counting base-10 digits (14).",
  ["18", "20", "22", "24", "26"])

q(A + "7", "Rectangle WXYZ has WX = 4 and WZ = 8. M is on XY and A on YZ with angle WMA = 90 degrees, and triangles WXM and WAZ have equal areas. What is the area of triangle WMA?",
  "(C) 15",
  "Use coordinates W(0,0), X(4,0), Y(4,8), Z(0,8), with M = (4, m) and A = (a, 8).",
  ["Equal areas: 2m = 4a, so m = 2a.", "WM perpendicular to MA: 4(a - 4) + m(8 - m) = 0, which becomes a^2 - 5a + 4 = 0. a = 4 puts both points at Y, so a = 1 and m = 2.", "Area WMA = |4 x 8 - 2 x 1|/2 = 15."],
  "Both small triangles have area 4.",
  "Putting M on the long side by mislabeling the rectangle.",
  ["13", "14", "15", "16", "17"])

q(A + "8", "Which x satisfies (log2 x x log3 x)/(log2 x + log3 x) = 2?",
  "(C) 36",
  "Write both logs with natural logs: log2 x = L/ln 2, log3 x = L/ln 3.",
  ["The left side simplifies to L/(ln 2 + ln 3) = log6 x.", "log6 x = 2 gives x = 36."],
  "log2 36 is about 5.17 and log3 36 about 3.26: product/sum = 2.",
  "Adding the bases and answering 25.",
  ["25", "32", "36", "42", "48"])

q(A + "9", "A dart lands at random in the square |x| + |y| <= 8. What is the probability it lands where (x^2 + y^2 - 25)^2 <= 49? Written as (m/n) pi, find m + n.",
  "(B) 71",
  "The target is a ring: 18 <= x^2 + y^2 <= 32.",
  ["Ring area: pi(32 - 18) = 14 pi. Its outer radius sqrt 32 equals the board's inradius 8/sqrt 2, so it fits inside.", "Board area: 2 x 8^2 = 128.", "Probability 14 pi/128 = 7 pi/64, so m + n = 71."],
  "The outer circle just touches the sides of the diamond.",
  "Taking the target as a full disc of radius sqrt 32.",
  ["39", "71", "73", "75", "135"])

q(A + "10", "A list of 9 numbers is 1, 2.2, 3.2, 5.2, 6.2, 7 and x <= y <= z. Its range is 7 and its mean and median are positive integers. How many triples (x, y, z) are possible?",
  "(C) 3",
  "Range 7 leaves three cases: x >= 1 and z = 8; x = 0 and z <= 7; or 0 < x < 1 and z = x + 7.",
  ["x >= 1, z = 8: the sum 32.8 + x + y must be 36 or 45. 36 leaves median 3.2; 45 gives x + y = 12.2 and the median forces x = 6, y = 6.2.", "x = 0: the sum 24.8 + y + z is 27 (median 2.2, fails) or 36, giving y + z = 11.2 and median y = 5, z = 6.2.", "0 < x < 1, z = x + 7: the sum 31.8 + 2x + y must be 36, so y = 4.2 - 2x; the median is y, so y = 4, x = 0.1, z = 7.1. Three triples."],
  "(0.1, 4, 7.1): sorted 0.1, 1, 2.2, 3.2, 4, 5.2, 6.2, 7, 7.1 has median 4 and sum 36.",
  "Assuming the list must contain 0 or 8.",
  ["1", "2", "3", "4", "infinitely many"])

q(A + "11", "Let x_n = sin^2(n degrees). What is the mean of x_1, ..., x_90?",
  "(E) 91/180",
  "Pair n with 90 - n: sin^2 n + cos^2 n = 1.",
  ["Pairs n = 1..44 with 89..46 give 44.", "Add sin^2 45 = 1/2 and sin^2 90 = 1: total 45.5.", "Mean 45.5/90 = 91/180."],
  "A numerical sum gives 0.50556.",
  "Forgetting the extra term at 90 and answering 1/2.",
  ["11/45", "22/45", "89/180", "1/2", "91/180"])

q(A + "12", "z has |z| = 2, real part above 1 and positive imaginary part. The quadrilateral 0, z, z^2, z^3 has area 15. What is Im z?",
  "(D) 3/2",
  "Split the quadrilateral along the diagonal from 0 to z^2.",
  ["With angle t = arg z, triangle 0, z, z^2 has area (1/2)(2)(4) sin t = 4 sin t, and 0, z^2, z^3 has (1/2)(4)(8) sin t = 16 sin t.", "20 sin t = 15 gives sin t = 3/4.", "Im z = 2 x 3/4 = 3/2 (and Re z = sqrt 7/2 > 1, as required)."],
  "A numerical shoelace check gives area 15 at Im z = 1.5.",
  "Using the area of triangle 0, z, z^3 instead.",
  ["3/4", "1", "4/3", "3/2", "5/3"])

q(A + "13", "Real x, y, h, k satisfy x^2 + y^2 - 6x - 8y = h and x^2 + y^2 - 10x + 4y = k. What is the smallest possible h + k?",
  "(C) -34",
  "Add the equations and complete the square.",
  ["h + k = 2x^2 + 2y^2 - 16x - 4y = 2[(x - 4)^2 + (y - 1)^2] - 34.", "The bracket is at least 0, so h + k >= -34, reached at (4, 1)."],
  "At (4, 1): h = -31, k = -3.",
  "Minimising h and k separately and adding.",
  ["-54", "-46", "-34", "-16", "16"])

q(A + "14", "How many different remainders can n^100 leave when divided by 125?",
  "(B) 2",
  "Split by whether n is a multiple of 5.",
  ["If 5 does not divide n, Euler's theorem (phi(125) = 100) gives n^100 = 1 mod 125.", "If 5 divides n, n^100 is a multiple of 125, remainder 0.", "So only 0 and 1."],
  "Computing all 125 cases by computer gives {0, 1}.",
  "Thinking every remainder is possible.",
  ["1", "2", "5", "25", "125"])

q(A + "15", "Triangle ABC has A = (log2 1, log2 2), B = (log2 3, log2 4), C = (log2 7, log2 8). What is its area?",
  "(B) log2(3/sqrt 7)",
  "Use the cross-product area formula from A.",
  ["A = (0, 1), B = (log2 3, 2), C = (log2 7, 3).", "AB = (log2 3, 1) and AC = (log2 7, 2): cross = 2 log2 3 - log2 7 = log2(9/7).", "Area = (1/2) log2(9/7) = log2(3/sqrt 7)."],
  "Numerically 0.1813 both ways.",
  "Forgetting the 1/2.",
  ["log2(sqrt 3/7)", "log2(3/sqrt 7)", "log2(7/sqrt 3)", "log2(11/sqrt 7)", "log2(11/sqrt 3)"])

q(A + "16", "16 people form 4 unlabelled committees of 4, each with a chair and a secretary. The number of ways is 3^r M with M not divisible by 3. What is r?",
  "(A) 5",
  "Count, then count the 3s.",
  ["Committees: 16!/((4!)^4 x 4!). Officers: 4 x 3 = 12 per committee, 12^4 in all.", "Powers of 3: 16! has 6, (4!)^4 x 4! has 5, 12^4 has 4.", "r = 6 - 5 + 4 = 5."],
  "Exact computation confirms 3^5 divides the count and 3^6 does not.",
  "Forgetting to divide by 4! for unlabelled committees.",
  ["5", "6", "7", "8", "9"])

q(A + "17", "a and b are chosen without replacement from the integers -10 to 10. What is the probability that x^3 + ax^2 + bx + 6 has 3 distinct integer roots?",
  "(C) 1/105",
  "List root sets with product -6, then keep those with a, b in range.",
  ["Sets: {1, 2, -3}, {1, -2, 3}, {-1, 2, 3}, {-1, -2, -3}, {1, -1, 6}.", "They give (a, b) = (0, -7), (-2, -5), (-4, 1), (6, 11), (-6, -1); b = 11 is out of range, leaving 4.", "Ordered pairs: 21 x 20 = 420. Probability 4/420 = 1/105."],
  "A computer check of all pairs gives 1/105.",
  "Keeping the pair with b = 11.",
  ["1/240", "1/221", "1/105", "1/84", "1/63"])

q(A + "18", "With Fibonacci numbers F_1 = F_2 = 1, what is F_2/F_1 + F_4/F_2 + ... + F_20/F_10?",
  "(B) 319",
  "F_(2n)/F_n is the Lucas number L_n (1, 3, 4, 7, 11, ...).",
  ["The ratios are 1, 3, 4, 7, 11, 18, 29, 47, 76, 123.", "Their sum is 319."],
  "F_20/F_10 = 6765/55 = 123.",
  "Assuming the ratios are 2, 3, 4, ... in a simple pattern.",
  ["318", "319", "320", "321", "322"])

q(A + "20", "AB = 40, AC = 42, and x is the length of the median from A. f(x) is the triangle's area. Its domain is (p, q), and its largest value r occurs at x = s. Find p + q + r + s.",
  "(C) 911",
  "The median is half the sum of the vectors AB and AC.",
  ["2x ranges strictly between 42 - 40 = 2 and 42 + 40 = 82, so the domain is (1, 41).", "The area (1/2)(40)(42) sin A is largest at A = 90 degrees: r = 840.", "Then BC = 58 and the median is half of it: s = 29. Total 1 + 41 + 840 + 29 = 911."],
  "In a right triangle the median to the hypotenuse is half the hypotenuse.",
  "Including the end points, where the triangle is flat.",
  ["909", "910", "911", "912", "913"])

q(A + "21", "The smallest angles of three primitive Pythagorean triangles add to 90 degrees. Two are 3-4-5 and 5-12-13. What is the perimeter of the third?",
  "(C) 154",
  "Use tan of the remaining angle.",
  ["tan of the two angles: 3/4 and 5/12. tan(sum) = (3/4 + 5/12)/(1 - 15/48) = 56/33.", "The third angle has tan 33/56: triangle 33-56-65.", "Perimeter 154."],
  "33^2 + 56^2 = 1089 + 3136 = 4225 = 65^2.",
  "Using the larger angles of the triangles.",
  ["40", "126", "154", "176", "208"])

q(A + "22", "A triangle with whole-number sides has angle B = 2 angle A. What is the smallest perimeter?",
  "(C) 15",
  "Angle B = 2 angle A exactly when b^2 = a(a + c).",
  ["For a = 1, 2, 3, 5, 6, 7 (no square factor), a must divide b; writing b = ma gives c = a(m^2 - 1), and the triangle rule a + b > c then forces m = 1, c = 0.", "a = 4: b = 2k with c = k^2 - 4; the triangle rule needs k < 4, so k = 3: b = 6, c = 5.", "Perimeter 4 + 6 + 5 = 15."],
  "36 = 4 x 9, and the angles check: cos A = 3/4, cos B = 1/8 = 2(3/4)^2 - 1.",
  "Trying angles 30 and 60, which give irrational sides.",
  ["13", "14", "15", "16", "17"])

q(A + "23", "A right pyramid has a regular octagon of side 1 as its base and apex V, with VA perpendicular to VD. What is the height squared?",
  "(B) (1 + sqrt 2)/2",
  "Find the octagon's circumradius R and the distance AD.",
  ["R^2 = 1/(2 - sqrt 2) = (2 + sqrt 2)/2. A and D are 135 degrees apart, so AD^2 = R^2 (2 + sqrt 2).", "VA^2 = VD^2 = R^2 + h^2, and the right angle gives 2(R^2 + h^2) = R^2 (2 + sqrt 2).", "h^2 = R^2 sqrt 2/2 = (1 + sqrt 2)/2."],
  "h^2 is about 1.21, a sensible height for a side-1 base.",
  "Taking A and D as opposite corners.",
  ["1", "(1 + sqrt 2)/2", "sqrt 2", "3/2", "(2 + sqrt 2)/3"])
