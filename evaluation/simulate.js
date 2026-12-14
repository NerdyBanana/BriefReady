// Evaluation harness only. Product algorithms are loaded unchanged from the manifest.
window.evaluateCase = function(c) {
  function run(modern) {
    const s={requirements:structuredClone(c.analysis.requirements),analysis:structuredClone(c.analysis),
      clarification:{mode:'expert',responses:{},reviewed:{},deferred:[],override:''},versions:[],quote:null,base:30000};
    const attempted=new Set(), steps=[], forecasts=[];
    for(let i=0;i<80;i++) {
      if(modern)Clarifier.sync(s);
      const queue=modern?Clarifier.plan(s).questions:s.analysis.questions;
      const q=queue.find(q=>!attempted.has(q.key));if(!q)break;
      attempted.add(q.key);
      const token=q.key.startsWith('custom_')||q.key.startsWith('manual-')?'custom_scope':q.key;
      const choice=c.answers[q.key]||c.answers[token]||'resolved';
      const structured=modern&&q.spec&&Object.keys(q.spec.options).length&&
        (Object.hasOwn(q.spec.options,choice)||choice==='undecided');
      if(modern&&q.information) {
        const probabilities=Object.fromEntries(q.information.probabilities.map(p=>[p.answer,p.p]));
        const scored=!!q.spec?.options&&Object.hasOwn(q.spec.options,choice)&&choice!=='undecided';
        forecasts.push({key:q.key,model:q.model,probabilities,observed:choice,scored,
          exclusion:scored?null:'Unmodelled/undecided answer; no calibration score'});
      }
      steps.push({key:q.key,decision:token,question:q.question,answer:choice,priority_heuristic:q.priority,
        information_bits:q.information?.bits??null,unresolved:choice==='undecided'});
      for(const row of s.requirements.filter(r=>r.key===q.key)) {
        row.detail=choice;row.origin='Recorded and reviewed fixture answer';
        (row.answer_evidence||=[]).push({text:choice,time:'2026-12-14T00:00:00.000Z'});
        row.status=structured||choice==='undecided'?'Unclear':'Confirmed';
        if(!structured&&choice!=='undecided')row.excluded=q.key==='orders'&&['browse','enquiry'].includes(choice)||q.key==='payment'&&choice==='manual';
      }
      if(structured)s.clarification.reviewed[q.key]={choice};
      if(modern)currentRebuild(s);else round2Reference(s);
    }
    if(steps.length===80)throw Error('Evaluation step limit reached: '+c.id);
    if(s.versions.length||s.quote!==null||s.base!==30000)throw Error('Simulation changed commercial state');
    const seen=new Set(),errors=[];
    for(const step of steps) {
      const key=step.decision;
      if(seen.has(key))errors.push({key,type:'duplicate generic/decision question'});
      else if(c.already_stated.includes(key))errors.push({key,type:'already stated'});
      else if(!c.critical.includes(key)&&!c.acceptable.includes(key))errors.push({key,type:'inapplicable/unlabelled question'});
      seen.add(key);
    }
    const covered=c.critical.filter(k=>seen.has(k)),missed=c.critical.filter(k=>!seen.has(k));
    let prefix=null;
    if(!missed.length) {
      if(!c.critical.length)prefix=0;
      else {const pending=new Set(c.critical);for(let i=0;i<steps.length;i++){pending.delete(steps[i].decision);if(!pending.size){prefix=i+1;break;}}}
    }
    return {questions_asked:steps.length,missed,covered,errors,steps,forecasts,prefix_to_full_critical_coverage:prefix,
      unresolved_answers:steps.filter(x=>x.unresolved).length};
  }
  return {id:c.id,project_id:c.project_id,split:c.split,root:c.root,difficulty:c.difficulty,critical:c.critical,
    old:run(false),new:run(true)};
};
