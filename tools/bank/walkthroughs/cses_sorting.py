"""CSES Problem Set, sorting and searching: our own task statements and solutions.

33 tasks; the three newest distinct-values tasks stay as links for now.
Every program was run against brute force on small random cases on 2026-12-16.
"""
from ._kit import kit
from .cses_code_sort import S

W, P = {}, {}
_q = kit(W, P)
A = "OFF-CSES-"


def q(num, problem, answer, idea, steps, check, trap):
    _q(A + num, problem, answer, idea, steps, check, trap)
    W[A + num]["code"] = S[num]


q("1621", "Given n numbers, how many different values are there?", "Put them in a set; O(n).",
  "A set keeps one copy of each value.",
  ["Read the numbers into a set.", "Print its size."],
  "2 3 2 2 3 has 2 different values.",
  "Comparing each pair, which is O(n²) and too slow for 2·10⁵ numbers.")

q("1084", "n applicants each want a flat of a given size, and each accepts any flat within k of it. There are m flats of given sizes. Each flat goes to at most one person. How many people can get a flat?",
  "Sort both lists and match with two pointers; O(n log n + m log m).",
  "After sorting, the smallest remaining applicant should take the smallest flat that fits; a bigger flat is never more useful to them than to the people after them.",
  ["Sort applicants a and flats b.", "If the flat is too small for the current applicant (b < a − k), it is too small for everyone after: skip the flat.",
   "If it is too big (b > a + k), no later flat fits this applicant: skip the applicant.", "Otherwise match them and move both pointers."],
  "Desired 60 45 80 60, flats 30 60 75, k = 5 gives 2.",
  "Giving each applicant the closest flat, which can steal a flat that only someone else could use.")

q("1090", "Children with given weights ride a Ferris wheel. A gondola holds one or two children with total weight at most x. What is the fewest gondolas?",
  "Sort; pair the lightest with the heaviest when possible; O(n log n).",
  "The heaviest child must ride with someone light or alone. If even the lightest cannot join them, they ride alone.",
  ["Sort the weights; keep pointers at the lightest (i) and heaviest (j).", "If p[i] + p[j] ≤ x, they share a gondola and i moves right.", "Either way the heaviest gets a gondola and j moves left."],
  "Weights 7 2 3 9 with x = 10 need 3 gondolas.",
  "Pairing neighbours in sorted order (two light, two heavy), which wastes space.")

q("1091", "There are n concert tickets with prices. Customers arrive one by one, each with a highest price they will pay, and take the most expensive ticket they can afford. Print what each pays, or −1.",
  "Sorted prices plus a ‘next unsold to the left’ jump table; about O((n + m) log n).",
  "Find the most expensive affordable ticket by binary search, then skip over tickets already sold. A union-find style pointer makes each skip quick.",
  ["Sort the prices.", "For a customer with limit c, binary search the position just after the last price ≤ c.",
   "Follow the jump pointers left past sold tickets. If none remain, print −1.", "Otherwise sell it and point that slot one further left."],
  "Prices 5 3 7 8 5 and limits 4 8 3: 3, 8, −1.",
  "Deleting from a Python list for each sale, which is O(n) per sale and too slow.")

q("1619", "Each restaurant customer has an arrival and a leaving time (all times different). What is the largest number of customers present at the same time?",
  "Sweep over sorted events; O(n log n).",
  "Turn each customer into +1 at arrival and −1 at leaving, then walk through time keeping a running count.",
  ["List the events (time, +1) and (time, −1).", "Sort them by time.", "Add them up in order and remember the highest total."],
  "Customers 5–8, 2–4, 3–9 give 2.",
  "Checking every moment of time, which is far too slow for times up to 10⁹.")

q("1629", "There are n movies with start and end times. What is the largest number you can watch completely if you can only watch one at a time?",
  "Sort by end time, take every movie that fits; O(n log n).",
  "Always watch the movie that ends first: it leaves the most time for the rest.",
  ["Sort movies by end time.", "Keep the time you become free.", "Watch a movie if it starts no earlier than that time, and update the free time to its end."],
  "Movies 3–5, 4–9, 5–8 give 2 (3–5, then 5–8).",
  "Sorting by start time or by length, which can be beaten.")

q("1640", "Given n numbers and a target x, find two different positions whose values add to x, or print IMPOSSIBLE.",
  "One pass with a dictionary of values seen; O(n).",
  "For each number v, the partner you need is x − v. Remember where earlier numbers were so you can look it up at once.",
  ["Walk through the array.", "If x − v was seen before, print both positions.", "Otherwise record v's position."],
  "2 7 5 1 with x = 8: positions 2 and 4 (7 + 1).",
  "Using the same element twice, e.g. 4 + 4 when only one 4 exists.")

