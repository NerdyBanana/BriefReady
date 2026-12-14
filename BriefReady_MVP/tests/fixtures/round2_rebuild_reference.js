// Frozen Round 2 checklist, copied verbatim from commit 1e122b8.
// Test-only reference; no production code loads this file.
window.round2Reference = function(s) {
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
rebuildReviewedGraph(); return s;
};
