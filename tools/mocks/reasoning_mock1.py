"""Genius Academy Reasoning Olympiad Mock 1: 30 original puzzles, answers checked by brute force."""
import itertools, datetime
from fractions import Fraction as F
from collections import deque
from common import mc, save

P = []
def add(*a): P.append(mc(len(P) + 1, *a))
def N(xs): return [f"${x}$" for x in xs], list(xs)
def T(xs): return list(xs), list(range(len(xs)))

c, v = N([42, 44, 48, 50, 56])
add("Sequences", r"What comes next: $2, 6, 12, 20, 30, \ldots$?", c, v, 6 * 7,
 r"Look at the gaps, or at how each term factors.",
 [r"Gaps: $4, 6, 8, 10$, so the next gap is $12$ and the next term $42$.", r"Equivalently the terms are $1\cdot2, 2\cdot3, 3\cdot4, 4\cdot5, 5\cdot6$, so next is $6\cdot7 = 42$."],
 "42", r"Both views give 42. ✓", r"Repeating the last gap (10) to get 40.")

c, v = N([13, 16, 18, 20, 21])
add("Sequences", r"What comes next: $1, 1, 2, 3, 5, 8, 13, \ldots$?", c, v, 8 + 13,
 r"Each term is the sum of the two before it.", [r"$8 + 13 = 21$."], "21", r"$5 + 8 = 13$ fits the rule too. ✓", r"Adding the last gap ($5$) to get $18$.")

c, v = T(["R", "S", "T", "U", "V"])
add("Letter patterns", r"What comes next: A, C, F, J, O, $\ldots$?", c, v, "RSTUV".index(chr(ord("O") + 6)),
 r"Turn letters into positions in the alphabet.",
 [r"A, C, F, J, O are positions $1, 3, 6, 10, 15$.", r"The gaps are $2, 3, 4, 5$, so the next gap is $6$: position $21$.", r"Letter 21 is U."],
 "U", r"Positions are the triangular numbers, and the next one is $21$. ✓", r"Repeating the gap of 5 and answering T.")

c, v = T(["Monday", "Thursday", "Friday", "Saturday", "Sunday"])
add("Calendar reasoning", r"Today is Wednesday. What day of the week will it be $100$ days from now?", c, v,
 ["Monday", "Thursday", "Friday", "Saturday", "Sunday"].index(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][(2 + 100) % 7]),
 r"Every 7 days the weekday comes back, so only the remainder matters.",
 [r"$100 = 7 \cdot 14 + 2$.", r"After 98 days it is Wednesday again; 2 more days gives Friday."],
 "Friday", r"7 days from now is Wednesday, so 100 days is $100 \bmod 7 = 2$ days past Wednesday. ✓", r"Counting today as day 1 and landing on Thursday.")

c, v = T(["2", "3", "5", "11", "9"])
add("Odd one out", r"Which number does not belong: $2, 3, 5, 9, 11$?", c, v, c.index("9"),
 r"Ask what property all but one share.",
 [r"$2, 3, 5, 11$ are primes.", r"$9 = 3 \times 3$ is not prime, so 9 is the odd one out."],
 "9", r"No other single number breaks a simple common rule. ✓", r"Choosing 2 because it is even: 9 is odd too, so 'odd numbers' is not a rule all the others share.")

c, v = T(["All bloops are lazzies.", "All lazzies are bloops.", "No bloop is a lazzie.", "Some razzies are not bloops.", "None of these must be true."])
add("Logic: syllogisms", r"All bloops are razzies, and all razzies are lazzies. Which statement must be true?", c, v, 0,
 r"Draw the groups as circles inside circles.",
 [r"The bloop circle is inside the razzie circle, which is inside the lazzie circle.", r"So every bloop is inside the lazzie circle: all bloops are lazzies."],
 "All bloops are lazzies.", r"The other statements can fail: for example, if bloops, razzies and lazzies are the same group, choice D is false. ✓",
 r"Reversing the statement: 'all lazzies are bloops' does not follow.")