q("1643", "Find the largest sum of a non-empty stretch of consecutive numbers in an array (values can be negative).",
  "Kadane's method; O(n).",
  "The best stretch ending at position i either is the number alone or extends the best stretch ending at i − 1.",
  ["cur = best = first value.", "For each next value v: cur = max(v, cur + v).", "best = max(best, cur)."],
  "−1 3 −2 5 3 −5 2 2 gives 9 (3 − 2 + 5 + 3).",
  "Starting best at 0, which gives 0 when every number is negative.")

q("1074", "Sticks have given lengths. Changing a stick's length by 1 costs 1. What is the least total cost to make all sticks the same length?",
  "Make them all equal to the median; O(n log n).",
  "Total distance to a point is smallest at a median: moving away from it increases the distance to more sticks than it decreases.",
  ["Sort the lengths and take the middle one, m.", "Answer = Σ|length − m|."],
  "2 3 1 5 2: median 2, cost 0 + 1 + 1 + 3 + 0 = 5.",
  "Using the average, which minimises squared distance, not plain distance.")

q("2183", "You have n coins. What is the smallest positive sum you cannot make with some of them?",
  "Sort; keep the first sum not yet reachable; O(n log n).",
  "If every sum below r can be made and the next coin c is at most r, adding c lets you reach every sum below r + c. If c > r, the sum r can never be made.",
  ["Sort the coins and set r = 1 (nothing below 1 is needed).", "For each coin c: if c > r stop; otherwise r = r + c.", "Answer r."],
  "Coins 2 9 1 2 7 give 6.",
  "Thinking the answer is just one more than the total.")

q("2216", "An array holds 1..n in some order. In each round you move left to right and pick up the numbers you can in increasing order (1, then 2, …). How many rounds do you need?",
  "1 + number of k with k + 1 appearing before k; O(n).",
  "A new round starts exactly when the next number you need lies to the left of the one you just took.",
  ["Record the position of each value.", "Count k from 1 to n − 1 with pos[k + 1] < pos[k].", "Add 1."],
  "4 2 1 5 3 needs 3 rounds.",
  "Simulating the rounds directly, which is O(n²) in the worst case.")

q("2217", "Same as before, but now there are m swaps of two positions. After each swap, print the number of rounds.",
  "Keep the count and update only the affected pairs; O(1) per swap.",
  "A swap of values x and y can only change the pairs (x − 1, x), (x, x + 1), (y − 1, y) and (y, y + 1).",
  ["Compute the starting count as before.", "Before the swap, subtract the ‘breaks’ among those pairs; do the swap; add them back.",
   "Use a set of pairs so a pair is not counted twice when x and y are neighbours."],
  "Random arrays with random swaps matched a full recount every time.",
  "Recounting all n pairs after each swap, which is too slow.")

q("1141", "Find the longest stretch of consecutive songs in a playlist with no song repeated.",
  "Sliding window with last positions; O(n).",
  "Move the right end forward; if the new song already appears inside the window, move the left end just past its earlier copy.",
  ["Keep last[v], the last position of song v, and left, the window start.", "On a repeat inside the window, set left = last[v] + 1.", "Track the largest window length."],
  "1 2 1 3 2 7 4 2 gives 5 (1 3 2 7 4).",
  "Moving left backwards when last[v] is older than the window start.")

q("1073", "Cubes come one by one. Each can go on top of a tower whose top cube is larger, or start a new tower. What is the fewest towers?",
  "Keep the tops sorted and use binary search; O(n log n).",
  "Put each cube on the tower with the smallest top that is still larger; this keeps big tops free for later cubes.",
  ["The list of tops stays sorted.", "Find the first top strictly larger than the cube (bisect_right).", "Replace that top with the cube, or start a new tower if there is none."],
  "3 8 2 1 5 needs 2 towers; random cases matched an exhaustive search.",
  "Using bisect_left, which allows a cube on an equal-sized cube.")

q("1163", "A street of length x gets n traffic lights one at a time. After each, print the length of the longest stretch with no light.",
  "Work backwards: remove lights from the full street with a linked list; O(n log n).",
  "Adding lights can only shrink gaps, which is hard to track. Removing them only merges gaps, which is easy. So start from the final street and go backwards.",
  ["Put all lights and the street ends in order and link neighbours.", "The answer after the last light is the largest gap now.",
   "Remove lights in reverse order: each removal joins its two neighbours' gaps; update the maximum.", "Print the answers in the original order."],
  "Street 8 with lights 3 6 2: answers 5 3 3.",
  "Recomputing every gap after each light, which is O(n²).")

q("2162", "Children 1..n stand in a circle. Going round, every second child is removed. Print the order of removal.",
  "Simulate with a queue: skip one, remove one; O(n).",
  "A queue models the circle: send the skipped child to the back and remove the next one.",
  ["Put 1..n in a double-ended queue.", "Repeat: move the front child to the back, then remove the new front and print it."],
  "n = 7 gives 2 4 6 1 5 3 7.",
  "Removing from the middle of an ordinary list, which is slow for large n.")

