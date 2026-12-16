"""Genius Academy AMC 10 Mock 1 and AMC 12 Mock 1 (original problems, checked answers).

As on the real contests, the AMC 12 paper shares fifteen problems with the AMC 10
paper (AMC 10 problems 11 to 25 appear as AMC 12 problems 1 to 15).
"""
import itertools, math
from fractions import Fraction as F
from common import mc, renumber, save, isprime

# ---------------------------------------------------------------- AMC 10 Mock 1
A = []

A.append(mc(1, "Arithmetic: powers",
 r"What is the value of $\dfrac{2^{10}-2^{8}}{2^{8}-2^{6}}$?",
 ["$4$", "$8$", "$16$", "$32$", "$64$"], [4, 8, 16, 32, 64], F(2**10 - 2**8, 2**8 - 2**6),
 r"Take the largest common power of 2 out of the top and the bottom before doing any big arithmetic.",
 [r"Top: $2^{10}-2^8 = 2^8(2^2-1) = 2^8\cdot 3$.",
  r"Bottom: $2^8-2^6 = 2^6(2^2-1) = 2^6\cdot 3$.",
  r"Divide: $\dfrac{2^8\cdot 3}{2^6\cdot 3} = 2^{2} = 4$."],
 "4", r"Directly: $(1024-256)/(256-64) = 768/192 = 4$.",
 r"Writing $2^{10}-2^8 = 2^2$ by subtracting exponents. Exponents subtract only when you divide powers, never when you subtract them."))

A.append(mc(2, "Ratios",
 r"A shop sells pens at 3 for \$2. How many dollars do 27 pens cost?",
 ["$9$", "$12$", "$15$", "$16$", "$18$"], [9, 12, 15, 16, 18], 27 // 3 * 2,
 r"Count how many groups of 3 pens you are buying.",
 [r"27 pens make $27 \div 3 = 9$ groups of 3.", r"Each group costs \$2, so the total is $9 \times 2 = 18$ dollars."],
 "18", r"One pen costs $\tfrac{2}{3}$ dollar, and $27\cdot\tfrac23 = 18$.",
 r"Multiplying $27 \times 3$ or dividing $27 \div 2$: decide first which quantity comes in groups."))

A.append(mc(3, "Averages",
 r"Five numbers have an average of $12$. When one of them is removed, the other four have an average of $10$. What number was removed?",
 ["$14$", "$16$", "$18$", "$20$", "$22$"], [14, 16, 18, 20, 22], 5 * 12 - 4 * 10,
 r"Work with totals, not averages: total = average × count.",
 [r"The five numbers add up to $5 \times 12 = 60$.", r"The four that remain add up to $4\times 10 = 40$.", r"The removed number is $60 - 40 = 20$."],
 "20", r"Put 20 back: $(40+20)/5 = 12$. ✓",
 r"Subtracting the averages ($12-10=2$). Averages of different-sized groups cannot be subtracted."))

A.append(mc(4, "Counting: arrangements with repeats",
 r"In how many different orders can the five letters of the word LEVEL be arranged?",
 ["$30$", "$40$", "$60$", "$90$", "$120$"], [30, 40, 60, 90, 120],
 len(set(itertools.permutations("LEVEL"))),
 r"Arrange as if all letters were different, then divide away the swaps of identical letters that you cannot see.",
 [r"If the five letters were all different there would be $5! = 120$ orders.",
  r"The two L's can be swapped without changing the word: divide by $2!$.",
  r"The two E's can also be swapped: divide by $2!$ again.",
  r"Answer: $\dfrac{120}{2\cdot 2} = 30$."],
 "30", r"Choose places for the two L's ($\binom52=10$ ways), then for the two E's among the 3 left ($\binom32 = 3$ ways); V goes in the last place. $10\times 3 = 30$.",
 r"Dividing by $2!$ only once, or by $4!$ for 'four repeated letters'."))

A.append(mc(5, "Rates: average speed",
 r"Tom walks to school at $4$ km/h and walks home along the same road at $6$ km/h. What is his average speed, in km/h, for the whole trip?",
 ["$4.5$", "$4.8$", "$5$", "$5.2$", "$5.5$"], [4.5, 4.8, 5, 5.2, 5.5], F(2 * 4 * 6, 4 + 6),
 r"Average speed is total distance divided by total time. Pick a convenient distance.",
 [r"Let the road be $12$ km (a number both 4 and 6 divide).",
  r"Going takes $12/4 = 3$ hours; coming back takes $12/6 = 2$ hours.",
  r"Total distance $24$ km, total time $5$ hours, so the average speed is $24/5 = 4.8$ km/h."],
 "4.8", r"The answer must be nearer 4 than 6, because Tom spends more time walking slowly. 4.8 is.",
 r"Answering $5$, the average of the two speeds. That is only right when equal *times* are spent at each speed, not equal distances."))

A.append(mc(6, "Geometry: clock angles",
 r"What is the smaller angle, in degrees, between the hour hand and the minute hand of a clock at $3{:}40$?",
 ["$120$", "$125$", "$130$", "$135$", "$140$"], [120, 125, 130, 135, 140], abs((3 * 30 + 40 * 0.5) - 40 * 6),
 r"Measure each hand's angle from 12 o'clock. The minute hand moves $6^\circ$ per minute; the hour hand moves $0.5^\circ$ per minute.",
 [r"Minute hand: $40 \times 6^\circ = 240^\circ$.",
  r"Hour hand: at 3:00 it is at $90^\circ$, and in 40 minutes it moves $40\times 0.5^\circ = 20^\circ$, so it is at $110^\circ$.",
  r"Difference: $240^\circ - 110^\circ = 130^\circ$, which is less than $180^\circ$, so it is the smaller angle."],
 "130", r"At 3:40 the hour hand is two-thirds of the way from 3 to 4, the minute hand is at 8: about $4\tfrac13$ hour-marks apart, and $4\tfrac13\times 30^\circ = 130^\circ$.",
 r"Forgetting that the hour hand keeps moving after 3:00 gives $150^\circ$."))

