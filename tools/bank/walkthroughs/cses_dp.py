"""CSES Problem Set, dynamic programming: our own task statements and solutions.

20 tasks; the newest ones stay as links until we have their exact wording checked.
Every program was run against brute force on small cases or on worked examples on 2026-12-15.
"""
from ._kit import kit
from .cses_code_dp import S

W, P = {}, {}
_q = kit(W, P)
A = "OFF-CSES-"


def q(num, problem, answer, idea, steps, check, trap):
    _q(A + num, problem, answer, idea, steps, check, trap)
    W[A + num]["code"] = S[num]


q("1633", "Count the ways to reach a total of n by throwing an ordinary die one or more times, where the order of throws matters (1 then 2 is different from 2 then 1). Give the answer modulo 10⁹ + 7. n can be up to 10⁶.",
  "ways[n] with ways[s] = ways[s−1] + ⋯ + ways[s−6]; O(6n) time.",
  "Look at the last throw. If it shows d, the throws before it made s − d. So the count for s is the sum of the counts for s − 1 to s − 6.",
  ["Let ways[s] be the number of throw sequences adding to s, with ways[0] = 1 (the empty sequence).",
   "For each s from 1 to n, add ways[s − d] for each face d from 1 to 6 that does not go below 0.",
   "Reduce modulo 10⁹ + 7 at every step so the numbers stay small."],
  "n = 3 gives 4: 1+1+1, 1+2, 2+1, 3. The program prints 4.",
  "Counting sets of throws instead of sequences, which forgets that order matters here.")

q("1634", "You have coin values c₁, …, cₙ (as many of each as you like). Find the fewest coins that add up to exactly x, or −1 if it cannot be done. n ≤ 100, x ≤ 10⁶.",
  "best[x] with best[s] = 1 + min over coins of best[s − c]; O(n·x).",
  "Whatever the best way to make s is, removing its last coin c leaves a best way to make s − c.",
  ["best[0] = 0 and every other best[s] starts as 'impossible'.",
   "For s from 1 to x, try each coin c ≤ s and keep the smallest best[s − c] + 1.",
   "If best[x] is still impossible, print −1."],
  "Coins 1, 5, 7 and x = 11: 5 + 5 + 1 uses 3 coins, and no 2 coins work. The program prints 3.",
  "Greedy (always take the largest coin) fails: for 11 it takes 7 + 1 + 1 + 1 + 1, five coins.")

q("1635", "Same coins, but now count the ordered ways to make x (using 2 then 3 is different from 3 then 2), modulo 10⁹ + 7.",
  "ways[s] = sum of ways[s − c] over coins; O(n·x).",
  "Order matters, so build the sum coin by coin and look at the last coin, exactly like the dice problem.",
  ["ways[0] = 1.", "For each s from 1 to x, add ways[s − c] for every coin c ≤ s.", "Print ways[x] modulo 10⁹ + 7."],
  "Coins 2, 3, 5 and x = 9 give 8 ordered ways (for example 2+2+5, 2+5+2, 5+2+2, 3+3+3, …). The program prints 8.",
  "Putting the coin loop outside the sum loop, which counts unordered ways instead (that is the next problem).")

q("1636", "Same coins, but count the ways to make x where order does not matter (2+3+... counted once however you arrange it), modulo 10⁹ + 7.",
  "Loop over coins outside, sums inside; O(n·x).",
  "Decide coin values one at a time: first how many of coin 1, then how many of coin 2, and so on. Then each set is built in only one order.",
  ["ways[0] = 1.", "For each coin c, for s from c up to x: ways[s] += ways[s − c].",
   "Because coins are processed in a fixed order, each multiset is counted once."],
  "Coins 2, 3, 5 and x = 9: {2,2,5}, {3,3,3}, {2,2,2,3} gives 3. The program prints 3.",
  "Swapping the two loops turns this back into the ordered count of the previous problem.")

