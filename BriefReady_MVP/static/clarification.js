'use strict';
window.Clarifier = (() => {
  // Versioned expert assumptions, not learned frequencies or calibrated confidence.
  const models = [
    {id:'commerce-expert-v1', root:'catalogue', label:'Catalogue journey', states:[
      {id:'browse', label:'Browse only', p:.45, answers:{orders:'browse',payment:'na',fulfilment:'na'}},
      {id:'enquiry', label:'Enquiry before purchase', p:.20, answers:{orders:'enquiry',payment:'na',fulfilment:'na'}},
      {id:'card_delivery', label:'Gateway / delivery', p:.175, answers:{orders:'checkout',payment:'gateway',fulfilment:'delivery'}},
      {id:'card_pickup', label:'Gateway / pickup', p:.075, answers:{orders:'checkout',payment:'gateway',fulfilment:'pickup'}},
      {id:'manual_delivery', label:'Manual payment / delivery', p:.07, answers:{orders:'checkout',payment:'manual',fulfilment:'delivery'}},
      {id:'manual_pickup', label:'Manual payment / pickup', p:.03, answers:{orders:'checkout',payment:'manual',fulfilment:'pickup'}}],
      questions:{
        orders:{text:'Will customers buy online or only browse the catalogue?', options:{browse:'Browse only',enquiry:'Enquiry before purchase',checkout:'Online checkout'}},
        payment:{text:'How will customers pay?', when:{orders:['checkout']}, options:{gateway:'Online payment gateway',manual:'Offline / manual payment'}},
        fulfilment:{text:'How will orders be fulfilled: delivery, pickup or another method?', when:{orders:['checkout']}, options:{delivery:'Delivery',pickup:'Pickup'}},
        cart:{text:'Is a shopping cart required?',when:{orders:['checkout']},options:{}},
        payment_provider:{text:'Which payment provider and payment methods are required?',when:{payment:['gateway']},options:{}},
        refunds:{text:'What is the refund and cancellation policy?',when:{payment:['gateway']},options:{}}}},
    {id:'booking-expert-v1', root:'booking', label:'Booking journey', states:[
      {id:'enquiry',label:'Booking enquiry',p:.5,answers:{booking_type:'enquiry',availability:'na'}},
      {id:'calendar_owner',label:'Calendar / owner-managed',p:.18,answers:{booking_type:'calendar',availability:'owner'}},
      {id:'calendar_team',label:'Calendar / team-managed',p:.12,answers:{booking_type:'calendar',availability:'team'}},
      {id:'platform_owner',label:'Platform / owner-managed',p:.12,answers:{booking_type:'platform',availability:'owner'}},
      {id:'platform_team',label:'Platform / team-managed',p:.08,answers:{booking_type:'platform',availability:'team'}}],
      questions:{
        booking_type:{text:'Is booking an enquiry, a live calendar, or a complete booking platform?', options:{enquiry:'Enquiry only',calendar:'Live calendar',platform:'Complete booking platform'}},
        availability:{text:'Who manages availability and time slots?',when:{booking_type:['calendar','platform']},options:{owner:'Business owner',team:'Team / multiple staff'}},
        cancellation:{text:'What is the cancellation policy?',when:{booking_type:['calendar','platform']},options:{}}}}
  ];
  const entropy = ps => -ps.reduce((sum,p) => sum + (p > 0 ? p * Math.log2(p) : 0), 0);
  function information(states, key) {
    const total = states.reduce((n,s) => n+s.p,0);
    if (!(total > 0) || states.some(s => !Number.isFinite(s.p) || s.p < 0 || typeof s.answers?.[key] !== 'string')) return null;
    const groups = new Map(), before = entropy(states.map(s => s.p/total));
    for (const s of states) {const answer=s.answers[key]; if (!groups.has(answer)) groups.set(answer,[]); groups.get(answer).push(s);}
    const probabilities = [...groups].map(([answer,rows]) => ({answer,p:rows.reduce((n,s)=>n+s.p,0)/total}));
    const expected = [...groups.values()].reduce((sum,rows) => {
      const mass=rows.reduce((n,s)=>n+s.p,0); return sum + mass/total * entropy(rows.map(s=>s.p/mass));
    },0);
    return {bits:Math.max(0,before-expected), before, expected, probabilities};
  }
  function context(state, model) {
    const reviewed = state.clarification?.reviewed || {}, conditions = {};
    for (const [key, decision] of Object.entries(reviewed)) if (decision.choice !== 'undecided' && model.states.some(s=>Object.hasOwn(s.answers,key))) conditions[key] = decision.choice;
    const orders = state.requirements.filter(r => r.key==='orders');
    if (!conditions.orders && orders.some(r => r.status==='Confirmed' && !r.excluded)) conditions.orders='checkout';
    const observed = new Set(state.requirements.filter(r=>r.quote&&r.status==='Confirmed'&&!r.excluded).map(r=>r.key));
    if(!conditions.payment&&observed.has('payment'))conditions.payment='gateway';
    // A historical answer on an inactive branch must not constrain another journey.
    for (const [key,spec] of Object.entries(model.questions)) if(spec.when && !observed.has(key) && !Object.entries(spec.when).every(([parent,choices])=>choices.includes(conditions[parent]))) delete conditions[key];
    const excluded = new Set(state.requirements.filter(r=>r.excluded && r.status==='Confirmed').map(r=>r.key));
    const valid = model.states.length && new Set(model.states.map(s=>s.id)).size===model.states.length &&
      model.states.every(s=>Number.isFinite(s.p)&&s.p>0) && Math.abs(model.states.reduce((n,s)=>n+s.p,0)-1)<1e-9;
    const states = valid ? model.states.filter(s => Object.keys(model.questions).every(k => !conditions[k] || s.answers[k]===conditions[k]) &&
      !(excluded.has('orders') && s.answers.orders==='checkout') && !(excluded.has('payment') && s.answers.payment==='gateway')) : [];
    return {conditions, excluded, states, valid:!!(valid && states.length)};
  }
  const active = (state, model) => state.requirements.some(r=>r.key===model.root&&!r.excluded&&r.status!=='Missing');
  const relevant = (spec, ctx) => !spec.when || Object.entries(spec.when).every(([k,choices])=>choices.includes(ctx.conditions[k]));
  function sync(state) {
    if (!state.analysis) return;
    state.clarification ||= {mode:'expert', responses:{}, reviewed:{}, deferred:[], override:''};
    const questions = new Map(state.analysis.questions.map(q=>[q.key,q]));
    const remove = new Set(), inactive = new Set();
    for (const model of models.filter(m=>active(state,m))) {
      const ctx=context(state,model);
      for (const [key,spec] of Object.entries(model.questions)) {
        const rows=state.requirements.filter(r=>r.key===key), retained=rows.some(r=>r.quote||r.answer_evidence?.length||r.acceptance||r.origin);
        // Enquiry does not resolve ownership. Keep this prompt (heuristic fallback)
        // until an actual recorded answer has its own status/planning review.
        const review=state.clarification.reviewed?.[key];
        const retainAvailability=key==='availability' && ctx.conditions.booking_type==='enquiry' && !rows.some(r=>
          r.answer_evidence?.length && (r.status==='Confirmed' || review?.choice!=='undecided' && review?.answer_id && review.answer_id===r.answer_evidence.at(-1).id));
        if (!relevant(spec,ctx) && spec.when && !retainAvailability) {
          if(rows.some(r=>r.quote))continue; // Observed source is independent of a hypothetical branch.
          inactive.add(key);
          if ((questions.get(key)?.priority||0)<98) questions.delete(key);
          if(!retained) remove.add(key);
          continue;
        }
        if (ctx.excluded.has(key) && !retainAvailability) continue;
        if (retainAvailability || relevant(spec,ctx) && !rows.some(r=>r.status==='Confirmed')) {
          if (!rows.length) state.requirements.push({id:'REQ-'+key,key,title:state.analysis.knowledge?.labels?.[key]||key.replaceAll('_',' '),
            detail:'To be confirmed',quote:'',evidence:[],status:'Missing',excluded:false});
          if (!questions.has(key)) questions.set(key,{key,question:spec.text,priority:state.analysis.knowledge?.impact?.[key]||65,reason:'Conditional scenario decision'});
        }
      }
    }
    state.requirements=state.requirements.filter(r=>!remove.has(r.key));
    state.analysis.questions=[...questions.values()];
    if (inactive.size) {
      state.analysis.graph.nodes=state.analysis.graph.nodes.filter(n=>!inactive.has(n.id));
      state.analysis.graph.edges=state.analysis.graph.edges.filter(e=>!inactive.has(e.source)&&!inactive.has(e.target));
    }
    // Newly relevant prompts are visible in the graph, never approved deliverables.
    for(const r of state.requirements) if(!inactive.has(r.key)) {
      const node=state.analysis.graph.nodes.find(n=>n.id===r.key);
      if(!node)state.analysis.graph.nodes.push({id:r.key,label:r.title,status:r.status,excluded:!!r.excluded});
      else if(!node.conflict){node.status=r.status;node.excluded=!!r.excluded;}
    }
    for(const model of models.filter(m=>active(state,m))) for(const [key,spec] of Object.entries(model.questions)) {
      if(!spec.when || !relevant(spec,context(state,model)) || !state.requirements.some(r=>r.key===key&&!r.excluded)) continue;
      const parent=Object.keys(spec.when)[0];
      if(state.requirements.some(r=>r.key===parent&&!r.excluded) && !state.analysis.graph.edges.some(e=>e.source===parent&&e.target===key)) state.analysis.graph.edges.push({source:parent,target:key});
    }
  }
  function plan(state, packs=models) {
    const config=state.clarification||{}, results=[], byKey=new Map();
    for(const model of packs.filter(m=>active(state,m))) {
      const ctx=context(state,model), sum=ctx.states.reduce((n,s)=>n+s.p,0);
      results.push({id:model.id,label:model.label,valid:ctx.valid,states:ctx.states.map(s=>({id:s.id,label:s.label,p:s.p/sum})),
        reason:ctx.valid?'Expert-set prior assumptions, conditioned on observed constraints and reviewed scenario decisions.':'Invalid priors or incompatible decisions: deterministic fallback.'});
      for(const [key,spec] of Object.entries(model.questions)) if(relevant(spec,ctx)&&!ctx.excluded.has(key)) byKey.set(key,{spec,ctx,model});
    }
    const questions=(state.analysis?.questions||[]).filter(q => !config.reviewed?.[q.key] || config.reviewed[q.key].choice==='undecided').map(q=>{
      const match=byKey.get(q.key), info=config.mode!=='deterministic'&&match?.ctx.valid?information(match.ctx.states,q.key):null;
      return {...q, information:info, spec:match?.spec, model:match?.model.id,
        deferred:(config.deferred||[]).includes(q.key), pinned:config.override===q.key,
        ranking:info?'Expected information gain from labelled expert assumptions':'Deterministic heuristic fallback; no probability estimate'};
    });
    questions.sort((a,b)=> Number(b.pinned)-Number(a.pinned) || Number(a.deferred)-Number(b.deferred) ||
      Number(b.priority>=98)-Number(a.priority>=98) || Number(!!b.information)-Number(!!a.information) ||
      (b.information?.bits||0)-(a.information?.bits||0) || b.priority-a.priority || a.key.localeCompare(b.key));
    return {questions,models:results};
  }
  return {models,entropy,information,context,sync,plan};
})();