A.append(mc(7, "Algebra: rectangle",
 r"A rectangle has perimeter $34$ and a diagonal of length $13$. What is its area?",
 ["$30$", "$40$", "$48$", "$60$", "$72$"], [30, 40, 48, 60, 72],
 next(l * (17 - l) for l in range(1, 17) if l * l + (17 - l) ** 2 == 169),
 r"You know $l+w$ and $l^2+w^2$. Squaring the first gives $2lw$ without finding $l$ and $w$.",
 [r"Perimeter 34 means $l + w = 17$.", r"Pythagoras on the diagonal: $l^2 + w^2 = 169$.",
  r"$(l+w)^2 = l^2 + 2lw + w^2$, so $289 = 169 + 2lw$ and $2lw = 120$.", r"Area $= lw = 60$."],
 "60", r"The sides are $5$ and $12$: $5+12 = 17$, $5^2+12^2 = 169$, $5\times 12 = 60$.",
 r"Using $l+w = 34$: the perimeter is $2(l+w)$."))

A.append(mc(8, "Geometry: incircle",
 r"A right triangle has legs $20$ and $21$. What is the radius of the circle inscribed in it?",
 ["$5$", "$6$", "$7$", "$8$", "$9$"], [5, 6, 7, 8, 9], F(20 * 21, 20 + 21 + 29),
 r"Area = $r\times s$, where $s$ is half the perimeter. (For a right triangle you can also use $r = \frac{a+b-c}{2}$.)",
 [r"Hypotenuse: $\sqrt{20^2+21^2} = \sqrt{841} = 29$.", r"Area $= \tfrac12\cdot 20\cdot 21 = 210$; half-perimeter $s = (20+21+29)/2 = 35$.",
  r"$r = \text{Area}/s = 210/35 = 6$."],
 "6", r"Right-triangle shortcut: $r = (20+21-29)/2 = 6$. ✓",
 r"Using the full perimeter 70 instead of half of it gives $r=3$."))

A.append(mc(9, "Number sense: digits",
 r"What is the sum of the digits of $10^{25} - 25$?",
 ["$201$", "$207$", "$213$", "$216$", "$219$"], [201, 207, 213, 216, 219], sum(map(int, str(10**25 - 25))),
 r"Try small cases to see the digit pattern: $10^3-25 = 975$, $10^4 - 25 = 9975$.",
 [r"$10^n - 25$ is written as $(n-2)$ nines followed by $75$. For example $10^4 - 25 = 9975$.",
  r"So $10^{25} - 25$ is $23$ nines followed by $75$.", r"Digit sum: $23\times 9 + 7 + 5 = 207 + 12 = 219$."],
 "219", r"The number has $23 + 2 = 25$ digits, one fewer than $10^{25}$ (which has 26). ✓",
 r"Counting 24 or 25 nines. Check the pattern on $10^3-25$ (one nine) before trusting it."))

A.append(mc(10, "Counting: inclusion–exclusion",
 r"How many positive integers less than $100$ are divisible by $3$ or by $5$, but not by both?",
 ["$34$", "$37$", "$40$", "$43$", "$46$"], [34, 37, 40, 43, 46],
 sum(1 for k in range(1, 100) if (k % 3 == 0) != (k % 5 == 0)),
 r"Count multiples of 3, multiples of 5, and multiples of both (that is, of 15), then remove the 'both' ones from each count.",
 [r"Multiples of 3 below 100: $33$. Multiples of 5: $19$. Multiples of 15: $6$.",
  r"'Only 3': $33 - 6 = 27$. 'Only 5': $19 - 6 = 13$.", r"Total: $27 + 13 = 40$."],
 "40", r"'3 or 5' is $33+19-6 = 46$; taking away the 6 that are both gives 40. ✓",
 r"Stopping at 46 (that counts 'or', including 'both'), or subtracting 6 only once."))

A.append(mc(11, "Algebra: absolute value",
 r"How many integers $n$ satisfy $|n-3| + |n+5| \le 12$?",
 ["$7$", "$9$", "$11$", "$12$", "$13$"], [7, 9, 11, 12, 13],
 sum(1 for n in range(-50, 50) if abs(n - 3) + abs(n + 5) <= 12),
 r"$|n-3|+|n+5|$ is the distance from $n$ to $3$ plus the distance from $n$ to $-5$ on the number line.",
 [r"For $n$ between $-5$ and $3$ the two distances add up to exactly the gap, $8 \le 12$: all $9$ integers $-5,\dots,3$ work.",
  r"To the right of 3, every step adds 2 to the total. $n=4$ gives 10, $n=5$ gives 12, $n=6$ gives 14. So $4, 5$ work.",
  r"By symmetry on the left, $-6, -7$ work.", r"Total: $9 + 2 + 2 = 13$."],
 "13", r"The solutions are $-7 \le n \le 5$: that is $5-(-7)+1 = 13$ integers.",
 r"Counting only the middle stretch (9), or forgetting that moving outside it costs 2 per step, not 1."))

