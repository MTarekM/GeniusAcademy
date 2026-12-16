"""Genius Academy Tactics Olympiad Mock 1: 20 original positions, White to move and mate.

Every position was composed by Genius Academy (patterns such as the back-rank, smothered
and Arabian mates are ideas, not anyone's text) or found by our own computer search.
tools/validate-mocks.mjs proves each answer with the site's own rules engine: the stated
first move forces mate in the stated number of moves, no shorter mate exists, and for a
mate in two or three no other first move works."""
from common import save

P = []
def add(topic, fen, mate_in, key, idea, steps, line, check, trap, also=()):
    n = len(P) + 1
    word = {1: "one", 2: "two", 3: "three"}[mate_in]
    P.append({"n": n, "type": "move", "topic": topic, "points": mate_in, "fen": fen, "mate_in": mate_in,
              "statement": f"White to move and mate in {word}." + (" Any mating move counts." if mate_in == 1 else " Enter White's first move."),
              "answer": key, "accept": [key, *also],
              "solution": {"idea": idea, "steps": steps, "answer": line, "check": check, "trap": trap}})

# ---------- Mates in one (1 point each) ----------
add("Back-rank mate", "6k1/pp3ppp/2n5/q7/8/2N5/PPQ2PPP/4R1K1 w - - 0 1", 1, "Re8#",
 "Black's king is boxed in by its own pawns on f7, g7 and h7, so a check along the back rank cannot be escaped.",
 ["Re8+ gives check along the 8th rank.",
  "The king's only free squares, f8 and h8, are on that rank, so the rook covers them too.",
  "No Black piece can take the rook or block on f8: the queen on a5 and the knight on c6 reach neither e8 nor f8."],
 "1. Re8#", "Black has only two pieces besides the king and pawns; check each one against e8 and f8 and you see neither helps.",
 "Qxh7+ looks forceful, but the queen is unprotected on h7 and the king simply takes it.")

add("Queen and bishop battery", "5rk1/5ppp/8/7Q/8/3B4/5PPP/6K1 w - - 0 1", 1, "Qxh7#",
 "The bishop on d3 already aims at h7, so the queen can land there with protection.",
 ["Qxh7+ takes the pawn with check.",
  "The king cannot take the queen, because the bishop on d3 guards h7 along d3, e4, f5, g6.",
  "f8 is blocked by Black's own rook, h8 is next to the queen, and f7 and g7 hold Black's own pawns."],
 "1. Qxh7#", "Count the king's squares one by one: f8, h8, f7, g7, h7. Each is blocked or covered.",
 "Bxh7+ wins the pawn with check, but the king slips to h8 and the queen no longer has a protected square on h7.")

add("Smothered mate", "r5rk/pp4pp/1q6/6N1/8/8/PPP2PPP/3Q2K1 w - - 0 1", 1, "Nf7#",
 "A king surrounded by its own pieces cannot run, and a knight's check cannot be blocked.",
 ["Nf7+ attacks h8.",
  "The king's neighbours g8, g7 and h7 are all occupied by Black's own rook and pawns.",
  "A knight check cannot be blocked, and nothing Black has attacks f7: the queen on b6 does not see it and the rooks do not reach it."],
 "1. Nf7#", "Look for any Black piece that could capture on f7; there is none.",
 "Hunting for a queen check: there is none here, and a quiet queen move like Qd8 is just taken by a rook.")

add("Anastasia's mate", "5r2/4Nppk/8/8/8/3R4/5PPP/6K1 w - - 0 1", 1, "Rh3#",
 "The knight on e7 takes g6 and g8 from the king, so a rook check on the h-file finishes it.",
 ["Rh3+ checks along the open h-file.",
  "h8 and h6 are on the rook's file; g8 and g6 are covered by the knight on e7; g7 holds Black's own pawn.",
  "No Black piece can block on h4, h5 or h6 or capture the rook."],
 "1. Rh3#", "The rook is far from the king, so Black would need a blocker; the rook on f8 cannot reach the h-file in one move.",
 "Moving the knight first throws away the guard of g6 and g8, and then a rook check is no longer mate.")

add("Arabian mate", "5r1k/R7/p4N2/1p6/8/8/5PPP/6K1 w - - 0 1", 1, "Rh7#",
 "Rook and knight together: the knight on f6 guards h7 and g8, the rook arrives on h7.",
 ["Rh7+ slides along the empty 7th rank and checks the king.",
  "The king cannot take the rook, because the knight on f6 protects h7.",
  "g8 is covered by the knight and g7 by the rook, so the king has no square."],
 "1. Rh7#", "The rook on f8 cannot capture h7 or block, since the rook is right next to the king.",
 "Using the knight first, for example to attack the rook on f8, removes the guard of h7 and g8.")