q("1637", "Start with a number n. In one step you may subtract one of its own non-zero digits. What is the fewest steps to reach 0? n ≤ 10⁶.",
  "steps[v] = 1 + min over non-zero digits d of v of steps[v − d]; O(7n).",
  "Every move goes to a smaller number, so compute the answer for all numbers from small to large.",
  ["steps[0] = 0.", "For v from 1 to n, look at each non-zero digit d of v and take 1 + steps[v − d] as small as possible.",
   "Print steps[n]."],
  "27 → 20 → 18 → 10 → 9 → 0 is 5 steps, and the program prints 5. Random checks up to 200 matched a direct search.",
  "Always subtracting the largest digit is a good habit but is not proven optimal; the table removes the doubt.")

q("1638", "An n × n grid has some trap cells marked *. Count the paths from the top-left to the bottom-right cell that move only right or down and never enter a trap, modulo 10⁹ + 7.",
  "ways[i][j] = ways[i−1][j] + ways[i][j−1], zero on traps; O(n²).",
  "You can only arrive at a cell from above or from the left, so its count is the sum of those two counts.",
  ["Set ways[0][0] = 1 (if it is not a trap).", "Fill the grid row by row: a trap gets 0, any other cell gets the sum of the cell above and the cell to the left.",
   "Print the bottom-right value."],
  "In the 4 × 4 example with traps at (2,2), (3,4), (4,1) there are 3 paths, and the program prints 3.",
  "Forgetting that the start cell itself can be a trap, in which case the answer is 0.")

q("1158", "A shop has n books; book i costs hᵢ and has sᵢ pages. With x money, buying each book at most once, what is the most pages you can get? n ≤ 1000, x ≤ 10⁵.",
  "0/1 knapsack with one array, money loop going down; O(n·x).",
  "For each amount of money m keep the most pages possible. Each new book either is skipped or is bought with m − h of the money.",
  ["best[m] starts at 0 for every m.", "For each book (h, s), for m from x down to h: best[m] = max(best[m], best[m − h] + s).",
   "Going down in m makes sure the same book is not bought twice."],
  "Prices 4, 8, 5, 3, pages 5, 12, 8, 1, budget 10: buy the 4 and 5 books for 13 pages. The program prints 13.",
  "Looping m upwards, which lets one book be bought many times (that would be the unbounded version).")

q("1746", "An array of length n has values from 1 to m, and neighbouring values differ by at most 1. Some values are known; unknown ones are written as 0. Count the ways to fill in the unknowns, modulo 10⁹ + 7.",
  "dp over positions with the last value; O(n·m).",
  "To know what can come next you only need the current value, so keep, for each possible value, the number of ways to reach it.",
  ["For the first position, every allowed value has 1 way.",
   "For each next position and each allowed value v, the ways are the sum of the previous ways at v − 1, v and v + 1.",
   "The answer is the total over all values at the last position."],
  "n = 3, m = 5 with 2, ?, 2: the middle can be 1, 2 or 3, so 3 ways. The program prints 3.",
  "Letting a known value be overwritten: a position with a known value allows only that value.")

q("2413", "A tower is 2 units wide and n units tall, built from rectangular blocks of whole sizes. Count the different towers of height n, modulo 10⁹ + 7. Several heights are asked.",
  "Two counts per height (top row split or joined); O(max n) once for all questions.",
  "Look at the top row of the tower. Either the two columns end in separate blocks there or one block covers both. Track both counts as the tower grows.",
  ["split[h]: towers of height h whose top row has two separate pieces; joined[h]: one 2-wide piece. Both are 1 at height 1.",
   "Adding a row on a split top: each column can extend or start a new block (4 ways), or a new 2-wide block can start (1 way). On a joined top: extend it, or start a new 2-wide block (2 ways), or start two 1-wide blocks (1 way).",
   "So split[h] = 4·split[h−1] + joined[h−1] and joined[h] = split[h−1] + 2·joined[h−1]. The answer is their sum."],
  "Height 2 gives 8 and height 6 gives 2864; the program prints both.",
  "Counting only how the blocks look, without tracking whether the top row is joined, which loses the information you need for the next row.")

