import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const readJson = (file) => JSON.parse(fs.readFileSync(new URL(file, import.meta.url), "utf8"));
const curriculum = readJson("../content/curriculum.v1.json");
const questions = readJson("../content/diagnostic-questions.v1.json");
const lessonIndex = readJson("../content/lessons.v1.json");
const lessonData = {lessons: (lessonIndex.lessons || []).map(e => e.file ? readJson("../" + e.file) : e)};
const resourceData = readJson("../content/resources.v1.json");
const advancedData = readJson("../content/advanced-modules.v1.json");

const { Game: ChessGame } = createRequire(import.meta.url)("../assets/js/chess-rules.js");
const errors = [];
const warn = [];
const knownStages = new Set(["Foundation", "Core", "Advanced", "Olympiad", "Competition", "University"]);
const unitMap = new Map();
const subjectUnits = new Map();

if (!Array.isArray(curriculum.subjects) || curriculum.subjects.length === 0) {
  errors.push("Curriculum must contain at least one subject.");
} else {
  for (const subject of curriculum.subjects) {
    if (!subject.id || !subject.name || !Array.isArray(subject.units)) {
      errors.push("Every subject needs an id, name and units array.");
      continue;
    }
    if (subjectUnits.has(subject.id)) errors.push(`Duplicate subject id: ${subject.id}`);
    const local = new Map();
    subjectUnits.set(subject.id, local);
    for (const unit of subject.units) {
      if (!Array.isArray(unit) || unit.length !== 6) {
        errors.push(`Malformed unit in ${subject.id}; expected [id,title,stage,prerequisites,objectives,description].`);
        continue;
      }
      const [id, title, stage, prerequisites, objectives, description] = unit;
      if (!id || !title || !description || !Array.isArray(prerequisites) || !Array.isArray(objectives) || objectives.length === 0) {
        errors.push(`Unit ${id || "(missing id)"} has missing required fields.`);
        continue;
      }
      if (!knownStages.has(stage)) errors.push(`Unit ${id} uses unknown stage "${stage}".`);
      if (unitMap.has(id)) errors.push(`Duplicate unit id: ${id}`);
      unitMap.set(id, { subjectId: subject.id, prerequisites });
      local.set(id, unit);
    }
  }
}

for (const [id, unit] of unitMap) {
  for (const prerequisite of unit.prerequisites) {
    if (!unitMap.has(prerequisite)) errors.push(`Unit ${id} references missing prerequisite ${prerequisite}.`);
    else if (unitMap.get(prerequisite).subjectId !== unit.subjectId) {
      errors.push(`Unit ${id} references prerequisite ${prerequisite} from another subject.`);
    }
  }
}

// Detect prerequisite cycles with a depth-first traversal.
const visiting = new Set();
const visited = new Set();
function visit(id, trail = []) {
  if (visiting.has(id)) {
    errors.push(`Prerequisite cycle detected: ${[...trail, id].join(" -> ")}`);
    return;
  }
  if (visited.has(id)) return;
  visiting.add(id);
  for (const dependency of unitMap.get(id)?.prerequisites ?? []) {
    if (unitMap.has(dependency)) visit(dependency, [...trail, id]);
  }
  visiting.delete(id);
  visited.add(id);
}
for (const id of unitMap.keys()) visit(id);

if (!Array.isArray(questions)) {
  errors.push("Diagnostic question bank must be a JSON array.");
} else {
  const questionIds = new Set();
  for (const q of questions) {
    if (!q.id || questionIds.has(q.id)) errors.push(`Missing or duplicate question id: ${q.id || "(missing)"}`);
    questionIds.add(q.id);
    if (!unitMap.has(q.unit)) errors.push(`Question ${q.id} references unknown unit ${q.unit}.`);
    if (q.type !== "single-choice") errors.push(`Question ${q.id} has unsupported type "${q.type}".`);
    if (!Array.isArray(q.choices) || q.choices.length < 2 || !Number.isInteger(q.answer) || q.answer < 0 || q.answer >= q.choices.length) {
      errors.push(`Question ${q.id} has invalid choices or answer index.`);
    }
    if (!q.prompt || !q.explanation) errors.push(`Question ${q.id} needs a prompt and explanation.`);
  }
}