add("Boden's mate", "2kr3r/p2p4/1p6/8/5B2/8/PPP1BPPP/6K1 w - - 0 1", 1, "Ba6#",
 "Two bishops on crossing diagonals can mate a castled king whose own pieces block its escape.",
 ["Ba6+ checks along a6, b7, c8; b7 is empty.",
  "The bishop on f4 covers c7 and b8 along f4, e5, d6, c7, b8.",
  "d8 holds Black's rook and d7 Black's pawn, and b7 is covered by the bishop on a6.",
  "Nothing can capture on a6 or block on b7."],
 "1. Ba6#", "The pawn on b6 cannot take a6 (pawns capture diagonally forward, towards White).",
 "Moving the f4 bishop: it must stay to cover b8 and c7, or the king escapes.")

add("Queen and knight mate", "2r3k1/5p1p/8/4QN2/8/8/5PPP/6K1 w - - 0 1", 1, "Qg7#",
 "The knight on f5 guards g7, so the queen can check from right next to the king.",
 ["Qg7+ checks from g7, arriving along e5, f6, g7.",
  "The king cannot take the queen, because the knight on f5 protects g7.",
  "f8 and h8 are covered by the queen; f7 and h7 hold Black's own pawns."],
 "1. Qg7#", "Black's rook on c8 cannot reach g7 or block, since the queen is touching the king.",
 "Qb8+ or Qe8+ look like back-rank mates, but the rook on c8 simply captures the queen.")

# ---------- Mates in two (2 points each) ----------
add("Back-rank mate", "3q2k1/5ppp/8/8/8/8/4RPPP/4R1K1 w - - 0 1", 2, "Re8+",
 "Two attackers against one defender: White's doubled rooks beat Black's single guard of e8.",
 ["1. Re8+ checks. The king cannot move: f8 and h8 are covered along the 8th rank.",
  "So Black must take: 1... Qxe8.",
  "2. Rxe8# The second rook recaptures with the same back-rank mate."],
 "1. Re8+ Qxe8 2. Rxe8#", "Black's only legal reply to 1. Re8+ is Qxe8, so there is no defence to check.",
 "A slow move like h3 lets Black play ...g6 or ...h6, making an escape square, and the mate is gone.")

add("Anastasia's mate", "5r1k/4Nppp/8/7Q/8/3R4/5PPP/6K1 w - - 0 1", 2, "Qxh7+",
 "Sacrifice the queen to drag the king to h7, where the knight and rook mate it.",
 ["1. Qxh7+ The king cannot go to g8, which the knight on e7 covers, so it must take.",
  "1... Kxh7",
  "2. Rh3# The h-file is now open; g6 and g8 are covered by the knight and g7 is Black's own pawn."],
 "1. Qxh7+ Kxh7 2. Rh3#", "After 1... Kxh7 count the king's squares: h6, h8 (rook), g6, g8 (knight), g7 (own pawn).",
 "1. Ng6+? looks natural, but after 1... Kg8 the king escapes and there is no mate.")

add("Smothered mate", "r6k/6pp/7N/8/2Q5/8/5PPP/6K1 w - - 0 1", 2, "Qg8+",
 "Force Black's rook onto g8 so that the king is completely smothered, then the knight checks from f7.",
 ["1. Qg8+ The king cannot take, because the knight on h6 guards g8.",
  "1... Rxg8 is forced.",
  "2. Nf7# The king's neighbours g8, g7 and h7 are all Black's own pieces, and a knight check cannot be blocked."],
 "1. Qg8+ Rxg8 2. Nf7#", "Black has exactly one legal move after 1. Qg8+, so the line is forced.",
 "1. Nf7+? Kg8 and the king escapes; the queen sacrifice has to come first.")

add("Lolli's mate", "5rk1/5p1p/5Pp1/8/8/8/3Q1PPP/6K1 w - - 0 1", 2, "Qh6",
 "The pawn on f6 guards g7, so a queen on g7 would be mate. Bring the queen to h6, from where it reaches g7.",
 ["1. Qh6 is quiet (not a check) and threatens 2. Qg7#.",
  "Black cannot cover g7: no Black piece reaches it.",
  "Rook moves, ...g5 and ...Kh8 all allow 2. Qg7# (after ...Kh8, 2. Qxf8# also works)."],
 "1. Qh6 (any) 2. Qg7#", "Try every Black reply: the king has no safe square and nothing can guard g7.",
 "1. Qd8? is met by ...Rxd8. The winning move is not a check, which is why it is easy to miss.")