q("2163", "Like the previous task, but each time k children are skipped before one is removed (n up to 2·10⁵).",
  "Fenwick tree with ‘find the t-th child still in’; O(n log n).",
  "Keep which children remain in a Fenwick tree. The next child to remove is the ((cur + k) mod remaining)-th remaining one.",
  ["Store 1 for each child still in the circle.", "cur = (cur + k) mod remaining.", "Find the (cur + 1)-th remaining child by walking down the tree; remove it."],
  "n = 7, k = 2 gives 3 6 2 7 5 1 4; random cases matched a slow simulation.",
  "Forgetting that k can be 0 or larger than the number left.")

q("2168", "For each of n ranges [l, r], say whether it contains another range and whether another range contains it.",
  "Sort by start, ends descending; running max and min; O(n log n).",
  "Sorted by start (longer first on ties), a range is inside an earlier one exactly when some earlier end reaches at least its end.",
  ["Sort by (l, −r).", "Forwards: if the largest earlier end ≥ r, it is contained.", "Backwards: if the smallest later end ≤ r, it contains one.",
   "Two identical ranges contain each other, so mark both."],
  "Ranges 1–6, 2–4, 4–8, 3–6: contains 1 0 0 0, contained 0 1 0 1.",
  "Missing identical ranges, which the running checks alone miss for one copy.")

q("2169", "For each range, count how many other ranges it contains and how many contain it.",
  "Sort plus a Fenwick tree over end points; O(n log n).",
  "Process ranges so that every candidate has already been added, then count those with a suitable end.",
  ["Contains: sort by start descending, end ascending. When a range comes, earlier ones start no earlier; count those that end no later.",
   "Contained by: sort by start ascending, end descending; count earlier ones that end no earlier.",
   "Treat identical ranges as one group so each copy counts the others."],
  "Random small sets of ranges matched a count of all pairs.",
  "Counting the range itself.")

q("1164", "Each hotel customer stays from day a to day b. A room can be reused the day after a guest leaves. Find the fewest rooms and give each customer a room.",
  "Sort by arrival; heap of rooms by leaving day; O(n log n).",
  "When a customer arrives, reuse any room whose guest has already left; otherwise open a new room.",
  ["Sort customers by arrival.", "Free every room whose leaving day is before today's arrival.",
   "Give a free room if there is one, otherwise a new one. Push its new leaving day."],
  "Stays 1–2, 2–4, 4–4 need 2 rooms; random cases were checked for clashes and the right count.",
  "Reusing a room on the guest's leaving day; the next guest may only arrive the day after.")

q("1620", "n machines take k₁, …, kₙ seconds per product. What is the shortest time to make t products together?",
  "Binary search on the time; O(n log answer).",
  "Given a time T, the products made are Σ T // kᵢ, which only grows with T. So search for the first T that is enough.",
  ["Low = 0, high = (fastest machine time) × t, which surely suffices.", "Check the middle: if Σ T // kᵢ ≥ t, the answer is at most T; otherwise more."],
  "Machines 3 2 5 and t = 7 need 8 seconds.",
  "Setting high too small, or using the slowest machine × t, which can overflow 64-bit numbers in C++.")

q("1630", "Tasks have a duration and a deadline. Doing them one after another, each task earns deadline − finishing time (possibly negative). What is the largest total?",
  "Do shortest tasks first; O(n log n).",
  "The deadlines add up to the same total whatever the order, so we only need to make the sum of finishing times as small as possible, which shortest-first does.",
  ["Total reward = Σ deadlines − Σ finishing times.", "Sort by duration and add up the finishing times.", "Subtract from the sum of deadlines."],
  "Tasks (6, 10), (8, 15), (5, 12) give 2.",
  "Sorting by deadline, which feels natural but does not minimise finishing times.")

q("1631", "Two children read the same n books, each taking tᵢ minutes per book, and the same book cannot be read by both at once. What is the least time for both to finish all books?",
  "max(total, 2 × longest).",
  "Each child needs the total time at least. If one book is longer than all the others together, they must wait for each other on it.",
  ["Each child reads every book, so the time is at least the total.", "The longest book is read twice, never at the same time, so the time is at least 2 × longest.",
   "One of the two always fits: let one child start with the longest book while the other reads the rest."],
  "Books 2 8 3 give 16 (2 × 8 > 13).",
  "Answering just the total and forgetting the long-book case.")

q("1641", "Find three different positions whose values add to x (n up to 5000), or print IMPOSSIBLE.",
  "Sort, fix one, two pointers for the other two; O(n²).",
  "After sorting, for a fixed first value the other two can be found by moving pointers from both ends inwards.",
  ["Sort (value, original position).", "For each i, set lo = i + 1, hi = n − 1.", "If the sum is too small move lo right; too big, move hi left; equal, done."],
  "2 7 5 1 with x = 8: 1 + 2 + 5, positions 4, 1, 3.",
  "Printing sorted positions instead of the original ones.")

