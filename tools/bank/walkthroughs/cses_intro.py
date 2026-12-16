"""CSES Problem Set, introductory problems: our own task statements and solutions.

17 tasks; the newest tasks, String Reorder and Grid Path Description stay as links for now.
Every program was run against brute force or worked examples on 2026-12-16.
"""
from ._kit import kit
from .cses_code_intro import S

W, P = {}, {}
_q = kit(W, P)
A = "OFF-CSES-"


def q(num, problem, answer, idea, steps, check, trap):
    _q(A + num, problem, answer, idea, steps, check, trap)
    W[A + num]["code"] = S[num]


q("1068", "Start from a positive number n (up to 10⁶). If it is even, halve it; if it is odd, replace it by 3n + 1. Repeat until you reach 1 and print every value on the way.",
  "Just follow the rules; O(length of the path).",
  "There is no trick: the task is to write a correct loop and to use whole-number division.",
  ["Print n, then repeat while n ≠ 1.", "Use n // 2 for even n (whole-number halving) and 3n + 1 for odd n.", "Print each new value."],
  "n = 3 gives 3 10 5 16 8 4 2 1.",
  "In C++ or Java, 3n + 1 can pass 2³¹ for some starts below 10⁶, so use a 64-bit type.")

q("1083", "The numbers 1 to n are all there except one. You are given the other n − 1 numbers in any order. Which one is missing?",
  "Total of 1..n minus the sum given; O(n).",
  "You know what the total should be, so the gap tells you the missing number.",
  ["1 + 2 + ⋯ + n = n(n + 1)/2.", "Add up the numbers you were given.", "The difference is the missing number."],
  "n = 5 with 2, 3, 1, 5: 15 − 11 = 4.",
  "Sorting and scanning works too but is slower; and with 32-bit integers the total can overflow for n = 2·10⁵.")

q("1069", "A DNA string uses the letters A, C, G, T. Find the length of the longest stretch where the same letter repeats.",
  "One pass, counting the current run; O(n).",
  "Walk along the string and keep the length of the run you are in; it grows or restarts at 1.",
  ["Start with run = best = 1.", "If a letter equals the one before, run grows by 1; otherwise it restarts at 1.", "Keep the largest run seen."],
  "ATTCGGGA has GGG, so the answer is 3.",
  "Starting best at 0, which gives the wrong answer for a one-letter string.")

q("1094", "You may increase any number in an array by 1 as many times as you like. What is the fewest such moves to make the array non-decreasing (each value at least the one before)?",
  "Raise each value to the running maximum; O(n).",
  "Never raise anything more than needed: each value only has to reach the largest value before it.",
  ["Keep top, the largest value so far.", "If the next value is smaller, add top − value moves (it becomes top).", "Otherwise it becomes the new top."],
  "3 2 5 1 7: raise 2 by 1 and 1 by 4, so 5 moves.",
  "Comparing only with the original previous value, which may already have been raised.")

q("1070", "Arrange 1, 2, …, n in a row so that no two neighbours differ by exactly 1, or say it is impossible.",
  "All evens, then all odds; impossible only for n = 2, 3.",
  "Numbers of the same parity differ by at least 2, so put the evens together and the odds together. Only the join needs checking.",
  ["n = 1 is just 1. For n = 2 and 3 every order has neighbours differing by 1.",
   "For n ≥ 4 write 2, 4, 6, … then 1, 3, 5, ….", "At the join the last even is at least 4 and the next number is 1, so they differ by at least 3."],
  "n = 5 gives 2 4 1 3 5; a computer check of all n up to 8 agrees.",
  "Writing the odds first: for n = 4 that gives 1 3 2 4, where 3 and 2 differ by 1.")

q("1071", "Numbers are written in an endless grid in a snake that grows one layer at a time (layer z is the L-shape of cells with max(row, column) = z, and the direction alternates). Given a row y and column x, print the number there; up to 10⁵ questions with y, x up to 10⁹.",
  "Find the layer z = max(y, x), then a formula; O(1) per question.",
  "Layer z ends at the number z², and the layer before ends at (z − 1)². Which end of the L you count from depends on whether z is odd or even.",
  ["z = max(y, x).",
   "If z is even, the layer runs down column z then left along row z: on row z the value is z² − x + 1, otherwise (z − 1)² + y.",
   "If z is odd, it runs right along row z then up column z: on column z the value is z² − y + 1, otherwise (z − 1)² + x."],
  "The formula matches a grid built cell by cell for every cell up to 8 × 8.",
  "Mixing up rows and columns; and using 32-bit numbers, since z² reaches 10¹⁸.")

