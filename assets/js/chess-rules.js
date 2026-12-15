/* Genius Academy chess rules: legal move generation, SAN and FEN.
   Written for Genius Academy (no third-party code). Works as a plain <script>
   (window.GAChessRules) and in Node (module.exports) for the content tests.
   Squares are indexed 0..63 from a8 (0) to h1 (63), the same order as a FEN. */
(function (root) {
  "use strict";
  const FILES = "abcdefgh";
  const START = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1";
  const sqName = i => FILES[i & 7] + (8 - (i >> 3));
  const sqIndex = s => { if (!/^[a-h][1-8]$/.test(s)) return -1; return (8 - +s[1]) * 8 + FILES.indexOf(s[0]); };
  const colorOf = p => p ? (p === p.toUpperCase() ? "w" : "b") : null;
  const typeOf = p => p ? p.toLowerCase() : null;
  const KN = [[-2, -1], [-2, 1], [-1, -2], [-1, 2], [1, -2], [1, 2], [2, -1], [2, 1]];
  const KG = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]];
  const DIAG = [[-1, -1], [-1, 1], [1, -1], [1, 1]], ORTH = [[-1, 0], [1, 0], [0, -1], [0, 1]];
  const at = (r, f) => (r < 0 || r > 7 || f < 0 || f > 7) ? -1 : r * 8 + f;
  // Rook home squares: a move from or to one clears that castling right.
  const CASTLE_ROOK = { 63: "K", 56: "Q", 7: "k", 0: "q" };

  function parseFen(fen) {
    const parts = String(fen || "").trim().split(/\s+/);
    const rows = (parts[0] || "").split("/");
    if (rows.length !== 8) throw new Error("FEN must have 8 ranks");
    const board = [];
    for (const row of rows) {
      let n = 0;
      for (const c of row) {
        if (/[1-8]/.test(c)) { for (let k = 0; k < +c; k++) board.push(null); n += +c; }
        else if (/[prnbqkPRNBQK]/.test(c)) { board.push(c); n++; }
        else throw new Error("Bad FEN character " + c);
      }
      if (n !== 8) throw new Error("FEN rank does not have 8 squares");
    }
    const turn = parts[1] === "b" ? "b" : "w";
    const castling = (parts[2] && parts[2] !== "-") ? parts[2].replace(/[^KQkq]/g, "") : "";
    const ep = parts[3] && parts[3] !== "-" ? sqIndex(parts[3]) : -1;
    return { board, turn, castling, ep, half: +(parts[4] || 0) || 0, full: +(parts[5] || 1) || 1 };
  }

  class Game {
    constructor(fen) { this.load(fen || START); }
    load(fen) { const s = parseFen(fen); Object.assign(this, s); this.history = []; return this; }
    get(sq) { const i = typeof sq === "number" ? sq : sqIndex(sq); const p = this.board[i]; return p ? { type: typeOf(p), color: colorOf(p) } : null; }
    turnColor() { return this.turn; }
    fen() {
      const rows = [];
      for (let r = 0; r < 8; r++) {
        let s = "", e = 0;
        for (let f = 0; f < 8; f++) { const p = this.board[r * 8 + f]; if (!p) e++; else { if (e) s += e; e = 0; s += p; } }
        rows.push(s + (e ? e : ""));
      }
      // Only print an en passant square when a capture there is actually possible.
      let ep = "-";
      if (this.ep >= 0 && this.pseudo().some(m => m.flags === "e")) ep = sqName(this.ep);
      return rows.join("/") + " " + this.turn + " " + (this.castling || "-") + " " + ep + " " + this.half + " " + this.full;
    }
    kingSquare(color) { const k = color === "w" ? "K" : "k"; return this.board.indexOf(k); }
    // Is square i attacked by side `by`?
    attacked(i, by) {
      const b = this.board, r = i >> 3, f = i & 7, up = by === "w" ? 1 : -1;
      const P = by === "w" ? "P" : "p", N = by === "w" ? "N" : "n", K = by === "w" ? "K" : "k";
      const B = by === "w" ? "B" : "b", R = by === "w" ? "R" : "r", Q = by === "w" ? "Q" : "q";
      // a white pawn attacking i sits one rank below it (higher row index)
      for (const df of [-1, 1]) { const j = at(r + up, f + df); if (j >= 0 && b[j] === P) return true; }
      for (const [dr, df] of KN) { const j = at(r + dr, f + df); if (j >= 0 && b[j] === N) return true; }
      for (const [dr, df] of KG) { const j = at(r + dr, f + df); if (j >= 0 && b[j] === K) return true; }
      for (const [dirs, a, c] of [[DIAG, B, Q], [ORTH, R, Q]]) for (const [dr, df] of dirs) {
        let rr = r + dr, ff = f + df;
        while (rr >= 0 && rr < 8 && ff >= 0 && ff < 8) { const p = b[rr * 8 + ff]; if (p) { if (p === a || p === c) return true; break; } rr += dr; ff += df; }
      }
      return false;
    }
    inCheck(color) { const c = color || this.turn, k = this.kingSquare(c); return k >= 0 && this.attacked(k, c === "w" ? "b" : "w"); }
    pseudo() {
      const b = this.board, me = this.turn, them = me === "w" ? "b" : "w", out = [];
      const add = (from, to, flags, promo) => {
        const m = { from, to, piece: typeOf(b[from]), color: me, captured: flags === "e" ? "p" : typeOf(b[to]) || undefined, flags };
        if (promo) for (const q of "qrbn") out.push(Object.assign({}, m, { promotion: q })); else out.push(m);
      };
      for (let i = 0; i < 64; i++) {
        const p = b[i]; if (!p || colorOf(p) !== me) continue;
        const t = typeOf(p), r = i >> 3, f = i & 7;
        if (t === "p") {
          const dir = me === "w" ? -1 : 1, startRow = me === "w" ? 6 : 1, lastRow = me === "w" ? 0 : 7;
          const one = at(r + dir, f);
          if (one >= 0 && !b[one]) {
            add(i, one, "n", (one >> 3) === lastRow);
            const two = at(r + 2 * dir, f);
            if (r === startRow && !b[two]) add(i, two, "b");
          }
          for (const df of [-1, 1]) {
            const j = at(r + dir, f + df); if (j < 0) continue;
            if (b[j] && colorOf(b[j]) === them) add(i, j, "c", (j >> 3) === lastRow);
            else if (j === this.ep && !b[j]) add(i, j, "e");
          }
        } else if (t === "n" || t === "k") {
          for (const [dr, df] of (t === "n" ? KN : KG)) {
            const j = at(r + dr, f + df); if (j < 0) continue;
            if (!b[j]) add(i, j, "n"); else if (colorOf(b[j]) === them) add(i, j, "c");
          }
          if (t === "k") {
            const home = me === "w" ? 60 : 4, cs = this.castling;
            if (i === home) {
              const K = me === "w" ? "K" : "k", Q = me === "w" ? "Q" : "q", R = me === "w" ? "R" : "r";
              if (cs.includes(K) && b[home + 3] === R && !b[home + 1] && !b[home + 2]) add(i, home + 2, "k");
              if (cs.includes(Q) && b[home - 4] === R && !b[home - 1] && !b[home - 2] && !b[home - 3]) add(i, home - 2, "q");
            }
          }
        } else {
          const dirs = t === "b" ? DIAG : t === "r" ? ORTH : DIAG.concat(ORTH);
          for (const [dr, df] of dirs) {
            let rr = r + dr, ff = f + df;
            while (rr >= 0 && rr < 8 && ff >= 0 && ff < 8) {
              const j = rr * 8 + ff;
              if (!b[j]) add(i, j, "n"); else { if (colorOf(b[j]) === them) add(i, j, "c"); break; }
              rr += dr; ff += df;
            }
          }
        }
      }
      return out;
    }
    // Apply a move object without any legality check; returns an undo record.
    _make(m) {
      const b = this.board, undo = { m, board: null, turn: this.turn, castling: this.castling, ep: this.ep, half: this.half, full: this.full };
      undo.board = b.slice();
      const piece = b[m.from];
      b[m.to] = m.promotion ? (m.color === "w" ? m.promotion.toUpperCase() : m.promotion) : piece;
      b[m.from] = null;
      if (m.flags === "e") b[m.to + (m.color === "w" ? 8 : -8)] = null;
      if (m.flags === "k") { b[m.to - 1] = b[m.to + 1]; b[m.to + 1] = null; }
      if (m.flags === "q") { b[m.to + 1] = b[m.to - 2]; b[m.to - 2] = null; }
      let cs = this.castling;
      if (m.piece === "k") cs = cs.replace(m.color === "w" ? /[KQ]/g : /[kq]/g, "");
      for (const s of [m.from, m.to]) if (CASTLE_ROOK[s] !== undefined) cs = cs.replace(CASTLE_ROOK[s], "");
      this.castling = cs;
      this.ep = m.flags === "b" ? (m.from + m.to) / 2 : -1;
      this.half = (m.piece === "p" || m.captured) ? 0 : this.half + 1;
      if (m.color === "b") this.full++;
      this.turn = m.color === "w" ? "b" : "w";
      return undo;
    }
    _unmake(u) { this.board = u.board; this.turn = u.turn; this.castling = u.castling; this.ep = u.ep; this.half = u.half; this.full = u.full; }
    _legal() {
      const me = this.turn, them = me === "w" ? "b" : "w", out = [];
      for (const m of this.pseudo()) {
        if (m.flags === "k" || m.flags === "q") {
          // cannot castle out of, through or into check
          if (this.attacked(m.from, them)) continue;
          const mid = m.flags === "k" ? m.from + 1 : m.from - 1;
          if (this.attacked(mid, them)) continue;
        }
        const u = this._make(m), ok = !this.inCheck(me);
        this._unmake(u);
        if (ok) out.push(m);
      }
      return out;
    }
    _san(m, legal) {
      let s;
      if (m.flags === "k") s = "O-O";
      else if (m.flags === "q") s = "O-O-O";
      else {
        const cap = m.captured ? "x" : "";
        if (m.piece === "p") s = (cap ? FILES[m.from & 7] : "") + cap + sqName(m.to) + (m.promotion ? "=" + m.promotion.toUpperCase() : "");
        else {
          const rivals = legal.filter(x => x.piece === m.piece && x.to === m.to && x.from !== m.from);
          let dis = "";
          if (rivals.length) {
            const sameFile = rivals.some(x => (x.from & 7) === (m.from & 7)), sameRank = rivals.some(x => (x.from >> 3) === (m.from >> 3));
            dis = !sameFile ? FILES[m.from & 7] : !sameRank ? String(8 - (m.from >> 3)) : sqName(m.from);
          }
          s = m.piece.toUpperCase() + dis + cap + sqName(m.to);
        }
      }
      const u = this._make(m);
      if (this.inCheck()) s += this._legal().length ? "+" : "#";
      this._unmake(u);
      return s;
    }
    _decorate(m, legal) {
      return { from: sqName(m.from), to: sqName(m.to), piece: m.piece, color: m.color, captured: m.captured, promotion: m.promotion, flags: m.flags,
        uci: sqName(m.from) + sqName(m.to) + (m.promotion || ""), san: this._san(m, legal), _m: m };
    }
    // All legal moves; {square} limits them to one starting square.
    moves(opts) {
      const legal = this._legal();
      let list = legal;
      if (opts && opts.square) { const s = sqIndex(opts.square); list = legal.filter(m => m.from === s); }
      return list.map(m => this._decorate(m, legal));
    }
    // Find a legal move from SAN ("Nf3", "exd5", "O-O", "e8=Q+"), UCI ("g1f3", "e7e8q") or {from,to,promotion}.
    find(input) {
      const list = this.moves();
      if (input && typeof input === "object") {
        const promo = input.promotion || "";
        return list.find(m => m.from === input.from && m.to === input.to && (m.promotion || "") === (m.promotion ? (promo || "q") : "")) || null;
      }
      const raw = String(input || "").trim();
      const uci = raw.toLowerCase();
      if (/^[a-h][1-8][a-h][1-8][qrbn]?$/.test(uci)) return list.find(m => m.uci === uci) || null;
      const clean = s => s.replace(/[+#!?]/g, "").replace(/0/g, "O").replace(/=/g, "");
      const want = clean(raw);
      return list.find(m => clean(m.san) === want) || null;
    }
    move(input) {
      const m = this.find(input); if (!m) return null;
      this.history.push(this._make(m._m)); return m;
    }
    undo() { const u = this.history.pop(); if (!u) return null; this._unmake(u); return u.m; }
    isCheckmate() { return this.inCheck() && this._legal().length === 0; }
    isStalemate() { return !this.inCheck() && this._legal().length === 0; }
    isGameOver() { return this._legal().length === 0; }
    // Legal moves (decorated) that deliver checkmate at once.
    mateMoves() {
      const legal = this._legal(), out = [];
      for (const m of legal) { const u = this._make(m), mate = this.inCheck() && this._legal().length === 0; this._unmake(u); if (mate) out.push(this._decorate(m, legal)); }
      return out;
    }
    // The opponent's most stubborn reply against a mate-in-one follow-up: the reply that leaves the fewest mating answers
    // (one that leaves none is taken at once). Used to extend mate puzzles whose stored line holds only the key move.
    toughestReply() {
      const legal = this._legal(); let best = null, bestN = Infinity;
      for (const m of legal) {
        const u = this._make(m); let n = 0;
        for (const a of this._legal()) { const v = this._make(a); if (this.inCheck() && this._legal().length === 0) n++; this._unmake(v); }
        this._unmake(u);
        // ties go to the most natural defence: a capture, then a king move, then anything else
        const rank = x => x.captured ? 0 : x.piece === "k" ? 1 : 2;
        if (n < bestN || (n === bestN && rank(m) < rank(best))) { best = m; bestN = n; if (n === 0) break; }
      }
      return best ? this._decorate(best, legal) : null;
    }
    // Move-path enumeration count, used to test the generator against published reference numbers.
    perft(depth) {
      if (depth === 0) return 1;
      const ms = this._legal(); if (depth === 1) return ms.length;
      let n = 0; for (const m of ms) { const u = this._make(m); n += this.perft(depth - 1); this._unmake(u); }
      return n;
    }
  }

  const api = { Game, START, parseFen, sqName, sqIndex };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.GAChessRules = api;
})(typeof window !== "undefined" ? window : globalThis);