const lessons = lessonData.lessons;
if (!Array.isArray(lessons)) {
  errors.push("Lesson file must contain a lessons array.");
} else {
  const lessonIds = new Set();
  for (const lesson of lessons) {
    if (!unitMap.has(lesson.unit)) errors.push(`Lesson references unknown unit ${lesson.unit}.`);
    if (lessonIds.has(lesson.unit)) errors.push(`Duplicate lesson for unit ${lesson.unit}.`);
    lessonIds.add(lesson.unit);
    if (!lesson.title || !Number.isFinite(lesson.estimatedMinutes) || lesson.estimatedMinutes <= 0) {
      errors.push(`Lesson ${lesson.unit} needs a title and positive estimatedMinutes.`);
    }
    for (const field of ["sections", "examples", "exercises"]) {
      if (!Array.isArray(lesson[field])) errors.push(`Lesson ${lesson.unit} is missing its ${field} array.`);
    }
    if (Array.isArray(lesson.sections) && lesson.sections.some(x => !x.heading || !x.body)) {
      errors.push(`Lesson ${lesson.unit} contains a section without a heading or body.`);
    }
    // Interactive blocks inside sections: check, mcq, reveal, widget and chess.
    for (const section of Array.isArray(lesson.sections) ? lesson.sections : []) {
      for (const block of section.blocks || []) {
        const where = `Lesson ${lesson.unit} block (${block.type})`;
        if (block.type === "check") { if (!block.q || block.answer === undefined || block.answer === "") errors.push(`${where} needs q and answer.`); }
        else if (block.type === "mcq") { if (!block.q || !Array.isArray(block.choices) || block.choices.length < 2 || !Number.isInteger(block.answer) || block.answer < 0 || block.answer >= block.choices.length) errors.push(`${where} has invalid choices or answer index.`); }
        else if (block.type === "reveal") { if (!Array.isArray(block.steps) || !block.steps.length) errors.push(`${where} needs steps.`); }
        else if (block.type === "widget") { if (!block.name) errors.push(`${where} needs a widget name.`); }
        else if (block.type === "chess") {
          let game = null;
          try { game = new ChessGame(block.fen); } catch (error) { errors.push(`${where} has an invalid FEN: ${error.message}`); }
          if (game && block.solution !== undefined && !Array.isArray(block.solution)) errors.push(`${where} solution must be an array of moves.`);
          if (game && Array.isArray(block.solution)) {
            for (const move of block.solution) if (!game.move(move)) { errors.push(`${where}: move ${move} is not legal.`); break; }
            if (block.mateIn && !game.isCheckmate()) errors.push(`${where}: solution does not end in checkmate.`);
          }
          if (block.orientation && !["white", "black"].includes(block.orientation)) errors.push(`${where} orientation must be white or black.`);
        } else errors.push(`${where}: unknown block type.`);
      }
    }
    if (Array.isArray(lesson.examples) && lesson.examples.some(x => !x.prompt || !x.solution)) {
      errors.push(`Lesson ${lesson.unit} contains an incomplete worked example.`);
    }
    if (Array.isArray(lesson.exercises) && lesson.exercises.some(x => !x.q || !x.a)) {
      errors.push(`Lesson ${lesson.unit} contains an incomplete practice exercise.`);
    }
  }
}

const allowedSubjects = new Set(["mathematics", "physics", "biology", "chemistry", "informatics", "chess", "reasoning"]);
const allowedRegions = new Set(["United States", "China", "International"]);
if (!Array.isArray(resourceData.resources) || resourceData.resources.length === 0) {
  errors.push("Resource library must contain at least one resource.");
} else {
  const resourceIds = new Set();
  for (const resource of resourceData.resources) {
    if (!resource.id || resourceIds.has(resource.id)) errors.push(`Missing or duplicate resource id: ${resource.id || "(missing)"}`);
    resourceIds.add(resource.id);
    if (!allowedSubjects.has(resource.subject)) errors.push(`Resource ${resource.id} has unknown subject ${resource.subject}.`);
    if (!allowedRegions.has(resource.region)) errors.push(`Resource ${resource.id} has unknown region ${resource.region}.`);
    if (!resource.title || !resource.description || !resource.type || !resource.level || !resource.language || !resource.access) {
      errors.push(`Resource ${resource.id} is missing descriptive metadata.`);
    }
    try {
      const url = new URL(resource.url);
      if (url.protocol !== "https:") errors.push(`Resource ${resource.id} must use HTTPS.`);
    } catch {
      errors.push(`Resource ${resource.id} has an invalid URL.`);
    }
  }
}

