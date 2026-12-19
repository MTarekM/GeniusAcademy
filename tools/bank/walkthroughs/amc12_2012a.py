"""AMC 12A 2012: our own restatements and step-by-step solutions (answers checked by code). Problems 14 and 22-25 stay as links for now."""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12A-2012-Q"

q(A + "1", "A bug starts at -2 on a number line, crawls to -6, then turns and crawls to 5. How far does it crawl in total?",
  "(E) 15",
  "Add the lengths of the two legs.",
  ["-2 to -6 is 4 units.", "-6 to 5 is 11 units.", "Total 15."],
  "The net move is 7 (from -2 to 5), and the extra 4 there and 4 back make 15.",
  "Answering 7 counts only the net change.",
  ["9", "11", "13", "14", "15"])

q(A + "2", "One person frosts a cupcake every 20 seconds and another every 30 seconds. Together, how many can they frost in 5 minutes?",
  "(D) 25",
  "Count each person's cupcakes in 300 seconds and add.",
  ["300/20 = 15 and 300/30 = 10.", "Together 25."],
  "Combined rate 1/20 + 1/30 = 1/12 per second; 300/12 = 25.",
  "Averaging the times (25 s) gives 12 cupcakes.",
  ["10", "15", "20", "25", "30"])

q(A + "3", "A 2 x 3 x 5 cm box holds 40 g of clay. A box twice as high, three times as wide and equally long holds n grams. Find n.",
  "(D) 240",
  "Capacity scales with volume, which grows by 2 x 3 = 6.",
  ["New volume is 6 times the old.", "n = 6 x 40 = 240."],
  "Old volume 30, new 4 x 9 x 5 = 180 = 6 x 30.",
  "Adding the factors (2 + 3 = 5) gives 200.",
  ["120", "160", "200", "240", "280"])

q(A + "4", "3/5 of a bag of marbles are blue and the rest red. If the red marbles are doubled, what fraction is red?",
  "(C) 4/7",
  "Use 5 marbles: 3 blue, 2 red.",
  ["Doubling red gives 4 red and 3 blue.", "Red fraction 4/7."],
  "Any multiple, such as 15 blue and 10 red becoming 20 red, gives 20/35 = 4/7.",
  "Doubling the fraction 2/5 to 4/5 ignores that the total also grows.",
  ["2/5", "3/7", "4/7", "3/5", "4/5"])

q(A + "5", "A fruit salad has 280 pieces. There are twice as many raspberries as blueberries, three times as many grapes as cherries, and four times as many cherries as raspberries. How many cherries?",
  "(D) 64",
  "Write everything in terms of blueberries b.",
  ["Raspberries 2b, cherries 8b, grapes 24b.", "b + 2b + 8b + 24b = 35b = 280, so b = 8.", "Cherries = 64."],
  "8 + 16 + 64 + 192 = 280.",
  "Reading 'four times as many cherries as raspberries' backwards gives a fraction of a cherry.",
  ["8", "16", "25", "64", "96"])

q(A + "6", "Three whole numbers add in pairs to 12, 17 and 19. What is the middle number?",
  "(D) 7",
  "Adding the three pair sums counts each number twice.",
  ["Total of the three numbers: (12 + 17 + 19)/2 = 24.", "Subtract each pair sum: 24 - 19 = 5, 24 - 17 = 7, 24 - 12 = 12.", "The middle one is 7."],
  "5 + 7 = 12, 5 + 12 = 17, 7 + 12 = 19.",
  "Answering 17 picks the middle pair sum, not the middle number.",
  ["4", "5", "6", "7", "8"])

q(A + "7", "A circle is split into 12 sectors whose angles are whole numbers of degrees in arithmetic progression. What is the smallest possible smallest angle?",
  "(C) 8",
  "The angles a, a + d, ..., a + 11d add to 360.",
  ["12a + 66d = 360, so 2a + 11d = 60 and a = (60 - 11d)/2.", "a is a whole number only for even d; larger d makes a smaller.", "d = 4 gives a = 8; d = 6 would give a negative a. So the answer is 8."],
  "Angles 8, 12, ..., 52 add to 12 x 30 = 360.",
  "Taking d = 5 gives a = 2.5, not a whole number.",
  ["5", "6", "8", "10", "12"])

q(A + "8", "Arrange 1, 2, 3, 4, 5 in some order; average the first two, then average that with the third, then with the fourth, then with the fifth. What is the difference between the largest and smallest possible results?",
  "(C) 17/8",
  "Later numbers count more: weights 1/16, 1/16, 1/8, 1/4, 1/2.",
  ["The final value is n1/16 + n2/16 + n3/8 + n4/4 + n5/2.", "Largest: put the big numbers last, order 1, 2, 3, 4, 5: 65/16.", "Smallest: order 5, 4, 3, 2, 1: 31/16.", "Difference 34/16 = 17/8."],
  "A code check over all 120 orders finds 65/16 and 31/16.",
  "Assuming every order gives the plain average 3.",
  ["31/16", "2", "17/8", "3", "65/16"])

