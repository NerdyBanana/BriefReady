'use strict';
// UI-only guidance. Progress never enters the guest workspace or event chain.
(() => {
  const KEY='briefready-judge-walkthrough-v1';
  const REQUEST="Hi, I run a small clothing boutique in Bengaluru and want a modern website for it. I'm thinking about five pages: Home, Shop, About, Lookbook and Contact. The Shop page should have a product catalogue so customers can see our dresses, kurtas and accessories with photos and prices. I want a contact form so people can send enquiries, and the site must look good on mobile phones because most of our customers find us on Instagram. I'd also like customers to be able to get the clothes easily without visiting the shop. Make it feel premium, like the big fashion brands. My budget is around 30,000 rupees and I need it quickly, ideally before the festive season. I don't need a blog.";
  const CHANGE="Thanks, the draft looks good! Can you also add customer login so people can save favourites, a shopping cart with card payments, and change the main colour to deep green? We also need three more pages for press and events.";
  const $=id=>document.getElementById(id);
  const fresh=()=>({schema:1,active:false,visible:false,expanded:false,current:0,completed:[],workspaceId:null,why:false,answer:false,tabs:[],verified:false,copied:false});
  let progress=fresh(),storageNotice='',intent={},stagedChange=false;
  try {
    const saved=JSON.parse(localStorage.getItem(KEY));
    if(saved?.schema===1 && ['active','visible','expanded','why','answer','verified','copied'].every(k=>typeof saved[k]==='boolean') &&
      Number.isInteger(saved.current)&&saved.current>=0&&saved.current<7 && Array.isArray(saved.completed)&&saved.completed.every(n=>Number.isInteger(n)&&n>=0&&n<7) &&
      Array.isArray(saved.tabs)&&saved.tabs.every(k=>['approved','pending','history'].includes(k)) && (saved.workspaceId===null||typeof saved.workspaceId==='string'))progress=saved;
  } catch {storageNotice='Walkthrough progress could not be restored; you can still use every step.';}
  if(progress.workspaceId && progress.workspaceId!==s.identity?.workspace_id)progress={...fresh(),active:progress.active,visible:progress.visible};
  function persist() {
    try {localStorage.setItem(KEY,JSON.stringify(progress));}
    catch {storageNotice='Walkthrough progress cannot be saved in this browser; workspace controls still work.';}
  }
  const guided=()=>progress.active&&s.analysisSource===REQUEST;
  const steps=[
    ['Analyse','Click Analyse request and inspect Confirmed, Unclear and Missing items with their source quotes.','analysis','#analyze'],
    ['Inspect evidence','Open a source quote or select a graph node to inspect the evidence behind it.','analysis','#requirements .req summary'],
    ['Questions','Open why this question is next, record an answer, and notice Defer plus the labelled prior assumptions.','clarify','#questions .question-context summary'],
    ['Baseline','Review the brief and terms, tick the agreement box, then explicitly save baseline V1.0.','brief','#reviewed'],
    ['ScopeGuard','Load the example change request, compare it, then review each suggested classification. The app suggests cautiously. You decide: for this example, review login, cart and card payments and the three extra pages as Scope expansion, and the colour change as Included revision. Then continue to ScopePrice.','scope','#loadExampleChange'],
    ['ScopePrice','Review each line and amount, calculate from your rates, then explicitly record a demonstration approval for V1.1.','price','#calculate'],
    ['History','Verify the chain, copy its head outside this browser, and open all three Drift tabs.','history','#verifyChain']
  ];
  const panel=el('aside',undefined,'panel judge-guide');panel.id='judgeWalkthrough';panel.hidden=true;panel.setAttribute('aria-labelledby','judgeGuideTitle');
  const header=el('div',undefined,'judge-guide-header'),title=el('h2','Guided walkthrough');title.id='judgeGuideTitle';
  const status=el('p',undefined,'hint');status.id='judgeGuideProgress';status.setAttribute('role','status');status.setAttribute('aria-live','polite');
  const controls=el('div',undefined,'actions');
  const expand=el('button','Show all steps','ghost');expand.id='expandWalkthrough';expand.setAttribute('aria-controls','judgeGuideSteps');
  const restart=el('button','Restart walkthrough','ghost');restart.id='restartWalkthrough';
  const hide=el('button','Hide','ghost');hide.id='hideWalkthrough';
  controls.append(expand,restart,hide);header.append(title,status,controls);
  const hint=el('p',undefined,'hint');hint.id='judgeGuideHint';hint.setAttribute('role','status');
  const currentPreview=el('div',undefined,'judge-current');currentPreview.id='judgeGuideCurrent';
  const list=el('ol',undefined,'judge-steps');list.id='judgeGuideSteps';
  panel.append(header,hint,currentPreview,list);$('workspaceChrome').after(panel);
  const show=el('button','Show walkthrough','text-button');show.id='showWalkthrough';show.hidden=true;$('helpOpen').before(show);
  function focusTarget(selector) {
    const node=document.querySelector(selector);if(!node)return;
    if(!node.matches('button,input,textarea,select,summary,a,[tabindex]'))node.tabIndex=-1;
    node.focus({preventScroll:true});
    node.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.dataset.motion!=='on'?'auto':'smooth'});
  }
  function prerequisite(index) {
    if(index>0&&!s.analysis)return 'Analyse the request first; this step will be ready afterwards.';
    if(index>=4&&!current())return 'Save a baseline first in Brief; navigation never saves or approves it.';
    if(index===5&&stagedChange)return 'Compare the loaded example change first; it is only an unsaved text draft.';
    if(index===5&&!s.changes.length)return 'Compare a change request first in ScopeGuard; then review its classifications.';
    return '';
  }
  function visit(index) {
    progress.current=index;persist();go(steps[index][2]);draw();
    const selector=document.querySelector(steps[index][3])?steps[index][3]:index===1?'#requirements':index===2?'#questions':'#'+steps[index][2];
    focusTarget(selector);
  }
  function card(index,preview=false) {
    const node=el(preview?'div':'li',undefined,'judge-step');node.dataset.step=String(index);
    if(progress.current===index)node.setAttribute('aria-current','step');
    const done=progress.completed.includes(index),badge=el('span',done?'✓ Completed':progress.current===index?'→ Current step':'○ To review','judge-step-state');
    const heading=el('h3',(index+1)+'. '+steps[index][0]);
    const button=el('button','Take me there','ghost');button.setAttribute('aria-label','Take me there: '+steps[index][0]);button.onclick=()=>visit(index);
    node.append(badge,heading,el('p',steps[index][1]),button);return node;
  }
  function draw() {
    panel.hidden=!progress.active||!progress.visible;show.hidden=!progress.active||progress.visible;
    status.textContent='Step '+(progress.current+1)+' of 7 · '+progress.completed.length+' completed';
    expand.textContent=progress.expanded?'Show current step only':'Show all steps';expand.setAttribute('aria-expanded',String(progress.expanded));
    list.hidden=!progress.expanded;currentPreview.hidden=progress.expanded;
    list.replaceChildren(...steps.map((_,i)=>card(i)));currentPreview.replaceChildren(card(progress.current,true));
    hint.textContent=[prerequisite(progress.current),storageNotice].filter(Boolean).join(' ');hint.hidden=!hint.textContent;
  }
  function complete(index) {
    if(!progress.active||progress.completed.includes(index))return;
    progress.completed.push(index);progress.completed.sort();
    const next=steps.findIndex((_,i)=>!progress.completed.includes(i));progress.current=next<0?6:next;
    progress.workspaceId=s.identity?.workspace_id||progress.workspaceId;persist();draw();
  }
  function finishHistory() {
    if(progress.verified&&progress.copied&&progress.tabs.length===3)complete(6);
  }
  function observe() {
    if(!guided())return;
    if(intent.analysis!==undefined&&s.analysis!==intent.analysis){complete(0);delete intent.analysis;}
    if(intent.answer && s.requirements.some(r=>r.answer_evidence?.some(a=>!intent.answer.has(a.id)))){progress.answer=true;delete intent.answer;persist();}
    if(progress.why&&progress.answer)complete(2);
    if(intent.baseline!==undefined&&s.versions.length>intent.baseline){complete(3);delete intent.baseline;}
    if(intent.reviewChanges&&s.comparedSource===CHANGE&&s.changes.length&&s.changes.every(r=>!tentative.has(r.classification))){complete(4);delete intent.reviewChanges;}
    if(intent.approval!==undefined&&s.versions.length>intent.approval){complete(5);delete intent.approval;}
  }
  expand.onclick=()=>{progress.expanded=!progress.expanded;persist();draw();};
  restart.onclick=()=>{progress={...fresh(),active:true,visible:true,workspaceId:s.identity?.workspace_id||null};intent={};persist();draw();focusTarget('#expandWalkthrough');};
  hide.onclick=()=>{progress.visible=false;persist();draw();focusTarget('#showWalkthrough');};
  show.onclick=()=>{progress.visible=true;persist();draw();focusTarget('#expandWalkthrough');};
  $('guidedStart').onclick=event=>{
    event.preventDefault();if(!editable())return;
    if((s.request||s.versions.length)&&!confirm('Load the guided example in place of this working draft? Export existing work first if needed. Nothing is analysed or approved until you click its action.'))return;
    // An explicit load changes only the in-memory draft. No save/API/approval.
    s=init();s.project='Boutique Website';s.request=REQUEST;s.useAI=false;hydrate();resetReview();stagedChange=false;
    progress={...fresh(),active:true,visible:true};intent={};persist();go('analysis');draw();focusTarget('#project');
  };
  $('originalSample').onclick=event=>{event.preventDefault();$('demo').click();};
  const originalSample=$('demo').onclick;
  $('demo').onclick=function(event){
    const before=s;originalSample.call(this,event);
    if(s!==before&&progress.active){progress.active=false;persist();draw();}
  };
  const loadChange=el('button','Load example change request','ghost');loadChange.id='loadExampleChange';$('change').before(loadChange);
  loadChange.onclick=()=>{
    if(!editable())return;
    // Stage form text only. The explicit Compare click below uses the existing
    // input/save boundary, preserving stale-write and chain rules unchanged.
    $('change').value=CHANGE;stagedChange=true;
    if(progress.active){progress.current=4;persist();draw();}
    focusTarget('#change');
  };
  $('change').addEventListener('input',()=>{stagedChange=false;});
  document.addEventListener('click',event=>{
    const button=event.target.closest('button,a');if(!button)return;
    if(['compare','calculate','approveChange'].includes(button.id)&&stagedChange){$('change').dispatchEvent(new Event('input',{bubbles:true}));stagedChange=false;}
    if(!progress.active)return;
    if(button.id==='analyze'&&s.request===REQUEST)intent.analysis=s.analysis;
    if(button.id==='apply'||button.textContent==='Record scenario answer')intent.answer=new Set(s.requirements.flatMap(r=>(r.answer_evidence||[]).map(a=>a.id)));
    if(button.id==='baseline')intent.baseline=s.versions.length;
    if(button.id==='approveChange')intent.approval=s.versions.length;
  },true);
  document.addEventListener('change',event=>{
    if(progress.active&&event.target.matches('#changes select'))intent.reviewChanges=true;
  },true);
  document.addEventListener('toggle',event=>{
    if(!guided()||!event.target.open)return;
    if(event.target.matches('#requirements details'))complete(1);
    if(event.target.matches('#questions .question-context')){progress.why=true;persist();if(progress.answer)complete(2);}
  },true);
  function graphInspection(event) {
    if(guided()&&event.target.closest('#graph [data-node]')?.getAttribute('aria-pressed')==='true')complete(1);
  }
  document.addEventListener('click',graphInspection);
  document.addEventListener('keyup',event=>{if([' ','Enter','Spacebar'].includes(event.key))graphInspection(event);});
  function recordTab() {
    if(!guided())return;
    const key=document.querySelector('.drift-tabs [aria-selected=true]')?.dataset.driftView;
    if(key&&!progress.tabs.includes(key)){progress.tabs.push(key);persist();finishHistory();draw();}
  }
  document.addEventListener('click',event=>{
    if(event.target.closest('.drift-tabs [role=tab]'))recordTab();
    if(guided()&&event.target.closest('#verifyChain')&&$('verificationResult').textContent.startsWith('PASS')){progress.verified=true;persist();finishHistory();draw();}
  });
  document.addEventListener('keydown',event=>{if(event.target.closest('.drift-tabs [role=tab]')&&['ArrowLeft','ArrowRight','Home','End'].includes(event.key))recordTab();});
  const copyHead=$('copyHead').onclick;
  $('copyHead').onclick=async function(event){
    await copyHead.call(this,event);
    if(guided()&&$('error').textContent==='Copied to clipboard.'){progress.copied=true;persist();finishHistory();draw();}
  };
  function explainAfter(id,text) {const p=el('p',text,'hint action-explainer');p.dataset.explains=id;$(id).after(p);}
  explainAfter('request',"Paste the client's message here (up to 10,000 characters). File upload is not supported.");
  explainAfter('change',"Paste the client's message here (up to 10,000 characters). File upload is not supported.");
  explainAfter('analyze','Builds a draft from this message; it does not record agreement.');
  explainAfter('apply','Answers never change approved scope or price; review them separately.');
  explainAfter('baseline','Records your reviewed agreement; unanswered decisions remain pending.');
  explainAfter('compare','Suggests differences from the baseline; nothing is approved.');
  explainAfter('changes',"An extra generic 'Additional request' row can appear for wording the rules do not recognise. Review it or leave it Unclear; Unclear items are never charged.");
  explainAfter('calculate','Estimates come from your rates, never AI; calculation does not approve work.');
  explainAfter('approveChange','Records an explicit agreement; no payment is collected.');
  explainAfter('verifyChain','Hashing shows local consistency only, not who agreed.');
  explainAfter('loadExampleChange','Loads an unsaved draft only; click Analyse changes to compare it.');
  function emptyStates() {
    if(!s.analysis?.interpretations?.length){
      const empty=$('interpretations').querySelector('p.hint');
      if(empty)empty.textContent=s.analysis?'This request has no catalogue or booking scenario model. Continue with its evidence and questions, or try a product catalogue or booking request.':'Analyse a request first to compare catalogue or booking possibilities; other projects use their evidence and questions.';
    }
    if(!s.analysis?.graph?.edges?.length){
      const empty=$('dependencyList').querySelector('p.hint');
      if(empty)empty.textContent=s.analysis?'No dependency connections were found for this request. Review the source evidence, or add detail and analyse again.':'No dependency connections to display yet. Analyse a request, then select a graph node or read its connections.';
    }
    if(!s.versions.length){const empty=$('versions').querySelector('p.hint');if(empty)empty.textContent='No approved versions yet. Review the Brief, record agreement and click Save approved baseline.';}
    if(!s.changes.length){const empty=$('driftPanelPending').querySelector('p.hint');if(empty)empty.textContent='No pending change request. Load the example change request in ScopeGuard, then click Analyse changes after saving a baseline.';}
  }
  const render=window.render;
  window.render=function(){render();emptyStates();observe();draw();};
  const interpretations=window.renderInterpretations;
  window.renderInterpretations=function(){interpretations();emptyStates();};
  emptyStates();draw();
})();
