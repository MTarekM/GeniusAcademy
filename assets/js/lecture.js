/* Lecture mode: turns a lesson into a slide lecture with narration (read aloud by the browser). */
(() => {
"use strict";
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const SAY = [[/\\times/g, " times "], [/\\div/g, " divided by "], [/\\cdot/g, " times "], [/\\le/g, " is at most "], [/\\ge/g, " is at least "], [/\\ne/g, " is not equal to "], [/\\approx/g, " is about "], [/\\pm/g, " plus or minus "],
  [/\\sqrt\{([^{}]*)\}/g, " the square root of $1 "], [/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, " $1 over $2 "], [/\\tfrac\{([^{}]*)\}\{([^{}]*)\}/g, " $1 over $2 "], [/\^2/g, " squared "], [/\^3/g, " cubed "], [/\^\{?([^{}\s]+)\}?/g, " to the power $1 "],
  [/\\operatorname\{([^{}]*)\}/g, "$1"], [/\\dots/g, " and so on up to "], [/\\circ/g, " degrees"], [/\{,\}/g, ","], [/\\[a-zA-Z]+/g, " "], [/[{}]/g, ""], [/=/g, " equals "], [/-/g, " minus "], [/\+/g, " plus "], [/\//g, " over "], [/</g, " is less than "], [/>/g, " is greater than "]];
const spokenMath = m => { let t = m; for (const [r, w] of SAY) t = t.replace(r, w);
  return t.replace(/\b([A-Z])([A-Z])([A-Z])?\b/g, (_, a, b, c) => [a, b, c].filter(Boolean).join(" ")); };
const spoken = s => String(s ?? "").replace(/\$\$([\s\S]*?)\$\$|\$([^$]*)\$/g, (_, a, b) => spokenMath(a ?? b)).replace(/^- /gm, "").replace(/\s+/g, " ").trim();
const chunks = body => { const ps = String(body || "").split(/\n\n+/), out = []; let cur = [];
  const len = a => a.join(" ").length;
  for (const p of ps) { if (cur.length && (len(cur) + p.length > 520 || cur.length >= 3)) { out.push(cur); cur = []; } cur.push(p); }
  if (cur.length) out.push(cur); return out.map(c => c.join("\n\n")); };

function build(lesson, unit) {
  const S = [];
  S.push({kind: "title", h: unit.title, sub: unit.description, list: lesson.goals || [], say: `${unit.title}. ${unit.description} By the end of this lecture you will be able to: ${(lesson.goals || []).map(spoken).join(". ")}.`});
  lesson.sections.forEach(sec => {
    const parts = chunks(sec.body);
    parts.forEach((txt, i) => S.push({kind: "text", h: sec.heading + (parts.length > 1 ? ` (${i + 1} of ${parts.length})` : ""), body: txt, say: (i ? "" : sec.heading.replace(/^\d+\.\s*/, "") + ". ") + spoken(txt)}));
    (sec.blocks || []).forEach(b => {
      if (b.type === "reveal") S.push({kind: "steps", h: b.title || "Step by step", body: b.prompt || "", steps: b.steps || [], say: spoken(b.prompt || "")});
      if (b.type === "check") S.push({kind: "pause", h: "Pause and try", body: b.q, answer: (b.explain || "Answer: " + b.answer), say: "Pause the lecture and try this. " + spoken(b.q)});
      if (b.type === "chess") S.push({kind: "pause", h: b.solution && b.solution.length ? "Find the move" : "Look at the position", body: b.prompt || "", fen: b.fen, orientation: b.orientation, arrows: b.arrows, highlight: b.highlight,
        answer: b.solution && b.solution.length ? "Solution: " + b.solution.join(" ") + (b.explain ? ". " + b.explain : "") : (b.explain || "Now play it out on the board in the lesson."), say: "Pause and look at the board. " + spoken(b.prompt || "")});
      if (b.type === "mcq") S.push({kind: "pause", h: "Pause and choose", body: b.q, list: b.choices, answer: `Answer: ${b.choices[b.answer]}. ${b.explain || ""}`, say: "Pause and choose. " + spoken(b.q) + " " + b.choices.map((c, i) => `Option ${i + 1}: ${spoken(c)}.`).join(" ")});
    });
  });
  (lesson.examples || []).forEach((x, i) => S.push({kind: "steps", h: `Worked example ${i + 1}` + (x.level ? ` · ${x.level}` : ""), body: x.prompt, steps: x.steps && x.steps.length ? x.steps : [x.solution], say: `Worked example ${i + 1}. ` + spoken(x.prompt)}));
  if (lesson.traps?.length) S.push({kind: "title", h: "Watch out for", list: lesson.traps, say: "Before you practise, watch out for these traps. " + lesson.traps.map(spoken).join(" ")});
  S.push({kind: "title", h: "Now practise", sub: `${(lesson.exercises || []).length} practice problems and the checkpoint are waiting under the lecture. Try each one before you open the hint.`, say: "That is the end of the lecture. Now try the practice problems, and then the checkpoint."});
  return S;
}

function open(lesson, unit, rich, typeset) {
  const S = build(lesson, unit); let i = 0, step = 0, auto = false;
  const synth = window.speechSynthesis;
  const dlg = document.createElement("div"); dlg.className = "lec"; dlg.setAttribute("role", "dialog"); dlg.setAttribute("aria-modal", "true"); dlg.setAttribute("aria-label", "Lecture: " + unit.title);
  dlg.innerHTML = `<div class="lec-top"><b>${esc(unit.id)} · ${esc(unit.title)}</b><span class="lec-count"></span><button class="lec-x" aria-label="Close lecture">✕</button></div>
  <div class="lec-bar"><i></i></div><div class="lec-stage"><div class="lec-slide tex"></div></div>
  <div class="lec-ctrl"><button class="btn quiet small" data-a="prev">← Back</button>${synth ? `<button class="btn small" data-a="say">▶ Narrate</button><label class="lec-auto"><input type="checkbox"> Play through</label>` : ""}<button class="btn small" data-a="next">Next →</button></div>
  <p class="lec-keys">Keys: ← → to move, space to narrate, Esc to close.</p>`;
  document.body.append(dlg); document.body.classList.add("lec-open");
  const slideEl = dlg.querySelector(".lec-slide"), count = dlg.querySelector(".lec-count"), barI = dlg.querySelector(".lec-bar i");
  const stop = () => { if (synth) synth.cancel(); };
  const speak = text => new Promise(res => { if (!synth || !text) return res(); stop(); const u = new SpeechSynthesisUtterance(text); u.rate = 0.98; u.onend = u.onerror = () => res(); synth.speak(u); });
  function draw() {
    const s = S[i]; let h = `<div class="lec-kicker">${esc(s.kind === "pause" ? "Your turn" : s.kind === "steps" ? "Work it through" : "Lecture")}</div><h2>${esc(s.h)}</h2>`;
    if (s.sub) h += `<p class="lec-sub">${esc(s.sub)}</p>`;
    if (s.body) h += `<div class="lec-body">${rich(s.body)}</div>`;
    if (s.fen) h += `<div class="lec-board"></div>`;
    if (s.list) h += `<ul class="lec-list">${s.list.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`;
    if (s.kind === "steps") h += `<ol class="lec-steps">${s.steps.map((x, k) => `<li ${k < step ? "" : "hidden"}>${esc(x)}</li>`).join("")}</ol>${step < s.steps.length ? `<p class="lec-hint">Press Next to see step ${step + 1} of ${s.steps.length}.</p>` : ""}`;
    if (s.kind === "pause") h += step ? `<div class="lec-ans">${esc(s.answer)}</div>` : `<p class="lec-hint">Try it, then press Next to see the answer.</p>`;
    slideEl.innerHTML = h; typeset(slideEl);
    if (s.fen && window.GAChess) try { GAChess.render(slideEl.querySelector(".lec-board"), s.fen, {orientation: s.orientation, arrows: s.arrows, highlight: s.highlight}); } catch (e) { console.warn(e); }
    count.textContent = `${i + 1} / ${S.length}`; barI.style.width = (100 * (i + 1) / S.length) + "%";
  }
  const inner = () => { const s = S[i]; return s.kind === "steps" ? s.steps.length : s.kind === "pause" ? 1 : 0; };
  async function next() {
    if (step < inner()) { step++; draw(); if (auto) { const s = S[i]; await speak(s.kind === "steps" ? spoken(s.steps[step - 1]) : spoken(s.answer)); if (auto) next(); } return; }
    if (i < S.length - 1) { i++; step = 0; draw(); if (auto) { await speak(S[i].say); if (auto) setTimeout(next, S[i].kind === "pause" ? 4000 : 400); } }
    else { auto = false; const cb = dlg.querySelector(".lec-auto input"); if (cb) cb.checked = false; }
  }
  const prev = () => { stop(); auto = false; const cb = dlg.querySelector(".lec-auto input"); if (cb) cb.checked = false; if (step > 0) step = 0; else if (i > 0) i--; draw(); };
  const close = () => { stop(); auto = false; dlg.remove(); document.body.classList.remove("lec-open"); document.removeEventListener("keydown", keys); };
  const keys = e => { if (e.key === "Escape") close(); else if (e.key === "ArrowRight") { stop(); next(); } else if (e.key === "ArrowLeft") prev(); else if (e.key === " " && synth) { e.preventDefault(); speak(S[i].say); } };
  dlg.querySelector(".lec-x").onclick = close;
  dlg.querySelector("[data-a=next]").onclick = () => { if (!auto) stop(); next(); };
  dlg.querySelector("[data-a=prev]").onclick = prev;
  const sb = dlg.querySelector("[data-a=say]"); if (sb) sb.onclick = () => speak(S[i].say);
  const ab = dlg.querySelector(".lec-auto input"); if (ab) ab.onchange = async () => { auto = ab.checked; if (auto) { await speak(S[i].say); if (auto) next(); } else stop(); };
  document.addEventListener("keydown", keys); draw(); dlg.querySelector("[data-a=next]").focus();
}
window.GALecture = {open, build, spoken};
})();
