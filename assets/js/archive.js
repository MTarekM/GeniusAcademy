// Competition archive explorer: reads content/bank/manifest.v1.json and loads
// track shards only when a search needs them.
(() => {
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const NAMES = { mathematics: "Mathematics", physics: "Physics", chemistry: "Chemistry", biology: "Biology", informatics: "Informatics", chess: "Chess", reasoning: "Reasoning" };
  const PIECES = { K: "♔", Q: "♕", R: "♖", B: "♗", N: "♘", P: "♙", k: "♚", q: "♛", r: "♜", b: "♝", n: "♞", p: "♟" };
  const cache = new Map();
  let manifest = null;

  const board = fen => {
    const rows = fen.split(" ")[0].split("/").map(row => row.replace(/\d/g, d => ".".repeat(+d)).split("").map(c => PIECES[c] || "·").join(" "));
    return '<pre class="archive-board" aria-label="Chess position">' + rows.map((r, i) => (8 - i) + " " + r).join("\n") + "\n  a b c d e f g h</pre>";
  };

  // Interactive board when the chess module is loaded: a playable puzzle if the record has a solution line, else a static position.
  const chessHost = (k) => window.GAChess && window.GAChessRules ? '<div class="archive-chess" data-k="' + k + '"></div>' : "";
  const mountChess = (host, p) => {
    const c = p.chess;
    try {
      if (p.has_solution && c.solution_uci && c.solution_uci.length) GAChess.puzzle(host, { fen: c.fen, solution: c.solution_uci, mateIn: c.mate_in, orientation: c.side_to_move === "black" ? "black" : "white" });
      else GAChess.render(host, c.fen, { orientation: c.side_to_move === "black" ? "black" : "white" });
    } catch (e) { console.warn(e); host.outerHTML = board(c.fen); }
  };

  const loadShard = file => {
    if (!cache.has(file)) cache.set(file, fetch(file).then(r => { if (!r.ok) throw Error("Archive shard unavailable"); return r.json(); }));
    return cache.get(file);
  };

  // Shards are split by track and by kind (official links, academy originals, licensed imports) so a filter loads only what it needs.
  const KIND_SHARDS = { all: null, link: ["official"], walk: ["official"], original: ["original"], full: ["original", "licensed"] };
  const shardsFor = (track, kind) => [...manifest.shards, ...(manifest.imported_shards || [])].filter(s =>
    (track === "all" || s.track === track) && (!KIND_SHARDS[kind] || KIND_SHARDS[kind].includes(s.kind || "original")));

  // A solution opens in layers: the key idea as a hint, then every step with its reason, the answer, a check and the usual trap.
  const walk = w => (w.choices ? '<ol type="A" class="choices">' + w.choices.map(c => "<li>" + esc(c) + "</li>").join("") + "</ol>" : "") +
    (w.idea ? "<details><summary>Hint: the key idea</summary><p>" + esc(w.idea) + "</p></details>" : "") +
    "<details><summary>Our step-by-step solution</summary>" + (w.idea ? "<p><b>Key idea:</b> " + esc(w.idea) + "</p>" : "") +
    "<ol>" + w.steps.map(st => "<li>" + esc(st) + "</li>").join("") + "</ol>" + (w.code ? '<pre class="code"><code>' + esc(w.code) + "</code></pre>" : "") + "<p><b>Answer:</b> " + esc(w.answer) + "</p>" +
    (w.check ? "<p><b>Check:</b> " + esc(w.check) + "</p>" : "") +
    (w.trap ? "<p><b>Common trap:</b> " + esc(w.trap) + "</p>" : "") + "</details>";

  const card = (p, k) => {
    const src = p.source || {};
    const tags = [NAMES[p.track], p.level_label, p.reasoning_index != null ? "index " + p.reasoning_index : "", src.competition ? src.competition + (src.year ? " " + src.year : "") : (p.competition_style ? "In the style of " + p.competition_style : "Academy original"), ...(p.topics || []).slice(0, 3), p.id].filter(Boolean);
    const tagHtml = '<div class="tags" style="margin:0 0 8px">' + tags.map(t => '<span class="tag">' + esc(t) + "</span>").join("") + "</div>";
    if (!p.full_text) {
      const own = p.walkthrough && p.walkthrough.problem;
      return '<div class="ex">' + tagHtml + (own ? '<p class="muted" style="margin:0">' + esc(p.title || p.id) + '</p><p class="q">' + esc(own) + '</p><p class="muted">Problem in our own words. Try it before opening the solution.</p>' :
        '<p class="q">' + esc(p.title || p.id) + '</p><p class="muted">' + (p.walkthrough ? "Read the statement on the official archive and try it before opening our solution." : "Our own version of this problem is still being written; the official wording is on the organiser's site.") + "</p>") +
        (src.canonical_url ? '<a class="btn small quiet" href="' + esc(src.canonical_url) + '" target="_blank" rel="noopener noreferrer">' + (own ? "Official wording ↗" : "Open the statement ↗") + "</a>" : "") +
        (p.walkthrough ? walk(p.walkthrough) : "") + "</div>";
    }
    const stmt = p.chess ? '<p class="q">' + esc(p.statement.split(" Position")[0]) + "</p>" + (chessHost(k) || board(p.chess.fen)) : '<p class="q">' + esc(p.statement) + "</p>";
    const hints = p.hints && p.hints.length ? "<details><summary>Hint</summary><p>" + esc(p.hints.join(" ")) + "</p></details>" : "";
    const sol = p.has_solution ? "<details><summary>Solution</summary><p>" + (p.answer ? "<b>Answer:</b> " + esc(p.answer) + ". " : "") + esc(p.solution) + "</p></details>" : "";
    return '<div class="ex">' + tagHtml + stmt + hints + sol + "</div>";
  };

  async function draw() {
    const q = document.getElementById("archive-search").value.trim().toLowerCase();
    const track = document.getElementById("archive-track").value;
    const level = document.getElementById("archive-level").value;
    const kind = document.getElementById("archive-kind").value;
    const out = document.getElementById("archive-list"), count = document.getElementById("archive-count");
    count.textContent = "Loading…";
    let records;
    try { records = (await Promise.all(shardsFor(track, kind).map(s => loadShard(s.file)))).flatMap(d => d.records); }
    catch (e) { count.textContent = e.message; return; }
    const matches = records.filter(p =>
      (level === "all" || String(p.level) === level) &&
      (kind === "all" || (kind === "full" && p.full_text) || (kind === "link" && !p.full_text) || (kind === "walk" && p.walkthrough) || (kind === "original" && p.source.type.startsWith("academy"))) &&
      (!q || [p.id, p.title, p.statement, p.competition, p.competition_style, p.source.competition, p.source.year, ...(p.topics || [])].filter(Boolean).join(" ").toLowerCase().includes(q)));
    count.textContent = matches.length.toLocaleString() + " matching · " + manifest.total_records.toLocaleString() + " in the archive" + (matches.length > 30 ? " · showing the first 30" : "");
    const shown = matches.slice(0, 30);
    out.innerHTML = shown.map(card).join("") || '<div class="empty">Nothing matches these filters.</div>';
    out.querySelectorAll(".archive-chess").forEach(h => mountChess(h, shown[+h.dataset.k]));
  }

  // Visible counts: per track (past problems vs academy originals) and per competition and year.
  const countsHtml = c => {
    const n = x => (x || 0).toLocaleString();
    const tk = c.by_track_and_kind || {};
    const rows = Object.keys(c.by_track).map(t => "<tr><td>" + esc(NAMES[t] || t) + "</td><td>" + n(tk[t] && tk[t].official) + "</td><td>" + n(tk[t] && tk[t].original) + "</td><td><b>" + n(c.by_track[t]) + "</b></td></tr>").join("");
    const cy = c.by_competition_year || {}, ct = c.by_competition_track || {};
    const comps = Object.keys(cy).sort((a, b) => (ct[a] || "").localeCompare(ct[b] || "") || a.localeCompare(b)).map(k => {
      const ys = Object.entries(cy[k]); const tot = ys.length ? ys.reduce((s, [, v]) => s + v, 0) : (c.by_competition || {})[k];
      const span = ys.length ? ", " + esc(ys[0][0]) + "–" + esc(ys[ys.length - 1][0]) : "";
      return "<details><summary><b>" + esc(k) + "</b> · " + esc(NAMES[ct[k]] || ct[k] || "") + " · " + n(tot) + " problems" + span + "</summary><p class=\"muted\">" +
        (ys.length ? ys.map(([y, v]) => esc(y) + ": " + n(v)).join(" · ") : "Problem set without years") + "</p></details>";
    }).join("");
    return '<div class="archive-counts"><table><thead><tr><th>Track</th><th>Past problems</th><th>Academy originals</th><th>Total</th></tr></thead><tbody>' + rows +
      "</tbody></table><p class=\"muted\">" + n(c.with_solution) + " problems have a full worked solution, and " + n(c.with_walkthrough) + " past problems have our own step-by-step solution. " + n(c.on_site || 0) + " problems are fully on this site with statement and solution; the rest are being rewritten in our own words.</p>" +
      "<details><summary><b>Past problems by competition and year</b> (" + Object.keys(cy).length + " competitions)</summary>" + comps + "</details></div>";
  };

  async function mount(host) {
    if (!host) return;
    if (!manifest) {
      const r = await fetch("content/bank/manifest.v1.json");
      if (!r.ok) return;
      manifest = await r.json();
    }
    const c = manifest.counts;
    host.innerHTML = '<div class="kicker">Competition archive</div><h2>' + manifest.total_records.toLocaleString() + " problems and past papers across seven tracks</h2>" +
      '<p class="muted">' + c.full_text.toLocaleString() + " full problems with hints and solutions, and " + c.link_only.toLocaleString() +
      " official past problems and papers linked to the organisers' archives. Academy originals await subject review. Reasoning items use a practice index, not an IQ score.</p>" +
      '<div class="filters"><input id="archive-search" type="search" placeholder="Try: IMO 2019, AIME, USACO Gold, dynamic programming, mate in 2" aria-label="Search the competition archive">' +
      '<select id="archive-track" aria-label="Track"><option value="all">All tracks</option>' + Object.entries(c.by_track).map(([t, n]) => '<option value="' + esc(t) + '">' + esc(NAMES[t] || t) + " (" + n.toLocaleString() + ")</option>").join("") + "</select>" +
      '<select id="archive-level" aria-label="Level"><option value="all">All levels</option>' + ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"].map((l, i) => '<option value="' + i + '">' + l + "</option>").join("") + "</select>" +
      '<select id="archive-kind" aria-label="Source"><option value="all">All sources</option><option value="full">Full text</option><option value="original">Academy originals</option><option value="link">Official papers (link)</option><option value="walk">Past problems with our solutions</option></select></div>' +
      countsHtml(c) +
      '<p class="muted" id="archive-count">Choose a track or search to browse.</p><div id="archive-list"></div>';
    let t;
    host.querySelector("#archive-search").addEventListener("input", () => { clearTimeout(t); t = setTimeout(draw, 250); });
    host.querySelectorAll("select").forEach(s => s.addEventListener("change", draw));
  }

  window.GAArchive = { mount };
})();
