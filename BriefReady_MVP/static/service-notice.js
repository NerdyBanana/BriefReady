'use strict';
// Presentation only: delegate requests unchanged; do not affect retries, prices or approvals.
(() => {
  const original=window.fetch.bind(window), started=new Set(), waiting=new Set();
  const notice=document.getElementById('serviceNotice');
  window.noticeFirstServiceCall=async function(kind,operation) {
    if(started.has(kind))return operation();
    started.add(kind);
    const timer=setTimeout(()=>{waiting.add(kind);notice.hidden=false;notice.textContent='Service may be waking up. This first request is taking longer than usual; please wait.';},5000);
    try{return await operation();}
    finally {clearTimeout(timer);waiting.delete(kind);notice.hidden=!waiting.size;if(!waiting.size)notice.textContent='';}
  };
  window.fetch=function(...args) {
    let health=false;
    try {const url=new URL(args[0] instanceof Request?args[0].url:args[0],location.href);health=url.origin===location.origin&&url.pathname==='/health';}catch {}
    return health?window.noticeFirstServiceCall('health',()=>original(...args)):original(...args);
  };
})();
