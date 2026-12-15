// Tests for the chess rules engine (assets/js/chess-rules.js) and the chess content:
// 1. perft counts against published reference numbers,
// 2. every chess-bank solution line is legal from its FEN, and mate puzzles really end in mate,
// 3. every lesson "chess" block has a valid FEN and a legal solution line.
// Usage: node tools/test-chess.mjs [--report]   (--report lists problems without failing on bank data)
import fs from "node:fs";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const { Game } = require("../assets/js/chess-rules.js");
const readJson = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url), "utf8"));
const report = process.argv.includes("--report");
const errors = [];

const PERFT = [
  ["rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1", [20, 400, 8902]],
  ["r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq - 0 1", [48, 2039]],
  ["8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - - 0 1", [14, 191, 2812]],
  ["r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq - 0 1", [6, 264, 9467]],
  ["rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ - 1 8", [44, 1486]],
];
for (const [fen, want] of PERFT) want.forEach((w, d) => { const n = new Game(fen).perft(d + 1); if (n !== w) errors.push(`perft ${d + 1} of ${fen}: ${n}, expected ${w}`); });

// Play a line; return {ok, game, at} where at is the index of the first illegal move.
function play(fen, moves) {
  let g; try { g = new Game(fen); } catch (e) { return { ok: false, at: -1, why: "bad FEN: " + e.message }; }
  for (let i = 0; i < moves.length; i++) if (!g.move(moves[i])) return { ok: false, at: i, game: g, why: `move ${i + 1} (${moves[i]}) is not legal` };
  return { ok: true, game: g };
}
// For a mate-in-n puzzle whose stored line is shorter than the mate: does every reply allow mate in the remaining moves?
function forcesMate(g, n) {
  if (g.isCheckmate()) return true;
  if (n <= 0) return false;
  for (const m of g._legal()) {
    const u = g._make(m); let ok;
    if (g.inCheck() && g._legal().length === 0) ok = true;
    else if (n === 1) ok = false;
    else ok = g._legal().length > 0 && g._legal().every(r => { const v = g._make(r); const res = forcesMate(g, n - 1); g._unmake(v); return res; });
    g._unmake(u); if (ok) return true;
  }
  return false;
}

const bank = { legal: 0, illegal: 0, mateOk: 0, mateBad: 0, total: 0 };
const manifest = readJson("../content/bank/manifest.v1.json");
for (const shard of [...manifest.shards, ...(manifest.imported_shards || [])].filter(s => s.track === "chess")) {
  for (const p of readJson("../" + shard.file).records) {
    if (!p.chess) continue;
    bank.total++;
    const sol = p.chess.solution_uci || [];
    const r = play(p.chess.fen, sol);
    if (!r.ok) { bank.illegal++; errors.push(`bank ${p.id}: ${r.why}`); continue; }
    bank.legal++;
    if (p.chess.mate_in) {
      const g = r.game, userMoves = Math.ceil(sol.length / 2), left = p.chess.mate_in - userMoves;
      // after the stored line the opponent is to move (or the game is over); every reply must allow mate in `left` more moves
      const ok = g.isCheckmate() || (left > 0 && g._legal().length > 0 && g._legal().every(m => { const u = g._make(m); const res = forcesMate(g, left); g._unmake(u); return res; }));
      if (ok) bank.mateOk++; else { bank.mateBad++; errors.push(`bank ${p.id}: line does not force mate in ${p.chess.mate_in}`); }
    }
  }
}

let blocks = 0;
const lessonIndex = readJson("../content/lessons.v1.json");
for (const e of lessonIndex.lessons || []) {
  const l = e.file ? readJson("../" + e.file) : e;
  for (const s of l.sections || []) for (const b of s.blocks || []) {
    if (b.type !== "chess") continue;
    blocks++;
    const r = play(b.fen, b.solution || []);
    if (!r.ok) errors.push(`lesson ${l.unit} chess block: ${r.why}`);
    else if (b.mateIn && !r.game.isCheckmate()) errors.push(`lesson ${l.unit} chess block: line does not end in mate`);
  }
}

console.log(`Chess rules perft: ${PERFT.length} reference positions checked.`);
console.log(`Chess bank: ${bank.total} positions | solution lines legal: ${bank.legal} | illegal: ${bank.illegal} | mate claims verified: ${bank.mateOk} | not verified: ${bank.mateBad}`);
console.log(`Lesson chess blocks: ${blocks}`);
const fatal = report ? errors.filter(e => !e.startsWith("bank ")) : errors;
if (errors.length) { console.log(errors.slice(0, 30).join("\n")); if (errors.length > 30) console.log(`... ${errors.length - 30} more`); }
if (fatal.length) { console.error("Chess tests FAILED."); process.exit(1); }
console.log("Chess tests passed.");