A.append(mc(12, "Probability: dice",
 r"Two fair six-sided dice are rolled. What is the probability that the product of the two numbers is a multiple of $3$?",
 [r"$\frac13$", r"$\frac49$", r"$\frac12$", r"$\frac59$", r"$\frac23$"], [F(1, 3), F(4, 9), F(1, 2), F(5, 9), F(2, 3)],
 F(sum(1 for a in range(1, 7) for b in range(1, 7) if a * b % 3 == 0), 36),
 r"Count the opposite event: the product is *not* a multiple of 3 exactly when neither die shows 3 or 6.",
 [r"One die avoids 3 and 6 with probability $\tfrac46 = \tfrac23$.", r"Both avoid them: $\tfrac23\cdot\tfrac23 = \tfrac49$.",
  r"So the product is a multiple of 3 with probability $1 - \tfrac49 = \tfrac59$."],
 r"$\frac59$", r"Direct count: $36 - 16 = 20$ of the 36 outcomes, and $\tfrac{20}{36} = \tfrac59$.",
 r"Adding $\tfrac13 + \tfrac13 = \tfrac23$ counts the outcomes where both dice are 3 or 6 twice."))

A.append(mc(13, "Sequences: arithmetic",
 r"In an arithmetic sequence the 3rd term is $11$ and the 10th term is $39$. What is the sum of the first $20$ terms?",
 ["$760$", "$800$", "$820$", "$840$", "$880$"], [760, 800, 820, 840, 880], sum(3 + 4 * k for k in range(20)),
 r"Find the common difference from the two given terms, then use 'sum = number of terms × average of first and last'.",
 [r"From term 3 to term 10 is 7 steps, rising by $39 - 11 = 28$: $d = 4$.",
  r"First term: $11 - 2\cdot 4 = 3$. 20th term: $3 + 19\cdot 4 = 79$.", r"Sum $= 20 \times \dfrac{3+79}{2} = 20\times 41 = 820$."],
 "820", r"The terms are $3, 7, 11, \dots, 79$; the 3rd is 11 and the 10th is $3+36 = 39$. ✓",
 r"Dividing 28 by 8 (counting terms instead of steps between them)."))

A.append(mc(14, "Number theory: remainders",
 r"What is the remainder when $3^{2026}$ is divided by $7$?",
 ["$1$", "$2$", "$3$", "$4$", "$5$"], [1, 2, 3, 4, 5], pow(3, 2026, 7),
 r"Remainders of powers repeat. Find the cycle of $3^k \bmod 7$.",
 [r"$3^1,3^2,\dots$ leave remainders $3, 2, 6, 4, 5, 1$, then the pattern repeats every 6.",
  r"$2026 = 6\cdot 337 + 4$, so $3^{2026}$ has the same remainder as $3^4$.", r"$3^4 = 81 = 7\cdot 11 + 4$: remainder $4$."],
 "4", r"$3^6 = 729 = 7\cdot 104 + 1$, so $3^6$ leaves 1, which confirms the cycle length 6.",
 r"Using $2026 \bmod 7$ instead of $2026 \bmod 6$: the exponent is reduced by the cycle length, not by the divisor."))

A.append(mc(15, "Geometry: coordinates",
 r"Square $ABCD$ has side length $6$. Point $E$ is the midpoint of side $BC$. Segments $AE$ and $BD$ meet at $P$. What is the area of triangle $ABP$?",
 ["$4$", "$5$", "$6$", "$8$", "$9$"], [4, 5, 6, 8, 9], F(1, 2) * 6 * 2,
 r"Put the square on coordinates and intersect two lines.",
 [r"Let $A=(0,0)$, $B=(6,0)$, $C=(6,6)$, $D=(0,6)$, so $E=(6,3)$.",
  r"Line $AE$: $y = \tfrac12 x$. Line $BD$: $x + y = 6$.", r"Solving, $x + \tfrac12 x = 6$, so $x = 4$, $y = 2$: $P = (4,2)$.",
  r"Triangle $ABP$ has base $AB = 6$ and height $2$ (the $y$-value of $P$): area $= \tfrac12\cdot 6\cdot 2 = 6$."],
 "6", r"Triangles $PBE$ and $PDA$ are similar with ratio $BE:DA = 1:2$, so $P$ is $\tfrac13$ of the way from $B$ to $D$, height $\tfrac13\cdot 6 = 2$. ✓",
 r"Taking $P$ as the centre of the square (height 3, area 9). $AE$ does not pass through the centre."))

A.append(mc(16, "Number theory: divisors",
 r"How many positive divisors of $3600$ are perfect squares?",
 ["$6$", "$8$", "$9$", "$10$", "$12$"], [6, 8, 9, 10, 12],
 sum(1 for d in range(1, 3601) if 3600 % d == 0 and math.isqrt(d) ** 2 == d),
 r"Factor into primes. A divisor is a square exactly when every exponent in it is even.",
 [r"$3600 = 2^4\cdot 3^2\cdot 5^2$.", r"Exponent of 2 in a square divisor: $0, 2$ or $4$ (3 choices). Of 3: $0$ or $2$ (2 choices). Of 5: $0$ or $2$ (2 choices).",
  r"Total: $3\cdot 2\cdot 2 = 12$."],
 "12", r"Equivalently, square divisors of $3600 = 60^2$ are $k^2$ with $k \mid 60$, and 60 has 12 divisors. ✓",
 r"Counting all divisors ($5\cdot3\cdot3 = 45$) or forgetting exponent 0 (which gives the divisor 1)."))