q("1072", "For each k from 1 to n, count the ways to put two identical knights on a k × k board so that they do not attack each other.",
  "All pairs minus attacking pairs: k²(k² − 1)/2 − 4(k − 1)(k − 2).",
  "Count every way to place two knights, then take away the attacking ones. Each attacking pair sits in a 2 × 3 or 3 × 2 box.",
  ["All placements: choose 2 of k² squares, k²(k² − 1)/2.",
   "A 2 × 3 box holds exactly 2 attacking pairs (its opposite corners), and so does a 3 × 2 box.",
   "There are (k − 1)(k − 2) boxes of each shape, so 4(k − 1)(k − 2) attacking pairs."],
  "k = 3: 36 − 8 = 28, and a computer count of all pairs gives 28.",
  "Counting each attacking pair once per knight, which doubles it.")

q("1092", "Split the numbers 1, 2, …, n into two groups with equal sums, and print the groups, or say NO.",
  "Possible exactly when n(n + 1)/2 is even; greedy from the top.",
  "The total must be even. Then going from n down, take each number into the first group if it still fits; the small numbers fill the last gap.",
  ["If n(n + 1)/2 is odd, print NO.", "Otherwise aim for half the total. For i = n, n − 1, …, 1, take i into group one when i ≤ what is still needed.",
   "Because every smaller number is still available, the remaining need always drops to exactly 0."],
  "n = 7: total 28, group one 7 6 1 (14) and group two 5 4 3 2 (14). Checked for every n up to 14.",
  "Starting from 1 upwards, which can get stuck one short.")

q("1617", "How many bit strings of length n are there? Give the answer modulo 10⁹ + 7 (n up to 10⁶).",
  "2ⁿ mod 10⁹ + 7.",
  "Each of the n positions is 0 or 1 independently.",
  ["There are 2 choices per position, so 2ⁿ strings.", "Compute 2ⁿ with fast modular power (or double n times, reducing each time)."],
  "n = 3 gives 8: 000 to 111.",
  "Computing 2ⁿ exactly first in a language without big integers, which overflows.")

q("1618", "How many zeros does n! end with? (n up to 10⁹)",
  "n//5 + n//25 + n//125 + ⋯.",
  "Each trailing zero needs a 10 = 2 × 5, and there are always more 2s than 5s, so count the 5s.",
  ["Every multiple of 5 up to n gives one 5: n//5 of them.", "Multiples of 25 give a second 5, multiples of 125 a third, and so on.", "Add n//5ᵏ until 5ᵏ > n."],
  "20! ends in 4 zeros and 125! in 31 (25 + 5 + 1).",
  "Counting only multiples of 5 and missing the extra 5 in 25, 50, ….")

q("1754", "Two piles have a and b coins. One move takes 2 from one pile and 1 from the other. Can both piles be emptied? Up to 10⁵ questions.",
  "YES exactly when a + b is divisible by 3 and 2·min(a, b) ≥ max(a, b).",
  "Every move removes 3 coins, and each pile loses at most twice what the other loses.",
  ["Each move removes 3 coins in total, so a + b must be a multiple of 3.", "A pile loses 2 at most per 1 the other loses, so the bigger pile can be at most twice the smaller.",
   "When both hold, the counts of the two kinds of move solve x + 2y = a, 2x + y = b with whole x, y ≥ 0."],
  "Checked against a search of all a, b up to 11.",
  "Checking only the divisibility by 3: (6, 0) passes it but is impossible.")

q("1755", "Rearrange the letters of a string into a palindrome (reads the same backwards), or say NO SOLUTION.",
  "Count letters; at most one odd count; build half, middle, mirror.",
  "In a palindrome every letter is paired with its mirror, except possibly one letter in the very middle.",
  ["Count each letter. If more than one letter has an odd count, print NO SOLUTION.",
   "Build the left half from half of each count, put the odd letter's whole block in the middle, then the left half reversed."],
  "AAAACACBA → AAACBCAAA (one valid answer); random strings were all checked.",
  "Splitting the odd letter's copies between the halves, which breaks the mirror.")

