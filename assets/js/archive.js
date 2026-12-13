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

  const loadShard = file => {
    if (!cache.has(file)) cache.set(file, fetch(file).then(r => { if (!r.ok) throw Error("Archive shard unavailable"); return r.json(); }));
    return cache.get(file);
  };

  const shardsFor = track => [...manifest.shards, ...(manifest.imported_shards || [])].filter(s => track === "all" || s.track === track);

  const card = p => {
    const src = p.source || {};
    const meta = [NAMES[p.track], p.level_label, p.reasoning_index != null ? "index " + p.reasoning_index : "", src.competition ? src.competition + (src.year ? " " + src.year : "") : (p.competition_style ? p.competition_style + " style" : "academy original"), p.id].filter(Boolean).map(esc).join(" · ");
    const body = p.full_text
      ? (p.chess ? "<p>" + esc(p.statement.split(" Position")[0]) + "</p>" + board(p.chess.fen) : "<p>" + esc(p.statement) + "</p>")
      : '<p class="muted">' + esc(p.title || "") + " · statement on the organiser's site.</p>";
    const actions = p.full_text
      ? (p.hints && p.hints.length ? '<button type="button" data-a-hint="' + esc(p.id) + '">Reveal hint</button>' : "") + (p.has_solution ? '<button type="button" data-a-sol="' + esc(p.id) + '">Show solution</button>' : "")
      : (src.canonical_url ? '<a class="button" href="' + esc(src.canonical_url) + '" target="_blank" rel="noopener noreferrer">Open official archive</a>' : "");
    const topics = (p.topics || []).slice(0, 4).map(esc).join(", ");
    return '<article class="bank-problem"><div class="bank-problem-meta">' + meta + "</div><h5>" + (topics || esc(p.format)) + "</h5>" + body +
      '<div class="bank-problem-actions">' + actions + '</div><div class="bank-reveal" data-a-reveal="' + esc(p.id) + '" hidden></div></article>';
  };

  async function draw() {
    const q = document.getElementById("archive-search").value.trim().toLowerCase();
    const track = document.getElementById("archive-track").value;
    const level = document.getElementById("archive-level").value;
    const kind = document.getElementById("archive-kind").value;
    const out = document.getElementById("archive-list"), count = document.getElementById("archive-count");
    count.textContent = "Loading…";
    let records;
    try { records = (await Promise.all(shardsFor(track).map(s => loadShard(s.file)))).flatMap(d => d.records); }
    catch (e) { count.textContent = e.message; return; }
    const matches = records.filter(p =>
      (level === "all" || String(p.level) === level) &&
      (kind === "all" || (kind === "full" && p.full_text) || (kind === "link" && !p.full_text) || (kind === "original" && p.source.type.startsWith("academy"))) &&
      (!q || [p.id, p.title, p.statement, p.competition, p.competition_style, p.source.competition, p.source.year, ...(p.topics || [])].filter(Boolean).join(" ").toLowerCase().includes(q)));
    count.textContent = matches.length + " matching · " + manifest.total_records + " in the archive" + (matches.length > 30 ? " · showing the first 30" : "");
    out.innerHTML = matches.slice(0, 30).map(card).join("") || "<p class='muted'>Nothing matches these filters.</p>";
    const find = id => matches.find(x => x.id === id);
    const show = (id, text) => { const box = out.querySelector('[data-a-reveal="' + CSS.escape(id) + '"]'); box.hidden = false; box.textContent = text; };
    out.querySelectorAll("[data-a-hint]").forEach(b => b.addEventListener("click", () => show(b.dataset.aHint, find(b.dataset.aHint).hints.join(" "))));
    out.querySelectorAll("[data-a-sol]").forEach(b => b.addEventListener("click", () => { const p = find(b.dataset.aSol); show(p.id, (p.answer ? "Answer: " + p.answer + ". " : "") + p.solution); }));
  }

  function mount(host) {
    const c = manifest.counts;
    const section = document.createElement("section");
    section.className = "bank-explorer archive-explorer";
    section.id = "competition-archive";
    section.innerHTML = '<div class="kicker">COMPETITION ARCHIVE</div><h4>' + manifest.total_records.toLocaleString() + " records across seven tracks</h4>" +
      '<p class="muted">' + c.full_text.toLocaleString() + " full problems with solutions (academy originals and openly licensed sets) and " + c.link_only.toLocaleString() +
      " official past problems and papers indexed by link. Originals are drafts pending subject review. Reasoning items use a practice index, not an IQ score.</p>" +
      '<div class="bank-filters"><input id="archive-search" type="search" placeholder="Search: IMO 2019, dynamic programming, mate in 2…" aria-label="Search the archive">' +
      '<select id="archive-track" aria-label="Track"><option value="all">All tracks</option>' + manifest.shards.map(s => '<option value="' + esc(s.track) + '">' + esc(NAMES[s.track]) + " (" + s.count + ")</option>").join("") + "</select>" +
      '<select id="archive-level" aria-label="Level"><option value="all">All levels</option>' + ["L0 Start", "L1 Foundation", "L2 Core", "L3 Advanced", "L4 Olympiad", "L5 Competition", "L6 Elite"].map((l, i) => '<option value="' + i + '">' + l + "</option>").join("") + "</select>" +
      '<select id="archive-kind" aria-label="Source"><option value="all">All sources</option><option value="full">Full text</option><option value="original">Academy originals</option><option value="link">Official papers (link)</option></select></div>' +
      '<p class="bank-result-count" id="archive-count"></p><div class="bank-problem-list" id="archive-list"></div>';
    host.after(section);
    let t;
    section.querySelector("#archive-search").addEventListener("input", () => { clearTimeout(t); t = setTimeout(draw, 250); });
    section.querySelectorAll("select").forEach(s => s.addEventListener("change", draw));
    document.getElementById("archive-count").textContent = "Choose a track or search to browse.";
  }

  function start() {
    fetch("content/bank/manifest.v1.json").then(r => r.ok ? r.json() : null).then(m => {
      if (!m) return;
      manifest = m;
      let tries = 0;
      const wait = setInterval(() => {
        const host = document.getElementById("bank-overview");
        if (host || ++tries > 50) { clearInterval(wait); if (host) mount(host); }
      }, 200);
    }).catch(() => {});
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