q("1639", "Find the edit distance between two strings: the fewest single-character insertions, deletions and replacements that turn one into the other. Lengths up to 5000.",
  "Classic edit-distance table, kept one row at a time; O(|a|·|b|).",
  "Compare the last characters. If they match, keep them; otherwise the last move was a delete, an insert or a replace. Take the cheapest.",
  ["dist[i][j] is the distance between the first i letters of a and the first j letters of b. dist[i][0] = i and dist[0][j] = j.",
   "dist[i][j] = min(dist[i−1][j] + 1, dist[i][j−1] + 1, dist[i−1][j−1] + (0 if the letters match else 1)).",
   "Only the previous row is needed, which keeps memory small."],
  "LOVE → MOVIE takes 2 moves (replace L by M, insert I). The program prints 2.",
  "Adding 1 even when the last letters match.")

q("1744", "An a × b rectangle must be cut into squares. Each cut goes straight across one piece, parallel to a side, along whole units. What is the fewest cuts? a, b ≤ 500.",
  "Try every first cut; table over all sizes; O(a·b·(a + b)).",
  "The first cut splits the rectangle into two smaller rectangles, and each of those is then solved the best way. Try all first cuts.",
  ["cuts[w][h] = 0 when w = h.",
   "Otherwise try every vertical cut position k (pieces k × h and (w − k) × h) and every horizontal cut, and take the smallest total plus 1.",
   "Fill the table from small sizes up."],
  "A 3 × 5 rectangle needs 3 cuts (3 × 3, then 3 × 2 into 2 × 2 and 1 × 2, then 1 × 2 into two 1 × 1). The program prints 3.",
  "Always cutting off the biggest square: it is not always best.")

q("1745", "You have n coins with given values. List every positive total you can make by choosing some of the coins (each at most once).",
  "Subset sums with a bitset; O(n · total).",
  "Keep the set of reachable totals. Adding a coin c lets you reach every old total and every old total plus c.",
  ["Start with only 0 reachable.", "For each coin, reachable = reachable ∪ (reachable + c). A big integer used as a row of bits does this in one shift.",
   "Print how many positive totals are reachable, then list them."],
  "Coins 4, 2, 5, 2 reach 2, 4, 5, 6, 7, 8, 9, 11, 13: nine totals. The program prints exactly that.",
  "Forgetting that each coin may be used only once.")

q("1097", "Numbers lie in a row. Two players take turns removing either the first or the last number and adding it to their score. Both play as well as possible. What is the first player's final score?",
  "Interval DP on the score difference; O(n²).",
  "For any stretch of the row, the player to move gets (what they take) minus (the best the opponent can then do on the rest). Track that difference.",
  ["diff[i][j] = best (mover's score − other's score) on numbers i to j. diff[i][i] = x[i].",
   "diff[i][j] = max(x[i] − diff[i+1][j], x[j] − diff[i][j−1]).",
   "First player's score = (total + diff[whole row]) / 2."],
  "Row 4, 5, 1, 3: the first player can secure 8. The program prints 8.",
  "Taking the larger end each time (greedy), which can lose.")

q("1093", "Count the ways to split 1, 2, …, n into two groups with equal sums, modulo 10⁹ + 7. Swapping the two groups does not give a new way.",
  "Count subsets with half the total, then halve; O(n · n²/4).",
  "A split is the same as choosing the group that adds to half the total; every split is found twice (once per group), so divide by 2.",
  ["If 1 + ⋯ + n is odd, the answer is 0.",
   "Count subsets of 1..n with sum total/2 using a 0/1 knapsack count.",
   "Divide by 2 using the modular inverse of 2."],
  "n = 7 has total 28, and there are 4 splits into two groups of 14. The program prints 4.",
  "Dividing by 2 with ordinary division after taking the remainder, which breaks the modular answer.")

q("1145", "Find the length of the longest strictly increasing subsequence of an array of n numbers (n up to 2 · 10⁵).",
  "Patience method with binary search; O(n log n).",
  "For each length k keep the smallest possible last value of an increasing run of that length. These values are increasing, so a binary search places each new number.",
  ["tails is an empty list.", "For each value v, find the first tail ≥ v. Replace it with v, or append v if there is none.",
   "The length of tails is the answer."],
  "7, 3, 5, 3, 6, 2, 9, 8 has longest run 3, 5, 6, 9 of length 4, and random small arrays matched a full search.",
  "Using bisect_right, which would allow equal values and solve the non-decreasing version.")

