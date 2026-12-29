(()=>{
'use strict';
const root=document.getElementById('prep-app');if(!root)return;
const $=id=>document.getElementById('pp-'+id),base=new URL('../',location.href),KEY='opos-prep-v1',ST='opos-study-tools-v1';
const read=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch{return null}};
let state=read(KEY)||{exam:'all',plan:[],diagnostic:{},practice:{correct:0,total:0},config:null};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(state));return true}catch{$('status').textContent='No hay espacio para guardar los cambios.';return false}};
const e=(tag,txt,cls)=>{let x=document.createElement(tag);if(txt!==undefined)x.textContent=txt;if(cls)x.className=cls;return x};
const link=(txt,p)=>{let a=e('a',txt);a.href=new URL(p,base);return a};
const date=d=>[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
const today=()=>date(new Date()),add=(s,n)=>{let d=new Date(s+'T12:00:00');d.setDate(d.getDate()+n);return date(d)};
const monday=s=>add(s,-((new Date(s+'T12:00:00').getDay()+6)%7));
const pretty=s=>new Date(s+'T12:00:00').toLocaleDateString('es-ES',{weekday:'short',day:'numeric',month:'short'});
const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const get=p=>fetch(new URL(p,base)).then(r=>{if(!r.ok)throw Error(p);return r.json()});
let topics=[],data,byId,section='dashboard',limit=35,diag=null,choice=null,practiceIndex=0,practiceLocked=false;
const visible=()=>topics.filter(t=>state.exam==='all'||t.exam===state.exam);
const name=t=>t.exam==='tai'?'TAI B'+t.block+'.T'+t.number+' · '+t.title:'Castellón T'+t.number+' · '+t.title;
const stats=()=>({...read('tai-libre-v1')?.topicStats,...read('opos-castello-v1')?.topicStats});
const progress=()=>read(ST)?.progress||{};
function priority(t){let p=progress()[t.id]?.status||'pending',d=state.diagnostic[t.id],s=stats()[t.id];return (p==='mastered'?0:p==='review'?4:p==='studying'?2:3)+(d&&!d.ok?3:d?.confidence==='doubt'?1:0)+(s?.total?2*(1-s.correct/s.total):0)}
function metric(v,l){let d=e('div');d.append(e('strong',v),e('span',l));return d}
function bar(n,a,b){let r=e('div',undefined,'prep-bar'),p=e('progress');p.max=Math.max(b,1);p.value=a;p.setAttribute('aria-label',n);r.append(e('span',n),e('strong',b?Math.round(a/b*100)+' %':'—'),p);return r}
function dashboard(){
 let v=visible(),p=progress(),s=read(ST)||{},ids=new Set(v.map(t=>t.id)),logs=(s.logs||[]).filter(l=>ids.has(l.topic)&&l.date>=monday(today())&&l.date<=today()),mins=logs.reduce((a,x)=>a+Number(x.minutes),0);
 let histories=[];for(let x of ['tai','cas'])if(state.exam==='all'||state.exam===x)histories.push(...(read(x==='tai'?'tai-libre-v1':'opos-castello-v1')?.history||[]).filter(h=>h.total>0&&Number.isFinite(h.correct)));
 let total=histories.reduce((a,x)=>a+x.total,0),good=histories.reduce((a,x)=>a+x.correct,0),dom=v.filter(t=>p[t.id]?.status==='mastered').length,due=v.filter(t=>p[t.id]?.due&&p[t.id].due<=today()).length;
 $('metrics').replaceChildren(metric(dom+' / '+v.length,'Temas dominados'),metric(Math.floor(mins/60)+' h '+mins%60+' min','Estudio esta semana'),metric(total?Math.round(good/total*100)+' %':'—','Aciertos en tests'),metric(due,'Temas con repaso vencido'));
 let groups={};for(let t of v){let g=t.exam==='tai'?'TAI · Bloque '+t.block:'Castellón · Bloque '+t.block;let a=groups[g]??=[];a.push(t)}
 $('blocks').replaceChildren(...Object.entries(groups).map(([k,a])=>bar(k,a.filter(t=>p[t.id]?.status==='mastered').length,a.length)));
 let weeks={};for(let h of histories){let d=new Date(h.date);if(!Number.isFinite(+d))continue;let w=monday(date(d)),a=weeks[w]??=[0,0];a[0]+=h.correct;a[1]+=h.total}
 $('history').replaceChildren(...Object.entries(weeks).sort().slice(-12).map(([w,a])=>bar('Semana del '+w,a[0],a[1])));if(!$('history').children.length)$('history').append(e('p','Realiza tests para ver la evolución.'));
 let weak=[...v].sort((a,b)=>priority(b)-priority(a)).slice(0,5);$('next').replaceChildren(...weak.map(t=>{let r=e('div',undefined,'prep-row');r.append(link(name(t),t.path),e('small',state.diagnostic[t.id]&&!state.diagnostic[t.id].ok?'Fallado / en blanco en diagnóstico':'Prioridad basada en estado y resultados disponibles'));return r}));
}
function setTopics(){for(let k of ['summary-topic','practice-topic']){let old=$(k).value;$(k).replaceChildren(...visible().map(t=>new Option(name(t),t.id)));if([...$(k).options].some(o=>o.value===old))$(k).value=old}}
function showSummary(){let t=byId.get($('summary-topic').value),d=data.summaries[t.id],r=$('summary');r.replaceChildren(e('h3',name(t)));let ul=e('ul');for(let f of d.facts)ul.append(e('li',f.trim()));r.append(ul);for(let [n,v] of [['No confundas',d.compare],['Regla de recuerdo',d.mnemonic]]){let b=e('div',undefined,'prep-note');b.append(e('strong',n),e('p',v));r.append(b)}let map=e('div',undefined,'prep-map');for(let m of d.map)map.append(e('div',m));r.append(e('h3','Relaciones entre conceptos'),map,link('Consultar tema completo',t.path));}
function makePlan(ev){
 ev.preventDefault();let end=$('end').value,start=today(),wd=+$('weekday').value,we=+$('weekend').value,days=[...$('days').querySelectorAll('input:checked')].map(x=>+x.value),v=visible();
 if(end<=start||end>add(start,365)||!days.length||(!wd&&!we)){ $('plan-info').textContent='Elige una fecha futura a un máximo de un año y al menos un día con minutos disponibles.';return}
 if(state.plan.length&&!confirm('¿Sustituir el plan automático anterior? Las tareas ya enviadas al plan semanal no se borran.'))return;
 let slots=[],capacity=0;
 for(let d=start;d<end;d=add(d,1)){let day=new Date(d+'T12:00:00').getDay(),m=day===0||day===6?we:wd;if(!days.includes(day)||m<15)continue;capacity+=m;while(m>=15){let take=m>=90?60:m;slots.push({date:d,minutes:take});m-=take}}
 if(!slots.length){$('plan-info').textContent='No hay sesiones disponibles de al menos 15 minutos.';return}
 let sorted=[...v].sort((a,b)=>priority(b)-priority(a)),p=progress(),first=sorted.filter(t=>p[t.id]?.status!=='mastered'),mastered=sorted.filter(t=>p[t.id]?.status==='mastered');let plan=[],covered=new Set(mastered.map(t=>t.id));
 // Reserve approximately 25% of slots when possible, without leaving avoidable first-pass gaps.
 let firstSlots=Math.min(slots.length,Math.max(first.length,Math.ceil(slots.length*.75))),cursor=0;
 for(let i=0;i<slots.length;i++){
  let t,goal;
  if(i<firstSlots&&first.length){t=first[cursor++%first.length];covered.add(t.id);goal=cursor<=first.length?'Estudiar un apartado, recordar y hacer preguntas':'Continuar teoría y practicar errores'}
  else{let pool=sorted.filter(t=>covered.has(t.id));if(!pool.length)pool=sorted;t=pool[(i-firstSlots+pool.length*10000)%pool.length];goal=i%4===0?'Simulacro o caso breve y corrección':'Recuperación activa y corrección de fallos'}
  plan.push({...slots[i],id:'auto-'+Date.now()+'-'+i,topic:t.id,goal,done:false})
 }
 state.plan=plan;state.config={end,wd,we,days,exam:state.exam,capacity,covered:covered.size,total:v.length};save();limit=35;renderPlan();
}
function renderPlan(){
 let all=state.plan||[],a=all.filter(x=>$('plan-filter').value==='all'||!x.done),r=$('plan-list'),cfg=state.config;
 $('plan-info').textContent=cfg?('Plan '+cfg.exam.toUpperCase()+' · '+all.length+' sesiones · '+Math.round(cfg.capacity/60*10)/10+' h disponibles · '+all.filter(x=>x.done).length+' completadas. '+(cfg.covered<cfg.total?'No caben todos los temas: '+cfg.covered+' de '+cfg.total+' tienen una sesión inicial o estaban dominados. Amplía el plazo o la carga si es viable.':'Todos los temas tienen una sesión inicial o ya estaban dominados. Una sesión no equivale a dominar un tema.')):'Genera tu primer plan.';
 r.replaceChildren(...a.slice(0,limit).map(x=>{let row=e('div',undefined,'prep-row'),label=e('label'),check=e('input');check.type='checkbox';check.checked=x.done;check.onchange=()=>{x.done=check.checked;save();renderPlan()};label.append(check,document.createTextNode(' '+pretty(x.date)+' · '+x.minutes+' min · '));let t=byId.get(x.topic);row.append(label,link(name(t),t.path),e('small',x.goal));return row}));$('more').hidden=a.length<=limit;$('plan-csv').disabled=!all.length;$('plan-send').disabled=!all.length;
}
function csv(){let rows=[['Fecha','Tema','Minutos','Objetivo','Completada'],...state.plan.map(x=>[x.date,name(byId.get(x.topic)),x.minutes,x.goal,x.done?'Sí':'No'])];let contents=rows.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(';')).join('\n');let a=e('a'),u=URL.createObjectURL(new Blob(['\ufeff',contents],{type:'text/csv;charset=utf-8'}));a.href=u;a.download='plan-estudio.csv';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}
function sendPlan(){let s=read(ST);if(!s||!Array.isArray(s.plan)){$('status').textContent='Abre primero Herramientas de estudio y guarda una tarea o un estado; después vuelve aquí.';return}let known=new Set(s.plan.map(x=>x.id)),fresh=state.plan.filter(x=>!known.has(x.id));if(!fresh.length){$('status').textContent='Las tareas ya están en el plan semanal.';return}if(!confirm('¿Añadir '+fresh.length+' tareas al plan semanal? Los cambios posteriores no se sincronizan automáticamente.'))return;s.plan.push(...fresh);try{localStorage.setItem(ST,JSON.stringify(s));$('status').textContent='Tareas añadidas al plan semanal.'}catch{$('status').textContent='No se pudieron guardar las tareas.'}}
function diagStart(){if(diag&&!confirm('¿Reiniciar el diagnóstico?'))return;let pool=visible().map(t=>{let a=data.diagnostic.filter(q=>q.topic===t.id);return shuffle(a)[0]}).filter(Boolean);if(!pool.length)return;diag={items:shuffle(pool),i:0,answers:[]};$('diag-result').replaceChildren();$('diag-live').hidden=false;diagRender()}
function diagRender(){choice=null;let q=diag.items[diag.i];$('diag-counter').textContent=(diag.i+1)+' / '+diag.items.length+' · '+name(byId.get(q.topic));$('diag-q').textContent=q.q;$('diag-confidence').value='sure';$('diag-next').disabled=true;$('diag-options').replaceChildren(...q.options.map((o,i)=>{let b=e('button',o);b.type='button';b.setAttribute('aria-pressed','false');b.onclick=()=>{choice=i;$('diag-next').disabled=false;$('diag-options').querySelectorAll('button').forEach((a,j)=>a.setAttribute('aria-pressed',String(i===j)))};return b}))}
function diagAnswer(skip){if(!diag||(!skip&&choice===null))return;let q=diag.items[diag.i];diag.answers.push({answer:skip?null:choice,confidence:skip?null:$('diag-confidence').value});if(++diag.i<diag.items.length){diagRender();return}let out=$('diag-result'),good=0;
 for(let i=0;i<diag.items.length;i++){let q=diag.items[i],a=diag.answers[i],ok=a.answer===q.correct;if(ok)good++;state.diagnostic[q.topic]={ok,confidence:a.confidence,date:today()};let d=e('details',undefined,'prep-row');d.append(e('summary',(ok?'Correcta':a.answer===null?'Blanco':'Incorrecta')+' · '+name(byId.get(q.topic))),e('p',q.q),e('p','Tu respuesta: '+(a.answer===null?'Sin respuesta':q.options[a.answer])),e('p','Solución: '+q.options[q.correct]+'. '+q.explanation));out.append(d)}out.prepend(e('h3','Diagnóstico: '+good+' / '+diag.items.length+' aciertos'));out.append(e('p','El planificador usará las señales de este diagnóstico. No representa la nota oficial.'));diag=null;$('diag-live').hidden=true;save()}
