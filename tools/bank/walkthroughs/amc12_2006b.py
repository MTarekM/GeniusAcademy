"""AMC 12B 2006: our own restatements and student-friendly solutions.

All 25 problems. Problems 13, 15 and 23 have official pictures; our restatements
describe the set-up in words so no picture is needed.
Answers match the official key; 9, 10, 14, 17-25 were rechecked by code on 2026-12-16.
"""
from ._kit import kit

W, P = {}, {}
q = kit(W, P)
A = "OFF-AMC12B-2006-Q"

q(A + "1", "Find (−1)¹ + (−1)² + (−1)³ + … + (−1)²⁰⁰⁶.", "(C) 0",
  "The terms go −1, +1, −1, +1, … so they cancel in pairs.",
  ["Group the terms in pairs: (−1 + 1) + (−1 + 1) + …", "2006 terms make 1003 pairs, and each pair is 0."],
  "With 4 terms instead: −1 + 1 − 1 + 1 = 0 ✓. An even number of terms always gives 0.",
  "Thinking an odd number of terms is left over; 2006 is even, so nothing is left.",
  ["−2006", "−1", "0", "1", "2006"])

q(A + "2", "Define x ♠ y = (x + y)(x − y). Find 3 ♠ (4 ♠ 5).", "(A) −72",
  "Do the inside operation first, then use the result.",
  ["4 ♠ 5 = 9 × (−1) = −9.", "3 ♠ (−9) = (3 − 9)(3 + 9) = (−6)(12) = −72."],
  "x ♠ y is x² − y²: 9 − 81 = −72 ✓.",
  "Losing the minus sign on −9 and getting 3 ♠ 9 = −72 by luck, or writing +72.",
  ["−72", "−27", "−24", "24", "72"])

q(A + "3", "Two teams scored 34 points between them, and the winners scored 14 more than the losers. How many did the losers score?", "(A) 10",
  "Take the 14-point gap away from the total, and what is left splits evenly.",
  ["34 − 14 = 20 points are shared equally.", "So the losers scored 20 ÷ 2 = 10 (and the winners 24)."],
  "10 + 24 = 34 and 24 − 10 = 14 ✓.",
  "Answering 24, the winners' score.",
  ["10", "14", "17", "20", "24"])

q(A + "4", "Mary buys items costing $7.99, $4.99, $2.99, $1.99 and $0.99, and pays with $20. Her change is closest to what percent of the $20?", "(A) 5",
  "Each price is a whole number of dollars minus 1 cent, so add the whole dollars and subtract 5 cents.",
  ["8 + 5 + 3 + 2 + 1 = 19 dollars, minus 5 cents, is $18.95.", "Change = 20 − 18.95 = $1.05.", "1.05 ÷ 20 = 0.0525, about 5%."],
  "$1 out of $20 is exactly 5%, and $1.05 is just over that ✓.",
  "Giving the change in dollars (about 1) instead of as a percent.",
  ["5", "10", "15", "20", "25"])

q(A + "5", "John walks east at 3 mph. Bob walks east at 5 mph and is 1 mile behind (west of) John. How many minutes until Bob catches John?", "(A) 30",
  "Only the difference in speed closes the gap.",
  ["Bob gains 5 − 3 = 2 miles every hour.", "To gain 1 mile takes 1/2 hour = 30 minutes."],
  "In 30 minutes Bob walks 2.5 miles and John 1.5 miles; 2.5 = 1 + 1.5 ✓.",
  "Adding the speeds (8 mph), which is for people walking towards each other.",
  ["30", "50", "60", "90", "120"])

q(A + "6", "Lemonade is made from 100 g lemon juice (25 calories), 100 g sugar (386 calories) and 400 g water (0 calories). How many calories are in 200 g of it?", "(B) 137",
  "Find the calories in the whole batch, then take the right fraction.",
  ["The batch weighs 600 g and has 25 + 386 = 411 calories.", "200 g is one third of 600 g, so 411 ÷ 3 = 137 calories."],
  "137 × 3 = 411 ✓.",
  "Forgetting the water's weight and using a 200 g batch, giving 411.",
  ["129", "137", "174", "223", "411"])