q(A + "9", "A writer's 200th birthday was Tuesday, February 7, 2012. On what weekday was he born (Feb 7, 1812)? Leap years: divisible by 400, or by 4 but not 100.",
  "(A) Friday",
  "Each ordinary year shifts the weekday by 1 and each leap day by 1 more.",
  ["Leap days between the two dates: Feb 29 of 1812, 1816, ..., 2008 is 50 years, minus 1900: 49.", "Total shift: 200 + 49 = 249 days, which is 4 more than a multiple of 7.", "Go back 4 days from Tuesday: Friday."],
  "A calendar library gives February 7, 1812 as a Friday.",
  "Counting 1900 as a leap year gives Thursday.",
  ["Friday", "Saturday", "Sunday", "Monday", "Tuesday"])

q(A + "10", "A triangle has area 30, a side of length 10, and the median to that side of length 9. Find the sine of the acute angle between that side and the median.",
  "(D) 2/3",
  "The median splits the triangle into two halves of area 15, each with sides 5 and 9 around the angle.",
  ["Each half has area (1/2)(5)(9) sin(theta) = 15.", "sin(theta) = 30/45 = 2/3."],
  "The other half uses the supplementary angle, which has the same sine.",
  "Using the whole side 10 with the whole area 30 gives the same, but using 10 with half the area gives 1/3.",
  ["3/10", "1/3", "9/20", "2/3", "9/10"])

q(A + "11", "In each of 6 independent rounds, one of three players wins: the first with probability 1/2, and the second is twice as likely as the third. What is the chance the first wins 3 rounds, the second 2 and the third 1?",
  "(B) 5/36",
  "The other two share 1/2 in the ratio 2 : 1, so they win with 1/3 and 1/6.",
  ["Probability of one particular order: (1/2)^3 (1/3)^2 (1/6) = 1/432.", "Number of orders: 6!/(3! 2! 1!) = 60.", "Total 60/432 = 5/36."],
  "The probabilities 1/2, 1/3, 1/6 add to 1.",
  "Forgetting to count the orders gives 1/432.",
  ["5/72", "5/36", "1/6", "1/3", "1"])

q(A + "12", "A square ABCD touches the unit circle from outside at (0, 1), which lies on side CD. Its other vertices A and B lie on the circle x^2 + y^2 = 4. Find the side length.",
  "(D) (2 sqrt(19) - 4)/5",
  "Put CD on the line y = 1 centred on the y-axis; then A and B are at (+/- s/2, 1 + s).",
  ["A = (s/2, 1 + s) lies on x^2 + y^2 = 4: s^2/4 + (1 + s)^2 = 4.", "This becomes 5s^2 + 8s - 12 = 0.", "The positive root is s = (-8 + sqrt(304))/10 = (2 sqrt(19) - 4)/5."],
  "s is about 0.944: (0.472)^2 + (1.944)^2 = 4.00.",
  "Centring the square at the origin ignores that it touches the small circle from outside.",
  ["(sqrt(10) + 5)/10", "2 sqrt(5)/5", "2 sqrt(2)/3", "(2 sqrt(19) - 4)/5", "(9 - sqrt(17))/5"])

q(A + "13", "A painter and two helpers start at 8:00 AM with the same lunch break each day. Monday all three paint 50% of a house and stop at 4:00 PM. Tuesday the helpers alone paint 24% and stop at 2:12 PM. Wednesday the painter alone finishes the last 26% at 7:12 PM. How long is lunch?",
  "(D) 48 minutes",
  "Let L be lunch in hours and set up three rate equations.",
  ["Working hours: Monday 8 - L, Tuesday 6.2 - L, Wednesday 11.2 - L.", "(p + h)(8 - L) = 0.5, h(6.2 - L) = 0.24, p(11.2 - L) = 0.26.", "Substituting h and p into the first equation and solving gives L = 0.8 hours = 48 minutes."],
  "With L = 0.8: h = 0.24/5.4, p = 0.26/10.4 = 0.025, and (0.025 + 0.0444) x 7.2 = 0.5.",
  "Forgetting the lunch break on one of the days breaks the equations.",
  ["30", "36", "42", "48", "60"])

q(A + "15", "Each square of a 3 x 3 grid is painted black or white at random. The grid is turned 90 degrees clockwise, and any white square sitting where a black square used to be is painted black. What is the probability the whole grid is now black?",
  "(A) 49/512",
  "The centre must already be black; corners and edges each form a cycle of 4 where no two neighbours in the cycle can both be white.",
  ["The centre stays in place, so it must be black: 1/2.", "The 4 corners rotate among themselves: a corner ends white only if it and the corner that moves onto it were both white. Patterns of 4 in a cycle with no two consecutive whites: 7 of 16.", "The 4 edge squares work the same way: 7 of 16.", "Probability = (1/2)(7/16)(7/16) = 49/512."],
  "A code check of all 512 grids finds 49 that turn fully black.",
  "Forgetting the centre square gives 49/256.",
  ["49/512", "7/64", "121/1024", "81/512", "9/32"])

