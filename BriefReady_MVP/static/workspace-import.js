'use strict';
window.WorkspaceImport = (() => {
  const LIMIT = 10 * 1024 * 1024;
  // Scan before JSON.parse: duplicate keys, overflow and ambiguous object keys must not be normalised away.
  function parse(text) {
    let i=0;
    const white=()=>{while(/[\x20\t\r\n]/.test(text[i]||'!'))i++;};
    function string() {
      const start=i++; while(i<text.length){const c=text[i++];if(c==='"')return JSON.parse(text.slice(start,i));if(c==='\\')i++;}
      throw Error('Unterminated JSON string');
    }
    function value(depth=0) {
      if(depth>80)throw Error('JSON nesting exceeds 80 levels'); white();
      if(text[i]==='"'){string();return;}
      if(text[i]==='{') {
        i++;white();const keys=new Set();if(text[i]==='}'){i++;return;}
        while(true){white();if(text[i]!=='"')throw Error('Invalid object key');const key=string();
          if(keys.has(key)||['__proto__','constructor','prototype'].includes(key))throw Error('Duplicate or unsafe field: '+key);
          keys.add(key);white();if(text[i++]!==':')throw Error('Expected colon');value(depth+1);white();
          const end=text[i++];if(end==='}')return;if(end!==',')throw Error('Invalid object separator');}
      }
      if(text[i]==='['){i++;white();if(text[i]===']'){i++;return;}while(true){value(depth+1);white();const end=text[i++];if(end===']')return;if(end!==',')throw Error('Invalid array separator');}}
      const match=/^(?:true|false|null|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?)/.exec(text.slice(i));
      if(!match)throw Error('Invalid JSON value');
      if(!['true','false','null'].includes(match[0])&&!Number.isFinite(Number(match[0])))throw Error('Non-finite JSON number');
      i+=match[0].length;
    }
    value();white();if(i!==text.length)throw Error('Trailing JSON content');return JSON.parse(text);
  }
  const str=v=>typeof v==='string', num=v=>typeof v==='number'&&Number.isFinite(v), bool=v=>typeof v==='boolean';
  const amount=v=>(str(v)&&v.trim()!==''||num(v))&&Number.isFinite(Number(v))&&Number(v)>=0;
  const object=fields=>({fields}), array=item=>({array:item}), map=item=>({map:item}), nullable=item=>({nullable:item});
  const strings=array(str), answer=object({id:str,rid:str,text:str,time:str});
  const knowledge=object({version:str,dependencies:map(array(v=>Array.isArray(v)&&v.length===2&&v.every(str))),labels:map(str),impact:map(num),clarifications:map(str)});
  const rowFields={id:str,rid:str,key:str,title:str,detail:str,status:str,excluded:bool,quote:str,evidence:strings,
    spans:array(object({start:num,end:num,quote:str})),answer_evidence:array(answer),origin:str,acceptance:str,source_id:str,quantity:nullable(num)};
  const row=object(rowFields), ai=nullable(object({status:str,model:str,accepted_requirements:num,http_status:num}));
  const change=object({...rowFields,baseline_evidence:strings,classification:str,suggested_classification:str,reason:str,operation:str,match_method:str,
    quantity_delta:nullable(object({before:num,after:num,change:num,unit:str,basis:str})),
    match_candidates:array(object({key:str,title:str,detail:str,excluded:bool,evidence:strings,shared_terms:strings,reason:str})),
    selected:bool,amount:nullable(amount),priceMode:str,hours:num,reviewReason:str,original_key:str});
  const quote=nullable(object({base:amount,additional:amount,discount:amount,proposed:amount,
    charges:array(object({id:str,key:str,amount:amount,mode:str,hours:amount,rate:nullable(amount),covers:strings}))}));
  const terms=object({allowance:num,revisionRate:num,hourlyRate:num});
  const version=object({version:str,time:str,price:num,requirements:array(row),request:str,change:str,originalRequest:str,changes:array(change),
    quote,approvalNote:str,unresolved:strings,terms,knowledge});
  const analysis=nullable(object({mode:str,ai,requirements:array(row),questions:array(object({key:str,question:str,priority:num,reason:str})),
    graph:object({nodes:array(object({id:str,label:str,status:str,excluded:bool,conflict:bool})),edges:array(object({source:str,target:str}))}),
    interpretations:array(object({name:str,detail:str,features:strings,decisions:strings})),knowledge}));
  const fields={project:str,request:str,analysis,analysisSource:str,answers:map(str),requirements:array(row),versions:array(version),change:str,comparedSource:str,changes:array(change),
    base:num,allowance:num,revisionRate:num,revisionUsed:num,discount:num,quote,quoteSource:str,rates:map(num),mode:str,ai,interpretation:nullable(num),hourlyRate:num,useAI:bool,
    decisions:array(object({time:str,version:str,text:str,reason:str,changes:array(change),quote})),approvalNote:str,rejectionReason:str,
    identity:object({schema:num,workspace_id:str,keys:map(str)}),sources:array(object({id:str,text:str,role:str,time:str})),
    clarification:object({mode:str,responses:map(object({choice:str,answer_id:str,text:str})),reviewed:map(object({choice:str,answer_id:str,time:str})),deferred:strings,override:str})};
  function check(v,s,path) {
    if(typeof s==='function'){if(!s(v))throw Error('Invalid field '+path);return;}
    if(s.nullable){if(v!==null)check(v,s.nullable,path);return;}
    if(s.array){if(!Array.isArray(v))throw Error('Expected array '+path);v.forEach((x,i)=>check(x,s.array,path+'['+i+']'));return;}
    if(v===null||typeof v!=='object'||Array.isArray(v))throw Error('Expected object '+path);
    for(const [k,x]of Object.entries(v)) {
      const spec=s.map||(Object.hasOwn(s.fields,k)?s.fields[k]:null);if(!spec)throw Error('Extra field '+path+'.'+k);check(x,spec,path+'.'+k);
    }
  }
  function validate(state, restore) {
    const {integrity,...workspace}=state;check(workspace,object(fields),'workspace');
    if(integrity) {
      check(integrity,object({schema:num,workspace_id:str,head:str,events:array(v=>v&&typeof v==='object')}),'integrity');
      // The chain verifier owns event schemas; also reject unexpected/non-finite historic workspace fields.
      for(const event of integrity.events)for(const [key,encoded]of Object.entries(event.payload.patch)) {
        if(!Object.hasOwn(fields,key))throw Error('Extra historical field '+key);
        if(encoded!==null)check(parse(encoded),fields[key],'patch.'+key);
      }
    }
    const normal=restore(JSON.stringify(state));
    if(JSON.stringify(normal.quote)!==JSON.stringify(state.quote??null))throw Error('Unsupported legacy quotation; read-only inspection only');
    return normal;
  }
  function inspect(text, checkpoint, restore) {
    let data, verification;
    try {
      if(new TextEncoder().encode(text).length>LIMIT)throw Error('File exceeds 10 MiB limit');
      data=parse(text);
      if(data===null||typeof data!=='object'||Array.isArray(data))throw Error('Expected a workspace object');
      // Verify unmodified input before any migration, normalisation or application.
      verification=EvidenceChain.verify(data,checkpoint);
      if(Object.hasOwn(data,'integrity')&&!verification.ok)return {data,verification,loadable:false};
      const normal=validate(data,restore);
      if(!Object.hasOwn(data,'integrity')) {
        if(checkpoint.trim())throw Error('An unchained legacy export cannot match a remembered head');
        const prior=JSON.parse(JSON.stringify(normal));
        Clarifier.sync(normal);Round3.identify(normal);EvidenceChain.append(normal,prior,'legacy.imported');
        const migrated=EvidenceChain.verify(normal);if(!migrated.ok)throw Error(migrated.reason);
        return {data,candidate:normal,legacy:true,loadable:true,verification:{ok:false,reason:'Unverified legacy export. Prepared existing v1 migration; earlier history is not authenticated.'}};
      }
      // Modern state is retained verbatim; never apply restore() defaults to a verified chain.
      return {data,candidate:data,verification,loadable:true};
    } catch(e){return {data,verification:{ok:false,reason:'Invalid payload: '+e.message},loadable:false};}
  }
  return {LIMIT,parse,validate,inspect};
})();