q(A + "7", "A family of four (two parents, two children) gets into a car: two seats in front, two in back. A parent must drive. How many seating plans are there?", "(B) 12",
  "Fill the driver's seat first because it has a rule; the others are free.",
  ["2 choices for the driver (either parent).", "The other 3 people fill the other 3 seats in 3 × 2 × 1 = 6 ways.", "2 × 6 = 12."],
  "Without the rule there would be 24 plans; half have a child driving, leaving 12 ✓.",
  "Counting only who sits where in each row as groups, and missing that the seats are different.",
  ["4", "12", "16", "24", "48"])

q(A + "8", "The lines x = y/4 + a and y = x/4 + b meet at (1, 2). Find a + b.", "(E) 9/4",
  "The point (1, 2) lies on both lines, so put x = 1 and y = 2 into each.",
  ["First line: 1 = 2/4 + a, so a = 1/2.", "Second line: 2 = 1/4 + b, so b = 7/4.", "a + b = 1/2 + 7/4 = 9/4."],
  "Back-substitute: 1/2 + 1/2 = 1 ✓ and 1/4 + 7/4 = 2 ✓.",
  "Swapping x and y when substituting (x = 2, y = 1).",
  ["0", "3/4", "1", "2", "9/4"])

q(A + "9", "How many even three-digit numbers have digits that strictly increase from left to right?", "(B) 34",
  "Fix the last digit (it must be even), then choose the two smaller digits before it.",
  ["The first digit is at least 1, so the last digit can't be 0 or 2. It is 4, 6 or 8.",
   "Last digit 4: choose 2 digits from {1, 2, 3}: 3 ways.",
   "Last digit 6: choose 2 from {1, …, 5}: 10 ways.",
   "Last digit 8: choose 2 from {1, …, 7}: 21 ways.",
   "Total 3 + 10 + 21 = 34. Once the digits are chosen, the increasing order fixes the number."],
  "A computer count of all even numbers 100–998 with increasing digits gives 34 ✓.",
  "Allowing 0 as a digit; it would have to come first, which is not allowed.",
  ["21", "34", "51", "72", "150"])

q(A + "10", "A triangle has whole-number sides. One side is three times another, and the third side is 15. What is the largest possible perimeter?", "(A) 43",
  "Call the sides x, 3x and 15 and use the triangle inequality to cap x.",
  ["The longest side must be shorter than the other two added: 3x < x + 15, so x < 7.5.", "So the biggest whole x is 7, giving sides 7, 21, 15.", "Perimeter 7 + 21 + 15 = 43."],
  "Check 7, 15, 21: 7 + 15 = 22 > 21 ✓.",
  "Taking x = 8 (perimeter 47) without checking: 8 + 15 = 23 < 24, so no triangle.",
  ["43", "44", "45", "46", "47"])

q(A + "11", "Joe and JoAnn each have 12 oz of coffee. Joe drinks 2 oz, then adds 2 oz cream. JoAnn adds 2 oz cream, stirs, then drinks 2 oz. What is the ratio of cream in Joe's cup to cream in JoAnn's?", "(E) 7/6",
  "Joe drank before adding cream, so he keeps all 2 oz. JoAnn drank a well-mixed drink, so she lost some cream.",
  ["Joe has 2 oz cream.", "JoAnn's 14 oz cup is 2/14 = 1/7 cream. Drinking 2 oz leaves 12 oz, of which 12/7 oz is cream.", "Ratio 2 ÷ (12/7) = 14/12 = 7/6."],
  "JoAnn drank 2 × 1/7 = 2/7 oz of cream, and 2 − 2/7 = 12/7 ✓.",
  "Turning the ratio upside down and answering 6/7.",
  ["6/7", "13/14", "1", "14/13", "7/6"])

q(A + "12", "The parabola y = ax² + bx + c has vertex (p, p) and crosses the y-axis at (0, −p), where p ≠ 0. Find b.", "(D) 4",
  "Write the parabola in vertex form, then use the y-intercept to find a.",
  ["Vertex form: y = a(x − p)² + p.", "At x = 0: ap² + p = −p, so a = −2/p.", "Expanding, the x-term is −2ap·x, so b = −2ap = −2(−2/p)p = 4."],
  "Try p = 1: y = −2(x − 1)² + 1 = −2x² + 4x − 1. Vertex (1, 1), intercept −1, b = 4 ✓.",
  "Expecting b to depend on p; the p's cancel.",
  ["−p", "0", "2", "4", "p"])

