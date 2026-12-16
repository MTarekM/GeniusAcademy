// Minimal fake DOM so the simulation widgets can be smoke-tested in Node (no browser needed).
// It records structure and attributes; it does not lay anything out.
class Node {
  constructor(tag, ns) { this.tagName = String(tag).toUpperCase(); this.nodeName = this.tagName; this.namespaceURI = ns || null; this.children = []; this.childNodes = this.children; this.attributes = {}; this.style = {}; this.dataset = {}; this.listeners = {}; this._text = ""; this.parentNode = null; this.nodeType = 1;
    const self = this; this.classList = {add: (...c) => { const s = new Set(self.className.split(/\s+/).filter(Boolean)); c.forEach(x => s.add(x)); self.className = [...s].join(" "); }, remove: (...c) => { self.className = self.className.split(/\s+/).filter(x => x && !c.includes(x)).join(" "); }, toggle: (c, f) => { const has = self.className.split(/\s+/).includes(c); const want = f === undefined ? !has : f; want ? self.classList.add(c) : self.classList.remove(c); return want; }, contains: c => self.className.split(/\s+/).includes(c)}; this.className = ""; }
  setAttribute(k, v) { this.attributes[k] = String(v); if (k === "class") this.className = String(v); }
  getAttribute(k) { return k === "class" ? this.className : (this.attributes[k] ?? null); }
  removeAttribute(k) { delete this.attributes[k]; }
  appendChild(c) { if (c.parentNode) c.parentNode.removeChild(c); this.children.push(c); c.parentNode = this; return c; }
  append(...cs) { cs.forEach(c => this.appendChild(typeof c === "string" ? Object.assign(new Node("#text"), {_text: c}) : c)); }
  insertBefore(c, ref) { if (c.parentNode) c.parentNode.removeChild(c); const i = this.children.indexOf(ref); if (i < 0) this.children.push(c); else this.children.splice(i, 0, c); c.parentNode = this; return c; }
  removeChild(c) { const i = this.children.indexOf(c); if (i >= 0) this.children.splice(i, 1); c.parentNode = null; return c; }
  remove() { if (this.parentNode) this.parentNode.removeChild(this); }
  replaceChildren(...cs) { this.children.length = 0; this.append(...cs); }
  get firstChild() { return this.children[0] || null; } get lastChild() { return this.children[this.children.length - 1] || null; }
  set textContent(v) { this.children.length = 0; this._text = String(v); } get textContent() { return this._text + this.children.map(c => c.textContent).join(""); }
  set innerHTML(v) { this.children.length = 0; this._text = String(v).replace(/<[^>]*>/g, ""); this._html = String(v); } get innerHTML() { return this._html || ""; }
  set innerText(v) { this.textContent = v; } get innerText() { return this.textContent; }
  addEventListener(t, f) { (this.listeners[t] ||= []).push(f); } removeEventListener(t, f) { this.listeners[t] = (this.listeners[t] || []).filter(x => x !== f); }
  dispatch(t, ev = {}) { const e = Object.assign({type: t, target: this, currentTarget: this, preventDefault() {}, stopPropagation() {}, clientX: 0, clientY: 0, pointerId: 1, key: ""}, ev); (this.listeners[t] || []).forEach(f => f(e)); const on = this["on" + t]; if (typeof on === "function") on(e); }
  click() { this.dispatch("click"); }
  focus() {} blur() {} setPointerCapture() {} releasePointerCapture() {} scrollIntoView() {}
  all() { return [this, ...this.children.flatMap(c => c.all())]; }
  matches(sel) { return sel.split(",").some(s => { s = s.trim(); if (s.startsWith(".")) return s.slice(1).split(".").every(c => this.classList.contains(c)); if (s.startsWith("[")) { const k = s.slice(1, -1).split("=")[0]; return k.startsWith("data-") ? this.dataset[k.slice(5).replace(/-(\w)/g, (_, a) => a.toUpperCase())] !== undefined || this.attributes[k] !== undefined : this.attributes[k] !== undefined; } return this.tagName === s.toUpperCase(); }); }
  querySelectorAll(sel) { return this.all().slice(1).filter(n => n.matches(sel.split(" ").pop())); }
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
  closest(sel) { let n = this; while (n) { if (n.matches && n.matches(sel)) return n; n = n.parentNode; } return null; }
  getBoundingClientRect() { return {left: 0, top: 0, width: 560, height: 320, right: 560, bottom: 320, x: 0, y: 0}; }
  get clientWidth() { return 560; } get clientHeight() { return 320; }
  getContext() { const noop = () => {}; return new Proxy({}, {get: (o, k) => (k in o ? o[k] : noop), set: (o, k, v) => { o[k] = v; return true; }}); }
  createSVGPoint() { return {x: 0, y: 0, matrixTransform() { return {x: this.x, y: this.y}; }}; }
  getScreenCTM() { return {inverse() { return {}; }}; }
  getTotalLength() { return 100; } getBBox() { return {x: 0, y: 0, width: 10, height: 10}; }
}
for (const t of ["value", "checked", "disabled", "type", "min", "max", "step", "hidden", "id", "placeholder", "title", "selected", "width", "height", "tabIndex", "href", "src", "name"]) {
  Object.defineProperty(Node.prototype, t, {get() { return this["_" + t] ?? (t === "value" ? "" : undefined); }, set(v) { this["_" + t] = v; }, configurable: true});
}
function install(g = globalThis) {
  const document = {createElement: t => new Node(t), createElementNS: (ns, t) => new Node(t, ns), createTextNode: s => Object.assign(new Node("#text"), {_text: String(s)}), body: new Node("body"), documentElement: new Node("html"), addEventListener() {}, removeEventListener() {}, dispatchEvent() {}};
  let rafQ = [];
  Object.assign(g, {document, Node, window: g, requestAnimationFrame: f => { rafQ.push(f); return rafQ.length; }, cancelAnimationFrame() {}, getComputedStyle: () => ({getPropertyValue: () => ""}), CustomEvent: class { constructor(t, o) { this.type = t; Object.assign(this, o); } }, matchMedia: () => ({matches: false, addEventListener() {}})});
  g.__flushRAF = (n = 30) => { let ts = 0; for (let i = 0; i < n && rafQ.length; i++) { const q = rafQ; rafQ = []; ts += 16; q.forEach(f => f(ts)); } };
  return document;
}
module.exports = {install, Node};