add("King joins the attack", "6k1/2Q5/6pp/4K2p/8/P7/7B/8 w - - 0 1", 2, "Kf6",
 "Use your king as an attacker: from f6 it takes e7, f7 and g7 away from Black's king.",
 ["1. Kf6 is a quiet king move.",
  "If 1... Kh8, then 2. Qg7#: the queen is protected by the king.",
  "If 1... Kf8, then 2. Qd8# (Qc8# and Qb8# also work): the king on f6 covers e7, f7 and g7.",
  "If Black moves a pawn, 2. Qg7# again."],
 "1. Kf6 (any) 2. Qg7# or 2. Qd8#", "Every Black reply has a mate, and the king on f6 is safe: no Black piece attacks it.",
 "1. Qd8+? (or Qb8+, Qc8+) Kf7 and the king walks out through f7. The king must take f7 first.")

add("Quiet queen move", "8/p5nQ/k7/8/8/2K1P3/6R1/8 w - - 0 1", 2, "Qb1",
 "Shut the b-file with the queen, then the rook mates on the a-file.",
 ["1. Qb1 covers b5, b6 and b7 along the b-file and threatens 2. Ra2#.",
  "If 1... Ka5, the king on c3 covers b4, so 2. Ra2# is still mate.",
  "Knight moves change nothing: 2. Ra2#."],
 "1. Qb1 (any) 2. Ra2#", "With the queen on b1, the king's squares are a5 (rook), b5 to b7 (queen) and a7 (own pawn).",
 "1. Ra2+? Kb7 and the king escapes along the b-file; the queen must close it first.")

add("Quiet bishop move", "2k1r3/Q2p4/4p3/8/2K5/B7/8/8 w - - 0 1", 2, "Bd6",
 "The queen has mating squares on b8 and c7 but needs support there. The bishop on d6 gives it.",
 ["1. Bd6 is quiet and guards b8, c7 and e7.",
  "Now 2. Qb8#, 2. Qc7# and 2. Qa8# are all threats.",
  "If 1... Kd8, then 2. Qb8#: c7 and e7 are covered by the bishop.",
  "Rook moves and ...e5 do not stop 2. Qb8#."],
 "1. Bd6 (any) 2. Qb8#", "After 1. Bd6, check 1... Kd8, the king's only move, and you find the mate on b8.",
 "1. Qb8+? Kxb8 because the queen is unprotected, and 1. Qa8+? Kc7 lets the king out.")

add("Rook around the pawn", "8/k7/2p4p/8/8/P7/7K/1RR5 w - - 0 1", 2, "Rc4",
 "The rook on b1 already fences the king on the a-file. The other rook needs to reach the a-file, but White's own a3 pawn blocks it from a1.",
 ["1. Rc4 is quiet and threatens 2. Ra4#.",
  "Whatever Black plays (...Ka8, ...Ka6, ...c5 or ...h5), 2. Ra4# follows.",
  "On a4 the rook checks along the a-file, while the rook on b1 covers b6, b7 and b8."],
 "1. Rc4 (any) 2. Ra4#", "After 1... Ka6 2. Ra4#, the king cannot take on a4 because it is two squares away.",
 "1. Rxc6? grabs a pawn, but after 1... h5 the check 2. Ra6+ is met by Kxa6. 1. Rb7+? Ka8 also fails.")

add("Quiet queen move", "7Q/k7/3p1B2/pp6/5K2/8/3P4/8 w - - 0 1", 2, "Qc8",
 "Take every square around the king except b6, then the bishop checks along the a7 to d4 diagonal.",
 ["1. Qc8 covers a8, b8, b7 and a6 and threatens 2. Bd4#.",
  "If 1... Kb6, then 2. Bd4# all the same: c5 is covered by the bishop and c6, c7, b7 and a6 by the queen.",
  "Pawn moves (...d5, ...a4, ...b4) do not help: 2. Bd4#."],
 "1. Qc8 (any) 2. Bd4#", "The check from d4 cannot be blocked: no Black piece can reach c5 or b6.",
 "1. Bd4+? Kb7 and the king escapes. The queen must take b7 first.")

