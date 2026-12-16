// Smoke test: build every widget with sample configs in a fake DOM, press every button, move every control.
const {install} = require('./fake-dom.cjs'); const doc = install(); const W = {}; globalThis.GAIX = {register: (n, f) => { W[n] = f; }};
for (const f of ['core', 'cs', 'chem', 'life', 'reason']) require('../../assets/js/sims-' + f + '.js');
const S = globalThis.GASim; let bad = 0, runs = 0;
const samples = require('./samples.json');
function exercise(name, cfg) {
  const errs = (S.checkers[name] || (() => [`no checker for ${name}`]))(cfg);
  if (errs.length) { bad++; console.log(`CHECK ${name}:`, errs.slice(0, 3)); return; }
  const stage = doc.createElement('div');
  try {
    W[name](stage, Object.assign({type: 'widget', name}, cfg)); globalThis.__flushRAF(60);
    for (const inp of stage.querySelectorAll('input')) { if (inp.type === 'range') inp.value = +inp.max; else if (inp.type === 'checkbox') inp.checked = !inp.checked; inp.dispatch('input'); inp.dispatch('change'); }
    for (const s of stage.querySelectorAll('select')) { const o = s.querySelectorAll('option')[1] || s.querySelectorAll('option')[0]; if (o) s.value = o.value; s.dispatch('change'); }
    for (const b of stage.querySelectorAll('button')) { b.click(); globalThis.__flushRAF(40); }
    for (const n of stage.querySelectorAll('circle').slice(0, 5)) { n.dispatch('pointerdown'); n.dispatch('pointermove', {clientX: 30, clientY: 20}); n.dispatch('pointerup'); }
    globalThis.__flushRAF(100); runs++;
    if (stage.textContent.match(/could not|not available|Error:/)) { console.log(`TEXT ${name}:`, stage.textContent.slice(0, 160)); bad++; }
  } catch (e) { bad++; console.log(`THROW ${name}:`, e.stack.split('\n').slice(0, 3).join(' | ')); }
}
for (const [name, list] of Object.entries(samples)) for (const cfg of list) exercise(name, cfg);
for (const n of Object.keys(W)) if (!samples[n]) console.log('no sample for', n);
console.log(`${runs} widget runs, ${bad} problems`); process.exit(bad ? 1 : 0);
