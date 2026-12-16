'use strict';
// DOM-only views over the existing drift engine. Nothing here writes workspace data.
(() => {
  const $=id=>document.getElementById(id), original=window.renderDrift;
  const originalAPI=window.api;
  window.api=(...args)=>window.noticeFirstServiceCall('workspace',()=>originalAPI(...args));
  const workbench=$('driftWorkbench'), originalPanel=$('driftPanelApproved'), pendingPanel=$('driftPanelPending'), historyPanel=$('driftPanelHistory');
  originalPanel.append($('approvedDrift'));
  let selected='approved';
  const badge=(text,kind)=>el('span',text,'scope-state state-'+kind);
  function selectTab(key,focus=false) {
    selected=key;
    workbench.querySelectorAll('[role=tab]').forEach(tab=>{
      const on=tab.dataset.driftView===key;tab.setAttribute('aria-selected',String(on));tab.tabIndex=on?0:-1;
      if(on&&focus)tab.focus();$(tab.getAttribute('aria-controls')).hidden=!on;
    });
  }
  const buttons=[...workbench.querySelectorAll('[role=tab]')];
  buttons.forEach((tab,i)=>{
    tab.onclick=()=>selectTab(tab.dataset.driftView);
    tab.onkeydown=event=>{
      let next;
      if(event.key==='ArrowRight')next=(i+1)%buttons.length;
      if(event.key==='ArrowLeft')next=(i+buttons.length-1)%buttons.length;
      if(event.key==='Home')next=0;if(event.key==='End')next=buttons.length-1;
      if(next!==undefined){event.preventDefault();selectTab(buttons[next].dataset.driftView,true);}
    };
  });
  function annotate(host,kind) {
    if(!host.querySelector(':scope > .scope-state'))host.prepend(badge(kind==='approved'?(s.versions.length?'✓ Approved snapshot':'○ No approved snapshot'):'… Pending proposal — not agreed',kind));
    for(const delta of host.querySelectorAll('.drift-delta'))if(!delta.querySelector('.effect-basis')) {
      const basis=el('p','Basis: '+(kind==='approved'?'recorded approved versions':'latest approved snapshot versus reviewed pending projection')+' compared by stable requirement identity.','hint effect-basis');
      delta.append(basis);
    }
    for(const effect of host.querySelectorAll('.impact-evidence'))if(!effect.querySelector('.scope-state'))effect.prepend(badge('◇ Hypothetical downstream review — no automatic work','hypothetical'));
    for(const unresolved of host.querySelectorAll('.drift-unresolved'))unresolved.setAttribute('aria-label','Unresolved match: '+unresolved.textContent);
  }
  window.renderDrift=function() {
    original();
    const result=ScopeDrift.evaluate(s);
    annotate($('approvedDrift'),'approved');annotate($('pendingDrift'),'pending');
    const net=result?['added','removed','modified','exclusions'].reduce((n,k)=>n+result.approved.counts[k],0):0;
    const transitions=result?.history||[];
    const events=transitions.reduce((n,step)=>n+['added','removed','modified','exclusions'].reduce((m,k)=>m+step.delta.counts[k],0),0);
    $('driftNetCount').textContent=String(net);$('driftEventCount').textContent=String(events);
    $('driftTransitionCount').textContent=String(transitions.length);
    const savedHistory=$('approvedDrift').querySelector('.drift-history');
    if(savedHistory)savedHistory.hidden=true;
    pendingPanel.replaceChildren(badge('… Pending proposal — outside approved totals','pending'));
    if(!s.changes.length)pendingPanel.append(el('p','No pending change request.','hint'));
    else {
      const copy=$('pendingDrift').cloneNode(true);copy.hidden=false;
      copy.removeAttribute('id');copy.querySelectorAll('[id]').forEach(n=>n.removeAttribute('id'));
      copy.querySelector(':scope > .scope-state')?.remove();
      for(const button of copy.querySelectorAll('.impact-path'))button.onclick=()=>{
        const detail=button.nextElementSibling;detail.hidden=!detail.hidden;button.setAttribute('aria-expanded',String(!detail.hidden));
      };
      pendingPanel.append(copy);
    }
    historyPanel.replaceChildren(badge('↺ Recorded approved change history','approved'),
      el('p',events+' requirement change events across '+transitions.length+' approval transitions. Net changes: '+net+'.','event-summary'),
      el('p',(s.decisions||[]).length+' rejected proposals remain outside approved totals.','hint'));
    for(const step of transitions) {
      const entry=el('details',undefined,'history-transition');
      entry.append(el('summary',step.from+' → '+step.to));
      for(const change of [...step.delta.added,...step.delta.removed,...step.delta.modified,...step.delta.exclusions]) {
        const row=el('p',change.kind+' · '+change.title);
        row.append(el('small','Basis: recorded transition '+step.from+' → '+step.to+'; stable identity '+change.rid+'.','effect-basis'));
        entry.append(row);
      }
      for(const unresolved of step.delta.unresolved)entry.append(el('p','Unresolved: '+(unresolved.title||unresolved.key)+' · '+unresolved.reason));
      historyPanel.append(entry);
    }
    if(!transitions.length)historyPanel.append(el('p','No approved change transitions yet.','hint'));
    selectTab(selected);
  };
  const interpretations=window.renderInterpretations;
  window.renderInterpretations=function(){
    interpretations();
    for(const simulation of document.querySelectorAll('#interpretations .simulation'))simulation.prepend(badge('◇ Hypothetical simulation — not an approval','hypothetical'));
  };
  window.renderDrift();window.renderInterpretations();
})();