c, v = N([28, 32, 36, 48, 56])
add("Counting: handshakes", r"Eight people meet and every pair shakes hands exactly once. How many handshakes are there?", c, v,
 len(list(itertools.combinations(range(8), 2))),
 r"Each handshake is a pair of people.",
 [r"Each person shakes $7$ hands: $8 \cdot 7 = 56$ counts.", r"Each handshake was counted twice, so $56 / 2 = 28$."],
 "28", r"$\binom82 = 28$. ✓", r"Forgetting to halve and answering 56.")

c, v = T(["Tom", "Ann", "Bob", "Cat", "It cannot be decided."])
add("Ordering", r"Tom is older than Ann. Ann is older than Bob. Bob is older than Cat. Who is the youngest?", c, v, 3,
 r"Put them on a line from oldest to youngest.", [r"Tom > Ann > Bob > Cat.", r"Cat is the youngest."],
 "Cat", r"Every statement is used and none conflict. ✓", r"Answering Bob by stopping one step early.")

c, v = N([1, 2, 3, 4, 8])
add("Weighing puzzles", r"Nine coins look the same, but one is heavier. Using a balance scale with no weights, what is the least number of weighings that always finds the heavy coin?", c, v, 2,
 r"Each weighing has three outcomes (left heavy, right heavy, balance), so it can split the coins into three groups.",
 [r"Weigh 3 against 3. If one side is heavier, the coin is among those 3; if they balance, it is among the other 3.", r"Now weigh 1 against 1 from that group of 3: the heavier side, or the third coin if they balance.", r"One weighing cannot do it: it only has 3 outcomes for 9 possibilities."],
 "2", r"In general $k$ weighings handle up to $3^k$ coins, and $3^2 = 9$. ✓", r"Halving each time (4 against 4) and needing 3 weighings.")

def kk():
    sols = []
    for a, b in itertools.product([True, False], repeat=2):  # True = knight
        sa = (not b); sb = (a == b)
        if (sa == a) and (sb == b): sols.append((a, b))
    assert len(sols) == 1; return sols[0]
c, v = T(["Both are knights.", "Both are knaves.", "A is a knight and B is a knave.", "A is a knave and B is a knight.", "It cannot be decided."])
add("Logic: knights and knaves", r"On an island, knights always tell the truth and knaves always lie. A says: 'B is a knave.' B says: 'A and I are the same type.' What are A and B?", c, v,
 {(True, True): 0, (False, False): 1, (True, False): 2, (False, True): 3}[kk()],
 r"Test each of the four possibilities against both statements.",
 [r"If B were a knight, A and B would be the same type, so A is a knight; but then A's claim 'B is a knave' would be true, a contradiction.", r"So B is a knave, and B's claim is false: A and B are different types, so A is a knight.", r"Check A: a knight saying 'B is a knave' is true. ✓"],
 "A is a knight and B is a knave.", r"All four cases checked by computer: only this one is consistent. ✓", r"Trusting B's statement at face value.")

c, v = N([14, 15, 17, 19, 21])
add("Dice", r"Three standard dice (opposite faces add to $7$) are stacked in a tower on a table. The top face shows $2$. What is the total of the five faces that cannot be seen (the faces touching each other and the table)?", c, v, (7 - 2) + 7 + 7,
 r"Use the opposite-faces rule on each die.",
 [r"Top die: its bottom face is opposite the $2$, so it is $5$.", r"Middle die: its top and bottom are opposite faces, adding to $7$.", r"Bottom die: same, $7$.", r"Total: $5 + 7 + 7 = 19$."],
 "19", r"Three dice total $3 \times 21 = 63$ on all faces; this counts only five hidden faces. ✓", r"Forgetting that the top die's bottom face is hidden too.")

def river():
    # state: (farmer, wolf, goat, cabbage) bank 0/1
    start, goal = (0, 0, 0, 0), (1, 1, 1, 1)
    def safe(s):
        f, w, g, c = s
        return not ((w == g != f) or (g == c != f))
    dist = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        for item in [None, 1, 2, 3]:
            if item is not None and s[item] != s[0]: continue
            t = list(s); t[0] ^= 1
            if item is not None: t[item] ^= 1
            t = tuple(t)
            if safe(t) and t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return dist[goal]