A.append(mc(17, "Algebra: symmetric expressions",
 r"A real number $x$ satisfies $x + \dfrac1x = 3$. What is $x^3 + \dfrac1{x^3}$?",
 ["$15$", "$18$", "$21$", "$24$", "$27$"], [15, 18, 21, 24, 27], (lambda x: x**3 + 1 / x**3)((3 + 5 ** .5) / 2),
 r"Cube $x + \frac1x$ and spot $x^3 + \frac1{x^3}$ inside.",
 [r"$\left(x+\tfrac1x\right)^3 = x^3 + 3x + \tfrac3x + \tfrac1{x^3} = x^3 + \tfrac1{x^3} + 3\left(x + \tfrac1x\right)$.",
  r"So $27 = x^3 + \tfrac1{x^3} + 3\cdot 3$.", r"$x^3 + \tfrac1{x^3} = 27 - 9 = 18$."],
 "18", r"$x = \tfrac{3+\sqrt5}{2} \approx 2.618$: $x^3 \approx 17.944$ and $1/x^3 \approx 0.056$, sum $18$. ✓",
 r"Answering $3^3 = 27$: cubing a sum is not the sum of cubes."))

def paths(n, avoid):
    g = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1):
            if (i, j) in avoid: continue
            g[i][j] = 1 if i == j == 0 else (g[i - 1][j] if i else 0) + (g[i][j - 1] if j else 0)
    return g[n][n]

A.append(mc(18, "Counting: lattice paths",
 r"A path goes from $(0,0)$ to $(4,4)$ using steps of one unit right or one unit up. How many such paths do **not** pass through the point $(2,2)$?",
 ["$28$", "$32$", "$34$", "$36$", "$40$"], [28, 32, 34, 36, 40], paths(4, {(2, 2)}),
 r"Count all paths, then subtract the ones through $(2,2)$.",
 [r"Every path has 4 R steps and 4 U steps; choosing where the R's go gives $\binom84 = 70$ paths.",
  r"Through $(2,2)$: $\binom42 = 6$ ways to get there and $6$ ways to continue, so $36$ paths.", r"Paths avoiding $(2,2)$: $70 - 36 = 34$."],
 "34", r"A grid count (writing at each point the number of ways to reach it, with 0 at $(2,2)$) also ends with 34 at $(4,4)$.",
 r"Adding $6 + 6 = 12$ for the paths through $(2,2)$: the two halves combine by multiplying."))

A.append(mc(19, "Number theory: Diophantine",
 r"How many ordered pairs $(a,b)$ of positive integers satisfy $\dfrac1a + \dfrac1b = \dfrac16$?",
 ["$9$", "$10$", "$12$", "$16$", "$18$"], [9, 10, 12, 16, 18],
 sum(1 for a in range(1, 100) for b in range(1, 100) if F(1, a) + F(1, b) == F(1, 6)),
 r"Clear fractions and factor: Simon's favourite factoring trick.",
 [r"Multiply by $6ab$: $6b + 6a = ab$, so $ab - 6a - 6b = 0$.", r"Add 36 to both sides: $(a-6)(b-6) = 36$.",
  r"Both $a,b$ exceed 6 (since $\tfrac1a < \tfrac16$), so $a-6$ and $b-6$ are positive, and each positive divisor $d$ of 36 gives one pair $(6+d,\ 6+36/d)$.",
  r"$36$ has $9$ positive divisors, so there are $9$ ordered pairs."],
 "9", r"$d = 1$ gives $(7, 42)$: $\tfrac17 + \tfrac1{42} = \tfrac{6+1}{42} = \tfrac16$. ✓",
 r"Counting unordered pairs (5) when the question asks for ordered pairs."))

A.append(mc(20, "Geometry: tangents",
 r"Two circles have radii $5$ and $3$ and their centres are $10$ apart. A line touches both circles, with both circles on the same side of it. What is the distance between the two points of tangency?",
 [r"$4\sqrt5$", r"$4\sqrt6$", r"$8$", r"$2\sqrt{26}$", r"$10$"], [4 * 5 ** .5, 4 * 6 ** .5, 8, 2 * 26 ** .5, 10], (10**2 - (5 - 3)**2) ** .5,
 r"Radii to the tangent points are both perpendicular to the tangent line. Slide the tangent segment over to the smaller centre to make a right triangle.",
 [r"Join the centres $O_1O_2 = 10$. Draw the radii $5$ and $3$ to the tangent points $T_1, T_2$; both are perpendicular to $T_1T_2$.",
  r"Draw from $O_2$ a line parallel to $T_1T_2$. It meets $O_1T_1$ at a point $2$ from $O_1$ (since $5-3=2$).",
  r"This makes a right triangle with hypotenuse $10$ and one leg $2$; the other leg equals $T_1T_2$.",
  r"$T_1T_2 = \sqrt{10^2 - 2^2} = \sqrt{96} = 4\sqrt6$."],
 r"$4\sqrt6$", r"$4\sqrt6 \approx 9.80$, a bit less than the centre distance 10, as expected for a nearly parallel tangent.",
 r"Using $5+3 = 8$ instead of $5-3$: that is for the tangent that *crosses* between the circles."))

