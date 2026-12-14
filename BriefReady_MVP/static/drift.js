'use strict';
window.ScopeDrift = (() => {
  const resolved = new Set(['Scope expansion','Major modification','Included revision','Extra revision','Clarification']);
  const copy = x => JSON.parse(JSON.stringify(x));
  const norm = x => (x || '').trim().replace(/\s+/g,' ');
  const signature = r => JSON.stringify([norm(r.title), norm(r.detail), norm(r.acceptance), r.status, !!r.excluded, r.quantity??null]);
  const active = r => r?.status === 'Confirmed' && !r.excluded;
  function index(rows) {
    const map = new Map(), problems = [];
    for (const row of rows) {
      if (!row.rid) {problems.push({key:row.key,reason:'Missing stable identity; review required'});continue;}
      if(!map.has(row.rid)) map.set(row.rid,[]);
      if(!map.get(row.rid).some(r=>signature(r)===signature(row))) map.get(row.rid).push(row);
    }
    return {map,problems};
  }
  function diff(before, after) {
    const a=index(before), b=index(after), added=[],removed=[],modified=[],exclusions=[],unresolved=[...a.problems,...b.problems];
    const keyIds=new Map(), ambiguous=new Set();
    for(const problem of [...a.problems,...b.problems])ambiguous.add(problem.key);
    for(const row of [...before,...after])if(row.rid){if(!keyIds.has(row.key))keyIds.set(row.key,new Set());keyIds.get(row.key).add(row.rid);}
    for(const [key,ids]of keyIds)if(ids.size>1){ambiguous.add(key);unresolved.push({key,reason:'Different identities claim the same domain key; Unclear, no inferred match'});}
    for(const rid of [...new Set([...a.map.keys(),...b.map.keys()])].sort()) {
      const old=a.map.get(rid)||[], next=b.map.get(rid)||[];
      if(old.length>1||next.length>1) {unresolved.push({rid,key:(next[0]||old[0]).key,reason:'Conflicting records share this identity; Unclear'});continue;}
      const from=old[0], to=next[0], row=to||from;
      if(ambiguous.has(row.key))continue;
      if((to && to.status!=='Confirmed') || (!to && from && from.status!=='Confirmed')) {
        if(!from||!to||signature(from)!==signature(to))unresolved.push({rid,key:row.key,title:row.title,reason:'Unresolved decision; no inferred removal or approval'});
        continue;
      }
      const quantity = row.key==='pages' && active(from) && active(to) && Number.isSafeInteger(from.quantity) && Number.isSafeInteger(to.quantity) ?
        {before:from.quantity,after:to.quantity,change:to.quantity-from.quantity,unit:'pages'} : null;
      const delta={rid,key:row.key,title:row.title,before:from?copy(from):null,after:to?copy(to):null,quantity};
      if(!active(from)&&active(to)) added.push({...delta,kind:'Added'});
      else if(active(from)&&!active(to)) removed.push({...delta,kind:'Removed'});
      else if(active(from)&&active(to)&&signature(from)!==signature(to)) modified.push({...delta,kind:'Modified wording / criteria'});
      else if(from?.excluded && to?.excluded && signature(from)!==signature(to)) exclusions.push({...delta,kind:'Exclusion wording changed'});
      // Absent -> excluded after an add/remove reversal is no net active-scope change.
    }
    const counts={added:added.length,removed:removed.length,modified:modified.length,exclusions:exclusions.length,unresolved:unresolved.length};
    return {added,removed,modified,exclusions,unresolved,counts,
      explicit_exclusions:[...new Map(after.filter(r=>r.status==='Confirmed'&&r.excluded).map(r=>[r.rid||r.key,{rid:r.rid,key:r.key,title:r.title}])).values()]};
  }
  function project(latest, changes) {
    const requirements=copy(latest), unresolved=[], groups=new Map();
    for(const row of changes) {const id=row.rid||'missing:'+row.id;if(!groups.has(id))groups.set(id,[]);groups.get(id).push(row);}
    for(const [rid,rows] of groups) {
      const row=rows[0];
      if(rows.length>1 || !row.rid || !resolved.has(row.classification) && row.classification!=='Defect correction') {
        unresolved.push({rid:row.rid,key:row.key,title:row.title,reason:rows.length>1?'Conflicting/repeated pending identity; Unclear':'Classification or identity requires review; Unclear'});continue;
      }
      if(row.classification==='Defect correction') continue;
      const prior=requirements.find(r=>r.rid===rid);
      const proposed={id:row.id,rid,key:row.key,title:row.title,
        detail:row.quantity_delta?row.quantity_delta.after+' pages (reviewed total)':row.detail,
        status:'Confirmed',excluded:row.operation==='remove'||!!row.excluded,
        acceptance:row.operation==='remove'?'':row.acceptance??prior?.acceptance??'',
        source_id:row.source_id,quote:row.quote||'',evidence:copy(row.evidence||[])};
      if(row.quantity_delta) proposed.quantity=row.quantity_delta.after;
      for(let i=requirements.length-1;i>=0;i--)if(requirements[i].rid===rid)requirements.splice(i,1);
      requirements.push(proposed);
    }
    return {requirements,unresolved};
  }
  function edgesFor(rows, knowledge) {
    const groups=new Map();
    for(const row of rows){if(!groups.has(row.key))groups.set(row.key,[]);groups.get(row.key).push(row);}
    const excluded=new Set([...groups].filter(([,r])=>r.every(x=>x.excluded&&x.status==='Confirmed')).map(([k])=>k));
    const activeKeys=new Set([...groups].filter(([,r])=>r.length===1&&active(r[0])).map(([k])=>k));
    const edges=[];
    for(const key of [...activeKeys].sort())for(const [child,question]of knowledge?.dependencies?.[key]||[])if(!excluded.has(child))edges.push({source:key,target:child,basis:question});
    return edges.sort((a,b)=>a.source.localeCompare(b.source)||a.target.localeCompare(b.target));
  }
  function paths(root, edges) {
    const result=[], queue=[[root]], visited=new Set([root]);
    while(queue.length){
      const path=queue.shift(), tail=path.at(-1);
      for(const edge of edges.filter(e=>e.source===tail).sort((a,b)=>a.target.localeCompare(b.target))) {
        if(visited.has(edge.target))continue;
        visited.add(edge.target); const next=[...path,edge.target];
        result.push({target:edge.target,path:next,basis:next.slice(1).map((target,i)=>edges.find(e=>e.source===next[i]&&e.target===target)?.basis||'Domain dependency')});
        queue.push(next);
      }
    }
    return result;
  }
  function impact(delta, before, after, knowledge, previousKnowledge=knowledge) {
    const effects=[], graphEdges=new Map(), nodes=new Set(), targets=new Set();
    for(const change of [...delta.added,...delta.removed,...delta.modified,...delta.exclusions]) {
      const rows=change.kind==='Removed'?before:after, pack=change.kind==='Removed'?previousKnowledge:knowledge, edges=edgesFor(rows,pack);
      for(const path of paths(change.key,edges)) {
        targets.add(path.target);path.path.forEach(key=>nodes.add(key));
        path.path.slice(1).forEach((target,i)=>graphEdges.set(path.path[i]+'\0'+target,{source:path.path[i],target}));
        const target=rows.find(r=>r.key===path.target), source=change.after||change.before;
        effects.push({...path,root:change.key,rid:change.rid,title:change.title,
          source_evidence:source?.quote||source?.detail||'', source_id:source?.source_id||'',
          state:active(target)?'Existing scope dependency':'Decision needs review',operation:change.kind,rule_version:pack?.version||'Legacy / unversioned domain pack'});
      }
    }
    const labels=knowledge?.labels||{}, graph={nodes:[...nodes].sort().map(id=>({id,label:labels[id]||id.replaceAll('_',' '),status:after.some(r=>r.key===id&&active(r))?'Confirmed':'Missing'})),edges:[...graphEdges.values()]};
    return {effects,unique_targets:targets.size,graph,available:!!knowledge?.dependencies};
  }
  function evaluate(state) {
    if(!state.versions.length)return null;
    const original=state.versions[0], latest=state.versions.at(-1), approved=diff(original.requirements,latest.requirements);
    const projection=project(latest.requirements,state.changes), pending=diff(latest.requirements,projection.requirements);
    pending.unresolved.push(...projection.unresolved);pending.counts.unresolved=pending.unresolved.length;
    const history=state.versions.slice(1).map((v,i)=>({from:state.versions[i].version,to:v.version,
      delta:diff(state.versions[i].requirements,v.requirements)}));
    const pack=latest.knowledge||state.analysis?.knowledge;
    return {original:original.version,latest:latest.version,approved,pending,history,
      approvedImpact:impact(approved,original.requirements,latest.requirements,pack,original.knowledge||pack),
      pendingImpact:impact(pending,latest.requirements,projection.requirements,pack),
      legacy_impact_basis:!latest.knowledge,
      pending_stale:!!state.changes.length&&state.change!==state.comparedSource};
  }
  return {diff,project,paths,edgesFor,impact,evaluate};
})();