q(A + "13", "Rhombus ABCD has area 24 and ∠BAD = 60°. A smaller rhombus BFDE sits inside it, with E and F on the long diagonal AC, so BD is the long diagonal of BFDE. BFDE is similar to ABCD. What is its area?", "(C) 8",
  "Compare matching lengths: BD is the short diagonal of the big rhombus but the long diagonal of the small one.",
  ["In a rhombus with a 60° angle, the long diagonal is √3 times the short one.",
   "In ABCD the short diagonal is BD. In BFDE, BD is the long diagonal.",
   "So the long diagonal shrinks from √3·BD to BD: scale factor 1/√3.",
   "Areas scale by the square: 24 × 1/3 = 8."],
  "With side 1: ABCD's diagonals are 1 and √3. BFDE's diagonals are 1/√3 and 1. Area ratio (1 × 1/√3)/(1 × √3) = 1/3 ✓.",
  "Using the side ratio (1/√3) for areas instead of its square, giving 8√3.",
  ["6", "4√3", "8", "9", "6√3"])

q(A + "14", "Elmo makes N sandwiches (N > 1). Each uses B globs of peanut butter at 4¢ and J blobs of jam at 5¢, with B, J positive whole numbers. Everything costs $2.53. How much does the jam cost?", "(D) $1.65",
  "The cost per sandwich times N is 253 cents, and 253 = 11 × 23 has very few factors.",
  ["N(4B + 5J) = 253 = 11 × 23.",
   "N = 23 needs 4B + 5J = 11, which has no positive whole solution.",
   "N = 253 needs 4B + 5J = 1, impossible. So N = 11 and 4B + 5J = 23.",
   "Only B = 2, J = 3 works (8 + 15 = 23).",
   "Jam cost = 11 × 3 × 5¢ = 165¢ = $1.65."],
  "Peanut butter 11 × 2 × 4 = 88¢; 88 + 165 = 253 ✓.",
  "Allowing N = 1, which the problem rules out and which gives many answers.",
  ["$1.05", "$1.25", "$1.45", "$1.65", "$1.85"])

q(A + "15", "Circles centred O (radius 2) and P (radius 4) touch on the outside. The two outer common tangents touch the small circle at A and B and the big circle at D and C, with AD and BC the tangent segments. Find the area of hexagon AOBCPD.", "(B) 24√2",
  "The hexagon is two equal right trapezoids, AOPD and BOPC. Find the tangent length and the trapezoid area.",
  ["Radii are perpendicular to tangents, so OA ⊥ AD and PD ⊥ AD: AOPD is a trapezoid with parallel sides 2 and 4.",
   "OP = 2 + 4 = 6. The tangent length is √(OP² − (4 − 2)²) = √(36 − 4) = √32 = 4√2.",
   "Trapezoid area = (2 + 4)/2 × 4√2 = 12√2.",
   "Two trapezoids: 24√2."],
  "The tangent 4√2 ≈ 5.66 is shorter than OP = 6, as it must be, and each trapezoid fits inside a 4 × 5.66 box (area about 22.6 > 12√2 ≈ 17) ✓.",
  "Using √(OP² − (4 + 2)²) = 0, the formula for internal tangents.",
  ["18√3", "24√2", "36", "24√3", "32√2"])

q(A + "16", "Regular hexagon ABCDEF has A at (0, 0) and C at (7, 1). What is its area?", "(C) 25√3",
  "AC skips one vertex, so it is a short diagonal: √3 times the side.",
  ["AC² = 7² + 1² = 50.", "Side² = AC²/3 = 50/3.", "Hexagon area = (3√3/2) × side² = (3√3/2)(50/3) = 25√3."],
  "Six equilateral triangles of area (√3/4)(50/3) each: 6 × 50√3/12 = 25√3 ✓.",
  "Treating AC as a side and getting 75√3.",
  ["20√3", "22√3", "25√3", "27√3", "50"])

q(A + "17", "On each of two dice, the chances of 1, 2, 3, 4, 5, 6 are in the ratio 1 : 2 : 3 : 4 : 5 : 6. What is the chance the total is 7?", "(C) 8/63",
  "First turn the ratio into probabilities (they must add to 1), then list the pairs that make 7.",
  ["1 + 2 + … + 6 = 21, so face k has chance k/21.",
   "Pairs making 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1).",
   "Sum of products: (6 + 10 + 12 + 12 + 10 + 6)/441 = 56/441 = 8/63."],
  "An exact fraction computation by code gives 8/63 ✓.",
  "Using the fair-dice answer 1/6 out of habit.",
  ["4/63", "1/8", "8/63", "1/6", "2/7"])

