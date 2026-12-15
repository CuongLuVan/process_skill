/* Offline design model editor. No external libraries or network calls. */
(function () {
  'use strict';
  const empty = () => ({schema_version:1,is_template:true,project_id:'',stage:'architecture',version:1,title:'Mẫu thiết kế — chưa có dữ liệu dự án',baselines:[],sections:[],issues:[],diagrams:[{id:'view-1',title:'Sơ đồ chưa điền',kind:'context',nodes:[],edges:[]}]});
  function validate(m) {
    const fail = s => { throw new Error(s); };
    const str = (s,n) => { if(typeof s!=='string'||s.length>50000) fail(n+' phải là chuỗi ≤ 50000 ký tự'); };
    const refs = a => {if(!Array.isArray(a)||a.some(x=>typeof x!=='string')) fail('refs phải là mảng chuỗi');};
    const id = s => {if(typeof s!=='string'||!/^[A-Za-z0-9_-]{1,100}$/.test(s)) fail('ID chỉ gồm chữ, số, _ và -');};
    if(!m||m.schema_version!==1) fail('schema_version phải là 1');
    if(!['architecture','detail-design'].includes(m.stage)) fail('stage không hợp lệ');
    if(!Number.isInteger(m.version)||m.version<1) fail('version phải là số nguyên dương');
    if(typeof m.is_template!=='boolean') fail('is_template phải là boolean');
    str(m.title,'title');str(m.project_id,'project_id');
    for(const key of ['baselines','sections','issues','diagrams']) if(!Array.isArray(m[key])||m[key].length>1000) fail(key+' phải là mảng ≤ 1000 mục');
    for(const b of m.baselines){for(const k of ['stage','version','manifest_path','manifest_sha256','approval_id']) str(b[k],k);}
    if(new Set(m.baselines.map(b=>b.stage)).size!==m.baselines.length)fail('Baseline stage trùng');
    for(const s of m.sections){id(s.id);str(s.title,'title');str(s.body,'body');refs(s.refs);}
    for(const issue of m.issues){id(issue.id);for(const k of ['severity','status','evidence','recommendation'])str(issue[k],k);if(typeof issue.blocks_next!=='boolean')fail('blocks_next phải là boolean');refs(issue.refs);}
    const unique = (a,key) => {const ids=a.map(x=>x.id);if(new Set(ids).size!==ids.length)fail('ID trùng trong '+key);};
    unique(m.sections,'sections');unique(m.issues,'issues');unique(m.diagrams,'diagrams');
    for(const d of m.diagrams){
      id(d.id);str(d.title,'diagram title');str(d.kind,'kind');
      if(!Array.isArray(d.nodes)||!Array.isArray(d.edges)||d.nodes.length>500||d.edges.length>2000)fail('Sơ đồ quá lớn hoặc thiếu nodes/edges');
      unique(d.nodes,'nodes');unique(d.edges,'edges');
      const ids=new Set(d.nodes.map(n=>n.id));
      for(const n of d.nodes){id(n.id);str(n.label,'label');str(n.kind,'kind');str(n.description,'description');refs(n.refs);if(!Number.isFinite(n.x)||!Number.isFinite(n.y)||Math.abs(n.x)>100000||Math.abs(n.y)>100000)fail('Tọa độ không hợp lệ');}
      for(const e of d.edges){id(e.id);str(e.label,'label');refs(e.refs);if(!ids.has(e.from)||!ids.has(e.to))fail('Cạnh tham chiếu node không tồn tại');}
    }
    return m;
  }
  const cell = s => String(s).replace(/\|/g,'\\|').replace(/[\r\n]+/g,' ');
  function markdown(m){
    validate(m);
    let out=`# ${cell(m.title)}\n\nDRAFT — chưa phải bằng chứng phê duyệt.\n\nProject: ${cell(m.project_id)} · Stage: ${m.stage} · Version: ${m.version}\n\n## Baselines\n\n`;
    for(const b of m.baselines)out+=`- ${cell(b.stage)} ${cell(b.version)}; manifest: ${cell(b.manifest_path)}; SHA-256: ${cell(b.manifest_sha256)}; approval: ${cell(b.approval_id)}\n`;
    for(const s of m.sections)out+=`\n## ${cell(s.title)}\n\n${s.body}\n\nRefs: ${s.refs.map(cell).join(', ')}\n`;
    out+='\n## Vấn đề / khuyến nghị\n\n';
    for(const i of m.issues)out+=`### ${i.id} · ${cell(i.severity)} · ${cell(i.status)}\n\nChặn bước tiếp: ${i.blocks_next}\n\nBằng chứng: ${i.evidence}\n\nĐề xuất: ${i.recommendation}\n\nRefs: ${i.refs.map(cell).join(', ')}\n\n`;
    for(const d of m.diagrams){out+=`\n## ${cell(d.title)} (${cell(d.kind)})\n\n| Node | Nhãn | Loại | Refs |\n| --- | --- | --- | --- |\n`;for(const n of d.nodes)out+=`| ${n.id} | ${cell(n.label)} | ${cell(n.kind)} | ${n.refs.map(cell).join(', ')} |\n`;out+='\n| Cạnh | Từ | Đến | Nhãn | Refs |\n| --- | --- | --- | --- | --- |\n';for(const e of d.edges)out+=`| ${e.id} | ${e.from} | ${e.to} | ${cell(e.label)} | ${e.refs.map(cell).join(', ')} |\n`;}
    return out;
  }
  if(typeof module!=='undefined'&&module.exports)module.exports={validate,markdown,empty};
  if(typeof document==='undefined')return;
  const $=id=>document.getElementById(id), svg=$('diagram'), source=$('source');
  let model=empty(), viewIndex=0, selected=null, dirtyCode=false, modelDirty=false, camera={x:0,y:0,w:1000,h:600};
  const status=t=>{$('status').textContent=t;};
  const error=e=>status('Lỗi: '+e.message);
  function ready(){if(dirtyCode){status('Có mã JSON chưa áp dụng. Hãy áp dụng hoặc nhập lại model trước.');return false;}return true;}
  const current=()=>model.diagrams[viewIndex];
  const uid=(prefix,items)=>{let n=1;while(items.some(x=>x.id===prefix+n))n++;return prefix+n;};
  function element(tag,text,parent,cls){const el=document.createElement(tag);if(text!==null)el.textContent=text;if(cls)el.className=cls;parent.appendChild(el);return el;}
  function item(){const d=current();return d&&selected?d[selected.type].find(x=>x.id===selected.id):null;}
  function inspect(){const it=item();$('selection').textContent=it?selected.id:'Chưa chọn';$('item-label').value=it?it.label:'';$('item-refs').value=it?it.refs.join(', '):'';const node=it&&selected.type==='nodes';$('node-x').disabled=!node;$('node-y').disabled=!node;$('node-x').value=node?it.x:'';$('node-y').value=node?it.y:'';}
  function draw(){
    svg.replaceChildren();svg.setAttribute('viewBox',`${camera.x} ${camera.y} ${camera.w} ${camera.h}`);
    const d=current();if(!d)return;
    const ns='http://www.w3.org/2000/svg';
    function S(tag,attrs,parent,text){const el=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))el.setAttribute(k,String(v));if(text!==undefined)el.textContent=text;parent.appendChild(el);return el;}
    const defs=S('defs',{},svg),mark=S('marker',{id:'arrow',viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'},defs);S('path',{d:'M 0 0 L 10 5 L 0 10 z',fill:'#60718a'},mark);
    for(const e of d.edges){const a=d.nodes.find(n=>n.id===e.from),b=d.nodes.find(n=>n.id===e.to);const g=S('g',{'class':'edge'+(selected&&selected.id===e.id&&selected.type==='edges'?' selected':''),'data-id':e.id,'data-type':'edges',tabindex:0},svg);if(a===b){S('path',{d:`M ${a.x+130} ${a.y} C ${a.x+230} ${a.y-100}, ${a.x+230} ${a.y+130}, ${a.x+160} ${a.y+40}`,fill:'none',stroke:'#60718a','stroke-width':3,'marker-end':'url(#arrow)'},g);}else{const dx=b.x-a.x,dy=b.y-a.y,t=Math.min(dx?80/Math.abs(dx):Infinity,dy?30/Math.abs(dy):Infinity,.49);S('line',{x1:a.x+80+dx*t,y1:a.y+30+dy*t,x2:b.x+80-dx*t,y2:b.y+30-dy*t,'marker-end':'url(#arrow)'},g);}S('text',{x:(a.x+b.x)/2+80,y:(a.y+b.y)/2+20},g,e.label);}
    for(const n of d.nodes){const g=S('g',{'class':'node'+(selected&&selected.id===n.id&&selected.type==='nodes'?' selected':''),'data-id':n.id,'data-type':'nodes',tabindex:0},svg);S('title',{},g,n.description+' · '+n.refs.join(', '));S('rect',{x:n.x,y:n.y,width:160,height:60,rx:8},g);S('text',{x:n.x+10,y:n.y+26},g,n.label.length>22?n.label.slice(0,21)+'…':n.label);S('text',{x:n.x+10,y:n.y+48},g,n.kind);}
  }
  function render(){
    $('report-title').textContent=model.title;$('summary').replaceChildren();
    element('p',`${model.stage} v${model.version} · ${model.project_id||'chưa có project_id'}${model.is_template?' · TEMPLATE':''}`,$('summary'),'meta');
    for(const b of model.baselines)element('p',`${b.stage} ${b.version} · ${b.approval_id} · ${b.manifest_sha256}`,$('summary'),'meta');
    $('sections').replaceChildren();for(const s of model.sections){element('h3',s.title,$('sections'));element('div',s.body,$('sections'),'body-text');element('p',s.refs.join(', '),$('sections'),'meta');}
    const q=$('issue-filter').value.toLowerCase();$('issues').replaceChildren();for(const i of model.issues){if(!JSON.stringify(i).toLowerCase().includes(q))continue;const box=element('div',null,$('issues'),'issue');element('strong',`${i.id} · ${i.severity} · ${i.status}${i.blocks_next?' · CHẶN BƯỚC TIẾP':''}`,box);element('p',i.evidence,box);element('p','Đề xuất: '+i.recommendation,box);element('p',i.refs.join(', '),box,'meta');}
    $('diagram-select').replaceChildren();model.diagrams.forEach((d,i)=>{const op=element('option',d.title,$('diagram-select'));op.value=i;});$('diagram-select').value=viewIndex;
    for(const id of ['edge-from','edge-to']){ $(id).replaceChildren();for(const n of (current()?current().nodes:[])){const op=element('option',n.id+' · '+n.label,$(id));op.value=n.id;}}
    draw();inspect();source.value=JSON.stringify(model,null,2);dirtyCode=false;
  }
  function changed(){validate(model);modelDirty=true;render();status('Đã cập nhật bản nháp trong bộ nhớ. Xuất JSON để giữ thay đổi.');}
  function load(m){validate(m);model=JSON.parse(JSON.stringify(m));viewIndex=0;selected=null;modelDirty=false;camera={x:0,y:0,w:1000,h:600};render();status('Đã nạp model. Phê duyệt phải được đối chiếu trong hồ sơ bởi AI/người dùng.');}
  function download(name,text,type){const blob=new Blob([text],{type}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
  source.addEventListener('input',()=>{dirtyCode=true;status('JSON đã sửa, chưa áp dụng.');});
  $('apply-source').onclick=()=>{try{if(source.value.length>2000000)throw Error('Model vượt 2 MB');load(JSON.parse(source.value));modelDirty=true;}catch(e){error(e);}};
  $('import-file').onchange=async e=>{try{const f=e.target.files[0];if(!f)return;if(f.size>2000000)throw Error('Model vượt 2 MB');if((dirtyCode||modelDirty)&&!window.confirm('Nhập model sẽ thay bản nháp trong bộ nhớ. Bạn đã xuất thay đổi cần giữ?'))return;load(JSON.parse(await f.text()));}catch(err){error(err);}finally{e.target.value='';}};
  $('export-json').onclick=()=>{if(ready()){download('design-model.draft.json',JSON.stringify(model,null,2),'application/json');modelDirty=false;}};
  $('export-md').onclick=()=>{if(ready())download('report.draft.md',markdown(model),'text/markdown;charset=utf-8');};
  $('export-svg').onclick=()=>{if(!ready()||!current())return;const copy=svg.cloneNode(true);copy.setAttribute('xmlns','http://www.w3.org/2000/svg');const style=document.createElementNS('http://www.w3.org/2000/svg','style');style.textContent='.node rect{fill:#eef5ff;stroke:#3975bb;stroke-width:2}.edge line{stroke:#60718a;stroke-width:3}text{fill:#172b4d;font:14px sans-serif}';copy.insertBefore(style,copy.firstChild);download(current().id+'.draft.svg',new XMLSerializer().serializeToString(copy),'image/svg+xml');};
  $('print-report').onclick=()=>{if(ready())window.print();};
  $('issue-filter').oninput=()=>{if(ready())render();};
  $('diagram-select').onchange=e=>{if(!ready()){e.target.value=viewIndex;return;}viewIndex=Number(e.target.value);selected=null;draw();inspect();render();};
  $('new-diagram').onclick=()=>{if(!ready())return;model.diagrams.push({id:uid('view-',model.diagrams),title:'View mới',kind:'structure',nodes:[],edges:[]});viewIndex=model.diagrams.length-1;selected=null;changed();};
  $('add-node').onclick=()=>{if(!ready()||!current())return;const d=current(),id=uid('node-',d.nodes);d.nodes.push({id,label:id,kind:'component',description:'',x:Math.max(-100000,Math.min(100000,camera.x+80)),y:Math.max(-100000,Math.min(100000,camera.y+80)),refs:[]});selected={type:'nodes',id};changed();};
  $('add-edge').onclick=()=>{if(!ready()||!current())return;const d=current(),from=$('edge-from').value,to=$('edge-to').value;if(!from||!to){status('Cần node đầu và cuối.');return;}const id=uid('edge-',d.edges);d.edges.push({id,from,to,label:'Quan hệ',refs:[]});selected={type:'edges',id};changed();};
  $('save-item').onclick=()=>{if(!ready())return;const it=item();if(!it)return;try{const candidate=JSON.parse(JSON.stringify(model)),ci=candidate.diagrams[viewIndex][selected.type].find(x=>x.id===selected.id);ci.label=$('item-label').value;ci.refs=$('item-refs').value.split(',').map(x=>x.trim()).filter(Boolean);if(selected.type==='nodes'){ci.x=Number($('node-x').value);ci.y=Number($('node-y').value);}validate(candidate);model=candidate;changed();}catch(e){error(e);}};
  $('delete-item').onclick=()=>{if(!ready()||!item())return;const d=current();if(selected.type==='nodes'){d.edges=d.edges.filter(e=>e.from!==selected.id&&e.to!==selected.id);d.nodes=d.nodes.filter(n=>n.id!==selected.id);}else d.edges=d.edges.filter(e=>e.id!==selected.id);selected=null;changed();};
  function zoom(f){if(!ready())return;const w=Math.max(100,Math.min(10000,camera.w*f)),h=w*.6;camera.x+=(camera.w-w)/2;camera.y+=(camera.h-h)/2;camera.w=w;camera.h=h;draw();}
  $('zoom-in').onclick=()=>zoom(.8);$('zoom-out').onclick=()=>zoom(1.25);$('reset-view').onclick=()=>{camera={x:0,y:0,w:1000,h:600};draw();};
  const point=e=>{const p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;return p.matrixTransform(svg.getScreenCTM().inverse());};
  let drag=null;
  svg.addEventListener('pointerdown',e=>{if(!ready())return;const target=e.target.closest('[data-id]'),p=point(e);if(target){selected={type:target.dataset.type,id:target.dataset.id};inspect();draw();if(selected.type==='nodes'){const n=item();drag={type:'node',id:n.id,start:p,x:n.x,y:n.y};}}else{selected=null;inspect();drag={type:'pan',start:p,x:camera.x,y:camera.y};}svg.setPointerCapture(e.pointerId);});
  svg.addEventListener('pointermove',e=>{if(!drag)return;const p=point(e);if(drag.type==='node'){const n=current().nodes.find(x=>x.id===drag.id);n.x=Math.max(-100000,Math.min(100000,Math.round(drag.x+p.x-drag.start.x)));n.y=Math.max(-100000,Math.min(100000,Math.round(drag.y+p.y-drag.start.y)));}else{camera.x-=p.x-drag.start.x;camera.y-=p.y-drag.start.y;}draw();inspect();});
  function finish(){if(!drag)return;const moved=drag.type==='node';drag=null;if(moved)changed();}
  svg.addEventListener('pointerup',finish);svg.addEventListener('pointercancel',finish);
  svg.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.dataset.id){selected={type:e.target.dataset.type,id:e.target.dataset.id};draw();inspect();$('item-label').focus();}});
  window.addEventListener('beforeunload',e=>{if(dirtyCode||modelDirty){e.preventDefault();e.returnValue='';}});
  try{const embedded=JSON.parse($('design-data').textContent);load(embedded||empty());}catch(e){render();error(e);}
})();
