/* Genius Academy chess board.
   window.GAChess.render(el, fen, opts)  static board: {orientation:"white"|"black", flip, highlight:["e4"], arrows:["e2e4"|["e2","e4"]], coords}
   window.GAChess.puzzle(el, cfg)        playable position: {fen, solution:[SAN or UCI], orientation, mateIn, onResult({ok, first, solved})}
   Needs window.GAChessRules (assets/js/chess-rules.js). Pieces are Unicode glyphs; no images. */
(() => {
  "use strict";
  const FILES = "abcdefgh";
  const GLYPH = { k: "♚", q: "♛", r: "♜", b: "♝", n: "♞", p: "♟" };
  const NAME = { k: "king", q: "queen", r: "rook", b: "bishop", n: "knight", p: "pawn" };
  const VS = "︎"; // text presentation, so phones do not draw the pawn as an emoji
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const rules = () => window.GAChessRules;
  const sqOf = (r, f) => FILES[f] + (8 - r);
  const pieceAt = (board, sq) => { const p = board[rules().sqIndex(sq)]; return p ? { color: p === p.toUpperCase() ? "w" : "b", type: p.toLowerCase() } : null; };
  const colorName = c => c === "w" ? "White" : "Black";
  const toPair = a => Array.isArray(a) ? a : [String(a).slice(0, 2), String(a).slice(2, 4)];

  // Build the board DOM once; draw() then only updates classes and glyphs.
  function build(el, orientation, interactive, label) {
    const black = orientation === "black";
    el.classList.add("gac");
    const wrap = document.createElement("div"); wrap.className = "gac-wrap";
    const grid = document.createElement("div"); grid.className = "gac-board";
    if (interactive) { grid.setAttribute("role", "grid"); grid.setAttribute("aria-label", label || "Chess board"); }
    else { grid.setAttribute("role", "img"); }
    const squares = {};
    for (let vr = 0; vr < 8; vr++) {
      const row = document.createElement("div"); row.className = "gac-row";
      if (interactive) row.setAttribute("role", "row"); else row.setAttribute("aria-hidden", "true");
      for (let vc = 0; vc < 8; vc++) {
        const r = black ? 7 - vr : vr, f = black ? 7 - vc : vc, sq = sqOf(r, f);
        const d = document.createElement("div");
        d.className = "gac-sq " + ((r + f) % 2 ? "d" : "l"); d.dataset.sq = sq;
        if (interactive) { d.setAttribute("role", "gridcell"); d.tabIndex = -1; }
        let co = "";
        if (vr === 7) co += `<span class="gac-co gac-file" aria-hidden="true">${FILES[f]}</span>`;
        if (vc === 0) co += `<span class="gac-co gac-rank" aria-hidden="true">${8 - r}</span>`;
        d.innerHTML = `<span class="gac-pc"></span>${co}`;
        row.appendChild(d); squares[sq] = d;
      }
      grid.appendChild(row);
    }
    const NS = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(NS, "svg"); svg.setAttribute("class", "gac-arrows"); svg.setAttribute("viewBox", "0 0 8 8"); svg.setAttribute("aria-hidden", "true");
    wrap.append(grid, svg); el.appendChild(wrap);
    const vis = sq => { const f = FILES.indexOf(sq[0]), r = 8 - +sq[1]; return black ? [7 - r, 7 - f] : [r, f]; };
    function arrows(list) {
      svg.innerHTML = "";
      for (const a of list || []) {
        const [from, to] = toPair(a); if (!squares[from] || !squares[to]) continue;
        const [r1, c1] = vis(from), [r2, c2] = vis(to);
        const x1 = c1 + .5, y1 = r1 + .5, x2 = c2 + .5, y2 = r2 + .5, len = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / len, uy = (y2 - y1) / len;
        const hx = x2 - ux * .2, hy = y2 - uy * .2, bx = hx - ux * .38, by = hy - uy * .38;
        const line = document.createElementNS(NS, "line");
        Object.entries({ x1: x1 + ux * .2, y1: y1 + uy * .2, x2: bx, y2: by, class: "gac-arrow" }).forEach(([k, v]) => line.setAttribute(k, v));
        const head = document.createElementNS(NS, "polygon");
        head.setAttribute("points", `${hx},${hy} ${bx - uy * .22},${by + ux * .22} ${bx + uy * .22},${by - ux * .22}`); head.setAttribute("class", "gac-arrowhead");
        svg.append(line, head);
      }
    }
    function draw(board, marks) {
      marks = marks || {};
      for (const sq in squares) {
        const d = squares[sq], p = pieceAt(board, sq), pc = d.firstChild;
        pc.textContent = p ? GLYPH[p.type] + VS : "";
        pc.className = "gac-pc" + (p ? " " + p.color : "");
        const cls = { hl: (marks.highlight || []).includes(sq), last: (marks.last || []).includes(sq), sel: marks.selected === sq,
          tgt: (marks.targets || []).includes(sq), has: !!p, chk: marks.check === sq, hint: marks.hint === sq, bad: (marks.bad || []).includes(sq), lift: marks.lift === sq };
        for (const k in cls) d.classList.toggle(k, cls[k]);
        if (interactive) {
          d.setAttribute("aria-label", sq + ", " + (p ? colorName(p.color).toLowerCase() + " " + NAME[p.type] : "empty") + (cls.tgt ? ", legal move" : "") + (cls.chk ? ", in check" : "") + (cls.hint ? ", hint" : ""));
          d.setAttribute("aria-selected", cls.sel ? "true" : "false");
        }
      }
      arrows(marks.arrows);
    }
    return { grid, squares, draw, vis };
  }

  function describe(board, turn) {
    const list = c => { const out = []; for (const t of "kqrbnp") for (let i = 0; i < 64; i++) { const p = board[i]; if (p && p.toLowerCase() === t && (p === p.toUpperCase()) === (c === "w")) out.push(NAME[t] + " " + rules().sqName(i)); } return out.join(", ") || "nothing"; };
    return `Chess position, ${colorName(turn)} to move. White: ${list("w")}. Black: ${list("b")}.`;
  }

  function render(el, fen, opts) {
    opts = opts || {};
    const pos = rules().parseFen(fen);
    let orientation = opts.orientation || "white"; if (opts.flip) orientation = orientation === "white" ? "black" : "white";
    el.innerHTML = "";
    const b = build(el, orientation, false);
    b.grid.setAttribute("aria-label", opts.label || describe(pos.board, pos.turn));
    b.draw(pos.board, { highlight: opts.highlight, arrows: opts.arrows });
    if (opts.coords === false) el.classList.add("gac-nocoords");
    return b;
  }

  function puzzle(el, cfg) {
    const { Game } = rules();
    const start = cfg.fen, game = new Game(start), me = game.turn;
    const orientation = cfg.orientation || (me === "w" ? "white" : "black");
    // Normalise the stored line to UCI; stop at the first move that is not legal.
    const line = []; { const g = new Game(start); for (const mv of cfg.solution || []) { const m = g.move(mv); if (!m) { console.warn("GAChess: solution move not legal:", mv, start); break; } line.push(m.uci); } }
    // Full line for hints and "Show solution": the stored line, extended for mate puzzles by the toughest reply and a mating move.
    let full = null;
    const fullLine = () => {
      if (full) return full;
      const g = new Game(start); full = [];
      for (const u of line) { full.push(g.move(u)); }
      const userMoves = () => full.filter(m => m.color === me).length;
      while (cfg.mateIn && !g.isCheckmate() && userMoves() < cfg.mateIn && full.length < 12) {
        let m = null;
        if (g.turn === me) { if (userMoves() === cfg.mateIn - 1) m = g.mateMoves()[0]; }
        else m = g.toughestReply();
        if (!m) break;
        full.push(g.move(m.uci));
      }
      return full;
    };
    let mode = "play", selected = null, targets = [], hint = null, bad = [], last = [], busy = false, tried = false, focusSq = null, lift = null, arrowsShown = [];
    el.innerHTML = "";
    el.classList.add("gac-play");
    const board = build(el, orientation, true, `Chess puzzle, ${colorName(me)} to move`);
    const status = document.createElement("div"); status.className = "gac-status"; status.setAttribute("aria-live", "polite");
    const moveList = document.createElement("p"); moveList.className = "gac-line"; moveList.hidden = true;
    const ctrl = document.createElement("div"); ctrl.className = "gac-ctrl";
    el.append(status, moveList, ctrl);
    const say = (msg, tone) => { status.textContent = msg; status.className = "gac-status" + (tone ? " " + tone : ""); };
    const kingInCheck = () => { if (!game.inCheck()) return null; return rules().sqName(game.kingSquare(game.turn)); };
    const redraw = () => board.draw(game.board, { selected, targets, hint, bad, last, check: kingInCheck(), lift, arrows: arrowsShown });
    const ply = () => game.history.length;
    const isMine = sq => { const p = pieceAt(game.board, sq); return p && p.color === game.turn; };
    const canAct = () => mode === "play" && !busy && game.turn === me;
    const prefix = (m, i) => { const startFull = rules().parseFen(start).full, n = startFull + Math.floor((i + (me === "b" ? 1 : 0)) / 2);
      return m.color === "w" ? n + ". " : (i === 0 ? n + "... " : ""); };
    const lineText = moves => moves.map((m, i) => prefix(m, i) + m.san).join(" ");

    function setFocus(sq, move) {
      if (focusSq && board.squares[focusSq]) board.squares[focusSq].tabIndex = -1;
      focusSq = sq; board.squares[sq].tabIndex = 0; if (move) board.squares[sq].focus();
    }
    function select(sq) {
      selected = sq; targets = sq ? game.moves({ square: sq }).map(m => m.to) : []; redraw();
    }
    function done() {
      mode = "solved"; selected = null; targets = []; hint = null; redraw();
      say("Solved! " + (game.isCheckmate() ? "Checkmate." : "Well played."), "good");
      if (cfg.onResult) cfg.onResult({ ok: true, first: false, solved: true });
      controls();
    }
    function attempt(from, to, promotion) {
      const legalHere = game.moves({ square: from }).filter(m => m.to === to);
      if (!legalHere.length) { select(null); return; }
      if (legalHere.some(m => m.promotion) && !promotion) return choosePromotion(from, to);
      const m = game.move({ from, to, promotion }); if (!m) return select(null);
      const want = ply() - 1 < fullLine().length ? fullLine()[ply() - 1] : null;
      const ok = (want && want.uci === m.uci) || game.isCheckmate();
      if (!tried) { tried = true; if (cfg.onResult) cfg.onResult({ ok, first: true, solved: false }); }
      selected = null; targets = []; hint = null; lift = null;
      if (!ok) {
        busy = true; bad = [from, to]; last = [from, to]; redraw(); say("Try again. " + m.san + " is not the best move here.", "bad");
        setTimeout(() => { game.undo(); bad = []; last = prevLast(); busy = false; redraw(); }, 650);
        return;
      }
      last = [from, to]; redraw();
      if (game.isCheckmate() || ply() >= fullLine().length) return done();
      say("Correct: " + m.san + ".", "good"); busy = true;
      setTimeout(() => {
        const r = game.move(fullLine()[ply()].uci); last = [r.from, r.to]; busy = false; redraw();
        if (game.isCheckmate() || ply() >= fullLine().length) return done();
        say(`Correct: ${m.san}. ${colorName(r.color)} replies ${r.san}. Your move.`, "good");
      }, 550);
    }
    const prevLast = () => { const h = game.history; if (!h.length) return []; const u = h[h.length - 1].m; return [rules().sqName(u.from), rules().sqName(u.to)]; };
    function choosePromotion(from, to) {
      const box = document.createElement("div"); box.className = "gac-promo"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Promote the pawn to");
      const color = game.turn;
      box.innerHTML = `<div>${"qrbn".split("").map(t => `<button type="button" data-p="${t}" aria-label="${NAME[t]}" class="gac-pc ${color}">${GLYPH[t]}${VS}</button>`).join("")}</div>`;
      const close = () => { box.remove(); board.squares[from].focus(); };
      box.onclick = e => { const b = e.target.closest("button"); close(); if (b) attempt(from, to, b.dataset.p); else select(null); };
      box.onkeydown = e => { if (e.key === "Escape") { e.preventDefault(); close(); select(null); } };
      el.querySelector(".gac-wrap").appendChild(box); box.querySelector("button").focus();
    }
    function press(sq) {
      if (!canAct()) return;
      if (selected && targets.includes(sq)) return attempt(selected, sq);
      if (isMine(sq)) select(selected === sq ? null : sq); else select(null);
    }
    function showHint() {
      if (!canAct()) return;
      const want = fullLine()[ply()]; if (!want) return say("No hint for this position.");
      hint = want.from; selected = null; targets = []; redraw();
      say(`Hint: move the ${NAME[want.piece]} on ${want.from}.`);
    }
    function reset() {
      while (game.history.length) game.undo();
      mode = "play"; selected = null; targets = []; hint = null; bad = []; last = []; busy = false; lift = null; arrowsShown = [];
      moveList.hidden = true; redraw(); say(cfg.prompt || `${colorName(me)} to move${cfg.mateIn ? " and mate in " + cfg.mateIn : ""}.`); controls();
    }
    function showSolution() {
      reset(); mode = "show"; moveList.hidden = false; step(0);
    }
    function step(d) {
      const f = fullLine();
      if (d > 0 && ply() < f.length) game.move(f[ply()].uci);
      if (d < 0 && ply() > 0) game.undo();
      const shown = f.slice(0, ply()), next = f[ply()];
      last = prevLast(); arrowsShown = next ? [[next.from, next.to]] : []; redraw();
      moveList.innerHTML = f.map((m, i) => `<span class="${i < ply() ? "on" : ""}">${esc(prefix(m, i) + m.san)}</span>`).join(" ");
      say(ply() ? `Move ${ply()} of ${f.length}: ${shown[shown.length - 1].san}.` + (ply() === f.length ? " End of the line." : "") : "Solution: press Next to play each move.");
      controls();
    }
    function controls() {
      const b = (id, label, dis) => `<button type="button" class="btn small quiet" data-a="${id}"${dis ? " disabled" : ""}>${label}</button>`;
      if (mode === "show") ctrl.innerHTML = b("prev", "← Back", ply() === 0) + b("next", "Next →", ply() >= fullLine().length) + b("reset", "Try it yourself");
      else ctrl.innerHTML = (mode === "play" ? b("hint", "Hint") : "") + b("reset", "Reset") + b("show", "Show solution");
    }
    ctrl.onclick = e => { const a = e.target.closest("button")?.dataset.a; if (a === "hint") showHint(); else if (a === "reset") reset(); else if (a === "show") showSolution(); else if (a === "next") step(1); else if (a === "prev") step(-1); };

    // Pointer: press a piece to select it, then click a target, or drag the piece and drop it.
    const grid = board.grid; let drag = null;
    const squareAt = (x, y) => {
      const r = grid.getBoundingClientRect(); if (x < r.left || y < r.top || x >= r.right || y >= r.bottom) return null;
      const vc = Math.floor((x - r.left) / r.width * 8), vr = Math.floor((y - r.top) / r.height * 8);
      const black = orientation === "black", rr = black ? 7 - vr : vr, ff = black ? 7 - vc : vc; return sqOf(rr, ff);
    };
    grid.addEventListener("pointerdown", e => {
      if (e.button > 0) return;
      const d = e.target.closest(".gac-sq"); if (!d) return;
      const sq = d.dataset.sq; setFocus(sq, false);
      if (!canAct()) return;
      if (selected && targets.includes(sq)) { e.preventDefault(); return attempt(selected, sq); }
      if (!isMine(sq)) { select(null); return; }
      e.preventDefault();
      const was = selected === sq; select(sq);
      drag = { sq, was, id: e.pointerId, x: e.clientX, y: e.clientY, ghost: null };
      try { grid.setPointerCapture(e.pointerId); } catch (_) {}
    });
    grid.addEventListener("pointermove", e => {
      if (!drag || e.pointerId !== drag.id) return;
      if (!drag.ghost && Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 5) return;
      if (!drag.ghost) {
        const size = grid.getBoundingClientRect().width / 8, p = pieceAt(game.board, drag.sq);
        drag.ghost = document.createElement("span"); drag.ghost.className = "gac-ghost gac-pc " + p.color; drag.ghost.textContent = GLYPH[p.type] + VS;
        drag.ghost.style.fontSize = Math.round(size * .82) + "px"; document.body.appendChild(drag.ghost);
        lift = drag.sq; redraw();
      }
      drag.ghost.style.left = e.clientX + "px"; drag.ghost.style.top = e.clientY + "px";
    });
    const endDrag = (e, cancel) => {
      if (!drag || e.pointerId !== drag.id) return;
      const dr = drag; drag = null; lift = null;
      if (dr.ghost) {
        dr.ghost.remove();
        const to = cancel ? null : squareAt(e.clientX, e.clientY);
        if (to && to !== dr.sq && targets.includes(to)) return attempt(dr.sq, to);
        redraw(); return; // snap back, keep the piece selected
      }
      if (dr.was) select(null);
    };
    grid.addEventListener("pointerup", e => endDrag(e, false));
    grid.addEventListener("pointercancel", e => endDrag(e, true));

    // Keyboard: arrow keys move between squares (as seen on screen), Enter or Space acts, Escape clears.
    grid.addEventListener("keydown", e => {
      const d = e.target.closest(".gac-sq"); if (!d) return;
      const [vr, vc] = board.vis(d.dataset.sq), mv = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[e.key];
      if (mv) {
        e.preventDefault(); const nr = Math.min(7, Math.max(0, vr + mv[0])), nc = Math.min(7, Math.max(0, vc + mv[1]));
        const black = orientation === "black"; setFocus(sqOf(black ? 7 - nr : nr, black ? 7 - nc : nc), true);
      } else if (e.key === "Enter" || e.key === " ") { e.preventDefault(); press(d.dataset.sq); }
      else if (e.key === "Escape") { select(null); }
    });
    const first = game.board.findIndex(p => p && (p === p.toUpperCase()) === (me === "w"));
    setFocus(rules().sqName(first >= 0 ? first : 0), false);
    reset();
    return { reset, showSolution, game, line: fullLine };
  }

  window.GAChess = { render, puzzle, describe };
})();
