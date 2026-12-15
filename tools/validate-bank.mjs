// Validates the competition archive in content/bank. Run: node tools/validate-bank.mjs
import { readFileSync, existsSync } from "node:fs";
const read = p => JSON.parse(readFileSync(new URL("../" + p, import.meta.url), "utf8"));
const errors = [];
const manifest = read("content/bank/manifest.v1.json");
const sources = new Set(read("content/bank/sources.v1.json").sources.map(s => s.id));
const tracks = new Set(["mathematics", "physics", "chemistry", "biology", "informatics", "chess", "reasoning"]);
const rightsOk = new Set(["link_only", "original_draft", "original_approved", "licensed", "public_domain_verified", "permission_pending"]);
const ids = new Set();
let total = 0;
for (const shard of [...manifest.shards, ...(manifest.imported_shards || [])]) {
  if (!existsSync(new URL("../" + shard.file, import.meta.url))) { errors.push(`Missing shard ${shard.file}`); continue; }
  const data = read(shard.file);
  if (data.count !== data.records.length || shard.count !== data.count) errors.push(`Count mismatch in ${shard.file}`);
  for (const r of data.records) {
    total++;
    const where = `${shard.file} ${r.id}`;
    if (!r.id || ids.has(r.id)) errors.push(`Missing or duplicate id: ${where}`);
    ids.add(r.id);
    if (!tracks.has(r.track) || r.track !== data.track) errors.push(`Bad track: ${where}`);
    if (!Number.isInteger(r.level) || r.level < 0 || r.level > 6) errors.push(`Bad level: ${where}`);
    if (!rightsOk.has(r.rights?.status) || typeof r.rights?.redistribution_allowed !== "boolean") errors.push(`Bad rights: ${where}`);
    if (!sources.has(r.source?.source_id)) errors.push(`Unknown source_id ${r.source?.source_id}: ${where}`);
    if (r.full_text && !r.rights.redistribution_allowed) errors.push(`Full text without redistribution rights: ${where}`);
    if (!r.full_text && (r.statement || r.solution)) errors.push(`Link-only record stores text: ${where}`);
    if (!r.full_text && !r.source?.canonical_url) errors.push(`Link-only record has no link: ${where}`);
    if (r.full_text && !r.statement) errors.push(`Full-text record has no statement: ${where}`);
    if (r.has_solution !== Boolean(r.solution)) errors.push(`has_solution does not match solution: ${where}`);
    if (r.track === "reasoning" && r.full_text && !Number.isInteger(r.reasoning_index)) errors.push(`Reasoning item lacks reasoning_index: ${where}`);
    if (r.walkthrough && (typeof r.walkthrough.answer !== "string" || !Array.isArray(r.walkthrough.steps) || r.walkthrough.steps.length < 2)) errors.push(`Bad walkthrough: ${where}`);
    for (const k of ["idea", "trap", "check", "code"]) if (r.walkthrough && r.walkthrough[k] != null && typeof r.walkthrough[k] !== "string") errors.push(`Walkthrough ${k} must be text: ${where}`);
    if (r.walkthrough?.choices && (!Array.isArray(r.walkthrough.choices) || r.walkthrough.choices.length !== 5)) errors.push(`Walkthrough choices must list five options: ${where}`);
    if (r.format === "chess_puzzle" && !r.chess?.fen) errors.push(`Chess puzzle lacks FEN: ${where}`);
  }
}
if (manifest.total_records !== total) errors.push(`Manifest total ${manifest.total_records} does not match ${total} records`);
if (errors.length) { console.error(errors.slice(0, 50).join("\n")); console.error(`${errors.length} error(s).`); process.exit(1); }
console.log(`Archive validation passed: ${total} records, ${manifest.counts.full_text} full text, ${manifest.counts.link_only} link only.`);