q(A + "18", "A point starts at the origin and takes 10 steps, each one unit up, down, left or right. How many different points can it end at?", "(B) 121",
  "An end point (x, y) works when it is close enough (|x| + |y| ≤ 10) and has the right parity (|x| + |y| even), because wasted steps come in back-and-forth pairs.",
  ["Each step changes x + y by 1, so after 10 steps |x| + |y| is even and at most 10.",
   "Any such point is reachable: walk there, then step back and forth to use up the rest.",
   "Points with |x| + |y| = k: 1 for k = 0, and 4k for k ≥ 1.",
   "1 + 4(2 + 4 + 6 + 8 + 10) = 1 + 120 = 121."],
  "A computer that tracks every reachable point step by step gets 121 ✓.",
  "Forgetting the parity rule and counting every point with |x| + |y| ≤ 10 (that gives 221).",
  ["120", "121", "221", "230", "231"])

q(A + "19", "Mr Jones has eight children of different ages; the oldest is 9. A four-digit number made of two digits, each used twice, is divisible by every child's age, and its last two digits are Mr Jones's age. Which is NOT a child's age?", "(B) 5",
  "Eight different ages from 1 to 9 means only one number from 1–9 is missing. Use that to rule out 5.",
  ["Divisible by 9: the digit sum 2(a + b) is a multiple of 9, so a + b = 9.",
   "Only one of 1–9 is missing, so at least one of 2, 4, 6, 8 is an age: the number is even.",
   "If 5 were also an age, the number would end in 0, so its digits are 0 and 9, like 9900 or 9090.",
   "Neither is divisible by both 7 and 8, so two ages would be missing. Contradiction: 5 is not an age."],
  "The number is 5544 = 2³ × 3² × 7 × 11, divisible by 1, 2, 3, 4, 6, 7, 8, 9 and not 5; Mr Jones is 44 ✓.",
  "Trying to find the number first; the elimination argument is quicker.",
  ["4", "5", "6", "7", "8"])

q(A + "20", "x is chosen at random from (0, 1). What is the chance that ⌊log₁₀ 4x⌋ = ⌊log₁₀ x⌋?", "(C) 1/6",
  "The two floors are equal when x and 4x are in the same decade (like 0.01 to 0.1). Measure those x in each decade and add.",
  ["In the decade [10⁻ᵏ, 10¹⁻ᵏ), we need 4x < 10¹⁻ᵏ, so x < 2.5 × 10⁻ᵏ.",
   "That piece has length 2.5 × 10⁻ᵏ − 10⁻ᵏ = 1.5 × 10⁻ᵏ.",
   "Add over k = 1, 2, 3, …: 1.5 × (0.1 + 0.01 + …) = 1.5 × 1/9 = 1/6."],
  "The first decade alone: [0.1, 0.25) has length 0.15, just under 1/6 ≈ 0.167 ✓.",
  "Counting only the decade [0.1, 1) and answering 3/20.",
  ["1/8", "3/20", "1/6", "1/5", "1/4"])

q(A + "21", "Rectangle ABCD has area 2006. An ellipse of area 2006π passes through A and C and has foci B and D. Find the rectangle's perimeter. (An ellipse with half-axes a and b has area πab.)", "(C) 8√1003",
  "A point on the ellipse has distances to the foci adding to 2a; the foci are BD apart, so BD = 2c with c² = a² − b².",
  ["Let the sides be x and y. A is on the ellipse, so x + y = AB + AD = 2a.",
   "BD is a diagonal: x² + y² = (2c)².",
   "(x + y)² − (x² + y²) = 2xy gives 4a² − 4c² = 2 × 2006, so b² = a² − c² = 1003.",
   "Area ab = 2006 gives a = 2006/√1003 = 2√1003.",
   "Perimeter = 2(x + y) = 4a = 8√1003."],
  "Numerically 8√1003 ≈ 253.4, and the code check of these steps agrees ✓.",
  "Answering x + y = 2a (half the perimeter).",
  ["16√2006/π", "1003/4", "8√1003", "6√2006", "32√1003/π"])

