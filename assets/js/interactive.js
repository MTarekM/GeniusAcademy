/* Genius Academy interactive lesson blocks.
   A lesson section may carry "blocks": check, mcq, reveal, widget and chess.
   chess: {type:"chess", fen, prompt, solution:[SAN moves, optional], orientation, mateIn, highlight, arrows, explain}
   window.GAIX.render(blocks) returns HTML; window.GAIX.bind(root) wires it up. */
(() => {
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
  const para = s => String(s ?? "").split(/\n\n+/).map(b => `<p>${esc(b).replace(/\n/g, "<br>")}</p>`).join("");
  let n = 0;
  const norm = s => String(s).toLowerCase().replace(/\s+/g, "").replace(/−/g, "-");
  function matches(given, b) {
    const g = norm(given); if (!g) return false;
    const want = [b.answer, ...(b.accept || [])].map(String);
    const num = Number(g.replace(/,/g, ""));
    for (const w of want) {
      if (norm(w) === g) return true;
      const wn = Number(w);
      if (Number.isFinite(wn) && Number.isFinite(num) && Math.abs(wn - num) <= (b.tol ?? 1e-9) * Math.max(1, Math.abs(wn))) return true;
      if (/^-?\d+\/\d+$/.test(g)) { const [p, q] = g.split("/").map(Number); if (Number.isFinite(wn) && Math.abs(p / q - wn) < 1e-9) return true; }
    }
    return false;
  }
  const html = {
    check: b => `<div class="ix ix-check" data-ix="check" data-i="${n}"><div class="ix-kicker">Check yourself</div><p class="ix-q">${esc(b.q)}</p>
      <div class="ix-row"><input type="text" inputmode="decimal" aria-label="Your answer" placeholder="Your answer"><button class="btn small" type="button">Check</button>${b.hint ? '<button class="btn small quiet ix-hint" type="button">Hint</button>' : ""}</div>
      <div class="ix-out" aria-live="polite"></div>${b.hint ? `<p class="ix-hinttext muted" hidden>${esc(b.hint)}</p>` : ""}<div class="ix-explain" hidden>${para(b.explain)}</div></div>`,
    mcq: b => `<div class="ix ix-mcq" data-ix="mcq" data-i="${n}"><div class="ix-kicker">Quick quiz</div><p class="ix-q">${esc(b.q)}</p>
      ${b.choices.map((c, i) => `<button type="button" class="ix-choice" data-c="${i}">${esc(c)}</button>`).join("")}<div class="ix-out" aria-live="polite"></div><div class="ix-explain" hidden>${para(b.explain)}</div></div>`,
    reveal: b => `<div class="ix ix-reveal" data-ix="reveal" data-i="${n}"><div class="ix-kicker">${esc(b.title || "Step by step")}</div>
      ${b.prompt ? `<p class="ix-q">${esc(b.prompt)}</p>` : ""}<ol class="ix-steps">${b.steps.map((s, i) => `<li ${i ? "hidden" : ""}>${para(s)}</li>`).join("")}</ol>
      <button class="btn small" type="button">Next step (1 of ${b.steps.length})</button></div>`,
    chess: b => `<div class="ix ix-chess" data-ix="chess" data-i="${n}"><div class="ix-kicker">${b.solution && b.solution.length ? "Your move" : "Position"}</div>${b.prompt ? `<p class="ix-q">${esc(b.prompt)}</p>` : ""}<div class="ix-board"></div>${b.explain ? `<div class="ix-explain" hidden>${para(b.explain)}</div>` : ""}</div>`,
    widget: b => `<div class="ix ix-widget" data-ix="widget" data-w="${esc(b.name)}" data-i="${n}"><div class="ix-kicker">Explore</div>${b.caption ? `<p class="ix-q">${esc(b.caption)}</p>` : ""}<div class="ix-stage"></div></div>`
  };
  const store = [];
  function render(blocks) {
    if (!Array.isArray(blocks)) return "";
    return blocks.map(b => { const h = html[b.type] ? html[b.type](b) : ""; store[n++] = b; return h; }).join("");
  }
  function bind(root) {
    root.querySelectorAll("[data-ix]").forEach(el => {
      const b = store[+el.dataset.i]; if (!b || el.dataset.bound) return; el.dataset.bound = 1;
      const out = el.querySelector(".ix-out"), ex = el.querySelector(".ix-explain");
      if (el.dataset.ix === "check") {
        const inp = el.querySelector("input"), go = el.querySelector(".ix-row .btn:not(.ix-hint)"); let tries = 0;
        const run = () => { tries++; const ok = matches(inp.value, b); if (tries === 1) document.dispatchEvent(new CustomEvent("ga:answer", {detail: {ok}}));
          out.textContent = ok ? "Correct." : tries < 2 ? "Not yet. Check your working and try again." : `The answer is ${b.answer}.`;
          out.className = "ix-out " + (ok ? "good" : "bad"); if (ok || tries >= 2) ex.hidden = false; };
        go.onclick = run; inp.onkeydown = e => { if (e.key === "Enter") run(); };
        const h = el.querySelector(".ix-hint"); if (h) h.onclick = () => { el.querySelector(".ix-hinttext").hidden = false; };
      } else if (el.dataset.ix === "mcq") {
        el.querySelectorAll(".ix-choice").forEach(btn => btn.onclick = () => {
          const ok = +btn.dataset.c === b.answer; btn.classList.add(ok ? "right" : "wrong"); if (!el.dataset.tried) { el.dataset.tried = 1; document.dispatchEvent(new CustomEvent("ga:answer", {detail: {ok}})); }
          out.textContent = ok ? "Correct." : "Not quite. Read the explanation."; out.className = "ix-out " + (ok ? "good" : "bad"); ex.hidden = false;
          if (ok) el.querySelectorAll(".ix-choice").forEach(x => x.disabled = true);
        });
      } else if (el.dataset.ix === "reveal") {
        const lis = [...el.querySelectorAll("li")], btn = el.querySelector("button"); let k = 1;
        btn.onclick = () => { if (k < lis.length) lis[k++].hidden = false; btn.textContent = k < lis.length ? `Next step (${k} of ${lis.length})` : "All steps shown"; btn.disabled = k >= lis.length; };
      } else if (el.dataset.ix === "chess") {
        const stage = el.querySelector(".ix-board");
        if (!window.GAChess || !window.GAChessRules) { stage.textContent = "Position (FEN): " + b.fen; return; }
        if (b.solution && b.solution.length) GAChess.puzzle(stage, {fen: b.fen, solution: b.solution, orientation: b.orientation, mateIn: b.mateIn, onResult: r => {
          if (r.first) document.dispatchEvent(new CustomEvent("ga:answer", {detail: {ok: r.ok}}));
          if (r.solved && ex) ex.hidden = false; }});
        else { GAChess.render(stage, b.fen, {orientation: b.orientation, highlight: b.highlight, arrows: b.arrows}); if (ex) ex.hidden = false; }
      } else if (el.dataset.ix === "widget") {
        const w = WIDGETS[el.dataset.w]; if (w) w(el.querySelector(".ix-stage"), b); else el.querySelector(".ix-stage").textContent = "This diagram is not available.";
      }
    });
  }
  /* ---------- widgets ---------- */
  const NS = "http://www.w3.org/2000/svg";
  const mk = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent && parent.appendChild(e); return e; };
  function draggable(svg, node, onMove) {
    const pt = svg.createSVGPoint(); let on = false;
    const loc = ev => { pt.x = ev.clientX; pt.y = ev.clientY; return pt.matrixTransform(svg.getScreenCTM().inverse()); };
    node.addEventListener("pointerdown", e => { on = true; node.setPointerCapture(e.pointerId); e.preventDefault(); });
    node.addEventListener("pointermove", e => { if (on) onMove(loc(e)); });
    node.addEventListener("pointerup", () => on = false);
    node.style.cursor = "grab"; node.style.touchAction = "none";
  }
  // Intersections of the line through P with direction angle t and the circle (centre 0,0 radius R).
  function hits(P, t, R) {
    const dx = Math.cos(t), dy = Math.sin(t), b = P.x * dx + P.y * dy, c = P.x * P.x + P.y * P.y - R * R, D = b * b - c;
    if (D < 0) return null; const s = Math.sqrt(D); return [-b - s, -b + s];
  }
  const WIDGETS = {
    "power-of-point"(stage) {
      const R = 120, f = v => (v / 40).toFixed(2), sq = v => (v / 40) ** 2;
      const svg = mk("svg", {viewBox: "-260 -170 520 340", class: "ix-svg", role: "img", "aria-label": "A circle, a point P and two lines through P. Drag P or the line handles."}, stage);
      mk("circle", {cx: 0, cy: 0, r: R, class: "ix-circle"}, svg); mk("circle", {cx: 0, cy: 0, r: 3, class: "ix-dot"}, svg); mk("text", {x: 6, y: -6, class: "ix-label"}, svg).textContent = "O";
      const P = {x: 190, y: 40}, th = [Math.PI + 0.25, Math.PI - 0.35], cols = ["ix-l1", "ix-l2"];
      const lines = th.map((_, i) => mk("line", {class: cols[i]}, svg)), pts = th.map((_, i) => [mk("circle", {r: 5, class: cols[i] + " ix-pt"}, svg), mk("circle", {r: 5, class: cols[i] + " ix-pt"}, svg)]);
      const handles = th.map((_, i) => mk("circle", {r: 9, class: "ix-handle " + cols[i]}, svg));
      const pDot = mk("circle", {r: 9, class: "ix-p"}, svg), pLab = mk("text", {class: "ix-label"}, svg); pLab.textContent = "P";
      const read = document.createElement("div"); read.className = "ix-readout"; stage.appendChild(read);
      const draw = () => {
        pDot.setAttribute("cx", P.x); pDot.setAttribute("cy", P.y); pLab.setAttribute("x", P.x + 12); pLab.setAttribute("y", P.y - 10);
        const d2 = P.x * P.x + P.y * P.y, pow = d2 - R * R, rows = [];
        th.forEach((t, i) => {
          const L = 400, hx = P.x + 70 * Math.cos(t), hy = P.y + 70 * Math.sin(t);
          lines[i].setAttribute("x1", P.x - L * Math.cos(t)); lines[i].setAttribute("y1", P.y - L * Math.sin(t)); lines[i].setAttribute("x2", P.x + L * Math.cos(t)); lines[i].setAttribute("y2", P.y + L * Math.sin(t));
          handles[i].setAttribute("cx", hx); handles[i].setAttribute("cy", hy);
          const h = hits(P, t, R);
          pts[i].forEach((c, j) => { c.style.display = h ? "" : "none"; if (h) { c.setAttribute("cx", P.x + h[j] * Math.cos(t)); c.setAttribute("cy", P.y + h[j] * Math.sin(t)); } });
          rows.push(h ? `<span class="${cols[i]}-t">Line ${i + 1}:</span> PA = ${f(Math.abs(h[0]))}, PB = ${f(Math.abs(h[1]))}, PA × PB = <b>${(sq(1) * Math.abs(h[0] * h[1])).toFixed(2)}</b>` : `<span class="${cols[i]}-t">Line ${i + 1}:</span> misses the circle`);
        });
        rows.push(`OP² − r² = ${f(Math.sqrt(d2))}² − ${f(R)}² = <b>${(pow / 1600).toFixed(2)}</b> (${pow > 0 ? "P is outside" : pow < 0 ? "P is inside: the products equal r² − OP²" : "P is on the circle"})`);
        read.innerHTML = rows.join("<br>");
      };
      draggable(svg, pDot, q => { P.x = Math.max(-250, Math.min(250, q.x)); P.y = Math.max(-160, Math.min(160, q.y)); draw(); });
      handles.forEach((hd, i) => draggable(svg, hd, q => { th[i] = Math.atan2(q.y - P.y, q.x - P.x); draw(); }));
      draw();
    }
  };
  window.GAIX = {render, bind, matches, register: (name, fn) => { WIDGETS[name] = fn; }};
})();
