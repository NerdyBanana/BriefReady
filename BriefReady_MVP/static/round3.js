'use strict';
// Browser-owned domain functions. No network, commercial calculations or approvals.
window.Round3 = (() => {
  const freshId = prefix => prefix + '-' + crypto.randomUUID();
  function identify(state) {
    state.identity ||= {schema: 1, workspace_id: freshId('workspace'), keys: {}};
    const keys = state.identity.keys;
    const rows = [...state.versions.flatMap(v => v.requirements), ...state.requirements,
      ...(state.analysis?.requirements || []), ...state.changes,
      ...state.versions.flatMap(v => v.changes || []), ...state.decisions.flatMap(d => d.changes || [])];
    for (const row of rows) {
      if (!Object.hasOwn(keys, row.key)) Object.defineProperty(keys, row.key, {value: row.rid || freshId('requirement'), writable: true, enumerable: true, configurable: true});
      row.rid = keys[row.key];
    }
    for (const row of rows) for (const answer of row.answer_evidence || []) {
      answer.id ||= freshId('answer'); answer.rid ||= row.rid;
    }
    return state;
  }
  function source(state, text, role) {
    state.sources ||= [];
    const record = {id: freshId('source'), text, role, time: new Date().toISOString()};
    state.sources.push(record);
    return record.id;
  }
  // Python offsets count code points, whereas String.slice counts UTF-16 units.
  function sourceParts(text, span) {
    if(!span || typeof span!=='object')return null;
    const points = Array.from(text);
    if (!Number.isInteger(span.start) || !Number.isInteger(span.end) || span.start < 0 ||
        span.end < span.start || span.end > points.length) return null;
    const quote = points.slice(span.start, span.end).join('');
    if (quote !== span.quote) return null;
    return [points.slice(0, span.start).join(''), quote, points.slice(span.end).join('')];
  }
  return {freshId, identify, source, sourceParts};
})();