c, v = N([5, 6, 7, 9, 11])
add("River crossing", r"A farmer must take a wolf, a goat and a cabbage across a river. The boat holds the farmer and at most one of them. The wolf cannot be left alone with the goat, nor the goat alone with the cabbage. What is the least number of one-way crossings needed?", c, v, river(),
 r"The goat is the problem: it clashes with both others, so it must sometimes come back.",
 [r"1: take the goat over. 2: return alone.", r"3: take the wolf over. 4: bring the goat back.", r"5: take the cabbage over. 6: return alone.", r"7: take the goat over."],
 "7", r"A computer search of all safe states confirms 7 is the minimum. ✓", r"Assuming nothing ever comes back, which gives 5 crossings and leaves the goat with the wolf or the cabbage.")

c, v = N([30, 31, 33, 40, 41])
add("Matchstick patterns", r"A row of $1$ square needs $4$ matchsticks, a row of $2$ joined squares needs $7$, and a row of $3$ needs $10$. How many matchsticks does a row of $10$ joined squares need?", c, v, 3 * 10 + 1,
 r"Each new square shares one side with the last one.", [r"Each extra square adds $3$ sticks.", r"$4 + 3 \cdot 9 = 31$, or $3n + 1$ with $n = 10$."],
 "31", r"$3 \cdot 3 + 1 = 10$ matches the given row of 3. ✓", r"Using $4 \times 10 = 40$, counting shared sides twice.")

c, v = N([64, 128, 140, 196, 204])
add("Counting squares", r"How many squares of any size (from $1 \times 1$ up to $8 \times 8$) can be found on a chessboard?", c, v, sum((9 - k) ** 2 for k in range(1, 9)),
 r"Count by size: a $k \times k$ square can start in $9 - k$ places across and $9 - k$ down.",
 [r"$1\times1$: $8^2 = 64$. $2\times2$: $7^2 = 49$. And so on down to $8\times8$: $1^2 = 1$.", r"Total: $1 + 4 + 9 + \cdots + 64 = 204$."],
 "204", r"Formula $\tfrac{8 \cdot 9 \cdot 17}{6} = 204$. ✓", r"Counting only the 64 small squares.")