A.append(mc(21, "Counting: stars and bars",
 r"How many positive integers less than $1000$ have digits that add up to $10$?",
 ["$63$", "$64$", "$66$", "$72$", "$75$"], [63, 64, 66, 72, 75], sum(1 for k in range(1, 1000) if sum(map(int, str(k))) == 10),
 r"Write every number as three digits with leading zeros ($7 = 007$). Now count solutions of $a+b+c = 10$ with each digit $0$ to $9$.",
 [r"Without the 'at most 9' rule, $a+b+c=10$ has $\binom{12}{2} = 66$ solutions in non-negative integers (stars and bars: 10 stars, 2 bars).",
  r"Bad solutions have a digit $\ge 10$; with a sum of 10 that means one digit is exactly 10 and the others are 0. There are 3 of these.",
  r"Good solutions: $66 - 3 = 63$. None of them is $000$, so all are positive integers less than 1000."],
 "63", r"Check one slice: two-digit-or-less numbers ($a=0$) with $b+c=10$: $b$ from 1 to 9, giving 9 numbers (19, 28, …, 91). ✓",
 r"Forgetting to remove the three cases $(10,0,0)$, which are not digits, and answering 66."))

A.append(mc(22, "Algebra: Vieta's formulas",
 r"Let $r$, $s$, $t$ be the roots of $x^3 - 4x^2 + 2x - 7 = 0$. What is $(r+s)(s+t)(t+r)$?",
 ["$-1$", "$0$", "$1$", "$7$", "$15$"], [-1, 0, 1, 7, 15], 4 * 2 - 7,
 r"Since $r+s+t = 4$, each bracket is '4 minus a root'. A product like $(4-r)(4-s)(4-t)$ is the polynomial evaluated at 4.",
 [r"By Vieta, $r+s+t = 4$, so $r+s = 4-t$, $s+t = 4-r$, $t+r = 4-s$.",
  r"The polynomial factors as $p(x) = (x-r)(x-s)(x-t)$, so $(4-r)(4-s)(4-t) = p(4)$.",
  r"$p(4) = 64 - 64 + 8 - 7 = 1$."],
 "1", r"Another route: $(r+s)(s+t)(t+r) = (r+s+t)(rs+st+tr) - rst = 4\cdot 2 - 7 = 1$. ✓",
 r"Sign errors in Vieta: for $x^3 + ax^2 + bx + c$ the sum of roots is $-a$ and the product is $-c$."))

A.append(mc(23, "Geometry: circumradius",
 r"A triangle has side lengths $13$, $14$ and $15$. What is the radius of the circle that passes through all three vertices?",
 ["$7$", r"$\frac{65}{8}$", r"$\frac{33}{4}$", r"$\frac{17}{2}$", "$9$"], [7, F(65, 8), F(33, 4), F(17, 2), 9], F(13 * 14 * 15, 4 * 84),
 r"Use $R = \dfrac{abc}{4K}$, where $K$ is the area. The 13-14-15 triangle splits into a 5-12-13 and a 9-12-15 right triangle.",
 [r"Drop the altitude to the side 14. It has length 12 and splits that side into $5 + 9$ (check: $5^2+12^2 = 13^2$, $9^2+12^2=15^2$).",
  r"Area $K = \tfrac12\cdot 14\cdot 12 = 84$.", r"$R = \dfrac{13\cdot 14\cdot 15}{4\cdot 84} = \dfrac{2730}{336} = \dfrac{65}{8}$."],
 r"$\frac{65}{8}$", r"Heron: $s=21$, $K = \sqrt{21\cdot8\cdot7\cdot6} = \sqrt{7056} = 84$. ✓ And $R = 8.125$ is more than half the longest side (7.5), as it must be.",
 r"Using $R = abc/(2K)$ or confusing $R$ with the inradius $r = K/s = 4$."))

def frog(n):
    p = [F(1), F(1, 2)]
    for k in range(2, n + 1): p.append((p[-1] + p[-2]) / 2)
    return p[n]

A.append(mc(24, "Probability: recursion",
 r"A frog starts at $0$ on the number line. Every second it jumps forward either $1$ or $2$, each with probability $\tfrac12$. What is the probability that it lands exactly on $6$ at some moment?",
 [r"$\frac{21}{32}$", r"$\frac{43}{64}$", r"$\frac23$", r"$\frac{85}{128}$", r"$\frac{11}{16}$"], [F(21, 32), F(43, 64), F(2, 3), F(85, 128), F(11, 16)], frog(6),
 r"Let $p_n$ be the chance of landing on $n$. To land on $n$ the frog must land on $n-1$ and then jump 1, or land on $n-2$ and then jump 2.",
 [r"These two cases cannot both happen, so $p_n = \tfrac12 p_{n-1} + \tfrac12 p_{n-2}$.",
  r"Start: $p_0 = 1$ (it starts there) and $p_1 = \tfrac12$.",
  r"$p_2 = \tfrac34$, $p_3 = \tfrac58$, $p_4 = \tfrac{11}{16}$, $p_5 = \tfrac{21}{32}$, $p_6 = \tfrac{43}{64}$."],
 r"$\frac{43}{64}$", r"The values settle towards $\tfrac23$, because on average the frog moves $1.5$ per jump and so visits $\tfrac{1}{1.5} = \tfrac23$ of the points. $\tfrac{43}{64}\approx 0.672$ fits.",
 r"Adding the two cases without the factor $\tfrac12$ for the final jump, or thinking the cases overlap."))