q("2205", "List all 2ⁿ bit strings of length n so that neighbouring strings differ in exactly one bit (a Gray code).",
  "The i-th string is i XOR (i >> 1).",
  "Reflect and prefix: the list for n is the list for n − 1 with 0 in front, then the same list backwards with 1 in front. The formula i XOR (i >> 1) produces exactly that.",
  ["For each i from 0 to 2ⁿ − 1, compute i ^ (i >> 1).", "Print it in binary padded to n digits."],
  "n = 2 gives 00 01 11 10. For n = 3 all 8 strings appeared once with one-bit steps.",
  "Printing plain binary counting, where 011 → 100 changes three bits.")

q("2165", "Move a tower of n disks from stack 1 to stack 3, one disk at a time, never putting a bigger disk on a smaller one. Print the fewest moves and the moves.",
  "Recursion; 2ⁿ − 1 moves.",
  "To move n disks, first move the top n − 1 out of the way, move the biggest disk, then put the n − 1 back on top of it.",
  ["Move n − 1 disks from 1 to 2 (using 3).", "Move the largest disk from 1 to 3.", "Move the n − 1 disks from 2 to 3 (using 1). Moves: 2·M(n − 1) + 1 = 2ⁿ − 1."],
  "A simulation of the printed moves never puts a bigger disk on a smaller one and ends with all disks on stack 3, for n up to 6.",
  "Swapping the roles of the helper and target stacks in the recursive calls.")

q("1622", "Print all different strings that can be made by rearranging the letters of a given string (length up to 8), in alphabetical order, with their count first.",
  "Generate permutations, remove repeats, sort.",
  "With at most 8 letters there are at most 40320 orders, so we can list them all and remove duplicates.",
  ["Generate every order of the letters.", "Keep each different string once (a set).", "Sort, print the count, then the strings."],
  "aabac gives 20 strings (5!/3! = 20).",
  "Printing all 5! = 120 orders when letters repeat.")

q("1623", "There are n ≤ 20 apples with given weights. Split them into two groups so that the difference of the group weights is as small as possible.",
  "Try all subsets; O(2ⁿ · n).",
  "With 20 apples there are about a million ways to choose a group, few enough to try them all.",
  ["Each subset (a bitmask) is one group; the rest is the other.", "Its difference is |total − 2 · subset sum|.", "Fix one apple in the second group to halve the work, and keep the smallest difference."],
  "Weights 3 2 7 4 1 give 1 (8 against 9). Random small cases matched a full search.",
  "Greedy (heaviest apple to the lighter group) is not always optimal.")

q("1624", "An 8 × 8 board has some squares that cannot be used. Count the ways to place 8 queens on free squares so that no two attack each other.",
  "Backtracking row by row with column and diagonal flags.",
  "Each row gets exactly one queen, so place them row by row and keep track of which columns and diagonals are already taken.",
  ["Place a queen in row r on a free square whose column and both diagonals are unused.",
   "Mark them, go to row r + 1, then unmark when you come back.", "Count how often you reach row 8."],
  "An empty board gives the famous 92; the example board with blocked squares gives 65.",
  "Forgetting one of the two diagonal directions (r + c and r − c).")

q("2431", "Write 123456789101112… forever. Answer up to 1000 questions: which digit is at position k (k up to 10¹⁸)?",
  "Skip whole blocks of 1-digit, 2-digit, … numbers; O(18) per question.",
  "The 1-digit numbers use 9 positions, the 2-digit numbers 180, the 3-digit numbers 2700, and so on. Skip blocks until k falls inside one.",
  ["Block with d-digit numbers: 9·10ᵈ⁻¹ numbers, using d·9·10ᵈ⁻¹ positions. Subtract while k is larger.",
   "Inside the block, the number is start + (k − 1)//d, where start = 10ᵈ⁻¹.", "The digit is at index (k − 1) mod d of that number."],
  "Positions 7, 19 and 12 give 7, 4 and 1; random positions matched the written-out string.",
  "Off-by-one errors: use k − 1 when dividing, since positions start at 1.")
