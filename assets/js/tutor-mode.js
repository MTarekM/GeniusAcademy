(()=>{
"use strict";
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const dlg=document.createElement("dialog");dlg.className="tutor-dialog";dlg.innerHTML='<button class="tutor-close" type="button" aria-label="Close tutor">×</button><div class="tutor-kicker">GENIUS ACADEMY · GUIDED TUTOR</div><div class="tutor-body"></div>';document.body.append(dlg);
const body=dlg.querySelector(".tutor-body");dlg.querySelector(".tutor-close").onclick=()=>dlg.close();
let guide=null,problem=null,step=0,hint=0,problemId="",guideKind="authored";
const key=()=>"ga-tutor-v2:"+problemId;
const readSaved=()=>{try{return JSON.parse(localStorage.getItem(key())||"{}")}catch{return {}}};
const save=(patch={})=>{const old=readSaved();localStorage.setItem(key(),JSON.stringify({...old,...patch,updatedAt:new Date().toISOString()}))};
const subjectMethods={
 mathematics:{orient:"Identify exactly what must be proved, calculated or constructed. Separate assumptions from the conclusion.",interpret:"Name the definitions, identities or theorems that genuinely apply. Check their hypotheses before using them.",plan:"Choose a short chain of lemmas or transformations. For a proof, state the key claim before writing algebra.",execute:"Work one justified step at a time. Keep equality, implication and divisibility directions explicit.",check:"Test boundary cases, reverse implications where relevant, and verify that the argument proves the full statement."},
 physics:{orient:"Choose the physical system and define the quantities, known values and target. Sketch the situation and choose axes/sign conventions.",interpret:"List assumptions and select the governing model: Newton's laws, energy, momentum, fields, waves or thermodynamics.",plan:"Write the governing equation symbolically before substituting numbers. Check whether conservation laws' conditions hold.",execute:"Substitute with units, preserve signs and vectors, and show intermediate steps.",check:"Check dimensions, significant figures, limiting cases and whether the result is physically plausible."},
 biology:{orient:"Identify the biological system, the question being asked and the level of organisation involved.",interpret:"Separate observation, hypothesis, mechanism and conclusion. Identify variables, controls and the relevant biological process.",plan:"Decide what evidence would distinguish competing explanations. For data, inspect axes, controls, sample size and variation.",execute:"Connect each inference to evidence. Distinguish correlation from causation and avoid claims beyond the data.",check:"Check whether the conclusion follows from the evidence, whether confounders remain and what further experiment would test it."},
 informatics:{orient:"Restate the input, required output and constraints. Estimate input size before choosing an algorithm.",interpret:"Consider a simple baseline, then identify the bottleneck. Choose data structures that support the needed operations.",plan:"State the algorithm and its invariant or correctness argument before coding. Estimate time and memory complexity.",execute:"Trace a small example, handle indices and boundary cases, then implement the core transition or operation.",check:"Test smallest and largest inputs, duplicates, disconnected or degenerate cases as appropriate. Recheck complexity."},
 chemistry:{orient:"List the species, phases, conditions and requested quantity. Write a balanced reaction when one is involved.",interpret:"Identify the governing framework: stoichiometry, equilibrium, acid-base, kinetics, redox or structure/property.",plan:"Set up the mole balance, ICE table, rate law or electron balance before inserting values.",execute:"Keep units and stoichiometric coefficients explicit. State approximations and solve the resulting equations carefully.",check:"Check atom and charge balance, units, physical bounds, significant figures and whether approximations are self-consistent."}
};
function makeFallback(p,lesson,advanced){
 const method=subjectMethods[p.subject]||subjectMethods.mathematics;
 const fmt=p.format||"problem";
 const formatPrompt=fmt==="proof"?"What is the exact proposition, and what would count as a complete proof?":fmt==="algorithm"?"What are the constraints, algorithmic invariant and required complexity?":fmt==="data-interpretation"?"What pattern is visible in the data, and which control or comparison supports the inference?":fmt==="numerical"||fmt==="derivation"?"Which equation or model connects the given quantities to the unknown?":"What is being asked, and what information or principle will determine the answer?";
 const transfer=lesson?.exercises?.find(x=>x.q&&x.q.trim()!==p.statement.trim());
 const related=advanced?.modules?.find(m=>m.unit===p.unit)?.problems?.find(x=>x.prompt&&x.prompt.trim()!==p.statement.trim());
 const transferText=transfer?.q||related?.prompt||"Without looking at the solution, explain the central idea in this problem and construct a small new example that tests the same idea.";
 const transferAnswer=transfer?.a||related?.solution||"";
 return {
  schema_version:"1.0.0",guide_id:"UNIVERSAL-"+p.id,problem_id:p.id,guide_mode:"universal_scaffold",
  teaching_goal:"Work through this "+p.subject_name+" problem using a disciplined, subject-specific problem-solving process.",
  teacher_brief:{core_idea:"This is a guided problem-solving scaffold built from the published problem record and the academy's subject methodology. It is not a separately authored or expert-reviewed individual tutor script.",why_it_works:"The sequence separates interpretation, planning, execution and verification so that the learner can expose their reasoning instead of jumping to an answer.",prerequisites:p.skills||[],do_not_give_away:["Do not reveal the solution before the learner has attempted the task.","Do not treat moving through the prompts as proof of mastery."]},
  lesson_flow:[
   {step_id:"orient",phase:"orient",teacher_explanation:"Problem: "+p.statement+(p.choices?.length?"\\n\\nOptions: "+p.choices.map((x,i)=>(i+1)+". "+x).join(" | "):""),student_prompt:"Restate the task in your own words. What exactly must your final answer establish?",expected_evidence:"A precise statement of the required output or conclusion.",if_stuck:"Underline the command verb and the quantity, object or claim the question asks for.",advance_when:"The target is stated without solving the problem."},
   {step_id:"interpret",phase:"interpret",teacher_explanation:method.orient+" "+method.interpret,student_prompt:formatPrompt+" List the relevant givens, definitions and constraints.",expected_evidence:"Relevant information is separated from irrelevant detail; assumptions are explicit.",if_stuck:"Start with the definitions and constraints. What would you need to know to justify the answer?",advance_when:"The learner identifies a plausible governing concept or model."},
   {step_id:"plan",phase:"plan",teacher_explanation:method.plan,student_prompt:"Write a short plan before calculating or proving anything. What is your first justified step, and why?",expected_evidence:"A coherent sequence of steps linked to the stated goal.",if_stuck:"Try a small example, draw a representation, or work backwards from the required conclusion.",advance_when:"A plan exists and its first step is justified."},
   {step_id:"execute",phase:"execute",teacher_explanation:method.execute,student_prompt:"Carry out the first part of your plan. Show the intermediate reasoning rather than only the final result.",expected_evidence:"Traceable steps, equations, evidence or algorithmic reasoning.",if_stuck:"Return to the governing definition or equation and apply it to one part of the problem.",advance_when:"The main reasoning is written in checkable steps."},
   {step_id:"justify",phase:"justify",teacher_explanation:"A correct-looking answer is not enough: explain why each key step is valid and what assumptions it uses.",student_prompt:"Which step is the most important in your argument? Justify it and identify any assumption it depends on.",expected_evidence:"The key inference is justified and assumptions are named.",if_stuck:"Ask whether the step follows from a definition, a theorem, a conservation law, a controlled comparison or an algorithm invariant.",advance_when:"The learner can defend the central inference."},
   {step_id:"check",phase:"check",teacher_explanation:method.check,student_prompt:"Check your result independently. What test could expose an error? Record the final answer with appropriate units, conditions or proof conclusion.",expected_evidence:"An independent check and a final answer that addresses the original task.",if_stuck:"Substitute the result back, test an edge case, inspect dimensions or compare against the data and controls.",advance_when:"The result is checked and communicated clearly."}
  ],
  hint_ladder:(p.hints?.length?p.hints.map((h,i)=>({level:i+1,hint:h,reveal_policy:"after_student_attempt",follow_up_question:"What does this hint let you do next?"})):["Identify the target and rewrite the givens clearly.","Choose the governing definition, theorem or model before substituting values.","Test your plan on a small case and check each inference."].map((h,i)=>({level:i+1,hint:h,reveal_policy:"after_student_attempt",follow_up_question:"What is your next justified step?"}))),
  misconception_routes:[],
  solution_debrief:{complete_solution:p.solution||"No worked solution is available in the problem record yet. Do not infer or invent one.",reasoning_map:["Interpret the exact task and constraints.","Choose a subject-appropriate model or proof strategy.","Execute the plan with explicit reasoning.","Verify the result independently."],verification:method.check,alternative_methods:[],transfer:[transferText]},
  mastery_check:{independent_prompt:transferText,success_criteria:["Work independently before opening any solution.","Explain the governing idea, not just the answer.","Show enough intermediate reasoning to be checked.","Verify the result and state assumptions or units."],retry_policy:"If the attempt is incomplete, return to the earliest step where the reasoning is unsupported, revise it, and retry. This browser tool does not automatically grade the response.",delayed_retrieval_prompt:"Revisit this skill after 24–72 hours and solve a fresh problem without hints."},
  transfer_answer:transferAnswer
 };
}
function render(){
 const s=guide.lesson_flow[step],saved=readSaved();
 body.innerHTML=(guideKind==="authored"?"":'<p class="tutor-notice">Universal guided scaffold · this item does not yet have its own expert-authored tutor script.</p>')+
 '<p class="tutor-progress">Step '+(step+1)+' / '+guide.lesson_flow.length+' · '+esc(s.phase.replaceAll("_"," "))+'</p><h2>'+esc(guide.teaching_goal)+'</h2>'+
 '<section class="tutor-teach"><h3>Explanation</h3><p>'+esc(s.teacher_explanation)+'</p></section>'+
 '<section class="tutor-question"><h3>Think and respond</h3><p>'+esc(s.student_prompt)+'</p><textarea id="tutor-response" rows="4" placeholder="Write your reasoning…">'+esc(saved.responses?.[step]||"")+'</textarea><p class="tutor-small">Evidence to look for: '+esc(s.expected_evidence)+'</p></section>'+
 '<details class="tutor-support"><summary>I am stuck</summary><p>'+esc(s.if_stuck)+'</p></details>'+
 '<section class="tutor-hints"><button type="button" id="tutor-hint" '+(hint>=guide.hint_ladder.length?"disabled":"")+'>Reveal hint '+(hint+1)+'</button><p>'+esc(guide.hint_ladder.slice(0,hint).map(h=>h.hint).join("\n\n")||"Try the prompt before revealing a hint.")+'</p></section>'+
 '<div class="tutor-actions"><button id="tutor-back" '+(step===0?"disabled":"")+'>Back</button><button id="tutor-next">'+(step===guide.lesson_flow.length-1?"Continue to debrief":"I have tried this · Next")+'</button></div>';
 body.querySelector("#tutor-back").onclick=()=>{save({responses:{...readSaved().responses,[step]:body.querySelector("#tutor-response").value},hintsUsed:hint});step--;render()};
 body.querySelector("#tutor-next").onclick=()=>{save({responses:{...readSaved().responses,[step]:body.querySelector("#tutor-response").value},hintsUsed:hint});if(step<guide.lesson_flow.length-1){step++;render()}else debrief()};
 body.querySelector("#tutor-hint").onclick=()=>{hint=Math.min(guide.hint_ladder.length,hint+1);save({hintsUsed:hint});render()};
}
function debrief(){
 const d=guide.solution_debrief,m=guide.mastery_check,saved=readSaved();
 body.innerHTML=(guideKind==="authored"?"":'<p class="tutor-notice">Scaffold-based debrief · the answer below is taken from the problem-bank record, not generated or independently verified by this tutor.</p>')+
 '<p class="tutor-progress">Guided steps complete</p><h2>Consolidate, then solve independently</h2>'+
 '<section class="tutor-teach"><h3>Reasoning map</h3><ol>'+d.reasoning_map.map(x=>'<li>'+esc(x)+'</li>').join("")+'</ol><p>'+esc(d.verification)+'</p></section>'+
 '<details class="tutor-support"><summary>Reveal recorded worked solution</summary><p>'+esc(d.complete_solution)+'</p></details>'+
 '<section class="tutor-question"><h3>Independent transfer task</h3><p>'+esc(m.independent_prompt)+'</p><textarea id="tutor-transfer" rows="5" placeholder="Solve without hints…">'+esc(saved.transferResponse||"")+'</textarea><ul>'+m.success_criteria.map(x=>'<li>'+esc(x)+'</li>').join("")+'</ul></section>'+
 (guide.transfer_answer?'<details class="tutor-support"><summary>Reveal transfer exercise answer</summary><p>'+esc(guide.transfer_answer)+'</p></details>':"")+
 '<button id="tutor-save">Save attempt on this device</button><p class="tutor-small">Saved locally in this browser. Responses are not automatically graded, uploaded or certified as mastery.</p>';
 body.querySelector("#tutor-save").onclick=()=>{save({transferResponse:body.querySelector("#tutor-transfer").value,hintsUsed:hint,guidedStepsCompleted:true,savedAt:new Date().toISOString(),guideKind});body.querySelector("#tutor-save").textContent="Saved on this device"};
}
async function openTutor(id,button){
 problemId=id;step=0;hint=0;guide=null;guideKind="authored";problem=null;button.disabled=true;
 try{
  const guideResponse=await fetch("content/tutor-guides/"+encodeURIComponent(id)+".json");
  if(guideResponse.ok){guide=await guideResponse.json();if(guide.problem_id!==id)throw Error("Tutor guide ID mismatch.");}
  else{
   const [bankRes,lessonsRes,advancedRes]=await Promise.all([
    fetch("content/problem-bank.v1.json"),fetch("content/lessons.v1.json"),fetch("content/advanced-modules.v1.json")
   ]);
   if(!bankRes.ok)throw Error("Problem bank could not be loaded. Please refresh and try again.");
   const bank=await bankRes.json(),lessons=lessonsRes.ok?await lessonsRes.json():{lessons:[]},advanced=advancedRes.ok?await advancedRes.json():{modules:[]};
   problem=bank.problems.find(p=>p.id===id);
   if(problem&&window.GALesson){try{const full=await window.GALesson(problem.unit);if(full)lessons.lessons=[full];}catch(e){}}
   if(!problem)throw Error("This problem is not present in the published problem bank.");
   const lesson=lessons.lessons?.find(x=>x.unit===problem.unit);
   guide=makeFallback(problem,lesson,advanced);guideKind="universal";
  }
  render();
 }catch(err){body.innerHTML='<h2>Tutor could not open</h2><p>'+esc(err.message)+'</p><p>No solution or explanation has been fabricated.</p>'}
 dlg.showModal();button.disabled=false;
}
document.addEventListener("click",e=>{const b=e.target.closest("[data-tutor]");if(!b)return;openTutor(b.dataset.tutor,b)});
function addButtons(){
 document.querySelectorAll(".bank-problem").forEach(card=>{
  const actions=card.querySelector(".bank-problem-actions");if(!actions||actions.querySelector("[data-tutor]"))return;
  const meta=card.querySelector(".bank-problem-meta")?.textContent||"",id=meta.split(" · ").pop()?.trim();if(!id)return;
  const b=document.createElement("button");b.type="button";b.dataset.tutor=id;b.textContent="Open tutor mode";actions.prepend(b);
 });
}
new MutationObserver(addButtons).observe(document.body,{childList:true,subtree:true});addButtons();
})();