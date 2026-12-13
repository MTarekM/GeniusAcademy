// Genius Academy exam worker (Cloudflare Workers + D1). Skeleton: not deployed.
const GRACE_MS = 30_000; // allowance for network delay on submit

const json = (env, body, status = 200) => new Response(JSON.stringify(body), {
  status,
  headers: {"Content-Type": "application/json", "Access-Control-Allow-Origin": env.ALLOWED_ORIGIN,
            "Access-Control-Allow-Headers": "Authorization, Content-Type", "Access-Control-Allow-Methods": "GET, POST, OPTIONS"}
});

// Verify a Google ID token with Google's tokeninfo endpoint and check the audience.
async function student(request, env) {
  const auth = request.headers.get("Authorization") || "";
  const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
  if (!token) return null;
  const r = await fetch("https://oauth2.googleapis.com/tokeninfo?id_token=" + encodeURIComponent(token));
  if (!r.ok) return null;
  const info = await r.json();
  if (info.aud !== env.GOOGLE_CLIENT_ID || !info.sub) return null;
  if (!["accounts.google.com", "https://accounts.google.com"].includes(info.iss)) return null;
  if (Number(info.exp) * 1000 < Date.now()) return null;
  return {sub: info.sub, email: info.email};
}

const norm = s => String(s ?? "").trim().toLowerCase().replace(/\s+/g, " ");

async function start(env, who, body) {
  const paper = await env.DB.prepare("SELECT * FROM papers WHERE id = ?").bind(body.paperId).first();
  if (!paper) return json(env, {error: "Unknown paper."}, 404);
  const now = new Date();
  if (paper.opens_at && now < new Date(paper.opens_at)) return json(env, {error: "Paper not open yet."}, 403);
  if (paper.closes_at && now > new Date(paper.closes_at)) return json(env, {error: "Paper closed."}, 403);
  let attempt = await env.DB.prepare("SELECT * FROM attempts WHERE paper_id = ? AND student_sub = ?").bind(paper.id, who.sub).first();
  if (!attempt) {
    attempt = {id: crypto.randomUUID(), started_at: now.toISOString(),
               deadline_at: new Date(now.getTime() + paper.duration_seconds * 1000).toISOString()};
    await env.DB.prepare("INSERT INTO attempts (id, paper_id, student_sub, started_at, deadline_at) VALUES (?, ?, ?, ?, ?)")
      .bind(attempt.id, paper.id, who.sub, attempt.started_at, attempt.deadline_at).run();
  }
  if (attempt.submitted_at) return json(env, {error: "Already submitted.", attemptId: attempt.id}, 409);
  const {results} = await env.DB.prepare("SELECT position, prompt, choices, marks FROM questions WHERE paper_id = ? ORDER BY position").bind(paper.id).all();
  return json(env, {attemptId: attempt.id, deadline: attempt.deadline_at, serverTime: now.toISOString(),
    questions: results.map(q => ({...q, choices: q.choices ? JSON.parse(q.choices) : null}))});
}

async function submit(env, who, body) {
  const a = await env.DB.prepare("SELECT * FROM attempts WHERE id = ? AND student_sub = ?").bind(body.attemptId, who.sub).first();
  if (!a) return json(env, {error: "Unknown attempt."}, 404);
  if (a.submitted_at) return json(env, {error: "Already submitted."}, 409);
  const late = Date.now() > new Date(a.deadline_at).getTime() + GRACE_MS;
  const {results: qs} = await env.DB.prepare("SELECT position, answer, marks FROM questions WHERE paper_id = ?").bind(a.paper_id).all();
  const answers = late ? {} : (body.answers || {});
  let score = 0, max = 0;
  const stmts = [];
  for (const q of qs) {
    max += q.marks;
    const given = answers[q.position];
    const ok = given != null && norm(given) === norm(q.answer);
    if (ok) score += q.marks;
    stmts.push(env.DB.prepare("INSERT INTO responses (attempt_id, position, response, correct) VALUES (?, ?, ?, ?)")
      .bind(a.id, q.position, given == null ? null : String(given), ok ? 1 : 0));
  }
  stmts.push(env.DB.prepare("UPDATE attempts SET submitted_at = ?, score = ?, max_score = ? WHERE id = ?")
    .bind(new Date().toISOString(), score, max, a.id));
  await env.DB.batch(stmts);
  return json(env, {score, max, late});
}

async function result(env, who, id) {
  const a = await env.DB.prepare("SELECT a.*, p.solutions_release_at FROM attempts a JOIN papers p ON p.id = a.paper_id WHERE a.id = ? AND a.student_sub = ?").bind(id, who.sub).first();
  if (!a) return json(env, {error: "Unknown attempt."}, 404);
  const released = a.solutions_release_at && new Date() >= new Date(a.solutions_release_at);
  const out = {score: a.score, max: a.max_score, submittedAt: a.submitted_at, solutionsReleased: !!released};
  if (released) {
    const {results} = await env.DB.prepare("SELECT q.position, q.answer, q.solution, r.response, r.correct FROM questions q LEFT JOIN responses r ON r.attempt_id = ? AND r.position = q.position WHERE q.paper_id = ? ORDER BY q.position").bind(a.id, a.paper_id).all();
    out.review = results;
  }
  return json(env, out);
}

export default {
  async fetch(request, env) {
    if (request.method === "OPTIONS") return json(env, {});
    const who = await student(request, env);
    if (!who) return json(env, {error: "Sign in with Google first."}, 401);
    const url = new URL(request.url);
    if (request.method === "POST" && url.pathname === "/exam/start") return start(env, who, await request.json());
    if (request.method === "POST" && url.pathname === "/exam/submit") return submit(env, who, await request.json());
    const m = url.pathname.match(/^\/exam\/result\/([\w-]+)$/);
    if (request.method === "GET" && m) return result(env, who, m[1]);
    return json(env, {error: "Not found."}, 404);
  }
};
