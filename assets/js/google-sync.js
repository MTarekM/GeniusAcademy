/* Google sign-in and Drive sync of progress (browser only, no backend).
   Scope drive.file: the app can see only the file it creates in the student's Drive.
   The access token stays in memory and is never written to storage. */
(() => {
"use strict";
const STORE = "genius-academy-progress-v1", PLACE = "genius-academy-placement-v1", META = "genius-academy-sync-v1";
const FILE = "genius-academy-progress.json";
const SCOPE = "openid email profile https://www.googleapis.com/auth/drive.file";
let token = null, tokenClient = null, user = null;
const read = k => { try { return JSON.parse(localStorage.getItem(k) || "{}"); } catch { return {}; } };
const write = (k, v) => localStorage.setItem(k, JSON.stringify(v));
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const clientId = () => (window.GA_CONFIG && window.GA_CONFIG.googleClientId || "").trim();

/* Merge two records keyed by unit or subject: keep the entry with the later timestamp. */
function mergeMaps(a, b, field) {
  const out = {...a};
  for (const [k, v] of Object.entries(b || {})) {
    const cur = out[k];
    if (!cur || String(v?.[field] || "") > String(cur?.[field] || "")) out[k] = v;
  }
  return out;
}
function merge(local, remote) {
  return {
    schema: "genius-academy-progress", version: 1,
    revision: Math.max(local.revision || 0, remote.revision || 0) + 1,
    progress: mergeMaps(local.progress || {}, remote.progress || {}, "completedAt"),
    placement: mergeMaps(local.placement || {}, remote.placement || {}, "date"),
    savedAt: new Date().toISOString()
  };
}

function loadScript() {
  if (window.google?.accounts?.oauth2) return Promise.resolve();
  return new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = "https://accounts.google.com/gsi/client"; s.async = true;
    s.onload = res; s.onerror = () => rej(Error("Could not load Google sign-in."));
    document.head.appendChild(s);
  });
}
function getToken(prompt) {
  return new Promise((res, rej) => {
    tokenClient = google.accounts.oauth2.initTokenClient({
      client_id: clientId(), scope: SCOPE,
      callback: r => r.error ? rej(Error(r.error_description || r.error)) : (token = r.access_token, res()),
      error_callback: e => rej(Error(e.message || "Sign-in was closed."))
    });
    tokenClient.requestAccessToken({prompt});
  });
}
async function api(url, opts = {}) {
  const r = await fetch(url, {...opts, headers: {...(opts.headers || {}), Authorization: "Bearer " + token}});
  if (r.status === 401) { token = null; throw Error("Google access expired. Sign in again."); }
  if (!r.ok) throw Error("Google Drive replied " + r.status + ".");
  return r;
}
async function findFile() {
  const q = encodeURIComponent(`name='${FILE}' and trashed=false`);
  const d = await (await api(`https://www.googleapis.com/drive/v3/files?q=${q}&spaces=drive&fields=files(id,modifiedTime)&orderBy=modifiedTime desc`)).json();
  return d.files?.[0] || null;
}
async function upload(body, id) {
  const meta = id ? {} : {name: FILE, mimeType: "application/json"};
  const bd = "ga" + Math.random().toString(36).slice(2);
  const payload = `--${bd}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n${JSON.stringify(meta)}\r\n--${bd}\r\nContent-Type: application/json\r\n\r\n${JSON.stringify(body)}\r\n--${bd}--`;
  const url = id ? `https://www.googleapis.com/upload/drive/v3/files/${id}?uploadType=multipart` : "https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart";
  return (await api(url, {method: id ? "PATCH" : "POST", headers: {"Content-Type": `multipart/related; boundary=${bd}`}, body: payload})).json();
}
async function sync() {
  const meta = read(META);
  const local = {revision: meta.revision || 0, progress: read(STORE), placement: read(PLACE)};
  const f = await findFile();
  const remote = f ? await (await api(`https://www.googleapis.com/drive/v3/files/${f.id}?alt=media`)).json() : {};
  const merged = merge(local, remote);
  const saved = await upload(merged, f?.id);
  write(STORE, merged.progress); write(PLACE, merged.placement);
  write(META, {revision: merged.revision, fileId: saved.id || f?.id, lastSync: merged.savedAt});
}

function view(el, msg) {
  const id = clientId(), meta = read(META);
  if (!id) {
    el.innerHTML = `<div class="card"><div class="kicker">Google Drive sync</div><h3>Not set up yet</h3><p class="muted">Sign-in with Google will appear here once the academy's Google client is configured. Until then, use Export progress to keep a copy.</p></div>`;
    return;
  }
  el.innerHTML = `<div class="card"><div class="kicker">Google Drive sync</div>
    <h3>${user ? "Signed in as " + esc(user.name || user.email) : "Keep progress in your Google Drive"}</h3>
    <p class="muted">${user ? `Progress is saved to <b>${FILE}</b> in your Drive. The academy can see only this file.` : "Sign in to save progress to a file in your own Drive and continue on any device."}
    ${meta.lastSync ? `<br>Last sync: ${esc(new Date(meta.lastSync).toLocaleString())}` : ""}</p>
    ${msg ? `<p class="muted"><b>${esc(msg)}</b></p>` : ""}
    <div style="display:flex;gap:10px;flex-wrap:wrap">${user
      ? '<button class="btn small" id="gsSync">Sync now</button><button class="btn small quiet" id="gsOut">Sign out</button>'
      : '<button class="btn small" id="gsIn">Continue with Google</button>'}</div>
    <p class="muted" style="font-size:.85em;margin-top:10px">Signing out does not delete the Drive file. Synced progress is a personal record, not a certified exam result.</p></div>`;
  const run = async (fn, okMsg) => { try { await fn(); view(el, okMsg); } catch (e) { view(el, e.message); } };
  el.querySelector("#gsIn")?.addEventListener("click", () => run(async () => {
    await loadScript(); await getToken("consent");
    user = await (await api("https://www.googleapis.com/oauth2/v3/userinfo")).json();
    await sync();
  }, "Synced with your Drive."));
  el.querySelector("#gsSync")?.addEventListener("click", () => run(async () => { if (!token) await getToken(""); await sync(); }, "Synced with your Drive."));
  el.querySelector("#gsOut")?.addEventListener("click", () => {
    if (token) google.accounts.oauth2.revoke(token, () => {});
    token = null; user = null; view(el, "Signed out. Progress stays in this browser.");
  });
}
window.GASync = {mount: el => el && view(el), merge};
if (typeof module !== "undefined") module.exports = {merge};
})();