q("1642", "Find four different positions whose values add to x (n up to 1000), or print IMPOSSIBLE.",
  "Meet in the middle with pair sums; O(n²).",
  "Split the four into two pairs (i, j) with j before b, and (b, c). Store sums of earlier pairs and look up the missing part.",
  ["Go through b from left to right.", "For each c > b, look up x − a[b] − a[c] among stored pair sums with both positions before b.",
   "Then store all pairs (i, b) with i < b."],
  "Random small arrays matched an exhaustive search.",
  "Storing pairs that overlap with b or c, which can reuse a position.")

q("1645", "For each position, find the nearest position to its left with a smaller value (0 if none).",
  "Monotonic stack; O(n).",
  "A value that is not smaller than a later one can never be the answer again, so throw it away.",
  ["Keep a stack of positions with increasing values.", "For a new value, pop while the top value is ≥ it.", "The top is the answer (or 0); then push the new position."],
  "2 5 1 4 8 3 2 5 gives 0 1 0 3 4 3 3 7.",
  "Popping only larger values and keeping equal ones, which gives equal values as ‘smaller’.")

q("1660", "All values are positive. Count the stretches of consecutive values that add up to exactly x.",
  "Two pointers; O(n).",
  "With positive numbers, extending a window only increases its sum, so the left end only moves forward.",
  ["Add a[right] to the sum.", "While the sum is above x, remove a[left] and move left on.", "If the sum is x, count it."],
  "2 4 1 2 7 with x = 7 gives 3.",
  "Using this on arrays with negative numbers, where it breaks (that is the next task).")

q("1661", "Values can be negative. Count the stretches that add up to exactly x.",
  "Prefix sums with a counter; O(n).",
  "A stretch from i + 1 to j adds to x exactly when prefix[j] − prefix[i] = x. So count earlier prefix sums equal to prefix[j] − x.",
  ["Start with prefix sum 0 seen once.", "For each new prefix s, add the count of earlier prefixes equal to s − x.", "Then record s."],
  "Random arrays with negatives matched a count of all stretches.",
  "Forgetting to count the empty prefix 0, which misses stretches starting at position 1.")

q("1662", "Count the stretches whose sum is divisible by n (the array length).",
  "Count prefix sums by remainder; O(n).",
  "Two prefix sums with the same remainder mod n differ by a multiple of n.",
  ["Track prefix sums mod n, with remainder 0 seen once at the start.", "For each new remainder, add how many earlier prefixes had it.", "Python's % already gives a remainder from 0 to n − 1 for negatives."],
  "3 1 2 7 4 (n = 5) gives 1.",
  "In C++ or Java, negative numbers give negative remainders; add n before taking % again.")

q("1085", "Split an array of positive numbers into k consecutive parts so that the largest part sum is as small as possible.",
  "Binary search on the answer with a greedy check; O(n log total).",
  "If a limit L allows k or fewer parts, every larger limit does too. Greedily fill each part up to L to count the parts needed.",
  ["Search L between max(a) and sum(a).", "Count parts by starting a new part whenever adding the next number would pass L.", "Keep the smallest L needing at most k parts."],
  "2 4 7 3 5 with k = 3 gives 8 (2 4 | 7 | 3 5).",
  "Starting the search below max(a), where no split is possible.")

q("1632", "A club of k members watches movies (start, end). Each member watches whole movies one at a time. What is the largest number of movies watched in total?",
  "Sort by end; give each movie to the member free latest but in time; O(n log n) with a balanced tree (O(n·k) worst case with a sorted list).",
  "Take movies in order of end time. Among members free by the start, use the one who became free last, so members free earlier stay available for earlier-starting movies.",
  ["Sort movies by end time.", "Keep the members' free times in sorted order.",
   "Find the last free time ≤ start. If there is one, that member watches the movie and their free time becomes its end."],
  "Random small cases matched an exhaustive search over all assignments.",
  "Giving the movie to any free member, which can waste someone who was free early.")

q("1644", "Find the largest sum of consecutive values whose length is between a and b.",
  "Prefix sums with a sliding-window minimum; O(n).",
  "A stretch ending at r has sum prefix[r] − prefix[j] with r − b ≤ j ≤ r − a. So we need the smallest prefix in a moving window.",
  ["Compute prefix sums.", "As r grows, add j = r − a to a deque that keeps increasing prefix values; drop indices older than r − b.",
   "The front of the deque gives the best j; update the answer."],
  "Random arrays matched a check of all allowed stretches.",
  "Letting the stretch be shorter than a by adding j too early.")