q(A + "22", "a, b, c are positive whole numbers with a + b + c = 2006. Write a!b!c! = m × 10ⁿ with m not divisible by 10. What is the smallest possible n?", "(B) 492",
  "n counts factors of 5 (there are always more 2s). Make each number sit just below a multiple of a big power of 5 so it carries few 5s.",
  ["The 5s in k! are ⌊k/5⌋ + ⌊k/25⌋ + ⌊k/125⌋ + ⌊k/625⌋.",
   "624 = 625 − 1 is the best 'just below' number: 124 + 24 + 4 = 152 fives.",
   "Take a = b = 624, so c = 758 with 151 + 30 + 6 + 1 = 188 fives.",
   "Total 152 + 152 + 188 = 492."],
  "A computer search over every split of 2006 confirms 492 is the minimum ✓.",
  "Using 2006! (500 fives); splitting the number saves the carries.",
  ["489", "492", "495", "498", "501"])

q(A + "23", "Triangle ABC has a right angle at C and CA = CB = s. A point P inside has PA = 11, PB = 7, PC = 6. If s = √(a + b√2) with whole a, b, find a + b.", "(E) 127",
  "Turn the triangle 90° about C so B lands on A. The three distances then sit in one small triangle you can solve.",
  ["Rotate P about C by 90° to P′. Then CP′ = 6, angle PCP′ = 90°, so PP′ = 6√2, and P′A = PB = 7.",
   "Triangle PP′A has sides 6√2, 7, 11: 72 + 49 = 121, so the angle at P′ is 90°.",
   "Angle CP′A = 45° + 90° = 135° (triangle CPP′ is isosceles right).",
   "Law of cosines in CP′A: s² = 6² + 7² − 2·6·7·cos 135° = 85 + 42√2.",
   "a + b = 85 + 42 = 127."],
  "Place C at (0,0), A at (s,0), B at (0,s) with s² = 85 + 42√2. The point with PC = 6, PA = 11 is exactly 7 from B ✓ (checked by code).",
  "Trying coordinates straight away; the rotation avoids messy equations.",
  ["85", "91", "108", "121", "127"])

q(A + "24", "In the square 0 ≤ x ≤ π/2, 0 ≤ y ≤ π/2, find the area where sin²x − sin x sin y + sin²y ≤ 3/4.", "(C) π²/6",
  "This is the law of sines and cosines for a triangle with a 60° angle in disguise, so the boundary is straight lines.",
  ["In a triangle with angles x, y and 60°: sin²60° = sin²x + sin²y − 2 sin x sin y cos 60°, which is our expression = 3/4.",
   "So equality holds on the lines x + y = 2π/3, y = x + π/3 and y = x − π/3.",
   "The origin satisfies the inequality; the three corners (π/2, π/2), (0, π/2), (π/2, 0) do not.",
   "Cut-off triangles: legs π/3 (area π²/18) and two with legs π/6 (area π²/72 each).",
   "Area = π²/4 − π²/18 − π²/36 = π²/6."],
  "A fine grid count over the square gives 1.6449 ≈ π²/6 ✓.",
  "Missing the two small corners and answering π²/4 − π²/18 = 7π²/36 (not an option, a sign to look again).",
  ["π²/9", "π²/8", "π²/6", "3π²/16", "2π²/9"])

q(A + "25", "A sequence of non-negative integers has a₁ = 999, a₂ < 999 and aₙ₊₂ = |aₙ₊₁ − aₙ|. If a₂₀₀₆ = 1, how many values can a₂ take?", "(B) 324",
  "The rule is a slow version of Euclid's algorithm, so the sequence ends in the gcd. Parity then decides which term lands on 1.",
  ["Taking differences keeps the gcd, so the terms eventually hit gcd(999, a₂) and 0. For 1 to appear, gcd(999, a₂) = 1.",
   "Parity: if a₂ is even, the parities cycle odd, even, odd, odd, even, odd, … and a₂₀₀₆ (position 2006 ≡ 2 mod 3) is even, never 1.",
   "If a₂ is odd and coprime to 999, the sequence reaches 1, 1, 0, 1, 1, 0, … and lands on 1 at step 2006 (the long run guarantees it has settled).",
   "Numbers below 999 coprime to 999 = 3³ × 37: φ(999) = 648; half are odd: 324."],
  "Running the sequence for every a₂ from 0 to 998 gives exactly 324 values with a₂₀₀₆ = 1 ✓.",
  "Counting all 648 coprime values and forgetting parity.",
  ["165", "324", "495", "499", "660"])