# ---------- Mates in three (3 points each) ----------
add("Smothered mate", "r5k1/5Npp/8/8/2Q5/8/5PPP/6K1 w - - 0 1", 3, "Nh6+",
 "A double check drives the king into the corner, then the queen sacrifice smothers it.",
 ["1. Nh6+ is a double check: the knight checks from h6 and the queen on c4 now checks along c4, d5, e6, f7, g8. The king must move.",
  "If 1... Kf8, then 2. Qf7#: the knight on h6 protects f7.",
  "If 1... Kh8, then 2. Qg8+! The king cannot take, because the knight guards g8.",
  "2... Rxg8 3. Nf7#"],
 "1. Nh6+ Kh8 2. Qg8+ Rxg8 3. Nf7#", "Against a double check only a king move helps, and both king moves lose.",
 "1. Qc8+? Rxc8 loses the queen for nothing. The knight's discovered double check is the only start.")

add("King walks in", "8/p6k/p7/8/2P1K3/2B2NR1/8/8 w - - 0 1", 3, "Kf5",
 "The rook on g3 and the bishop on c3 have nearly trapped the king. The White king comes to f5 to protect a rook on g6.",
 ["1. Kf5 is quiet. Black has only two kinds of move.",
  "If 1... Kh6, then 2. Rh3# at once.",
  "If 1... a5, then 2. Rg6! The rook, protected by the king, covers g7, g8 and h6, and the bishop covers h8.",
  "2... a4 3. Ng5#"],
 "1. Kf5 a5 2. Rg6 a4 3. Ng5#", "After 2. Rg6, the king on h7 has no square at all, so the knight's check is mate.",
 "1. Ng5+? blocks your own rook's g-file and 1... Kg8 escapes. 1. Rh3+? Kg8 also lets it out.")

add("Battery on the long diagonal", "8/2p4k/8/5p2/2P5/2B4K/8/3Q4 w - - 0 1", 3, "Qg1",
 "The bishop on c3 guards g7. Put the queen on the g-file, and Qg7 is mate as soon as the king cannot run to h6 and beyond.",
 ["1. Qg1 is quiet and threatens 2. Qg7#.",
  "Pawn moves allow 2. Qg7# at once.",
  "If 1... Kh6, then 2. Kh4! This quiet move takes g5 and h5 from the king.",
  "Whatever Black plays now, 3. Qg7#."],
 "1. Qg1 Kh6 2. Kh4 (any) 3. Qg7#", "In the final position the king on h6 or h7 meets the protected queen on g7 with h5 and g5 covered by White's king.",
 "1. Qh5+? Kg8 and 1. Qd7+? Kg6 both let the king run.")

add("Two rooks on two files", "2R5/3p4/k7/2p3pK/8/8/5P2/3R4 w - - 0 1", 3, "Rb8",
 "One rook guards the b-file, the other mates on the a-file.",
 ["1. Rb8 is quiet. Now the b-file is closed and 2. Ra1# is threatened.",
  "Most replies (pawn moves) allow 2. Ra1# at once.",
  "The toughest defence is 1... Ka7, attacking the rook. Then 2. Rb3! keeps the b-file closed from a safe distance.",
  "Whatever Black plays, 3. Ra1#. After 1... Ka5 the same idea works: 2. Rb2 and 3. Ra1#."],
 "1. Rb8 Ka7 2. Rb3 (any) 3. Ra1#", "In the final position the king on the a-file has b6, b7 and b8 covered by the rook on the b-file.",
 "1. Ra1+? Kb7 and 1. Ra8+? Kb7: a check now lets the king out through the b-file.")

assert len(P) == 20 and sum(p["points"] for p in P) == 37

paper = {"id": "chess-tactics-mock-1", "competition": "chess-tactics", "title": "Tactics Olympiad Mock 1",
 "minutes": 60,
 "instructions": ["Every position is White to move.",
  "Enter White's first move in algebraic notation, for example Qh7, Nf7 or Rxe8 (capital letter for the piece, nothing for a pawn), or tap the piece and then its square on the board.",
  "A mate in two or three may start with a quiet move that is not a check.",
  "Only the first move is marked. It counts only if it forces mate in the stated number of moves against any defence; for a mate in one, any mating move counts.",
  "1 point for a mate in one, 2 for a mate in two, 3 for a mate in three (maximum 37)."],
 "scoring": {"mode": "per_item", "correct": 1, "wrong": 0, "blank": 0},
 "scaled_note": "Points: 1 for a mate in one, 2 for a mate in two, 3 for a mate in three (maximum 37).",
 "problems": P}
save("content/mocks/chess/chess-tactics-mock-1.json", paper)