if (!Array.isArray(advancedData.modules)) {
  errors.push("Advanced modules must be an array.");
} else {
  const advancedUnits = new Set();
  const problemIds = new Set();
  const levels = new Set(["Foundation", "National", "Olympiad"]);
  for (const module of advancedData.modules) {
    if (!unitMap.has(module.unit)) errors.push(`Advanced module references unknown unit ${module.unit}.`);
    if (advancedUnits.has(module.unit)) errors.push(`Duplicate advanced module for ${module.unit}.`);
    advancedUnits.add(module.unit);
    if (!module.title || !module.standard || !Number.isFinite(module.minutes) || module.minutes <= 0) {
      errors.push(`Advanced module ${module.unit} needs title, alignment standard and study time.`);
    }
    if (!Array.isArray(module.objectives) || module.objectives.length < 2) errors.push(`Advanced module ${module.unit} needs measurable objectives.`);
    for (const field of ["sections", "examples", "problems"]) {
      if (!Array.isArray(module[field]) || module[field].length < 2) errors.push(`Advanced module ${module.unit} needs at least two ${field}.`);
    }
    for (const section of module.sections || []) if (!section.heading || !section.body) errors.push(`Incomplete section in ${module.unit}.`);
    for (const example of module.examples || []) if (!example.prompt || !example.solution) errors.push(`Incomplete example in ${module.unit}.`);
    for (const problem of module.problems || []) {
      if (!problem.id || problemIds.has(problem.id)) errors.push(`Duplicate or missing advanced problem ID ${problem.id}.`);
      problemIds.add(problem.id);
      if (!problem.id?.includes("-"+module.unit+"-")) errors.push(`Advanced problem ${problem.id} does not match its unit ${module.unit}.`);
      if (!levels.has(problem.level) || !problem.prompt || !problem.hint || !problem.solution || !problem.format || !Array.isArray(problem.skills) || !problem.skills.length) {
        errors.push(`Incomplete or malformed advanced problem ${problem.id}.`);
      }
    }
  }
}

const problemBank = readJson("../content/problem-bank.v1.json");
const coverage = readJson("../content/problem-bank-coverage.v1.json");
if (!Array.isArray(problemBank.problems)) {
  errors.push("Problem bank must contain a problems array.");
} else {
  const bankIds = new Set();
  const bankLevels = new Set(["Foundation", "Core", "Advanced", "National", "Olympiad", "International Olympiad", "University"]);
  for (const problem of problemBank.problems) {
    if (!problem.id || bankIds.has(problem.id)) errors.push(`Problem bank has a missing or duplicate ID: ${problem.id || "(missing)"}.`);
    bankIds.add(problem.id);
    if (!unitMap.has(problem.unit)) errors.push(`Problem ${problem.id} references unknown unit ${problem.unit}.`);
    if (!problem.subject || !problem.pathway || !problem.statement || !problem.solution) errors.push(`Problem ${problem.id} is missing required content or classification.`);
    if (!bankLevels.has(problem.difficulty_label)) errors.push(`Problem ${problem.id} has unknown difficulty label ${problem.difficulty_label}.`);
    if (!Number.isInteger(problem.difficulty) || problem.difficulty < 1 || problem.difficulty > 5) errors.push(`Problem ${problem.id} has invalid numeric difficulty.`);
    if (!problem.source?.type || !problem.rights?.status || !problem.review?.status) errors.push(`Problem ${problem.id} is missing provenance, rights or review metadata.`);
    if (!Array.isArray(problem.skills) || !Array.isArray(problem.hints)) errors.push(`Problem ${problem.id} must have skills and hints arrays.`);
    if (!problem.marking || !Object.prototype.hasOwnProperty.call(problem.marking, "max_marks")) errors.push(`Problem ${problem.id} must declare marking metadata (null is allowed).`);
  }
  if (problemBank.problem_count !== problemBank.problems.length) errors.push("Problem bank problem_count does not match its records.");
  if (coverage.total_unique_problems !== bankIds.size) errors.push("Coverage total does not match unique problem IDs.");
  const computed = new Map();
  for (const problem of problemBank.problems) computed.set(problem.subject, (computed.get(problem.subject) || 0) + 1);
  for (const row of coverage.counts_by_subject || []) {
    if (computed.get(row.subject) !== row.total) errors.push(`Coverage count mismatch for subject ${row.subject}.`);
  }
}