q("1140", "There are n projects; project i runs from day aᵢ to day bᵢ and pays pᵢ. You can work on one project at a time, and two chosen projects may not share a day. What is the most money you can earn?",
  "Sort by end day, DP with binary search; O(n log n).",
  "Sort by end day. For each project, either skip it or take it together with the best plan among projects that end before it starts.",
  ["Sort projects by end day.",
   "best[i] is the most money using the first i projects. For project i with start s, find how many projects end before s (binary search on end days).",
   "best[i+1] = max(best[i], best[k] + p)."],
  "Projects (2–4, 4), (3–6, 6), (6–8, 2), (5–7, 3): take (2–4) and (5–7) for 7. The program prints 7.",
  "Allowing a project that ends on the day another starts; the days overlap, so they cannot both be chosen.")

q("1653", "n people (n ≤ 20) with given weights must ride an elevator with capacity x. What is the fewest rides?",
  "Bitmask DP storing (rides, weight in the last ride); O(2ⁿ · n).",
  "For every group of people already moved, remember the best state: the fewest rides, and among those, the lightest current ride. Add one more person at a time.",
  ["best[group] = (rides, last load). Start with best[empty] = (1 ride, load 0).",
   "From each group, add a person i not yet in it: if they fit, the load grows; otherwise start a new ride with just them.",
   "Keep the smaller pair at each new group. The answer is the rides for everybody."],
  "Weights 4, 8, 6, 1 with capacity 10: rides {4, 6} and {8, 1}, so 2. The program prints 2.",
  "Sorting people and packing greedily, which can waste space.")

q("2181", "Count the ways to tile an n × m grid with 1 × 2 and 2 × 1 dominoes, modulo 10⁹ + 7. n ≤ 10 and m ≤ 1000.",
  "Column-by-column profile DP; about O(m · 2ⁿ · 2ⁿ) at worst, much less in practice.",
  "Go across the grid one column at a time. A bit mask records which cells of the next column are already covered by dominoes sticking out from the current one.",
  ["Start with an empty mask (nothing sticks into the first column).",
   "For a column with a given mask, fill its free cells from top to bottom: either a vertical domino covering two free cells, or a horizontal domino sticking into the next column (set that bit in the next mask).",
   "After m columns, the answer is the number of ways that end with nothing sticking out."],
  "A 4 × 7 grid has 781 tilings; the program prints 781.",
  "Trying to place dominoes cell by cell without a mask, which double counts.")

q("2220", "Count the whole numbers between a and b (inclusive, up to 10¹⁸) with no two equal neighbouring digits.",
  "Digit DP: count(b) − count(a − 1); O(digits · 10 · 10).",
  "Build numbers digit by digit from the left. You only need to know the previous digit, whether you are still matching the limit's digits, and whether the number has started (to allow leading zeros).",
  ["count(limit) walks over the digits of limit and, for each position, tries each digit not equal to the previous one.",
   "'tight' means all earlier digits equal the limit's, so the next digit may not exceed the limit's next digit.",
   "Leading zeros do not count as neighbours, which is why 'started' is tracked. Answer = count(b) − count(a − 1)."],
  "Between 123 and 321 there are 171 such numbers; random ranges up to 600 matched a direct count.",
  "Forgetting leading zeros: if 7 is padded to 007, the two zeros look like equal neighbours and 7 is wrongly rejected.")

q("1748", "Count the strictly increasing subsequences of an array (any length ≥ 1), modulo 10⁹ + 7. n up to 2 · 10⁵.",
  "For each element, count runs ending at it with a Fenwick tree over values; O(n log n).",
  "The number of increasing subsequences ending at x[i] is 1 (just itself) plus the number ending at any earlier smaller value.",
  ["Compress the values to ranks 1, 2, ….",
   "Scan left to right. For x[i], ask the Fenwick tree for the total stored at smaller ranks, add 1, and store that at x[i]'s rank.",
   "The answer is the sum of all these counts."],
  "2, 1, 3 has 5: {2}, {1}, {3}, {2, 3}, {1, 3}. Random small arrays matched a full search.",
  "Counting equal values as increasing; the comparison must be strict, so ask for ranks below, not up to, the current one.")