def triangles(n):
    up = sum((n - k + 1) * (n - k + 2) // 2 for k in range(1, n + 1))
    down = sum((n - 2 * k + 1) * (n - 2 * k + 2) // 2 for k in range(1, n // 2 + 1))
    return up + down
assert triangles(1) == 1 and triangles(2) == 5
c, v = N([9, 10, 12, 13, 16])
add("Counting shapes", r"An equilateral triangle with side $3$ is divided into $9$ small equilateral triangles of side $1$ by lines parallel to its sides. How many triangles of any size are there in the figure?", c, v, triangles(3),
 r"Count by size, and remember the upside-down ones.",
 [r"Side 1: $9$ small triangles (6 pointing up, 3 pointing down).", r"Side 2: $3$ (all pointing up).", r"Side 3: $1$ (the whole).", r"Total: $9 + 3 + 1 = 13$."],
 "13", r"Formula count of up and down triangles gives $10 + 3 = 13$. ✓", r"Missing the 3 upside-down small triangles and answering 10.")

def statements():
    good = []
    for truth in itertools.product([True, False], repeat=5):
        false = truth.count(False)
        if all(truth[k] == (false == k + 1) for k in range(5)): good.append(truth)
    assert len(good) == 1; return good[0].index(True)
c, v = T(["Statement 1", "Statement 2", "Statement 3", "Statement 4", "Statement 5"])
add("Logic: self-reference", r"A list has five statements. Statement $k$ says: 'Exactly $k$ of these five statements are false.' Which statement is true?", c, v, statements(),
 r"The statements contradict each other, so at most one can be true.",
 [r"Two statements give different counts, so at most one is true, and at least $4$ are false.", r"If none were true, all $5$ would be false, which makes statement 5 true: a contradiction.", r"So exactly one is true and exactly $4$ are false: statement 4 is the true one."],
 "Statement 4", r"Statement 4 true, the other four false: four are false, as it says. ✓", r"Choosing statement 5 without checking that it then becomes false.")

def max_f13():
    best = 0
    for y in range(2001, 2029):
        best = max(best, sum(datetime.date(y, m, 13).weekday() == 4 for m in range(1, 13)))
    return best
c, v = N([1, 2, 3, 4, 5])
add("Calendar reasoning", r"What is the greatest number of Friday-the-13ths that can occur in one calendar year?", c, v, max_f13(),
 r"The 13ths of the months fall on weekdays fixed by how many days each month moves them on.",
 [r"From one 13th to the next the weekday moves by the month's length mod 7: January to February $+3$, February to March $+0$ (or $+1$ in a leap year), and so on.",
  r"In a common year the 13ths of February, March and November fall on the same weekday, and no weekday is shared by four months.",
  r"So the most is $3$ (for example, 2026 has Friday-the-13ths in February, March and November)."],
 "3", r"Checked by computer over all 28 years of a full calendar cycle. ✓", r"Assuming one per month on average gives about 2 and stopping there.")

c, v = N([2, 3, 10, 11, 12])
add("Pigeonhole", r"A drawer holds $10$ black and $10$ white socks, all mixed up. In the dark, how many socks must you take to be sure of a black pair?", c, v, 10 + 2,
 r"Think of the unluckiest draw.", [r"You could take all $10$ white socks first.", r"Then you need $2$ more, which must be black: $12$."],
 "12", r"With 11 socks you might have 10 white and only 1 black. ✓", r"Answering 3, which guarantees a pair of some colour, not a black pair.")

c, v = N([35, 36, 37, 38, 50])
add("Sequences", r"What comes next: $2, 5, 10, 17, 26, \ldots$?", c, v, 6 ** 2 + 1,
 r"Compare each term with the square numbers.", [r"The terms are $1^2+1, 2^2+1, 3^2+1, 4^2+1, 5^2+1$.", r"Next: $6^2 + 1 = 37$."],
 "37", r"Gaps $3, 5, 7, 9$ continue with $11$: $26 + 11 = 37$. ✓", r"Using the gap of 9 again to get 35.")

c, v = N([26, 27, 28, 30, 35])
add("Codes", r"In a code, each letter is replaced by its position in the alphabet and the numbers are added, so CAT $= 3 + 1 + 20 = 24$. What is DOG?", c, v, sum(ord(ch) - 64 for ch in "DOG"),
 r"Apply the same rule letter by letter.", [r"D $= 4$, O $= 15$, G $= 7$.", r"$4 + 15 + 7 = 26$."],
 "26", r"CAT by the same rule gives 24, matching the example. ✓", r"Miscounting O as 14 or 16.")

c, v = N([10, 12, 13, 15, 37])
add("Ages", r"A father and son have ages adding up to $50$. Five years ago the father was four times as old as the son. How old is the son now?", c, v,
 next(s for s in range(1, 50) if 50 - s - 5 == 4 * (s - 5)),
 r"Let the son be $s$; the father is $50 - s$.",
 [r"Five years ago: $50 - s - 5 = 4(s - 5)$.", r"$45 - s = 4s - 20$, so $5s = 65$ and $s = 13$."],
 "13", r"Now 13 and 37. Five years ago 8 and 32, and $32 = 4 \times 8$. ✓", r"Writing $50 - 5 = 4s$, forgetting that both ages go back 5 years.")

c, v = N([15, 16, 31, 32, 64])
add("Tournaments", r"$16$ teams play a knockout tournament: the loser of each match is out, and there are no draws. How many matches are played to find the champion?", c, v, 16 - 1,
 r"Count losers instead of rounds.", [r"Each match knocks out exactly one team.", r"All teams except the champion are knocked out: $15$ matches."],
 "15", r"By rounds: $8 + 4 + 2 + 1 = 15$. ✓", r"Answering 16 or counting 4 rounds.")

c, v = N([300, 342, 351, 402, 450])
add("Counting digits", r"How many digits are printed when the pages of a book are numbered from $1$ to $150$?", c, v, sum(len(str(k)) for k in range(1, 151)),
 r"Group the page numbers by how many digits they have.",
 [r"Pages 1 to 9: $9$ digits.", r"Pages 10 to 99: $90 \times 2 = 180$.", r"Pages 100 to 150: $51 \times 3 = 153$.", r"Total: $9 + 180 + 153 = 342$."],
 "342", r"Average about $2.3$ digits a page over 150 pages. ✓", r"Counting 50 three-digit pages instead of 51.")

c, v = N([15, 30, 48, 54, 56])
add("Number grids", r"In each row the third number follows the same rule: row 1 is $2, 3, 6$; row 2 is $4, 5, 20$; row 3 is $7, 8, ?$. What is the missing number?", c, v, 7 * 8,
 r"Find one rule that works for both complete rows.", [r"$2 \times 3 = 6$ and $4 \times 5 = 20$: the third number is the product.", r"$7 \times 8 = 56$."],
 "56", r"A sum rule fails on row 1 ($2 + 3 = 5 \ne 6$). ✓", r"Adding to get 15.")

def lineup():
    sols = []
    for p in itertools.permutations("ABCDE"):
        i = p.index
        if p[0] != "C" or i("B") != i("A") + 1 or abs(i("D") - i("C")) == 1: continue
        if abs(i("E") - i("B")) == 1 or p[4] in "DE": continue
        sols.append("".join(p))
    assert sols == ["CEDAB"], sols
    return sols[0]
c, v = T(["A", "B", "C", "D", "E"])
add("Arrangements", r"Five friends A, B, C, D, E stand in a line. C is at the left end. B stands immediately to the right of A. D is not next to C. E is not next to B. Neither D nor E is at the right end. Who stands in the middle?", c, v,
 "ABCDE".index(lineup()[2]),
 r"Start from the fixed person, then ask who can stand at the right end.",
 [r"Position 1 is C. Neither D nor E can be at the right end, and C is at the left, so A or B is at the right end.",
  r"B is right after A, so A cannot be last: B is in position 5 and A in position 4.",
  r"E is not next to B, so E is not in position 4 (that is A anyway) and must be in 2 or 3. D is not next to C, so D is not in position 2.",
  r"So E is in position 2 and D in position 3: C, E, D, A, B. The middle person is D."],
 "D", r"Every clue holds for C, E, D, A, B, and a computer search finds no other line-up. ✓", r"Placing the A–B pair first in positions 2 and 3 without using the 'right end' clue, which leads to dead ends.")

def jugs(a, b, target):
    start = (0, 0); dist = {start: 0}; q = deque([start])
    while q:
        x, y = q.popleft()
        if target in (x, y): return dist[(x, y)]
        nxt = [(a, y), (x, b), (0, y), (x, 0)]
        t = min(x, b - y); nxt.append((x - t, y + t))
        t = min(y, a - x); nxt.append((x + t, y - t))
        for s2 in nxt:
            if s2 not in dist: dist[s2] = dist[(x, y)] + 1; q.append(s2)
c, v = N([6, 7, 8, 9, 10])
add("Measuring puzzles", r"You have a $3$-litre jug and a $5$-litre jug and a tap. Filling a jug, emptying a jug, or pouring from one jug into the other until one is empty or the other is full each counts as one step. What is the least number of steps to get exactly $4$ litres in a jug?", c, v, jugs(3, 5, 4),
 r"Use the 3-litre jug to cut the 5-litre jug down in pieces.",
 [r"1: fill the 5. 2: pour into the 3 (now 2 left in the 5).", r"3: empty the 3. 4: pour the 2 litres into the 3.", r"5: fill the 5. 6: pour into the 3 until full (1 more litre fits), leaving $4$ in the 5."],
 "6", r"A computer search of all jug states confirms 6 is the minimum. ✓", r"Starting by filling the 3-litre jug: that route also works but takes 8 steps.")

c, v = N([3, 5, 8, 10, 13])
add("Sets and overlaps", r"In a class of $30$ students, $18$ play football, $15$ play basketball and $5$ play neither. How many play both?", c, v, 18 + 15 - (30 - 5),
 r"Players of at least one sport $=$ football $+$ basketball $-$ both.",
 [r"Students who play at least one: $30 - 5 = 25$.", r"$18 + 15 - \text{both} = 25$, so both $= 8$."],
 "8", r"Football only 10, basketball only 7, both 8, neither 5: $10 + 7 + 8 + 5 = 30$. ✓", r"Forgetting the 5 who play neither and answering 3.")

def boys():
    fam = [f for f in itertools.product("BG", repeat=2) if "B" in f]
    return F(sum(f == ("B", "B") for f in fam), len(fam))
c = [r"$\tfrac14$", r"$\tfrac13$", r"$\tfrac12$", r"$\tfrac23$", r"$\tfrac34$"]; v = [F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4)]
add("Probability puzzles", r"A family has two children, and you are told that at least one of them is a boy. Assuming boys and girls are equally likely and independent, what is the probability that both are boys?", c, v, boys(),
 r"List the equally likely families and cross out the ones the information rules out.",
 [r"Families: BB, BG, GB, GG, each with probability $\tfrac14$.", r"'At least one boy' rules out GG, leaving BB, BG, GB.", r"Only BB has two boys: probability $\tfrac13$."],
 r"$\tfrac13$", r"Computer enumeration gives $\tfrac13$. ✓", r"Answering $\tfrac12$ by thinking only about 'the other child', which treats BG and GB as one case.")

def monty():
    win = total = 0
    for car in range(3):
        for pick in range(3):
            opens = [d for d in range(3) if d != car and d != pick]
            for o in opens:
                w = 1 / len(opens)
                switch = next(d for d in range(3) if d not in (pick, o))
                total += w; win += w * (switch == car)
    return win / total
c = [r"$\tfrac13$", r"$\tfrac12$", r"$\tfrac23$", r"$\tfrac34$", r"$1$"]; v = [1 / 3, 1 / 2, 2 / 3, 3 / 4, 1]
add("Probability puzzles", r"A prize is behind one of three closed doors. You pick a door. The host, who knows where the prize is, opens one of the other two doors that has no prize behind it, and offers you the chance to switch to the last closed door. If you always switch, what is your chance of winning?", c, v, monty(),
 r"Switching wins exactly when your first pick was wrong.",
 [r"Your first pick is right with probability $\tfrac13$ and wrong with probability $\tfrac23$.", r"If it was wrong, the host must open the other empty door, so switching lands on the prize.", r"So switching wins with probability $\tfrac23$."],
 r"$\tfrac23$", r"All 9 (prize, pick) cases weighted and checked by computer give $\tfrac23$. ✓", r"Saying two doors are left so it is $\tfrac12$: the host's choice is not random, it depends on where the prize is.")

def bulbs(n):
    on = [False] * (n + 1)
    for k in range(1, n + 1):
        for j in range(k, n + 1, k): on[j] = not on[j]
    return sum(on)
c, v = N([0, 10, 25, 50, 100])
add("Switches", r"$100$ lamps, numbered $1$ to $100$, start off. Person $1$ flips every lamp, person $2$ flips every second lamp ($2, 4, 6, \ldots$), person $3$ every third lamp, and so on up to person $100$. How many lamps are on at the end?", c, v, bulbs(100),
 r"Lamp $n$ is flipped once for each divisor of $n$; it ends on if it was flipped an odd number of times.",
 [r"Divisors come in pairs $d$ and $n/d$, so most numbers have an even number of divisors.", r"The pair breaks only when $d = n/d$, that is when $n$ is a perfect square: then the count is odd.", r"The squares up to 100 are $1, 4, 9, \ldots, 100$: $10$ lamps."],
 "10", r"Simulated by computer: 10 lamps on, at positions 1, 4, 9, …, 100. ✓", r"Guessing half (50) or that the primes stay on: a prime is flipped twice, so it ends off.")

assert len(P) == 30, len(P)
paper = {
 "id": "reasoning-mock-1", "competition": "reasoning", "title": "Reasoning Olympiad Mock 1",
 "description": "30 original puzzles in 45 minutes, easiest first: sequences, logic, counting, arrangements and probability puzzles.",
 "minutes": 45,
 "instructions": ["30 puzzles, 45 minutes. Each has five choices and exactly one is correct.", "1 point for each correct answer, no penalty for a wrong one.", "No calculator. Scrap paper is allowed."],
 "scoring": {"mode": "per_item", "correct": 1, "blank": 0, "wrong": 0},
 "problems": P,
}
save("content/mocks/reasoning/reasoning-mock-1.json", paper)
print("REASONING letters", "".join(p["answer"] for p in P))