A.append(mc(25, "Number theory: difference of squares",
 r"How many of the integers $1, 2, 3, \dots, 1000$ can be written as $a^2 - b^2$ for some non-negative integers $a$ and $b$?",
 ["$500$", "$667$", "$700$", "$725$", "$750$"], [500, 667, 700, 725, 750],
 len({a * a - b * b for a in range(0, 600) for b in range(0, a + 1) if 1 <= a * a - b * b <= 1000}),
 r"$a^2 - b^2 = (a-b)(a+b)$, and the two factors $a-b$ and $a+b$ always have the same parity (both odd or both even).",
 [r"Odd numbers work: $2k+1 = (k+1)^2 - k^2$.", r"Multiples of 4 work: $4k = (k+1)^2 - (k-1)^2$.",
  r"Numbers that are $2 \bmod 4$ never work: if both factors are odd the product is odd; if both are even the product is a multiple of 4.",
  r"From 1 to 1000 there are $250$ numbers that are $2 \bmod 4$ (2, 6, …, 998), so $1000 - 250 = 750$ numbers work."],
 "750", r"Small check: $1 = 1-0$, $3 = 4-1$, $4 = 4-0$, $5 = 9-4$, but 2 and 6 cannot be made. ✓",
 r"Thinking every even number fails, which gives 500. Multiples of 4 do work."))

# ---------------------------------------------------------------- AMC 12 Mock 1 (problems 16 to 25)
B = []

def seq(n):
    a = F(2)
    for _ in range(n - 1): a = 1 / (1 - a)
    return a

B.append(mc(16, "Sequences: periodic",
 r"A sequence has $a_1 = 2$ and $a_{n+1} = \dfrac{1}{1-a_n}$ for $n \ge 1$. What is $a_{2026}$?",
 ["$-1$", r"$\frac12$", "$1$", "$2$", "$3$"], [-1, F(1, 2), 1, 2, 3], seq(2026),
 r"Compute a few terms: the sequence comes back to where it started.",
 [r"$a_2 = \tfrac{1}{1-2} = -1$, $a_3 = \tfrac{1}{1-(-1)} = \tfrac12$, $a_4 = \tfrac{1}{1-\frac12} = 2$.",
  r"So the terms repeat with period 3: $2, -1, \tfrac12, 2, -1, \tfrac12, \dots$",
  r"$2026 = 3\cdot 675 + 1$, so $a_{2026} = a_1 = 2$."],
 "2", r"Indices $1, 4, 7, \dots$ all give 2, and these are exactly the indices leaving remainder 1 on division by 3; 2026 is one of them.",
 r"Off-by-one: matching $2026 \bmod 3 = 1$ with the wrong term."))

B.append(mc(17, "Complex numbers",
 r"A complex number $z$ satisfies $z + |z| = 3 + 4i$. What is $|z|$?",
 ["$4$", r"$\frac{25}{6}$", r"$\frac{13}{3}$", r"$\frac92$", "$5$"], [4, F(25, 6), F(13, 3), F(9, 2), 5], F(25, 6),
 r"$|z|$ is a real number, so the imaginary part of $z$ must be all of $4i$.",
 [r"Write $z = a + 4i$ with $a$ real. Then $a + \sqrt{a^2+16} = 3$.", r"So $\sqrt{a^2+16} = 3 - a$. Squaring: $a^2 + 16 = 9 - 6a + a^2$, so $a = -\tfrac76$.",
  r"$|z| = 3 - a = 3 + \tfrac76 = \tfrac{25}{6}$."],
 r"$\frac{25}{6}$", r"$\sqrt{(7/6)^2 + 16} = \sqrt{49/36 + 576/36} = \sqrt{625/36} = 25/6$, and $-\tfrac76 + \tfrac{25}6 = 3$. ✓",
 r"Answering $|3+4i| = 5$: the modulus of $z + |z|$ is not the modulus of $z$."))

B.append(mc(18, "Functional equations",
 r"A function $f$ satisfies $f(x) + 2f\!\left(\tfrac1x\right) = 3x$ for every non-zero real $x$. What is $f(2)$?",
 ["$-1$", "$0$", "$1$", "$2$", "$3$"], [-1, 0, 1, 2, 3], (lambda x: 2 / x - x)(2),
 r"Put in $x = 2$ and $x = \tfrac12$. You get two equations in the two unknowns $f(2)$ and $f(\tfrac12)$.",
 [r"$x = 2$: $f(2) + 2f(\tfrac12) = 6$.", r"$x = \tfrac12$: $f(\tfrac12) + 2f(2) = \tfrac32$.",
  r"Double the second and subtract the first: $4f(2) - f(2) = 3 - 6$, so $3f(2) = -3$ and $f(2) = -1$."],
 "-1", r"In general $f(x) = \tfrac2x - x$ works: $f(x) + 2f(\tfrac1x) = \tfrac2x - x + 2(2x - \tfrac1x) = 3x$. ✓ And $f(2) = 1 - 2 = -1$.",
 r"Plugging in only $x=2$ and treating $f(\tfrac12)$ as if it were $\tfrac12 f(2)$."))

B.append(mc(19, "Trigonometry: sums",
 r"What is $\sin^2 1^\circ + \sin^2 2^\circ + \sin^2 3^\circ + \cdots + \sin^2 89^\circ$?",
 ["$42$", "$43$", r"$\frac{87}{2}$", "$44$", r"$\frac{89}{2}$"], [42, 43, F(87, 2), 44, F(89, 2)], sum(math.sin(math.radians(k)) ** 2 for k in range(1, 90)),
 r"Pair $k^\circ$ with $(90-k)^\circ$: $\sin(90^\circ - k) = \cos k$, and $\sin^2 + \cos^2 = 1$.",
 [r"Pairs $(1,89), (2,88), \dots, (44,46)$: 44 pairs, each adding to $\sin^2 k + \cos^2 k = 1$.",
  r"The middle term is $\sin^2 45^\circ = \tfrac12$.", r"Total: $44 + \tfrac12 = \tfrac{89}{2}$."],
 r"$\frac{89}{2}$", r"There are 89 terms averaging $\tfrac12$ (the graph of $\sin^2$ is symmetric about $45^\circ$), so the sum is $\tfrac{89}2$. ✓",
 r"Counting 45 pairs and forgetting that $45^\circ$ has no partner."))