function practiceItem(){let x=data.practice.find(v=>v.topic===$('practice-topic').value);return $('practice-mode').value==='blank'?x.blank:x.open[practiceIndex%x.open.length]}
function practiceRender(){practiceLocked=false;let q=practiceItem();$('practice-q').textContent=q.q;$('practice-num').textContent=$('practice-mode').value==='blank'?'Completar hueco':'Pregunta '+(practiceIndex%3+1)+' / 3';$('practice-answer').value='';$('practice-feedback').replaceChildren();$('practice-rate').hidden=true;$('practice-show').disabled=false}
function practiceShow(){if(practiceLocked)return;let q=practiceItem(),normalize=s=>s.trim().toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu,'').replace(/\s+/g,' ');practiceLocked=true;$('practice-show').disabled=true;$('practice-feedback').append(e('p','Solución orientativa: '+q.a));if($('practice-mode').value==='blank'&&!q.self){let ok=normalize($('practice-answer').value)===normalize(q.a);$('practice-feedback').prepend(e('strong',ok?'Correcto':'Revisa la respuesta'));rate(ok)}else $('practice-rate').hidden=false}
function rate(ok){state.practice.total++;if(ok)state.practice.correct++;save();$('practice-rate').hidden=true}
function show(panel){section=panel;root.querySelectorAll('[data-prep-panel]').forEach(x=>x.hidden=x.dataset.prepPanel!==panel);root.querySelectorAll('[data-prep]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.prep===panel)));if(panel==='dashboard')dashboard();if(panel==='plan')renderPlan();if(panel==='summaries')showSummary();if(panel==='practice')practiceRender()}
Promise.all([get('herramientas/temas.json'),get('repaso/preparacion.json')]).then(([t,d])=>{topics=t;data=d;byId=new Map(t.map(x=>[x.id,x]));$('exam').value=state.exam;setTopics();if(state.config){$('end').value=state.config.end;$('weekday').value=state.config.wd;$('weekend').value=state.config.we;$('days').querySelectorAll('input').forEach(x=>x.checked=state.config.days.includes(+x.value))}else $('end').value=read('opos-portal-plus-v1')?.examDate||'';$('exam').onchange=()=>{state.exam=$('exam').value;save();setTopics();show(section)};root.querySelectorAll('[data-prep]').forEach(b=>b.onclick=()=>show(b.dataset.prep));$('plan-form').onsubmit=makePlan;$('plan-filter').onchange=()=>{limit=35;renderPlan()};$('more').onclick=()=>{limit+=35;renderPlan()};$('plan-csv').onclick=csv;$('plan-send').onclick=sendPlan;$('diag-start').onclick=diagStart;$('diag-next').onclick=()=>diagAnswer(false);$('diag-skip').onclick=()=>diagAnswer(true);$('summary-topic').onchange=showSummary;$('practice-topic').onchange=$('practice-mode').onchange=()=>{practiceIndex=0;practiceRender()};$('practice-next').onclick=()=>{practiceIndex++;practiceRender()};$('practice-show').onclick=practiceShow;$('practice-good').onclick=()=>rate(true);$('practice-bad').onclick=()=>rate(false);dashboard()}).catch(err=>{$('status').textContent='No se pudieron cargar los recursos de preparación.';console.error(err)});
})();
