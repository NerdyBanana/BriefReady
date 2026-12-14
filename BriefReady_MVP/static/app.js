'use strict';
const $ = id => document.getElementById(id);
const el = (tag, text, cls) => {
  const n = document.createElement(tag);
  if (text !== undefined) n.textContent = text;
  if (cls) n.className = cls;
  return n;
};
const put = (id, ...nodes) => $(id).replaceChildren(...nodes);
const clone = x => JSON.parse(JSON.stringify(x));
const money = n => Number(n).toLocaleString('en-IN', {style: 'currency', currency: 'INR'});
const storageKey = 'briefready-mvp-v1';
const billable = new Set(['Scope expansion', 'Major modification', 'Extra revision']);
const tentative = new Set(['Unclear', 'Potential revision', 'Potential scope expansion']);
const init = () => ({
  project: '', request: '', analysis: null, analysisSource: '', answers: {}, requirements: [],
  versions: [], change: '', comparedSource: '', changes: [], base: 30000, allowance: 2,
  revisionRate: 1000, revisionUsed: 0, discount: 0, quote: null, quoteSource: '',
  rates: {auth: 5000, cart: 4000, payment: 7000, pages: 1500, admin: 8000, design: 3000, booking: 6000, tracking: 4000},
  mode: '', ai: null, interpretation: null, hourlyRate: 1500, useAI: false, decisions: [],
  approvalNote: '', rejectionReason: ''
});
let s = init(), storageSnapshot = null, storageConflict = false, storageAvailable = true, startupWarning = '';
function restore(raw) {
  const data = JSON.parse(raw);
  const record = v => v !== null && typeof v === 'object' && !Array.isArray(v);
  const number = v => typeof v === 'number' && Number.isFinite(v) && v >= 0;
  const strings = v => Array.isArray(v) && v.every(x => typeof x === 'string');
  const optional = (v, check) => v === undefined || check(v);
  const string = v => typeof v==='string';
  const validSpan = span => record(span) && Number.isInteger(span.start) && Number.isInteger(span.end) && span.start>=0 && span.end>=span.start && string(span.quote);
  const validKnowledge = k => record(k) && optional(k.version,string) &&
    optional(k.dependencies, v=>record(v)&&Object.values(v).every(pairs=>Array.isArray(pairs)&&pairs.every(pair=>Array.isArray(pair)&&pair.length===2&&pair.every(string)))) &&
    optional(k.labels,v=>record(v)&&Object.values(v).every(string)) && optional(k.impact,v=>record(v)&&Object.values(v).every(number)) &&
    optional(k.clarifications,v=>record(v)&&Object.values(v).every(string));
  const validPlanning = c => record(c) && ['expert','deterministic'].includes(c.mode) && strings(c.deferred) && string(c.override) &&
    record(c.responses) && Object.values(c.responses).every(r=>record(r)&&['choice','answer_id','text'].every(k=>string(r[k]))) &&
    record(c.reviewed) && Object.values(c.reviewed).every(r=>record(r)&&['choice','answer_id','time'].every(k=>string(r[k])));
  const validRow = r => record(r) && typeof r.key === 'string' && typeof r.title === 'string' &&
    typeof r.detail === 'string' && ['Confirmed', 'Unclear', 'Missing'].includes(r.status) &&
    optional(r.quote, v => typeof v === 'string') && optional(r.excluded, v => typeof v === 'boolean') &&
    optional(r.acceptance, v => typeof v === 'string') && optional(r.evidence, strings) &&
    optional(r.rid,string) && optional(r.source_id,string) && optional(r.quantity,v=>v===null||Number.isSafeInteger(v)&&v>=0&&v<=100000) &&
    optional(r.spans,v=>Array.isArray(v)&&v.every(validSpan)) &&
    optional(r.answer_evidence, v => Array.isArray(v) && v.every(a => record(a) && typeof a.text === 'string' && typeof a.time === 'string'));
  const amount = v => ['number', 'string'].includes(typeof v) && String(v).trim() !== '' && number(Number(v));
  const validQuote = q => record(q) && ['base', 'additional', 'discount', 'proposed'].every(k => amount(q[k])) &&
    Array.isArray(q.charges) && q.charges.every(c => record(c) && typeof c.id === 'string' && amount(c.amount) && optional(c.covers, strings));
  const validAnalysis = a => record(a) && Array.isArray(a.requirements) && a.requirements.every(validRow) &&
    optional(a.knowledge,validKnowledge) &&
    Array.isArray(a.questions) && a.questions.every(q => record(q) && typeof q.key === 'string' && typeof q.question === 'string') &&
    record(a.graph) && Array.isArray(a.graph.nodes) && a.graph.nodes.every(n => record(n) && typeof n.id === 'string' && typeof n.label === 'string') &&
    Array.isArray(a.graph.edges) && a.graph.edges.every(e => record(e) && typeof e.source === 'string' && typeof e.target === 'string') &&
    Array.isArray(a.interpretations) && a.interpretations.every(i => record(i) && typeof i.name === 'string' && typeof i.detail === 'string' && strings(i.features) && strings(i.decisions));
  const validChange = r => record(r) && typeof r.id === 'string' && typeof r.key === 'string' &&
    typeof r.title === 'string' && typeof r.detail === 'string' && typeof r.classification === 'string' &&
    optional(r.rid,string) && optional(r.source_id,string) &&
    optional(r.match_candidates,v=>Array.isArray(v)&&v.every(c=>record(c)&&string(c.key)&&string(c.title)&&strings(c.evidence)&&strings(c.shared_terms))) &&
    optional(r.quantity_delta,v=>v===null||record(v)&&['before','after'].every(k=>number(v[k]))&&Number.isFinite(v.change)&&string(v.unit)&&string(v.basis)) &&
    optional(r.evidence, strings) && optional(r.baseline_evidence, strings);
  if (!record(data) ||
      !['requirements', 'versions', 'changes'].every(k => Array.isArray(data[k])) ||
      !['project', 'request', 'change'].every(k => typeof data[k] === 'string') ||
      !record(data.answers) || !Object.values(data.answers).every(v => typeof v === 'string') ||
      !record(data.rates) || !Object.values(data.rates).every(number) ||
      !['base', 'allowance', 'revisionRate', 'revisionUsed', 'discount'].every(k => number(data[k])) ||
      !data.requirements.every(validRow) ||
      !data.versions.every(v => record(v) && typeof v.version === 'string' && typeof v.time === 'string' && number(v.price) && Array.isArray(v.requirements) && v.requirements.every(validRow) && optional(v.knowledge,validKnowledge) && optional(v.changes,rows=>Array.isArray(rows)&&rows.every(validChange))) ||
      !data.changes.every(validChange) ||
      (data.analysis != null && !validAnalysis(data.analysis)) ||
      (data.quote != null && !validQuote(data.quote)) ||
      !optional(data.hourlyRate, number) ||
      !optional(data.identity,v=>record(v)&&v.schema===1&&string(v.workspace_id)&&record(v.keys)&&Object.values(v.keys).every(string)) ||
      !optional(data.sources,v=>Array.isArray(v)&&v.every(src=>record(src)&&['id','text','role','time'].every(k=>string(src[k])))) ||
      !optional(data.clarification,validPlanning) ||
      !optional(data.decisions, v => Array.isArray(v) && v.every(d => record(d) && typeof d.version === 'string' && typeof d.text === 'string' && typeof d.reason === 'string' && optional(d.changes,rows=>Array.isArray(rows)&&rows.every(validChange))))) throw Error('Invalid saved workspace');
  // Never revive a pre-update quotation: its input snapshot was not recorded.
  return {...init(), ...data, quote: data.quoteSource ? data.quote : null};
}
try {
  storageSnapshot = localStorage.getItem(storageKey);
  if (storageSnapshot) s = restore(storageSnapshot);
} catch (e) {
  if (e.name === 'SecurityError' || e.name === 'NotSupportedError') {
    storageAvailable = false;
    startupWarning = 'Browser storage is unavailable. Work is temporary; export before closing.';
  } else {
    startupWarning = 'Saved browser data could not be read. Clear the workspace before saving new work.';
    storageConflict = true;
  }
}
function error(message = '') {
  $('error').hidden = !message;
  $('error').textContent = message;
}
function save(kind) {
  try {
    if (storageConflict || (storageAvailable && localStorage.getItem(storageKey) !== storageSnapshot)) {
      storageConflict = true;
      error('This workspace changed in another tab. Reload this tab before editing to avoid overwriting newer work.');
      return false;
    }
    Clarifier.sync(s);
    Round3.identify(s);
    let previous = storageSnapshot ? JSON.parse(storageSnapshot) : null;
    if (previous?.identity?.workspace_id !== s.identity.workspace_id && previous?.integrity) previous = null;
    EvidenceChain.append(s, previous, kind);
    if (!storageAvailable) {error('Browser storage is unavailable. Export before closing.'); return false;}
    const serialized = JSON.stringify(s);
    localStorage.setItem(storageKey, serialized);
    storageSnapshot = serialized;
    return true;
  } catch (e) {
    error('Workspace could not be saved. Storage may be full or a value invalid. Export before closing.');
    return false;
  }
}
if (storageSnapshot && !storageConflict) {
  if (s.integrity) {
    const check = EvidenceChain.verify(s);
    if (!check.ok) {storageConflict = true; startupWarning = 'Integrity check failed: ' + check.reason + '. Export retained data before clearing; edits are blocked.';}
  } else {
    const persisted=save('legacy.imported');
    startupWarning = persisted ? 'Legacy workspace migrated. Earlier records are preserved but were not integrity-verified before this import.' :
      'Legacy migration is temporary and could not be persisted. Original retained records are unchanged; export before closing. Earlier history was not integrity-verified.';
  }
}
window.addEventListener('storage', event => {
  if (event.key === storageKey) {
    storageConflict = true;
    error('This workspace changed in another tab. Reload this tab before editing to avoid overwriting newer work.');
  }
});
function editable() {
  if (storageConflict) {
    error('Reload this tab before continuing; browser data is corrupt or changed in another tab.');
    return false;
  }
  return true;
}
const value = (id, v) => {$(id).value = v ?? '';};
const current = () => s.versions.at(-1);
function invalidateQuote() {s.quote = null; s.quoteSource = ''; put('quote');}
function resetReview() {$('reviewed').checked = false;}
function textInput(v, callback, type = 'text', label = '') {
  const n = el('input'); n.type = type; n.value = v ?? '';
  n.setAttribute('aria-label', label || 'Requirement detail');
  if (type === 'number') {n.min = '0'; n.max = '100000000'; n.step = '0.01';}
  n.onchange = () => {if (editable()) callback(type === 'number' ? Number(n.value) : n.value);};
  return n;
}
function select(options, v, callback, label) {
  const n = el('select'); n.setAttribute('aria-label', label || 'Classification');
  for (const option of options) {const x = el('option', option); x.value = option; n.append(x);}
  n.value = v; n.onchange = () => {if (editable()) callback(n.value);}; return n;
}
function check(label, on, callback) {
  const l = el('label'), c = el('input'); c.type = 'checkbox'; c.checked = !!on;
  c.onchange = () => {if (editable()) callback(c.checked);};
  l.append(c, document.createTextNode(' ' + label)); return l;
}
async function api(path, data) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 30000);
  try {
    const response = await fetch('/api/' + path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data), signal: controller.signal});
    if (!response.ok) {
      let detail = '';
      try {const body = await response.json(); if (typeof body.detail === 'string') detail = ': ' + body.detail;} catch {}
      throw Error('Request failed (' + response.status + ')' + detail + '. Check inputs and retry.');
    }
    return await response.json();
  } catch (e) {
    if (e.name === 'AbortError') throw Error('The request timed out. Retry when the service is ready.');
    throw e;
  } finally {clearTimeout(timeout);}
}
async function busy(id, fn) {
  if (!editable()) return;
  error(); const button = $(id), text = button.textContent;
  button.disabled = true; button.textContent = 'Working…';
  try {await fn();} catch (e) {error(e.message || 'Something went wrong.');}
  finally {button.disabled = false; button.textContent = text;}
}
const tabs = {
  overview: ['Clarity before commitment', 'A better brief. A fairer scope.'],
  analysis: ['Start with the request.', 'Paste the client message. We’ll separate facts from gaps.'],
  clarify: ['Connect the decisions.', 'Trace a requirement. Resolve what’s missing.'],
  brief: ['Make it an agreement.', 'Review deliverables, terms and open decisions.'],
  scope: ['What changed?', 'Compare the new request with the approved scope.'],
  price: ['Price the difference.', 'Your rates. Reviewed changes. One clear proposal.'],
  history: ['The agreement, over time.', 'Approved versions and recorded decisions.']
};
function go(tab, updateHistory = true) {
  if (!tabs[tab]) tab = 'overview';
  for (const k in tabs) $(k).hidden = k !== tab;
  document.querySelectorAll('[data-tab]').forEach(link => {
    link.classList.toggle('active', link.dataset.tab === tab);
    if (link.dataset.tab === tab) link.setAttribute('aria-current', 'page'); else link.removeAttribute('aria-current');
  });
  $('workspaceChrome').hidden = tab === 'overview';
  const inBrief = ['analysis','clarify','brief'].includes(tab);
  document.querySelector('.workflow-strip').hidden = !inBrief;
  document.querySelector('#nav [data-tab=analysis]').classList.toggle('active', inBrief);
  document.querySelectorAll('[data-step]').forEach(link => link.classList.toggle('current-step', link.dataset.step === tab));
  document.documentElement.dataset.page = tab;
  $('heading').textContent = tabs[tab][0]; $('subtitle').textContent = tabs[tab][1];
  error(); render(); if (storageConflict) error('Reload before continuing; this workspace changed or could not be read.');
  if (updateHistory && location.hash !== '#' + tab) history.pushState(null, '', '#' + tab);
  document.title = tab === 'overview' ? 'BriefReady | Clarity before commitment' : tabs[tab][0] + ' | BriefReady';
  document.body.classList.remove('route-changing'); $(tab).classList.remove('entering');
  if (document.documentElement.dataset.motion === 'on') {
    void $(tab).offsetWidth; document.body.classList.add('route-changing'); $(tab).classList.add('entering');
  }
  window.scrollTo(0, 0);
}
document.querySelectorAll('[data-tab],[data-go]').forEach(link => {link.onclick = event => {
  if (link.tagName === 'A' && (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0)) return;
  event.preventDefault(); go(link.dataset.tab || link.dataset.go);
};});
window.addEventListener('popstate', () => go(location.hash.slice(1), false));
window.addEventListener('hashchange', () => go(location.hash.slice(1), false));