def no_consec(n):
    return sum(1 for m in range(1 << n) if not (m & (m >> 1)))

B.append(mc(20, "Counting: recursion",
 r"How many subsets of $\{1, 2, 3, \dots, 10\}$, including the empty set, contain no two consecutive integers?",
 ["$89$", "$123$", "$144$", "$233$", "$512$"], [89, 123, 144, 233, 512], no_consec(10),
 r"Let $S_n$ count good subsets of $\{1,\dots,n\}$. Split by whether $n$ is in the subset.",
 [r"If $n$ is not used, the rest is any good subset of $\{1,\dots,n-1\}$: $S_{n-1}$ ways.",
  r"If $n$ is used, then $n-1$ is not, and the rest is a good subset of $\{1,\dots,n-2\}$: $S_{n-2}$ ways.",
  r"So $S_n = S_{n-1} + S_{n-2}$ with $S_1 = 2$ ($\varnothing$, $\{1\}$) and $S_2 = 3$.",
  r"$S_3 = 5, S_4 = 8, S_5 = 13, S_6 = 21, S_7 = 34, S_8 = 55, S_9 = 89, S_{10} = 144$."],
 "144", r"$S_3 = 5$: $\varnothing, \{1\}, \{2\}, \{3\}, \{1,3\}$. ✓",
 r"Stopping one step early (89) by starting the Fibonacci numbers at the wrong place."))

def count_sin():
    xs = [i / 10000 for i in range(-100000, 100001)]
    f = lambda x: math.sin(x) - x / 10
    roots = 1  # x = 0 exactly
    for a, b in zip(xs, xs[1:]):
        if a == 0 or b == 0: continue
        if f(a) * f(b) < 0: roots += 1
    return roots

B.append(mc(21, "Functions: graphs",
 r"How many real numbers $x$ satisfy $\sin x = \dfrac{x}{10}$?",
 ["$3$", "$4$", "$5$", "$6$", "$7$"], [3, 4, 5, 6, 7], count_sin(),
 r"Sketch $y = \sin x$ and the line $y = x/10$. Solutions need $|x/10| \le 1$, so $-10 \le x \le 10$. Both sides are odd functions, so count $x > 0$ and double, then add $x=0$.",
 [r"$x = 0$ is a solution.",
  r"On $(0, \pi]$: the sine curve starts above the line (its slope at 0 is $1 > \tfrac1{10}$) and drops to 0 at $\pi$, where the line is positive. One crossing.",
  r"On $(\pi, 2\pi)$: $\sin x < 0 < x/10$. No crossing.",
  r"On $[2\pi, 3\pi]$: the sine arch rises to $1$ at $x = 2.5\pi \approx 7.85$, where the line is only $0.785$, and both ends of the arch are 0, below the line. So the arch crosses the line twice.",
  r"From $3\pi \approx 9.42$ to $10$: $\sin x < 0$. No crossing. So 3 positive solutions, 3 negative ones and $x=0$: $7$ in all."],
 "7", r"The arch near $2.5\pi$ peaks at 1, above the line's 0.785, so it really does reach the line; a peak below the line would give 0 crossings there.",
 r"Forgetting the solution $x=0$, or forgetting the negative side (both give an even number)."))

B.append(mc(22, "Probability: continuous",
 r"Two numbers $x$ and $y$ are chosen independently and uniformly at random from the interval $[0, 2]$. What is the probability that $xy < 1$?",
 [r"$\frac14$", r"$\frac{1+\ln 2}{4}$", r"$\frac{1+2\ln 2}{4}$", r"$\frac12$", r"$\frac{2+\ln 2}{4}$"],
 [0.25, (1 + math.log(2)) / 4, (1 + 2 * math.log(2)) / 4, 0.5, (2 + math.log(2)) / 4], (1 + math.log(4)) / 4,
 r"The pair $(x,y)$ is a random point in a $2\times 2$ square of area 4. Find the area under the curve $y = 1/x$ inside the square.",
 [r"For $0 \le x \le \tfrac12$, $1/x \ge 2$, so the whole column of height 2 counts: area $\tfrac12\cdot 2 = 1$.",
  r"For $\tfrac12 \le x \le 2$, the good part has height $1/x$: area $\int_{1/2}^{2} \tfrac{1}{x}\,dx = \ln 2 - \ln\tfrac12 = 2\ln 2$.",
  r"Good area $= 1 + 2\ln 2$; probability $= \dfrac{1 + 2\ln 2}{4}$."],
 r"$\frac{1+2\ln2}{4}$", r"$\approx 0.597$. Sanity: the point $(1,1)$ is on the curve, and more than half the square lies below it, so a value a bit above $\tfrac12$ is right.",
 r"Integrating $1/x$ from 0 (it diverges) instead of capping the height at 2."))