// Validate authored tutor guides. Every bank item also has a universal, subject-aware
// guided scaffold in tutor-mode.js when no bespoke guide exists.
const tutorGuideDir = new URL("../content/tutor-guides/", import.meta.url);
const knownBankIds = new Set(problemBank.problems.map(problem => problem.id));
let authoredTutorGuideCount = 0;
if (!fs.existsSync(tutorGuideDir)) {
  errors.push("Tutor guide directory is missing.");
} else {
  for (const filename of fs.readdirSync(tutorGuideDir).filter(name => name.endsWith(".json"))) {
    let guide;
    try {
      guide = JSON.parse(fs.readFileSync(new URL(filename, tutorGuideDir), "utf8"));
    } catch (error) {
      errors.push(`Tutor guide ${filename} is not valid JSON: ${error.message}`);
      continue;
    }
    if (!knownBankIds.has(guide.problem_id)) errors.push(`Tutor guide ${filename} references unknown problem ${guide.problem_id}.`);
    if (filename !== `${guide.problem_id}.json`) errors.push(`Tutor guide filename ${filename} must match its problem ID.`);
    if (!Array.isArray(guide.lesson_flow) || guide.lesson_flow.length < 1) errors.push(`Tutor guide ${filename} needs a lesson_flow.`);
    if (!Array.isArray(guide.hint_ladder) || guide.hint_ladder.length < 1) errors.push(`Tutor guide ${filename} needs a hint_ladder.`);
    if (!Array.isArray(guide.misconception_routes) || !guide.solution_debrief || !guide.mastery_check) errors.push(`Tutor guide ${filename} is missing remediation, debrief or mastery sections.`);
    authoredTutorGuideCount++;
  }
}
const universalTutorCoverage = Math.max(0, problemBank.problems.length - authoredTutorGuideCount);

const resourceRegistry = readJson("../content/resource-registry.v1.json");
if (!Array.isArray(resourceRegistry.records) || resourceRegistry.count !== resourceRegistry.records.length) {
  errors.push("Resource registry count must match its records array.");
} else {
  const sourceIds = new Set();
  for (const source of resourceRegistry.records) {
    if (!source.id || sourceIds.has(source.id)) errors.push(`Missing or duplicate resource source id: ${source.id || "(missing)"}`);
    sourceIds.add(source.id);
    if (!source.name || !source.type || !Array.isArray(source.pathways) || !source.url || !source.authority || !source.role || !source.reuse) {
      errors.push(`Resource source ${source.id || "(missing)"} is missing required metadata.`);
    }
    if (!/^https:\/\//.test(source.url)) errors.push(`Resource source ${source.id} must use HTTPS.`);
    if (source.pathways?.some(p => !["IMO","Putnam","IPhO","IBO","IOI","ICPC","IChO","shared_foundations"].includes(p))) {
      errors.push(`Resource source ${source.id} references an unknown pathway.`);
    }
  }
}

if (errors.length) {
  console.error("Genius Academy content validation FAILED:");
  for (const error of errors) console.error(`- ${error}`);
  process.exit(1);
}

const subjectCount = curriculum.subjects.length;
const questionCount = questions.length;
console.log("Genius Academy content validation passed.");
console.log(`Subjects: ${subjectCount} | Units: ${unitMap.size} | Lessons: ${lessons.length} | Diagnostic questions: ${questionCount}`);
console.log(`Advanced modules: ${advancedData.modules.length} | Original graduated problems: ${advancedData.modules.reduce((n,m)=>n+m.problems.length,0)}`);
console.log(`Tutor coverage: ${problemBank.problems.length} problems supported | ${authoredTutorGuideCount} problem-specific guides | ${universalTutorCoverage} universal guided scaffolds`);
if (lessons.length < unitMap.size) {
  console.log(`Coverage note: ${unitMap.size - lessons.length} units do not yet have authored lesson content.`);
}
