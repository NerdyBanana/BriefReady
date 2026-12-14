'use strict';
window.EvidenceChain = (() => {
  const ZERO = '0'.repeat(64), HEX = /^[a-f0-9]{64}$/;
  const record = v => v !== null && typeof v === 'object' && [Object.prototype,null].includes(Object.getPrototypeOf(v));
  // This deliberately small canonical domain has no floating-point values.
  // Workspace values are JSON strings in a sorted-key patch, preserving exact text.
  function canonical(v) {
    if (v === null || typeof v === 'boolean' || typeof v === 'string') return JSON.stringify(v);
    if (typeof v === 'number' && Number.isSafeInteger(v)) return String(v);
    if (Array.isArray(v)) return '[' + v.map(canonical).join(',') + ']';
    if (record(v)) return '{' + Object.keys(v).sort().map(k => JSON.stringify(k) + ':' + canonical(v[k])).join(',') + '}';
    throw Error('Unsupported canonical value (only null, booleans, strings, safe integers, arrays and objects).');
  }
  // SHA-256 over UTF-8, synchronous so one localStorage write contains state + event.
  function sha256(text) {
    const bytes = new TextEncoder().encode(text), size = Math.ceil((bytes.length + 9) / 64) * 64;
    const data = new Uint8Array(size); data.set(bytes); data[bytes.length] = 128;
    const view = new DataView(data.buffer), bits = bytes.length * 8;
    view.setUint32(size - 8, Math.floor(bits / 4294967296)); view.setUint32(size - 4, bits >>> 0);
    const k = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
    let h = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
    const rotate = (x, n) => (x >>> n) | (x << (32 - n)), w = new Uint32Array(64);
    for (let offset = 0; offset < size; offset += 64) {
      for (let i = 0; i < 16; i++) w[i] = view.getUint32(offset + i * 4);
      for (let i = 16; i < 64; i++) {
        const a = w[i-15], b = w[i-2];
        w[i] = (w[i-16] + (rotate(a,7)^rotate(a,18)^(a>>>3)) + w[i-7] + (rotate(b,17)^rotate(b,19)^(b>>>10))) >>> 0;
      }
      let [a,b,c,d,e,f,g,z] = h;
      for (let i = 0; i < 64; i++) {
        const t1 = (z + (rotate(e,6)^rotate(e,11)^rotate(e,25)) + ((e&f)^(~e&g)) + k[i] + w[i]) >>> 0;
        const t2 = ((rotate(a,2)^rotate(a,13)^rotate(a,22)) + ((a&b)^(a&c)^(b&c))) >>> 0;
        z=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
      }
      h = h.map((v,i) => (v + [a,b,c,d,e,f,g,z][i]) >>> 0);
    }
    return h.map(v => v.toString(16).padStart(8, '0')).join('');
  }
  function snapshot(state) {
    const result = Object.create(null);
    for (const key of Object.keys(state).sort()) if (key !== 'integrity') {
      result[key] = JSON.stringify(state[key], (_k, v) => {
        if (typeof v === 'number' && !Number.isFinite(v)) throw Error('Non-finite workspace value');
        return v;
      });
      if (result[key] === undefined) throw Error('Undefined workspace value');
    }
    return result;
  }
  const digest = value => sha256(canonical(value));
  function verify(state, checkpoint = '') {
    try {
      const chain = state.integrity;
      if (!record(chain) || chain.schema !== 1 || !Array.isArray(chain.events) || !chain.events.length) throw Error('No version-1 event chain');
      if (chain.workspace_id !== state.identity?.workspace_id) throw Error('Workspace identity mismatch');
      let head = ZERO, index = 0; const values = Object.create(null), ids = new Set(), hashes = new Set();
      for (const event of chain.events) {
        index++;
        try {
          if (!record(event) || Object.keys(event).sort().join(',') !== 'hash,payload') throw Error('Invalid event envelope');
          const p = event.payload;
          const fields=record(p)?Object.keys(p).filter(k=>k!=='links').sort().join(','):'';
          if (!record(p) || fields !== 'event_id,kind,patch,prev,refs,schema,seq,state_hash,time,workspace_id' ||
              p.schema !== 1 || p.seq !== index || p.workspace_id !== chain.workspace_id || p.prev !== head ||
              typeof p.event_id !== 'string' || ids.has(p.event_id) || typeof p.kind !== 'string' ||
              typeof p.time !== 'string' || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}Z$/.test(p.time) || new Date(p.time).toISOString() !== p.time ||
              !record(p.patch) || !record(p.refs) || !HEX.test(p.state_hash) || !HEX.test(event.hash)) throw Error('Invalid schema, sequence, identity or previous link');
          if (Object.keys(p.refs).sort().join(',') !== 'answers,requirements,sources,versions' ||
              Object.values(p.refs).some(items => !Array.isArray(items) || items.some(x => typeof x !== 'string'))) throw Error('Invalid lineage references');
          if(p.links!==undefined && (!Array.isArray(p.links)||p.links.some(link=>!record(link)||Object.keys(link).sort().join(',')!=='from,to,type'||
              typeof link.from!=='string'||typeof link.to!=='string'||!['observes','records_answer','reviews','records_approval','records_rejection','supersedes','supports','informs','state_of','contains'].includes(link.type)))) throw Error('Invalid typed lineage links');
          if (digest(p) !== event.hash) throw Error('Payload hash differs');
          for (const [key, value] of Object.entries(p.patch)) {
            if (key === 'integrity') throw Error('Recursive journal patch');
            if (value === null) delete values[key];
            else {
              if (typeof value !== 'string' || JSON.stringify(JSON.parse(value)) !== value) throw Error('Invalid JSON-string patch');
              values[key] = value;
            }
          }
          if (digest(values) !== p.state_hash) throw Error('Reconstructed state hash differs');
          head = event.hash; ids.add(p.event_id); hashes.add(head);
        } catch (e) {return {ok: false, first_broken: index, reason: 'Event ' + index + ': ' + e.message};}
      }
      if (digest(snapshot(state)) !== digest(values)) return {ok: false, reason: 'Workspace differs from the last retained event'};
      if (chain.head !== head) return {ok: false, reason: 'Stored head differs from the retained chain'};
      checkpoint = checkpoint.trim().toLowerCase();
      if (checkpoint && (!HEX.test(checkpoint) || !hashes.has(checkpoint))) return {ok: false, reason: 'External checkpoint is absent: truncation, rewrite, wrong workspace or invalid checkpoint'};
      return {ok: true, head, count: index, anchored: !!checkpoint, extends_checkpoint: !!checkpoint && checkpoint !== head,
        legacy: chain.events[0].payload.kind === 'legacy.imported',
        reason: checkpoint ? 'Verified against the supplied external checkpoint' + (checkpoint !== head ? '; later local events extend it' : '') :
          'Local chain consistent. No external checkpoint supplied; full rewrite or suffix truncation cannot be ruled out.'};
    } catch (e) {return {ok: false, reason: e.message};}
  }
  function append(state, previous, kind) {
    const before = previous?.integrity ? snapshot(previous) : Object.create(null), after = snapshot(state), patch = Object.create(null);
    for (const key of new Set([...Object.keys(before), ...Object.keys(after)])) if (before[key] !== after[key]) patch[key] = after[key] ?? null;
    if (!Object.keys(patch).length && state.integrity?.events.length) return;
    const events = state.integrity?.events || [];
    const rows = [...state.requirements, ...state.changes], oldRows = [...(previous?.requirements || []), ...(previous?.changes || [])];
    const changed = rows.filter(r => !oldRows.some(old => old.rid === r.rid && JSON.stringify(old) === JSON.stringify(r)));
    const unique = xs => [...new Set(xs.filter(Boolean))].sort();
    const newSources=unique((state.sources||[]).filter(x=>!(previous?.sources||[]).some(y=>y.id===x.id)).map(x=>x.id));
    const newAnswers=unique(changed.flatMap(r=>r.answer_evidence||[]).filter(x=>!oldRows.some(r=>(r.answer_evidence||[]).some(a=>a.id===x.id))).map(x=>x.id));
    const refs = {requirements: unique(changed.map(r => r.rid)), sources: newSources,
      answers: newAnswers,
      versions: state.versions.length !== (previous?.versions.length || 0) ? [state.versions.at(-1).version] : []};
    if (refs.versions.length) refs.requirements = unique([...refs.requirements, ...state.versions.at(-1).requirements.map(r => r.rid)]);
    if (state.decisions.length > (previous?.decisions.length || 0)) refs.requirements = unique([...refs.requirements, ...(state.decisions.at(-1).changes || []).map(r => r.rid)]);
    if (!kind) kind = !previous ? 'workspace.created' : !previous.integrity ? 'legacy.imported' :
      refs.versions.length ? (state.versions.length === 1 ? 'baseline.recorded' : 'change.approved') :
      state.decisions.length !== previous.decisions.length ? 'change.rejected' : newAnswers.length ? 'answer.recorded' :
      newSources.length ? 'source.observed' : 'draft.edited';
    const linkedRows=refs.versions.length?state.versions.at(-1).requirements:kind==='legacy.imported'?state.requirements:changed;
    const reviewedAnswers=kind==='clarification.reviewed'?Object.values(state.clarification?.reviewed||{}).map(x=>x.answer_id):[];
    refs.requirements=unique([...refs.requirements,...rows.filter(r=>(r.answer_evidence||[]).some(a=>reviewedAnswers.includes(a.id))).map(r=>r.rid)]);
    refs.sources=unique([...refs.sources,...linkedRows.map(r=>r.source_id)]);
    refs.answers=unique([...refs.answers,...linkedRows.flatMap(r=>r.answer_evidence||[]).map(a=>a.id),...reviewedAnswers]);
    const eventId=Round3.freshId('event'), links=[], add=(from,type,to)=>{if(from&&to)links.push({from,type,to});};
    const version=state.versions.at(-1), priorVersion=state.versions.at(-2), versionNode=v=>state.identity.workspace_id+':'+v.version;
    const owner=refs.versions.length?versionNode(version):eventId;
    for(const row of linkedRows) {
      const revision=owner+':'+row.rid;
      add(owner,'contains',revision);add(revision,'state_of',row.rid);
      add(row.source_id,'supports',revision);
      for(const answer of row.answer_evidence||[])add(answer.id,'informs',revision);
      if(refs.versions.length&&priorVersion?.requirements.some(r=>r.rid===row.rid))add(revision,'supersedes',versionNode(priorVersion)+':'+row.rid);
      else if(kind==='requirement.reviewed')add(eventId,'reviews',revision);
    }
    newSources.forEach(id=>add(eventId,'observes',id));newAnswers.forEach(id=>add(eventId,'records_answer',id));
    reviewedAnswers.forEach(id=>add(eventId,'reviews',id));
    if(refs.versions.length){add(eventId,'records_approval',versionNode(version));if(priorVersion)add(versionNode(version),'supersedes',versionNode(priorVersion));}
    if(kind==='change.rejected')add(eventId,'records_rejection',eventId+':rejection');
    const payload = {schema: 1, workspace_id: state.identity.workspace_id, seq: events.length + 1,
      event_id: eventId, time: new Date().toISOString(), kind, refs, patch, links,
      prev: events.at(-1)?.hash || ZERO, state_hash: digest(after)};
    const hash = digest(payload);
    state.integrity = {schema: 1, workspace_id: state.identity.workspace_id, events: [...events, {payload, hash}], head: hash};
  }
  return {canonical, sha256, digest, snapshot, verify, append};
})();