B.append(mc(23, "Solid geometry",
 r"A regular tetrahedron has edge length $6$. What is the radius of the sphere that touches all four of its faces?",
 [r"$\frac{\sqrt6}{4}$", r"$\frac{\sqrt6}{2}$", r"$\sqrt3$", r"$\frac32$", r"$\sqrt2$"], [6 ** .5 / 4, 6 ** .5 / 2, 3 ** .5, 1.5, 2 ** .5], 6 / (2 * 6 ** .5),
 r"Split the tetrahedron into 4 small pyramids from the centre of the sphere, one on each face. Each has height $r$, so $V = 4\cdot\tfrac13 A r$, where $A$ is a face's area. Also $V = \tfrac13 A h$, so $r = h/4$.",
 [r"Face area $A = \tfrac{\sqrt3}{4}\cdot 36 = 9\sqrt3$.",
  r"Height of the tetrahedron: the foot of the height is the face's centre, at distance $\tfrac{6}{\sqrt3} = 2\sqrt3$ from a vertex, so $h = \sqrt{6^2 - (2\sqrt3)^2} = \sqrt{24} = 2\sqrt6$.",
  r"$r = \tfrac{h}{4} = \tfrac{2\sqrt6}{4} = \tfrac{\sqrt6}{2}$."],
 r"$\frac{\sqrt6}{2}$", r"Known formula: inradius $= \dfrac{a}{2\sqrt6} = \dfrac{6}{2\sqrt6} = \dfrac{\sqrt6}{2} \approx 1.22$. ✓",
 r"Taking $r = h/3$ (a triangle fact: the centroid is 1/3 of the way up). In a tetrahedron it is 1/4."))

B.append(mc(24, "Polynomials",
 r"A polynomial $P$ of degree $3$ has $P(1) = 1$, $P(2) = 2$, $P(3) = 3$ and $P(4) = 10$. What is $P(5)$?",
 ["$29$", "$30$", "$31$", "$33$", "$35$"], [29, 30, 31, 33, 35], 5 + (5 - 1) * (5 - 2) * (5 - 3),
 r"$P(x) - x$ is zero at $1, 2, 3$, so it is a multiple of $(x-1)(x-2)(x-3)$.",
 [r"Since $P(x) - x$ has degree 3 and roots $1, 2, 3$: $P(x) - x = k(x-1)(x-2)(x-3)$ for a constant $k$.",
  r"$x = 4$: $10 - 4 = k\cdot 3\cdot 2\cdot 1$, so $k = 1$.", r"$P(5) = 5 + 4\cdot 3\cdot 2 = 29$."],
 "29", r"$P(x) = x + (x-1)(x-2)(x-3)$ gives $P(4) = 4 + 6 = 10$. ✓",
 r"Guessing the pattern continues ($P(5) = 5$) or fitting a quadratic: four points fix a cubic, not a line."))

B.append(mc(25, "Number theory: sums of two squares",
 r"How many ordered pairs $(x, y)$ of integers satisfy $x^2 + y^2 = 8125$?",
 ["$24$", "$32$", "$36$", "$40$", "$48$"], [24, 32, 36, 40, 48],
 sum(1 for x in range(-91, 92) for y in range(-91, 92) if x * x + y * y == 8125),
 r"$8125 = 5^4 \cdot 13$, and both 5 and 13 are sums of two squares ($5 = 1^2+2^2$, $13 = 2^2+3^2$). Use the rule: the number of integer pairs with $x^2+y^2 = n$ is $4(d_1 - d_3)$, where $d_1$ and $d_3$ count divisors of $n$ that are $1$ and $3 \bmod 4$.",
 [r"Every prime factor of $8125$ (5 and 13) is $1 \bmod 4$, so every divisor is $1 \bmod 4$: $d_3 = 0$.",
  r"Number of divisors: $(4+1)(1+1) = 10$, so $d_1 = 10$.", r"Count $= 4\cdot 10 = 40$."],
 "40", r"Concretely the non-negative solutions with $x > y$ include $(90, 5)$, $(86, 27)$, $(75, 50)$, $(85,30)$, $(69, 58)$: $90^2 + 5^2 = 8100 + 25 = 8125$. ✓ Each such pair gives 8 signed, ordered pairs.",
 r"Counting only positive solutions, or forgetting that $(x,y)$ and $(y,x)$ are different ordered pairs."))

amc10 = {
 "id": "amc10-mock-1", "competition": "amc10", "title": "AMC 10 Mock 1",
 "description": "25 original multiple-choice problems in 75 minutes, from quick arithmetic to number theory and counting. Fifteen of them also appear on AMC 12 Mock 1, as on the real contests.",
 "minutes": 75,
 "instructions": ["25 questions, five choices each, 75 minutes.", "6 points for a correct answer, 1.5 for a blank, 0 for a wrong answer (maximum 150).",
                  "Guess only when you can rule out at least two choices: a blank is worth more than a random guess.", "No calculator. Scrap paper, pencil, ruler and compass are allowed."],
 "scoring": {"mode": "per_item", "correct": 6, "blank": 1.5, "wrong": 0},
 "problems": A,
}
shared = renumber(A[10:], 1)
amc12 = {
 "id": "amc12-mock-1", "competition": "amc12", "title": "AMC 12 Mock 1",
 "description": "25 original multiple-choice problems in 75 minutes. Problems 1 to 15 also appear on AMC 10 Mock 1; problems 16 to 25 add complex numbers, trigonometry, calculus-free probability with logarithms and solid geometry.",
 "minutes": 75,
 "instructions": amc10["instructions"],
 "scoring": amc10["scoring"],
 "problems": shared + B,
}
assert [p["n"] for p in amc12["problems"]] == list(range(1, 26)) and [p["n"] for p in amc10["problems"]] == list(range(1, 26))
save("content/mocks/amc/amc10-mock-1.json", amc10)
save("content/mocks/amc/amc12-mock-1.json", amc12)
