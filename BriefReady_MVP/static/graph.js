
'use strict';
// Deterministic SVG layout; animation and camera controls never change requirements.
function drawDependencyGraph(host, graph, requirements, onSelect) {
  const selected = host.dataset.selectedNode;
  host.replaceChildren();
  if (!graph?.nodes?.length) {
    host.textContent = 'Analyse a request to reveal its decision map.';
    onSelect(null);
    return;
  }
  const ns = 'http://www.w3.org/2000/svg';
  const make = (tag, attrs = {}) => {
    const node = document.createElementNS(ns, tag);
    for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
    return node;
  };
  const toolbar = document.createElement('div'); toolbar.className = 'graph-tools';
  const svg = make('svg', {viewBox: '0 0 1000 650', role: 'group', tabindex: 0, 'aria-label': 'Interactive requirement dependency network'});
  const defs = make('defs'), marker = make('marker', {id:'graph-arrow',viewBox:'0 0 10 10',refX:8,refY:5,markerWidth:5,markerHeight:5,orient:'auto'});
  marker.append(make('path',{d:'M 0 1 L 9 5 L 0 9 z',fill:'var(--edge)'}));defs.append(marker);svg.append(defs);
  const viewport = make('g');svg.append(viewport);
  const positions = new Map(), elements = new Map(), edges = [];
  let scale = 1, tx = 0, ty = 0, drag = null, dragged = false;
  const camera = () => viewport.setAttribute('transform', `translate(${tx},${ty}) scale(${scale})`);
  const button = (symbol, label, action) => {
    const b = document.createElement('button');b.type='button';b.className='ghost';b.textContent=symbol;
    b.setAttribute('aria-label',label);b.title=label;b.onclick=action;toolbar.append(b);return b;
  };
  button('+','Zoom in',()=>{scale=Math.min(3,scale*1.2);camera();});
  button('−','Zoom out',()=>{scale=Math.max(.4,scale/1.2);camera();});
  const reset = () => {scale=1;tx=0;ty=0;camera();};
  button('⌖','Reset view',reset);
  const clear = button('×','Clear selection',()=>highlight(null));clear.disabled=true;
  const count = document.createElement('span');count.className='graph-count';count.textContent=graph.nodes.length+' items · '+graph.edges.length+' connections';toolbar.append(count);
  const filter = document.createElement('select');filter.setAttribute('aria-label','Filter graph status');
  for (const name of ['All','Confirmed','Unclear','Missing','Excluded']) {const option=document.createElement('option');option.textContent=name;filter.append(option);}
  toolbar.append(filter);const canvas=document.createElement('div');canvas.className='graph-viewport';canvas.append(svg);host.append(toolbar,canvas);
  const shortcuts=document.createElement('p');shortcuts.className='graph-shortcuts';shortcuts.textContent='Drag to arrange · Scroll to zoom · Arrow keys to pan · Esc to clear';host.append(shortcuts);

  const incoming=new Map(graph.nodes.map(n=>[n.id,0])),levels=new Map();
  for(const edge of graph.edges) if(incoming.has(edge.target)) incoming.set(edge.target,incoming.get(edge.target)+1);
  const queue=[...incoming].filter(([,n])=>n===0).map(([id])=>id);queue.forEach(id=>levels.set(id,0));
  while(queue.length){const id=queue.shift();for(const edge of graph.edges.filter(e=>e.source===id)){
    levels.set(edge.target,Math.max(levels.get(edge.target)||0,(levels.get(id)||0)+1));
    incoming.set(edge.target,incoming.get(edge.target)-1);if(incoming.get(edge.target)===0)queue.push(edge.target);
  }}
  const columns=new Map();
  graph.nodes.forEach(node=>{const level=levels.get(node.id)||0;if(!columns.has(level))columns.set(level,[]);columns.get(level).push(node);});
  const depth=Math.max(0,...columns.keys()),height=Math.max(650,Math.max(...[...columns.values()].map(v=>v.length))*94+100);
  svg.setAttribute('viewBox',`0 0 1000 ${height}`);
  for(const [level,column] of columns){
    const x=depth?170+660*level/depth:500;
    const label=make('text',{x,y:36,'text-anchor':'middle',class:'graph-column-label'});
    label.textContent=level===0?'REQUIREMENTS':level===depth?'DECISIONS':'DEPENDENCIES';viewport.append(label);
    column.forEach((node,i)=>positions.set(node.id,{x,y:92+i*(height-140)/Math.max(1,column.length-1)}));
  }
  for(const edge of graph.edges){
    const path=make('path',{class:'graph-edge',pathLength:1,'marker-end':'url(#graph-arrow)'});
    viewport.append(path);edges.push({edge,path});
  }
  function highlight(id){
    const neighbors=new Set(id?[id]:[]);
    graph.edges.forEach(e=>{if(e.source===id||e.target===id){neighbors.add(e.source);neighbors.add(e.target);}});
    elements.forEach(({group},key)=>{group.classList.toggle('selected',key===id);group.classList.toggle('dimmed',!!id&&!neighbors.has(key));group.setAttribute('aria-pressed',String(key===id));});
    edges.forEach(({edge,path})=>{const connected=edge.source===id||edge.target===id;path.classList.toggle('highlight',!!id&&connected);path.classList.toggle('dimmed',!!id&&!connected);});
    clear.disabled=!id;
    if(id)host.dataset.selectedNode=id;else delete host.dataset.selectedNode;
    onSelect(id);
  }
  graph.nodes.forEach((node,index)=>{
    const row=node.conflict?node:requirements.find(r=>r.key===node.id)||node;
    const state=row.excluded?'Excluded':row.status;
    const group=make('g',{class:'graph-node '+state,tabindex:0,role:'button','aria-label':node.label+': '+state,'aria-pressed':'false','data-node':node.id});
    const surface=make('g',{class:'node-surface',style:`--node-delay:${Math.min(index*28,350)}ms`});
    surface.append(make('rect',{x:-88,y:-33,width:176,height:66,rx:9}));
    const title=make('title');title.textContent=node.label+': '+state;group.append(title);
    const words=node.label.split(' ');let first='',second='';
    for(const word of words){if((first+' '+word).length<=21&&!second)first=(first+' '+word).trim();else second=(second+' '+word).trim();}
    const text=make('text',{'text-anchor':'middle',y:second?-12:-5});text.textContent=first;surface.append(text);
    if(second){const line=make('text',{'text-anchor':'middle',y:4});line.textContent=second;surface.append(line);}
    surface.append(make('circle',{cx:-56,cy:20,r:2.5,class:'node-dot'}));
    const status=make('text',{x:-48,y:23,class:'node-status'});status.textContent=state;surface.append(status);
    group.append(surface);
    group.onclick=()=>{if(!dragged)highlight(node.id);};
    group.onkeydown=event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();event.stopPropagation();highlight(node.id);}};
    group.onpointerdown=event=>{event.stopPropagation();dragged=false;drag={id:node.id,x:event.clientX,y:event.clientY};svg.setPointerCapture(event.pointerId);};
    viewport.append(group);elements.set(node.id,{group,row});
  });
  function position(){
    elements.forEach(({group},id)=>{const p=positions.get(id);group.setAttribute('transform',`translate(${p.x},${p.y})`);});
    edges.forEach(({edge,path})=>{
      const a=positions.get(edge.source),b=positions.get(edge.target);if(!a||!b)return;
      const sign=b.x>=a.x?1:-1,start=a.x+88*sign,end=b.x-94*sign,bend=Math.max(50,Math.abs(end-start)*.45);
      path.setAttribute('d',`M ${start} ${a.y} C ${start+bend*sign} ${a.y}, ${end-bend*sign} ${b.y}, ${end} ${b.y}`);
    });
  }
  filter.onchange=()=>{
    const visible=id=>{const r=elements.get(id)?.row;return filter.value==='All'||(filter.value==='Excluded'?r?.excluded:!r?.excluded&&r?.status===filter.value);};
    elements.forEach(({group},id)=>group.style.display=visible(id)?'':'none');
    edges.forEach(({edge,path})=>path.style.display=visible(edge.source)&&visible(edge.target)?'':'none');
  };
  svg.onpointerdown=event=>{dragged=false;drag={x:event.clientX,y:event.clientY};svg.setPointerCapture(event.pointerId);};
  svg.onpointermove=event=>{
    if(!drag)return;
    const factor=1000/svg.getBoundingClientRect().width,dx=(event.clientX-drag.x)*factor,dy=(event.clientY-drag.y)*factor;
    if(Math.abs(dx)+Math.abs(dy)>2)dragged=true;
    if(drag.id){const p=positions.get(drag.id);p.x+=dx/scale;p.y+=dy/scale;position();}else{tx+=dx;ty+=dy;camera();}
    drag.x=event.clientX;drag.y=event.clientY;
  };
  svg.onpointerup=()=>{if(drag?.id&&!dragged)highlight(drag.id);drag=null;};
  svg.onpointercancel=()=>{drag=null;};
  svg.onwheel=event=>{event.preventDefault();scale=Math.max(.4,Math.min(3,scale*(event.deltaY<0?1.1:.9)));camera();};
  svg.onkeydown=event=>{
    if(event.key==='Escape'){event.preventDefault();highlight(null);}
    else if(event.key==='Home'){event.preventDefault();reset();}
    else if(['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(event.key)){
      event.preventDefault();tx+=event.key==='ArrowLeft'?35:event.key==='ArrowRight'?-35:0;ty+=event.key==='ArrowUp'?35:event.key==='ArrowDown'?-35:0;camera();
    }
  };
  position();camera();if(selected&&elements.has(selected))highlight(selected);else highlight(null);
}