q(A + "16", "Circle C1 has centre O, which lies on circle C2. The circles meet at X and Y. A point Z on C2, outside C1, has XZ = 13, OZ = 11 and YZ = 7. Find the radius of C1.",
  "(E) sqrt(30)",
  "OX = OY are equal chords of C2, so they make equal angles at Z.",
  ["Let r be the radius and a the angle OZX = angle OZY.", "Law of cosines in OXZ and OYZ: r^2 = 169 + 121 - 286 cos a = 49 + 121 - 154 cos a.", "So 120 = 132 cos a, cos a = 10/11, and r^2 = 290 - 260 = 30."],
  "Both triangles give r^2 = 30 with cos a = 10/11.",
  "Assuming the right angle at Z (cos a = 0) gives an impossible radius.",
  ["5", "sqrt(26)", "3 sqrt(3)", "2 sqrt(7)", "sqrt(30)"])

q(A + "17", "S is a subset of {1, ..., 30} in which no two different elements add to a multiple of 5. What is the largest size of S?",
  "(B) 13",
  "Sort the numbers by remainder mod 5; each remainder class has 6 numbers.",
  ["Remainders 1 and 4 can't both appear: take one full class (6).", "Remainders 2 and 3 likewise: take one class (6).", "Remainder 0: at most one number.", "Total 6 + 6 + 1 = 13."],
  "Example: all numbers with remainder 1 or 2, plus 5.",
  "Taking two multiples of 5 breaks the rule (5 + 10 = 15).",
  ["10", "13", "15", "16", "18"])

q(A + "18", "Triangle ABC has AB = 27, BC = 25, CA = 26, and I is its incentre. Find BI.",
  "(A) 15",
  "BI is the hypotenuse of a right triangle with legs r and the tangent length from B.",
  ["s = 39 and the tangent length from B is s - CA = 13.", "Area = sqrt(39 x 14 x 13 x 12) = sqrt(85176), so r^2 = area^2/s^2 = 56.", "BI^2 = 56 + 169 = 225, BI = 15."],
  "r is about 7.48, and 7.48^2 + 13^2 = 225.",
  "Using s - AB or s - BC as the tangent length from B picks the wrong vertex.",
  ["15", "5 + sqrt(26) + 3 sqrt(3)", "3 sqrt(26)", "(2/3) sqrt(546)", "9 sqrt(3)"])

q(A + "19", "Six people form a friendship network: some but not all pairs are friends, and everyone has the same number of friends. How many networks are possible?",
  "(B) 170",
  "Count regular graphs on 6 labelled people by degree; degree d and 5 - d are complements.",
  ["Degree 1: pairings, 5 x 3 x 1 = 15.", "Degree 2: one 6-cycle (5!/2 = 60) or two triangles (10): 70.", "Degree 3 and 4 are complements of degree 2 and 1: 70 and 15.", "Total 15 + 70 + 70 + 15 = 170."],
  "A code count of all 2^15 graphs finds 170 regular ones of degree 1 to 4.",
  "Including the empty and complete networks gives 172.",
  ["60", "170", "290", "320", "660"])

q(A + "20", "P(x) = (x + 1)(x^2 + 2)(x^4 + 4) ... (x^1024 + 1024). The coefficient of x^2012 is 2^a. Find a.",
  "(B) 6",
  "From each factor take either the power of x or the constant; the x-powers must add to 2012, which has only one binary form.",
  ["2012 = 1024 + 512 + 256 + 128 + 64 + 16 + 8 + 4 in binary.", "So the factors for 1, 2 and 32 give their constants 1, 2 and 32.", "Coefficient = 1 x 2 x 32 = 2^6."],
  "Binary representations are unique, so no other choice gives x^2012.",
  "Multiplying the constants of the chosen factors instead of the skipped ones.",
  ["5", "6", "7", "10", "24"])

q(A + "21", "Whole numbers a >= b >= c satisfy a^2 - b^2 - c^2 + ab = 2011 and a^2 + 3b^2 + 3c^2 - 3ab - 2ac - 2bc = -1997. Find a.",
  "(E) 253",
  "Adding the equations gives a sum of three squares.",
  ["Sum: 2a^2 + 2b^2 + 2c^2 - 2ab - 2ac - 2bc = 14, so (a - b)^2 + (b - c)^2 + (a - c)^2 = 14 = 1 + 4 + 9.", "So a - c = 3 and the other gaps are 1 and 2 in some order.", "Try b = a - 2, c = a - 3 in the first equation: 8a - 13 = 2011, a = 253. The other order gives 7a - 10 = 2011, not a whole number."],
  "a, b, c = 253, 251, 250 satisfy both equations.",
  "Trying to solve the original equations directly is slow and messy.",
  ["249", "250", "251", "252", "253"])