// Reviewed domain graph; conditional prompts are reconciled by Clarifier at save.
function rebuildReviewedGraph() {
  const pack = s.analysis?.knowledge;
  if (!pack || !pack.dependencies || !pack.labels) return;
  const rows = s.requirements.filter(r => !(r.status === 'Missing' && !r.quote && !r.answer_evidence?.length && !r.acceptance && !r.origin));
  const present = new Set(rows.map(r => r.key)), excluded = new Set(), active = new Set(), byKey = new Map();
  for (const row of rows) {
    if (!byKey.has(row.key)) byKey.set(row.key, []);
    byKey.get(row.key).push(row);
  }
  for (const [key, entries] of byKey) {
    if (entries.some(r => !r.excluded && r.status !== 'Missing')) active.add(key);
    if (entries.every(r => r.excluded)) excluded.add(key);
  }
  const nodes = new Map(rows.map(r => [r.key, {id: r.key, label: r.title, status: r.status, excluded: !!r.excluded,
    conflict: byKey.get(r.key).some(x => !!x.excluded !== !!r.excluded)}]));
  for (const node of nodes.values()) if (node.conflict) {node.status = 'Unclear'; node.excluded = false;}
  const questions = new Map(), edges = [];
  for (const root of [...active].sort()) for (const [child, question] of pack.dependencies[root] || []) {
    if (excluded.has(child)) continue;
    if (!nodes.has(child)) nodes.set(child, {id: child, label: pack.labels[child] || child, status: 'Missing', excluded: false});
    edges.push({source: root, target: child});
    if (!present.has(child)) questions.set(child, question);
  }
  for (const row of rows) if (row.status === 'Unclear') questions.set(row.key,
    nodes.get(row.key)?.conflict ? 'Is ' + row.title + ' included or excluded? Which conflicting statement is the agreed decision?' :
    (s.analysis.questions || []).find(q => q.key === row.key)?.question || pack.clarifications?.[row.key] || 'Please clarify ' + row.title + ': what exactly is included or excluded?');
  for (const [key] of questions) if (!present.has(key)) rows.push({id: 'REQ-' + key, key,
    title: pack.labels[key] || key, status: 'Missing', detail: 'To be confirmed', quote: '', evidence: [], excluded: false});
  const descendants = key => {
    const visited = new Set([key]), pending = [key];
    while (pending.length) {
      const current = pending.pop();
      for (const edge of edges.filter(e => e.source === current)) if (!visited.has(edge.target)) {visited.add(edge.target); pending.push(edge.target);}
    }
    return visited.size - 1;
  };
  s.requirements = rows; s.analysis.graph = {nodes: [...nodes.values()], edges};
  s.analysis.questions = [...questions].map(([key, question]) => ({key, question,
    priority: Math.min(100, (nodes.get(key)?.conflict ? 98 : pack.impact?.[key] || 65) + Math.min(8, descendants(key) * 2)),
    reason: nodes.get(key)?.conflict ? 'Conflicting reviewed statements' : 'Reviewed decision and domain dependency'})).sort((a,b) => b.priority - a.priority || a.key.localeCompare(b.key));
}
function reviewUpdated() {resetReview(); rebuildReviewedGraph(); save('requirement.reviewed'); render();}
function evidence(row) {
  const quotes = row.evidence?.length ? row.evidence : row.quote ? [row.quote] : [];
  const answers = row.answer_evidence || [];
  if (!quotes.length && !answers.length) return el('small', row.origin || 'Unresolved decision; no source quotation.', 'hint');
  const details = el('details', undefined, 'evidence');
  details.append(el('summary', 'Evidence · ' + (quotes.length + answers.length)));
  for (const quote of quotes) details.append(el('p', quote));
  const source = (s.sources || []).find(item => item.id === row.source_id);
  for (const span of row.spans || []) {
    const parts = source && Round3.sourceParts(source.text, span);
    if (!parts) continue;
    const line = el('p', undefined, 'source-highlight');
    line.append(document.createTextNode(parts[0]), el('mark', parts[1]), document.createTextNode(parts[2]));
    details.append(line);
  }
  if (row.rid) details.append(el('small', 'Stable identity: ' + row.rid));
  if (row.origin) details.append(el('small', row.origin));
  for (const answer of answers) details.append(el('p', 'Recorded answer (' + new Date(answer.time).toLocaleString() + '): ' + answer.text));
  return details;
}
function card(row) {
  const c = el('div', undefined, 'req'), line = el('div', undefined, 'line');
  line.append(el('strong', row.id + ' · ' + row.title), el('span', row.status + (row.excluded ? ' / excluded' : ''), 'status ' + row.status));
  c.append(line, el('p', row.detail), evidence(row)); return c;
}
function aiLabel(mode, ai) {
  const reasons = {
    not_configured: 'Gemini key is not configured', not_requested: 'Gemini was not requested',
    local_rate_limit: 'local AI request limit reached; retry after a minute',
    invalid_model: 'model configuration is invalid', authentication_failed: 'Gemini authentication failed',
    access_denied: 'Gemini access denied', model_unavailable: 'Gemini model is unavailable',
    quota_or_rate_limit: 'Gemini quota or rate limit reached', network_or_timeout: 'Gemini network error or timeout',
    invalid_response: 'Gemini returned an invalid response', invalid_request: 'Gemini rejected the request',
    provider_error: 'Gemini service error', no_valid_requirements: 'Gemini returned no valid grounded requirements'
  };
  return 'Analysis mode: ' + mode + ' · ' +
    (ai?.status === 'success' ? 'Live Gemini response validated (' + ai.accepted_requirements + ' items)' :
      reasons[ai?.status] || 'AI inference not verified for this result') + ' · Human review required.';
}
function quoteFingerprint() {
  return JSON.stringify({version: current()?.version, price: current()?.price, change: s.change,
    changes: s.changes, discount: s.discount, revisionRate: s.revisionRate,
    allowance: s.allowance, revisionUsed: s.revisionUsed, hourlyRate: s.hourlyRate});
}
function renderInterpretations() {
  const options = s.analysis?.interpretations || [];
  const undecided = el('button', 'Other / undecided', 'ghost');
  undecided.onclick = () => {s.interpretation = null; save(); renderInterpretations();};
  put('interpretations', ...options.map((option, i) => {
    const d = el('div', undefined, 'req');
    d.append(el('strong', option.name), el('p', option.detail));
    const button = el('button', s.interpretation === i ? 'Selected simulation' : 'Simulate this option', 'ghost');
    button.onclick = () => {s.interpretation = i; save(); renderInterpretations();};
    d.append(button); return d;
  }));
  if (options.length) $('interpretations').append(undecided);
  if (!options.length) {$('interpretations').append(el('p', 'No scenario comparison for this request.', 'hint')); return;}
  const option = options[s.interpretation];
  if (!option) return;
  const result = el('div', undefined, 'simulation'); result.id = 'simulationResult';
  result.append(el('strong', option.name + ' — hypothetical scope'));
  for (const feature of option.features) {
    const row = s.requirements.find(r => r.key === feature);
    result.append(el('p', (s.analysis?.knowledge?.labels?.[feature] || feature.replaceAll('_', ' ')) + ': ' + (row?.excluded ? 'Excluded · needs agreement' :
      row?.status === 'Confirmed' ? 'Already in the brief' : 'Needs confirmation')));
  }
  result.append(el('p', 'Decisions: ' + option.decisions.map(x => x.replaceAll('_', ' ')).join(', ')),
    el('small', 'Simulation only. Scope and price stay unchanged.'));
  $('interpretations').append(result);
}
function render() {
  const rows = s.requirements;
  document.querySelector('.graph-note').textContent = s.analysis && !s.analysis.knowledge ? 'This saved analysis uses an earlier rule pack. Export your work and re-analyse to enable reviewed dependency updates. Approved snapshots remain in history.' : 'Review an answer as Confirmed, and mark it excluded if the client said no. Dependencies update immediately; approved history stays intact.';
  put('counts', ...['Confirmed', 'Unclear', 'Missing'].map(status => {
    const n = el('div', undefined, 'stat'); n.append(el('strong', String(rows.filter(r => r.status === status).length)), el('span', status)); return n;
  }));
  const filter = $('requirementFilter').value;
  const filtered = rows.filter(r => filter === 'All' || (filter === 'Excluded' ? r.excluded : !r.excluded && r.status === filter));
  put('requirements', ...filtered.map(card));
  if (!filtered.length) $('requirements').append(el('p', rows.length ? 'No requirements match this filter.' : 'Analyse a request to reveal its requirements.', 'hint empty-state'));
  const relevant = rows.filter(r => !r.excluded);
  $('readiness').textContent = relevant.length ? Math.round(100 * relevant.filter(r => r.status === 'Confirmed').length / relevant.length) + '% reviewed · heuristic' : '';
  $('progress').value = relevant.length ? Math.round(100 * relevant.filter(r => r.status === 'Confirmed').length / relevant.length) : 0;
  $('progress').hidden = !rows.length;
  $('mode').textContent = s.analysis ? aiLabel(s.analysis.mode, s.analysis.ai) : '';
  $('analysisMethod').hidden = !s.analysis; $('analysisMethodLabel').textContent = s.analysis?.mode || 'Analysis method';
  drawDependencyGraph($('graph'), s.analysis?.graph, rows, id => {
    const inspector = $('graphDetail'), row = rows.find(x => x.key === id);
    inspector.hidden = !row;
    if (!row) {inspector.replaceChildren(); return;}
    const title = el('div', undefined, 'inspector-title');
    title.append(el('strong', row.title), el('span', row.excluded ? 'Excluded' : row.status, 'status ' + row.status));
    inspector.replaceChildren(title, el('p', row.detail), evidence(row));
    const review = el('button', 'Review in brief', 'ghost');
    review.onclick = () => {go('brief'); const item = [...document.querySelectorAll('#editor .edit-row')].find(node => node.dataset.key === id); if (item) {item.scrollIntoView({block:'center',behavior:'instant'}); item.querySelector('input')?.focus({preventScroll:true});}};
    inspector.append(review);
  });
  const graph = s.analysis?.graph;
  put('dependencyList', ...(graph?.edges || []).map(edge => {
    const label = id => graph.nodes.find(n => n.id === id)?.label || id;
    return el('p', label(edge.source) + ' requires a decision about ' + label(edge.target) + '.');
  }));
  if (!graph?.edges?.length) $('dependencyList').append(el('p', 'No dependency connections to display yet.', 'hint'));
  renderInterpretations();
  const plan = Clarifier.plan(s);
  renderClarification(plan);
  const questionCards = plan.questions.map((q, index) => {
    const d = el('div', undefined, 'edit-row');
    d.dataset.key = q.key;
    const row = rows.find(r => r.key === q.key), resolved = row?.status === 'Confirmed';
    const heading = el('div', undefined, 'question-heading');
    const shortQuestion = {budget: 'What’s the budget?', deadline: 'When should it launch?', content: 'Who supplies the content?', acceptance: 'What counts as done?', hosting: 'Who owns hosting?', product_data: 'Who supplies product data?', contact_destination: 'Where do enquiries go?', orders: 'Browse only, or buy online?', payment_provider: 'Which payment provider?', fulfilment: 'Delivery, pickup, or both?', design: 'What should it look like?'};
    heading.append(el('span', resolved ? '✓' : String(index + 1).padStart(2, '0'), 'question-number'), el('strong', shortQuestion[q.key] || q.question));
    const context = el('details', undefined, 'question-context');
    context.append(el('summary', q.information ? q.information.bits.toFixed(3) + ' bits · assumed information gain' : resolved ? 'Reviewed' : q.priority >= 80 ? 'High priority' : 'Review next'),
      el('p', q.question), el('p', q.ranking + '. Priority ' + q.priority + '/100 is a separate heuristic.', 'hint'));
    if (q.information) context.append(el('p', 'Entropy ' + q.information.before.toFixed(3) + ' − expected remaining ' + q.information.expected.toFixed(3) +
      ' = ' + q.information.bits.toFixed(3) + ' bits. Assumed answer distribution: ' + q.information.probabilities.map(x=>x.answer+' '+(x.p*100).toFixed(1)+'%').join(', ') + '. Other / undecided has no modelled probability.'));
    const answer = textInput(s.answers[q.key], v => {s.answers[q.key] = v; resetReview(); save();}, 'text', 'Answer: ' + q.question);
    answer.placeholder = {design: 'Reference, colours, layout and approval check', deadline: 'Launch date and review dates', budget: 'Agreed total and payment milestones'}[q.key] || 'Record the client’s answer; review before confirming';
    d.append(heading, context, answer);
    if (q.spec && Object.keys(q.spec.options).length) {
      const choices=el('select'); choices.setAttribute('aria-label','Scenario answer for ' + q.key);
      choices.add(new Option('Choose a scenario answer',''));
      for(const [key,label] of Object.entries(q.spec.options)) choices.add(new Option(label,key));
      choices.add(new Option('Other / undecided','undecided'));
      const record=el('button','Record scenario answer','ghost'); record.onclick=()=>recordScenario(q, choices.value);
      d.append(choices,record);
    }
    const actions=el('div',undefined,'actions question-actions'), pin=el('button',q.pinned?'Clear ask-next override':'Ask this next','text-button'),
      defer=el('button',q.deferred?'Return to queue':'Defer question','text-button');
    pin.onclick=()=>{if(editable()){planningState().override=q.pinned?'':q.key;save('clarification.override');render();}};
    defer.onclick=()=>{if(editable()){const config=planningState();config.deferred=q.deferred?config.deferred.filter(k=>k!==q.key):[...config.deferred,q.key];save('clarification.deferred');render();}};
    actions.append(pin,defer); d.append(actions);
    return d;
  });
  put('questions', ...questionCards.slice(0, 5));
  if (questionCards.length > 5) {
    const more = el('details', undefined, 'more-questions'); more.id = 'moreQuestions';
    more.append(el('summary', (questionCards.length - 5) + ' more decisions'), ...questionCards.slice(5));
    $('questions').append(more);
  }
  if (!questionCards.length) $('questions').append(el('p', rows.length ? 'No open clarification questions. Review the brief before saving agreement.' : 'Analyse a request to find the decisions worth asking about.', 'hint empty-state'));
  put('editor', ...rows.map(row => {
    const d = el('div', undefined, 'edit-row'); d.dataset.key = row.key;
    d.append(el('strong', row.id + ' · ' + row.title), evidence(row));
    const f = el('div', undefined, 'edit-fields');
    f.append(textInput(row.detail, v => {row.detail = v; delete row.quantity; row.origin = 'Edited · source preserved'; resetReview(); save();}, 'text', row.title + ' detail'),
      select(['Confirmed', 'Unclear', 'Missing'], row.status, v => {row.status = v; reviewUpdated();}, row.title + ' status'));
    const acceptance = el('textarea'); acceptance.rows = 2; acceptance.value = row.acceptance || '';
    acceptance.placeholder = 'Define how the client will verify this deliverable';
    acceptance.setAttribute('aria-label', row.title + ' acceptance criteria');
    acceptance.onchange = () => {if (editable()) {row.acceptance = acceptance.value; resetReview(); save();}};
    const criteria = el('details', undefined, 'acceptance-control'); criteria.open = !!row.acceptance;
    criteria.append(el('summary', 'Acceptance criteria'), acceptance);
    d.append(f, check('Explicitly excluded', row.excluded, v => {row.excluded = v; reviewUpdated();}), criteria); return d;
  }));
  $('baselineInfo').textContent = current() ? 'Comparing with ' + current().version + ' · ' + money(current().price) + ' · ' + current().requirements.length + ' records.' : 'Save a reviewed baseline in Project brief first.';
  $('changeMode').textContent = s.mode ? aiLabel(s.mode, s.ai) : '';
  $('changeMethod').hidden = !s.mode; $('changeMethodLabel').textContent = s.mode || 'Analysis method';
  const classes = ['Potential revision', 'Included revision', 'Extra revision', 'Major modification', 'Scope expansion', 'Potential scope expansion', 'Defect correction', 'Clarification', 'Unclear'];
  put('changes', ...s.changes.map(row => {
    const d = el('div', undefined, 'req'); d.dataset.key = row.key;
    d.append(el('strong', row.title), el('span', (row.operation || 'review') + ' · ' + (row.match_method || 'manual review'), 'operation'));
    const comparison = el('div', undefined, 'comparison');
    const original = el('div'); original.append(el('small', 'APPROVED SCOPE'),
      el('p', row.baseline_evidence?.length ? row.baseline_evidence.join(' | ') : 'No confirmed matching feature. Absence does not prove exclusion.', 'evidence'));
    const incoming = el('div'); incoming.append(el('small', 'NEW CLIENT REQUEST'), el('p', row.quote || row.detail, 'evidence'));
    comparison.append(original, incoming);
    d.append(comparison);
    if (row.quantity_delta) {
      const delta = row.quantity_delta, strip = el('div', undefined, 'quantity-delta');
      strip.append(el('span', delta.before + ' agreed'), el('span', '→', 'delta-arrow'),
        el('strong', delta.after + ' proposed'), el('span', (delta.change > 0 ? '+' : '') + delta.change + ' ' + delta.unit, 'delta-change'));
      d.append(strip);
    }
    for (const candidate of row.match_candidates || []) {
      const box = el('div', undefined, 'match-candidate');
      box.append(el('strong', 'Possible existing deliverable'), el('p', candidate.detail, 'evidence'),
        el('p', 'Shared wording: ' + candidate.shared_terms.join(', ') + '. Verify meaning before using this match.', 'hint'));
      const useMatch = el('button', 'Use this baseline match', 'ghost');
      useMatch.onclick = () => {
        if (!editable()) return;
        row.original_key ||= row.key; row.key = candidate.key; row.title = candidate.title;
        row.baseline_evidence = clone(candidate.evidence); row.match_method = 'Reviewed wording match';
        row.classification = 'Unclear'; row.selected = false;
        row.operation = candidate.excluded ? 'add' : row.excluded ? 'remove' : 'modify';
        row.reason = 'You linked this request to an existing deliverable. Review the requested difference, classification and commercial terms.';
        row.match_candidates = []; invalidateQuote(); save(); render();
      };
      box.append(useMatch); d.append(box);
    }
    d.append(el('p', row.reason || 'Review against the agreement.', 'hint'),
      select(classes, row.classification, v => {row.classification = v; row.selected = false; invalidateQuote(); save(); render();}, row.title + ' classification'),
      textInput(row.reviewReason || '', v => {row.reviewReason = v; invalidateQuote(); save();}, 'text', row.title + ' review reason'));
    d.lastChild.placeholder = 'Record why you accepted or changed this classification';
    return d;
  }));
  put('prices', ...s.changes.map(row => {
    const d = el('div', undefined, 'price-row'); d.dataset.key = row.key;
    const label = el('div'), eligible = billable.has(row.classification);
    const c = check(row.title + ' · ' + row.classification, eligible && row.selected, v => {row.selected = v; invalidateQuote(); save();});
    c.querySelector('input').disabled = !eligible;
    label.append(c, el('small', row.classification === 'Extra revision' ? 'Uses the agreed extra revision rate' : eligible ? 'Select to quote' : 'Included · no extra charge'));
    const controls = el('div', undefined, 'price-controls');
    const mode = row.classification === 'Extra revision' ? 'revision' : row.priceMode || 'fixed';
    if (eligible && mode !== 'revision') controls.append(select(['fixed', 'hourly'], mode, v => {row.priceMode = v; invalidateQuote(); save(); render();}, row.title + ' pricing mode'));
    const amount = textInput(mode === 'revision' ? s.revisionRate : eligible ? row.amount : 0, v => {row.amount = v; s.rates[row.key] = v; invalidateQuote(); save();}, 'number', row.title + ' amount');
    amount.disabled = !eligible || row.classification === 'Extra revision';
    if (mode === 'hourly') {
      const hours = textInput(row.hours || '', v => {row.hours = v; invalidateQuote(); save();}, 'number', row.title + ' estimated hours');
      hours.placeholder = 'Hours'; controls.append(hours, el('small', money(s.hourlyRate) + ' / hour · developer estimate'));
    } else controls.append(amount);
    d.append(label, controls); return d;
  }));
  if (!s.changes.length) $('prices').append(el('p', 'Analyse a change request in ScopeGuard first.', 'hint'));
  put('quote');
  if (s.quote) {
    const q = el('div', undefined, 'quote');
    q.append(el('p', 'Current agreement: ' + money(s.quote.base)), el('p', 'Selected additional work: ' + money(s.quote.additional)),
      el('p', 'Discount: ' + money(s.quote.discount)), el('strong', money(s.quote.proposed)), el('p', 'Proposed total · awaiting agreement', 'hint'));
    $('quote').append(q);
    for (const line of s.quote.charges) {
      const row = s.changes.find(r => r.id === line.id);
      q.append(el('p', (line.covers?.length > 1 ? 'One revision event (' + line.covers.length + ' items)' : row?.title || line.key) + ': ' + money(line.amount)));
    }
  }
  put('versions', ...s.versions.map(v => {
    const d = el('div', undefined, 'req');
    d.append(el('strong', v.version + ' · ' + money(v.price)), el('p', new Date(v.time).toLocaleString() + ' · recorded approval'));
    const source = el('details'); source.append(el('summary', v.request ? 'Original approved request' : 'Approved change request'), el('p', v.request || v.change || '', 'evidence')); d.append(source);
    for (const r of v.requirements.filter(x => x.status === 'Confirmed')) d.append(el('p', (r.excluded ? 'Excluded: ' : '') + r.title + ' — ' + r.detail, 'hint'));
    if (v.approvalNote) d.append(el('p', 'Approval note: ' + v.approvalNote, 'hint'));
    return d;
  }));
  if (!s.versions.length) $('versions').append(el('p', 'No approved versions yet.', 'hint'));
  for (const decision of s.decisions || []) {
    const d = el('div', undefined, 'req'); d.append(el('strong', 'Rejected request · ' + decision.version), el('p', decision.text), el('p', decision.reason, 'hint'));
    $('versions').append(d);
  }
  put('historySummary', ...[[s.versions.length, 'Approved versions'], [current() ? money(current().price) : '—', 'Current agreement'], [(s.decisions || []).length, 'Rejected requests']].map(([v, label]) => {const item = el('div', undefined, 'stat'); item.append(el('strong', String(v)), el('span', label)); return item;}));
  put('catalogue', ...Object.entries(s.rates).map(([key, rate]) => {
    const label = el('label', key.replaceAll('_', ' '));
    label.append(textInput(rate, v => {s.rates[key] = v; save();}, 'number', key + ' catalogue rate'));
    return label;
  }));
  renderIntegrity();
  renderDrift();
}
function renderDrift() {
  const result=ScopeDrift.evaluate(s);
  $('pendingDrift').hidden=!s.changes.length;
  if(!result) {
    put('approvedDrift',el('p','Save an approved baseline to compare scope over time.','hint'));
    put('pendingDrift',el('p','An approved baseline anchors pending comparisons.','hint'));return;
  }
  driftPanel('approvedDrift', result.approved,result.approvedImpact,'Approved net scope · '+result.original+' → '+result.latest);
  if(result.pending_stale) put('pendingDrift',el('h2','Pending comparison is stale'),el('p','The request changed. Analyse it again before inspecting proposed drift.','hint'));
  else driftPanel('pendingDrift',result.pending,result.pendingImpact,'Pending proposal · outside the agreement');
  if(result.legacy_impact_basis) $('approvedDrift').append(el('p','Legacy impact basis: these versions predate stored rule packs; the available saved analysis is used.','hint'));
  const history=el('details',undefined,'drift-history');
  history.append(el('summary','Recorded transitions · '+result.history.length+' (separate from net scope)'));
  for(const step of result.history) history.append(el('p',step.from+' → '+step.to+': '+step.delta.counts.added+' added, '+step.delta.counts.removed+' removed, '+step.delta.counts.modified+' modified wording / criteria.'));
  $('approvedDrift').append(history);
}
function driftPanel(id, delta, impact, title) {
  const host=$(id);host.replaceChildren(el('p','CUMULATIVE SCOPE','eyebrow'),el('h2',title));
  const stats=el('div',undefined,'stats drift-stats');
  for(const [key,label]of [['added','Added'],['removed','Removed'],['modified','Modified'],['unresolved','Unclear']]) {
    const item=el('div',undefined,'stat'); item.dataset.count=key; item.append(el('strong',String(delta.counts[key])),el('span',label));stats.append(item);
  }
  host.append(stats,el('p','Unique requirement identities. Modified means changed wording / criteria, not measured effort. No count or path approves work, creates charges or changes price.','hint'));
  const list=el('div',undefined,'drift-deltas');
  for(const change of [...delta.added,...delta.removed,...delta.modified,...delta.exclusions]) {
    const row=el('details',undefined,'drift-delta');row.dataset.rid=change.rid;
    const q=change.quantity;
    row.append(el('summary',change.kind+' · '+change.title+(q?' · '+q.before+' → '+q.after+' pages ('+(q.change>0?'+':'')+q.change+')':'')),
      el('p','Before: '+(change.before?.detail||'No active requirement'),'hint'),el('p','After: '+(change.after?.detail||'Absent'),'hint'),el('small',change.rid));
    const src=change.after||change.before;
    if(src?.quote)row.append(el('p','Observed quote: '+src.quote,'evidence'));
    if(src?.source_id)row.append(el('small','Source: '+src.source_id));
    list.append(row);
  }
  for(const row of delta.unresolved) list.append(el('p',(row.title||row.key)+': '+row.reason,'drift-unresolved'));
  if(!list.childNodes.length)list.append(el('p','No net scope changes.','hint'));
  host.append(list,el('p',delta.explicit_exclusions.length+' explicit exclusions in the comparison target. Excluded/uncertain nodes do not activate downstream work.','hint'));
  const paths=el('details',undefined,'impact-paths');paths.append(el('summary','Potential downstream effects · '+impact.unique_targets+' unique decisions'));
  paths.append(el('p','Domain dependencies are review prompts. Paths stop at excluded or unresolved intermediate features; a removed root uses its former active dependencies.','hint'));
  for(const effect of impact.effects) {
    const button=el('button',effect.path.map(key=>s.analysis?.knowledge?.labels?.[key]||key.replaceAll('_',' ')).join(' → '),'impact-path');
    button.setAttribute('aria-expanded','false');
    const detail=el('div',undefined,'impact-evidence');detail.hidden=true;
    detail.append(el('p',effect.operation+' · '+effect.state),el('p','Source basis: '+effect.source_evidence,'evidence'),el('small','Requirement: '+effect.rid+' · Source: '+(effect.source_id||'Reviewed record')+' · Rules: '+effect.rule_version));
    effect.basis.forEach((basis,i)=>detail.append(el('p',(i+1)+'. '+basis,'hint')));
    button.onclick=()=>{detail.hidden=!detail.hidden;button.setAttribute('aria-expanded',String(!detail.hidden));};
    paths.append(button,detail);
  }
  if(!impact.effects.length)paths.append(el('p',impact.available?'No active downstream paths for these net changes.':'Dependency model unavailable; no impact conclusion can be drawn.','hint'));
  host.append(paths);
}
function planningState() {return s.clarification ||= {mode:'expert',responses:{},reviewed:{},deferred:[],override:''};}
function recordScenario(q, choice) {
  if (!editable() || !choice || (!Object.hasOwn(q.spec.options, choice) && choice!=='undecided')) return;
  const row=s.requirements.find(r=>r.key===q.key); if(!row) return;
  const text=choice==='undecided'?'Other / undecided':q.spec.options[choice];
  const answer={id:Round3.freshId('answer'),rid:row.rid,text,time:new Date().toISOString()};
  (row.answer_evidence ||= []).push(answer); row.detail=text; row.status='Unclear'; row.origin='Recorded answer · needs review';
  s.answers[q.key]=text; s.clarification.responses[q.key]={choice,answer_id:answer.id,text}; delete s.clarification.reviewed[q.key];
  resetReview(); save('answer.recorded'); render();
}
function renderClarification(plan) {
  $('clarificationMode').value=s.clarification?.mode||'expert';
  put('priorModels',...plan.models.map(model=>{
    const d=el('details',undefined,'prior-model'); d.append(el('summary',model.label+' · expert assumptions'),el('p',model.reason,'hint'));
    for(const scenario of model.states) {
      const row=el('div',undefined,'scenario-row'),bar=el('progress');bar.max=1;bar.value=scenario.p;bar.setAttribute('aria-label',scenario.label+' assumed conditional probability');
      row.append(el('span',scenario.label),bar,el('span',(scenario.p*100).toFixed(1)+'%'));d.append(row);
    }
    return d;
  }));
  if(!plan.models.length) $('priorModels').append(el('p','No probability model for these decisions. The deterministic checklist remains available.','hint'));
  put('scenarioDecisions',...Object.entries(s.clarification?.responses||{}).map(([key,response])=>{
    const d=el('div',undefined,'scenario-decision'),reviewed=s.clarification.reviewed[key];
    d.append(el('strong',key.replaceAll('_',' ')+': '+response.text),el('p',reviewed?'Reviewed for question planning. Scope approval is still separate.':'Recorded answer; not reviewed for planning.','hint'));
    const review=el('button',reviewed?'Reopen planning decision':'Review scenario decision','ghost');
    review.onclick=()=>{
      if(!editable()) return;
      if(reviewed) delete s.clarification.reviewed[key];
      else {
        const row=s.requirements.find(r=>r.key===key);
        if(!row?.answer_evidence?.some(a=>a.id===response.answer_id) || row.answer_evidence.at(-1).id!==response.answer_id) return error('Record the current scenario answer again before reviewing it.');
        s.clarification.reviewed[key]={choice:response.choice,answer_id:response.answer_id,time:new Date().toISOString()};
      }
      rebuildReviewedGraph();resetReview();save('clarification.reviewed');render();
    };
    d.append(review);return d;
  }));
}
function renderIntegrity() {
  const result = s.integrity ? EvidenceChain.verify(s) : {ok: false, reason: 'Start a workspace to create its event chain.'};
  $('integrityStatus').textContent = result.reason;
  $('chainHead').textContent = result.head || s.integrity?.head || 'No head yet';
  $('integrityStatus').dataset.valid = String(result.ok);
  const filter = $('lineageFilter'), previous = filter.value;
  filter.replaceChildren(new Option('All requirements', ''));
  for (const [key, rid] of Object.entries(s.identity?.keys || {})) filter.add(new Option(key.replaceAll('_', ' ') + ' · ' + rid.slice(-8), rid));
  filter.value = previous;
  const events = (Array.isArray(s.integrity?.events) ? s.integrity.events : []).filter(e =>
    e?.payload?.refs && ['requirements', 'sources', 'answers'].every(key => Array.isArray(e.payload.refs[key])) &&
    typeof e.payload.kind==='string' && typeof e.payload.time==='string' && typeof e.payload.seq==='number' &&
    typeof e.payload.prev==='string' && typeof e.hash==='string' &&
    (!filter.value || e.payload.refs.requirements.includes(filter.value)));
  put('evidenceTimeline', ...events.slice().reverse().map(event => {
    const p = event.payload, d = el('details', undefined, 'temporal-event');
    d.append(el('summary', '#' + p.seq + ' · ' + p.kind + ' · ' + new Date(p.time).toLocaleString()),
      el('p', 'Requirement IDs: ' + (p.refs.requirements.join(', ') || 'Workspace settings'), 'hint'),
      el('p', 'Source IDs: ' + (p.refs.sources.join(', ') || 'None added') + ' · Answer IDs: ' + (p.refs.answers.join(', ') || 'None added'), 'hint'),
      el('p', 'Previous: ' + p.prev, 'hash'), el('p', 'Hash: ' + event.hash, 'hash'));
    for(const link of Array.isArray(p.links)?p.links:[]) if(link&&['from','to','type'].every(k=>typeof link[k]==='string')) d.append(el('p',link.from+' — '+link.type+' → '+link.to,'hash lineage-link'));
    const data = el('pre', JSON.stringify(p.patch, null, 2)); d.append(data); return d;
  }));
}
const fields = {project: 'project', request: 'request', base: 'base', allowance: 'allowance', revisionRate: 'revisionRate', change: 'change', discount: 'discount', hourlyRate: 'hourlyRate', approvalNote: 'approvalNote', rejectionReason: 'rejectionReason'};
function hydrate() {for (const [id, k] of Object.entries(fields)) value(id, s[k]); $('useAI').checked = s.useAI;}
hydrate();
for (const [id, k] of Object.entries(fields)) {
  $(id).oninput = () => {
    if (!editable()) return;
    s[k] = ['base', 'allowance', 'revisionRate', 'discount', 'hourlyRate'].includes(k) ? Number($(id).value) : $(id).value;
    if (['discount', 'change', 'revisionRate', 'allowance', 'hourlyRate'].includes(k)) invalidateQuote();
    if (k !== 'change' && k !== 'discount') resetReview();
    save();
  };
}
$('requirementFilter').onchange = () => render();
$('clarificationMode').onchange = () => {
  if(!editable()||!s.analysis) return;
  planningState().mode=$('clarificationMode').value;save('clarification.method');render();
};
$('useAI').onchange = () => {if (editable()) {s.useAI = $('useAI').checked; save();}};
$('demo').onclick = () => {
  if (!editable()) return;
  if ((s.request || s.versions.length) && !confirm('Replace the current workspace with the sample? Export it first if needed.')) return;
  s = init(); s.project = 'Clothing Store Website';
  s.request = 'Build a modern five pages website for my clothing store with a product catalogue, contact form and responsive design. Online purchasing is not included. Complete it quickly.';
  s.change = 'Just a small revision: add customer login, shopping cart and payment gateway. Change the homepage colour to black.';
  hydrate(); resetReview(); save(); go('analysis');
};
$('analyze').onclick = () => busy('analyze', async () => {
  if (!s.request.trim()) throw Error('Paste a client request first.');
  if (current() && !confirm('Replace analysis? Approved baseline stays in history.')) return;
  if (s.analysis && !current() && !confirm('Replace the current analysis, recorded answers and brief edits? Export your workspace first if needed.')) return;
  const source = s.request, result = await api('analyze', {text: source, use_ai: s.useAI});
  if (s.request !== source) throw Error('Request changed while analysing. Analyse the current text again.');
  s.analysis = result; s.analysisSource = source; s.requirements = clone(result.requirements);
  s.clarification={mode:'expert',responses:{},reviewed:{},deferred:[],override:''};
  const sourceId = Round3.source(s, source, 'original request');
  for (const row of s.requirements) if (row.quote) row.source_id = sourceId;
  s.answers = {}; s.interpretation = null; resetReview(); save(); render();
});
$('apply').onclick = () => {
  if (!editable()) return;
  for (const [k, answer] of Object.entries(s.answers)) {
    if (!answer.trim()) continue;
    const row = s.requirements.find(r => r.key === k);
    if (row && row.answer_evidence?.at(-1)?.text !== answer.trim()) {
      row.detail = answer.trim(); delete row.quantity; row.origin = 'Recorded answer · needs review'; row.status = 'Unclear';
      (row.answer_evidence ||= []).push({id: Round3.freshId('answer'), rid: row.rid,
        text: answer.trim(), time: new Date().toISOString()});
      if(s.clarification) delete s.clarification.reviewed[k];
    }
  }
  resetReview(); save(); go('brief');
};
$('add').onclick = () => {
  if (!editable()) return;
  const id = 'manual-' + crypto.randomUUID();
  s.requirements.push({id, key: id, title: 'Manual requirement', detail: '', status: 'Unclear', quote: '', evidence: [], excluded: false, origin: 'Manually entered'});
  resetReview(); save(); render();
};
function briefText() {
  const pending = s.requirements.filter(r => r.status !== 'Confirmed');
  return [s.project || 'Project brief', 'Original client request:', s.analysisSource,
    'Deliverables (reviewed confirmed):', ...s.requirements.filter(r => r.status === 'Confirmed' && !r.excluded).map(r => '☐ ' + r.title + ': ' + r.detail),
    'Explicit exclusions:', ...s.requirements.filter(r => r.status === 'Confirmed' && r.excluded).map(r => '- ' + r.title + ': ' + r.detail),
    'Acceptance criteria:', ...s.requirements.filter(r => r.status === 'Confirmed' && !r.excluded).map(r => '- ' + r.title + ': ' + (r.acceptance || 'To be confirmed')),
    'To be confirmed:', ...pending.map(r => '- ' + r.title + ': ' + r.detail),
    'Price: ' + money(current()?.price ?? s.base), 'Included revisions: ' + s.allowance, 'Additional hourly rate: ' + money(s.hourlyRate),
    'Clarification questions:', ...(s.analysis?.questions || []).filter(q => pending.some(r => r.key === q.key)).map(q => '- ' + q.question)].join('\n');
}
async function copy(text) {
  try {await navigator.clipboard.writeText(text); error('Copied to clipboard.');}
  catch {error('Clipboard unavailable. Select and copy the text below.'); const area = el('textarea'); area.id = 'copyFallback'; area.value = text; $('error').append(area); area.focus(); area.select();}
}
$('copyBrief').onclick = () => copy(briefText());
$('copyChecklist').onclick = () => copy(s.requirements.filter(r => r.status === 'Confirmed' && !r.excluded).map(r => '☐ ' + r.title + ': ' + r.detail + '\nAcceptance: ' + (r.acceptance || 'To be confirmed')).join('\n\n'));
$('copyQuestions').onclick = () => copy((s.analysis?.questions || []).filter(q => s.requirements.find(r => r.key === q.key)?.status !== 'Confirmed').map((q, i) => (i + 1) + '. ' + q.question).join('\n'));
$('lineageFilter').onchange = renderIntegrity;
$('copyHead').onclick = () => s.integrity ? copy(s.integrity.head) : error('No chain head yet.');
$('downloadHead').onclick = () => {
  if (!s.integrity) return error('No chain head yet.');
  download(s.integrity.head + '\n', 'briefready-checkpoint.txt', 'text/plain');
};
$('verifyChain').onclick = () => {
  const result = EvidenceChain.verify(s, $('expectedHead').value);
  $('verificationResult').textContent = (result.ok ? 'PASS · ' : 'FAIL · ') + result.reason;
};
$('verifyFile').onchange = async () => {
  try {
    const file = $('verifyFile').files[0]; if (!file) return;
    if (file.size > 10 * 1024 * 1024) throw Error('Export exceeds the 10 MiB verification limit');
    const result = EvidenceChain.verify(JSON.parse(await file.text()), $('expectedHead').value);
    $('verificationResult').textContent = (result.ok ? 'FILE PASS · ' : 'FILE FAIL · ') + result.reason;
  } catch (e) {$('verificationResult').textContent = 'FILE FAIL · ' + e.message;}
};
let importText='', importCandidate=null, importBase=null, importSequence=0;
function previewImport(message) {
  const result=message?{verification:{ok:false,reason:message},loadable:false}:WorkspaceImport.inspect(importText,$('expectedHead').value,restore);
  importCandidate=result;
  const data=result.data;
  put('importSummary',...[
    ['Project',typeof data?.project==='string'?data.project:'Unavailable'],
    ['Approved versions',Array.isArray(data?.versions)?String(data.versions.length):'Unavailable'],
    ['Events',Array.isArray(data?.integrity?.events)?String(data.integrity.events.length):'0 / unavailable'],
    ['Head',typeof data?.integrity?.head==='string'?data.integrity.head:'No retained head'],
    ...(result.legacy?[['Prepared migration head',result.candidate.integrity.head]]:[])
  ].flatMap(([label,text])=>[el('dt',label),el('dd',text,'hash')]));
  $('importResult').textContent=(result.legacy?'UNVERIFIED LEGACY · ':result.loadable?'VALID · ':'REFUSED · ')+result.verification.reason;
  $('legacyImportChoice').hidden=!result.legacy;
  $('replaceImport').disabled=!result.loadable||!!result.legacy&&!$('allowLegacyImport').checked;
  $('importPreview').hidden=false;
}
$('importFile').onchange=async()=>{
  const sequence=++importSequence,file=$('importFile').files[0];
  importText='';importCandidate=null;importBase=storageSnapshot;$('replaceImport').disabled=true;$('allowLegacyImport').checked=false;
  if(!file){$('importPreview').hidden=true;return;}
  try {
    if(file.size>WorkspaceImport.LIMIT)throw Error('File exceeds 10 MiB limit');
    const bytes=await file.arrayBuffer();if(sequence!==importSequence)return;
    importText=new TextDecoder('utf-8',{fatal:true}).decode(bytes);
    $('importInspection').textContent=importText.slice(0,4000)+(importText.length>4000?'\n[Inspection truncated; file remains unchanged]':'');
    previewImport();
  }catch(e){if(sequence===importSequence){$('importInspection').textContent='';previewImport('Invalid payload: '+e.message);}}
};
$('expectedHead').oninput=()=>{if(importText){$('allowLegacyImport').checked=false;previewImport();}};
$('allowLegacyImport').onchange=()=>{$('replaceImport').disabled=!importCandidate?.loadable||!!importCandidate.legacy&&!$('allowLegacyImport').checked;};
$('backupBeforeImport').onclick=()=>$('export').click();
$('cancelImport').onclick=()=>{importSequence++;importText='';importCandidate=null;$('importFile').value='';$('importInspection').textContent='';$('importPreview').hidden=true;};
$('replaceImport').onclick=()=>{
  if(!editable()||!importCandidate?.loadable||!storageAvailable)return error('Import refused: reload if stale, and enable browser storage before replacement.');
  if(importCandidate.legacy&&!$('allowLegacyImport').checked)return error('Legacy migration requires explicit opt-in.');
  try {
    if(storageSnapshot!==importBase||localStorage.getItem(storageKey)!==importBase)throw Error('Workspace changed since preview. Select the file again before replacement.');
    const candidate=importCandidate.candidate;
    WorkspaceImport.validate(candidate,restore);
    const verified=EvidenceChain.verify(candidate,$('expectedHead').value);if(!verified.ok)throw Error(verified.reason);
    if(!confirm('Replace the current workspace with '+(candidate.project||'this saved project')+'? Saved approvals and totals are restored, not newly approved. Download your current workspace first if needed.'))return;
    if(localStorage.getItem(storageKey)!==importBase||storageSnapshot!==importBase)throw Error('Workspace changed during confirmation. Reload before importing.');
    const serialized=JSON.stringify(candidate);
    // One atomic write; never call save(), price(), approval handlers or re-hash a verified import.
    localStorage.setItem(storageKey,serialized);
    s=candidate;storageSnapshot=serialized;resetReview();hydrate();$('cancelImport').click();go('history');
    error('Workspace imported. Saved totals and approvals restored exactly; no new charge or approval recorded.');
  }catch(e){error('Import refused: '+e.message);}
};
$('baseline').onclick = () => {
  if (!editable()) return;
  if (!s.analysis || s.analysisSource !== s.request) return error('Analyse the current original request before saving.');
  if (!$('reviewed').checked) return error("Confirm that the reviewed agreement has been recorded.");
  if (!s.requirements.some(r => r.status === 'Confirmed' && !r.excluded)) return error('Confirm at least one deliverable.');
  if (s.requirements.some(r => r.status === 'Confirmed' && !r.detail.trim())) return error('Confirmed requirements need a non-empty detail.');
  const polarities = new Map();
  for (const row of s.requirements.filter(r => r.status === 'Confirmed')) {
    if (polarities.has(row.key) && polarities.get(row.key) !== !!row.excluded) return error('Resolve conflicting confirmed inclusion and exclusion before saving a baseline.');
    polarities.set(row.key, !!row.excluded);
  }
  if (current()) return error('Baseline already exists. Record new approved requests through ScopeGuard.');
  if (!Number.isFinite(s.base) || s.base < 0 || s.base > 100000000 || !Number.isInteger(s.allowance) || s.allowance < 0 || s.allowance > 100000 || !Number.isFinite(s.revisionRate) || s.revisionRate < 0 || s.revisionRate > 100000000 || !Number.isFinite(s.hourlyRate) || s.hourlyRate < 0 || s.hourlyRate > 100000000) return error('Check commercial terms.');
  const before = clone(s);
  s.versions.push({version: 'V1.0', time: new Date().toISOString(), price: s.base,
    knowledge: clone(s.analysis.knowledge || {}),
    requirements: clone(s.requirements), request: s.analysisSource,
    approvalNote: s.approvalNote, unresolved: s.requirements.filter(r => r.status !== 'Confirmed').map(r => r.key),
    terms: {allowance: s.allowance, revisionRate: s.revisionRate, hourlyRate: s.hourlyRate}});
  if (!save()) {s = before; render(); return;}
  go('scope');
};
$('compare').onclick = () => busy('compare', async () => {
  if (!current()) throw Error('Save an approved baseline first.');
  if (!s.change.trim()) throw Error('Enter a change request.');
  const source = s.change, version = current().version;
  if (s.changes.length && !confirm('Replace the current change review? Export first if needed.')) return;
  const result = await api('compare', {text: source, baseline: current().requirements, use_ai: s.useAI});
  if (s.change !== source || current()?.version !== version) throw Error('The request or baseline changed. Analyse changes again.');
  s.mode = result.mode; s.ai = result.ai; s.comparedSource = source;
  const sourceId = Round3.source(s, source, 'change request');
  s.changes = result.changes.map(r => ({...r, source_id: sourceId, selected: false, amount: s.rates[r.key] ?? null, priceMode: 'fixed', hours: 0}));
  invalidateQuote(); save(); render();
});
$('calculate').onclick = () => busy('calculate', async () => {
  if (!current() || !s.changes.length) throw Error('Save a baseline and compare a request first.');
  if (s.comparedSource !== s.change) throw Error('Change request was edited. Analyse changes again before pricing.');
  const terms = current().terms || s.versions[0]?.terms;
  if (terms && (terms.allowance !== s.allowance || terms.revisionRate !== s.revisionRate || (terms.hourlyRate != null && terms.hourlyRate !== s.hourlyRate))) throw Error('Restore approved revision terms before calculating.');
  if (s.changes.some(r => r.selected && r.classification !== 'Extra revision' && r.priceMode !== 'hourly' && r.amount == null)) throw Error('Enter a reviewed price for every selected billable item.');
  const items = s.changes.map(r => ({id: r.id, key: r.key, classification: r.classification,
    selected: !!r.selected, amount: r.classification === 'Extra revision' ? s.revisionRate : r.amount ?? 0,
    mode: r.classification === 'Extra revision' ? 'revision' : r.priceMode || 'fixed', hours: r.hours || 0, rate: s.hourlyRate}));
  if (items.some(r => r.classification === 'Extra revision' && r.selected) && s.revisionUsed < s.allowance) throw Error('Included revision allowance remains. Review classification before charging.');
  const fingerprint = quoteFingerprint();
  const quote = await api('price', {base: current().price, items, discount: s.discount, remaining_revisions: Math.max(0, s.allowance - s.revisionUsed)});
  if (fingerprint !== quoteFingerprint()) throw Error('Pricing inputs changed during calculation. Calculate again.');
  s.quote = quote; s.quoteSource = fingerprint; save(); render();
});
function quoteText() {
  const charges = new Map((s.quote.charges || []).map(c => [c.id, c]));
  return [s.project, 'Proposed scope change quotation', 'Current price: ' + money(s.quote.base),
    ...s.changes.filter(r => charges.has(r.id)).map(r => (charges.get(r.id).covers?.length > 1 ? 'One additional revision event' : r.title) + ' — ' + money(charges.get(r.id).amount) + (charges.get(r.id).mode === 'hourly' ? ' (' + charges.get(r.id).hours + ' hours × ' + money(charges.get(r.id).rate) + ')' : '')),
    'Additional: ' + money(s.quote.additional), 'Discount: ' + money(s.quote.discount), 'Proposed total: ' + money(s.quote.proposed), 'Subject to client approval.'].join('\n');
}
$('copyQuote').onclick = () => s.quote ? copy(quoteText()) : error('Calculate the quotation first.');
$('approveChange').onclick = () => {
  if (!editable()) return;
  if (!s.quote || !current() || s.quoteSource !== quoteFingerprint()) return error('Calculate the current quotation first.');
  if (s.comparedSource !== s.change) return error('Analyse the edited change request first.');
  if (s.changes.some(r => tentative.has(r.classification))) return error('Resolve all tentative classifications before recording approval.');
  if (new Set(s.changes.map(r=>r.rid)).size!==s.changes.length || new Set(s.changes.map(r=>r.key)).size!==s.changes.length) return error('Resolve repeated or conflicting requirement identities before approval.');
  if (s.changes.some(r => billable.has(r.classification) && !r.selected)) return error('Select every approved billable item or classify agreed free work as Included revision or Clarification.');
  if (s.changes.some(r => r.operation === 'remove' && billable.has(r.classification))) return error('Review removals as non-billable changes. Credits require a separate commercial agreement.');
  if (!confirm('Record that the client approved this revised scope and price?')) return;
  const before = clone(s), previous = current(); let requirements = clone(previous.requirements);
  for (const row of s.changes) {
    if (['Scope expansion', 'Major modification', 'Included revision', 'Extra revision', 'Clarification'].includes(row.classification)) {
      const existing = requirements.find(x => x.key === row.key && !x.excluded);
      requirements = requirements.filter(x => x.key !== row.key);
      requirements.push({id: 'CHG-' + (s.versions.length + 1) + '-' + row.id, key: row.key, rid: row.rid,
        source_id: row.source_id,
        title: row.title, detail: row.quantity_delta ? row.quantity_delta.after + ' pages (reviewed total)' : row.detail, quote: row.quote, evidence: row.evidence,
        status: 'Confirmed', excluded: row.operation === 'remove' || !!row.excluded,
        ...(row.quantity_delta && row.operation!=='remove' ? {quantity: row.quantity_delta.after} : {}),
        acceptance: row.operation === 'remove' ? '' : row.acceptance ?? existing?.acceptance ?? ''});
    }
  }
  if (s.changes.some(r => ['Included revision', 'Extra revision'].includes(r.classification))) s.revisionUsed++;
  s.versions.push({version: 'V1.' + s.versions.length, time: new Date().toISOString(),
    knowledge: clone(previous.knowledge || s.analysis?.knowledge || {}),
    price: Number(s.quote.proposed), requirements, change: s.comparedSource,
    originalRequest: s.versions[0].request, changes: clone(s.changes), quote: clone(s.quote),
    approvalNote: s.approvalNote,
    terms: clone(previous.terms || {allowance: s.allowance, revisionRate: s.revisionRate})});
  s.requirements = clone(requirements); rebuildReviewedGraph(); s.changes = []; s.change = ''; s.comparedSource = '';
  value('change', ''); invalidateQuote(); resetReview();
  if (!save()) {s = before; hydrate(); render(); return;}
  go('history');
};
$('rejectChange').onclick = () => {
  if (!editable()) return;
  if (!current() || !s.changes.length || s.comparedSource !== s.change) return error('Analyse the current change request first.');
  if (!s.rejectionReason.trim()) return error('Record a rejection reason first.');
  if (!confirm('Record this change request as rejected? The approved scope and price will stay as agreed.')) return;
  const before = clone(s);
  s.decisions.push({time: new Date().toISOString(), version: current().version, text: s.comparedSource,
    reason: s.rejectionReason.trim(), changes: clone(s.changes), quote: clone(s.quote)});
  s.changes = []; s.change = ''; s.comparedSource = ''; s.rejectionReason = '';
  hydrate(); invalidateQuote();
  if (!save()) {s = before; hydrate(); render(); return;}
  go('history');
};
function download(text, name, type) {
  const url = URL.createObjectURL(new Blob([text], {type}));
  const a = el('a'); a.href = url; a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
$('export').onclick = () => download(storageConflict&&storageSnapshot?storageSnapshot:JSON.stringify(s, null, 2), 'briefready-workspace.json', 'application/json');
$('reset').onclick = () => {
  if (confirm('Delete all local project data?')) {
    try {localStorage.removeItem(storageKey); location.reload();}
    catch {error('Browser storage could not be cleared. Check browser settings.');}
  }
};
fetch('/health').then(r => r.json()).then(data => {
  $('health').textContent = data.ai_configured ? 'Gemini key configured · inference status appears after each analysis' : 'Rule-only mode · Gemini key not configured';
}).catch(() => {$('health').textContent = 'Service status unavailable';});
go(location.hash.slice(1) || 'overview', false); if (startupWarning) error(startupWarning);
