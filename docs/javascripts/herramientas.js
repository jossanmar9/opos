(() => {
  'use strict';
  const root = document.getElementById('study-tools');
  if (!root) return;
  const $ = id => document.getElementById('st-' + id);
  const base = new URL('../', location.href);
  const key = 'opos-study-tools-v1';
  const labels = {pending:'Pendiente',studying:'En estudio',review:'Necesita repaso',mastered:'Dominado'};
  const intervals = [1,3,7,14,30];
  const exams = {tai:'TAI',cas:'Castellón'};
  const checklist = ['Objetivo escrito y material preparado','Móvil apartado y notificaciones desactivadas','Recuerdo activo sin mirar','Ejercicio o test y corrección','Próximo repaso anotado'];
  const seed = [
    ['tai-1-8','¿Qué diferencia hay entre ENS y ENI?','El ENS establece requisitos de seguridad; el ENI facilita la interoperabilidad y conservación de documentos y servicios.'],
    ['tai-1-7','¿Qué distingue responsable y encargado del tratamiento?','El responsable determina fines y medios; el encargado trata datos por cuenta del responsable.'],
    ['tai-2-1','¿Qué diferencia hay entre RAM y almacenamiento persistente?','La RAM convencional es volátil; el almacenamiento persistente conserva datos al apagar.'],
    ['tai-2-3','¿Qué estructura utiliza LIFO?','Una pila: último en entrar, primero en salir.'],
    ['tai-3-1','¿Qué persigue la normalización de una base de datos?','Reducir redundancias y anomalías mediante una organización basada en dependencias.'],
    ['tai-3-3','¿Para qué sirve GROUP BY?','Agrupa filas por valores para calcular agregados por grupo.'],
    ['tai-4-7','¿Qué diferencia hay entre TCP y UDP?','TCP ofrece conexión y entrega fiable y ordenada; UDP no garantiza entrega ni orden.'],
    ['tai-4-2','¿Qué restaura una copia diferencial?','La copia completa de referencia y la última diferencial correspondiente.'],
    ['cas-3','¿Qué significan las siglas DORA?','Discover, Offer, Request, Acknowledge.'],
    ['cas-2','¿Qué es una ACL?','Una lista de control de acceso que especifica permisos o reglas sobre recursos.'],
    ['cas-6','¿Qué diferencia hay entre incidente y petición de servicio?','Un incidente interrumpe o degrada un servicio; una petición solicita una prestación prevista.'],
    ['cas-7','¿Qué indican RPO y RTO?','RPO: pérdida de datos tolerable en tiempo; RTO: tiempo objetivo de recuperación.'],
    ['cas-10','¿Qué es el encapsulamiento en POO?','Agrupar estado y comportamiento, controlando el acceso al estado interno.'],
    ['cas-12','¿Qué distingue WHERE de HAVING?','WHERE filtra filas antes de agrupar; HAVING filtra grupos tras la agrupación.'],
    ['cas-15','¿Qué distingue autenticación de autorización?','Comprobar identidad frente a comprobar permisos.'],
    ['cas-17','¿Qué finalidad tiene el ENS?','Establecer principios y requisitos de seguridad para los sistemas de información incluidos en su ámbito.']
  ];
  const date = d => [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
  const today = () => date(new Date());
  const addDays = (s,n) => {const d=new Date(s+'T12:00:00');d.setDate(d.getDate()+n);return date(d);};
  const monday = s => {const d=new Date(s+'T12:00:00');return addDays(s,-((d.getDay()+6)%7));};
  const pretty = s => new Date(s+'T12:00:00').toLocaleDateString('es-ES',{day:'numeric',month:'short',year:'numeric'});
  const uid=()=>globalThis.crypto?.randomUUID?.()||Date.now().toString(36)+Math.random().toString(36).slice(2);
  const empty=()=>({version:1,exam:'all',progress:{},plan:[],logs:[],cards:seed.map(([topic,front,back],i)=>({id:'seed-'+i,topic,front,back,due:today(),step:-1})),notes:[],checks:{}});
  const read=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch{return null}};
  let state=read(key)||empty(), topics=[], byId=new Map(), week=monday(today()), active='progress', cardId=null, revealed=false;
  const msg=s=>$('message').textContent=s;
  function save(note=''){try{localStorage.setItem(key,JSON.stringify(state));msg(note)}catch{msg('No se pudieron guardar los cambios en este navegador. Exporta una copia JSON antes de salir.');}}
  const el=(tag,text,cls)=>{let n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n};
  const btn=(text,fn)=>{const b=el('button',text);b.type='button';b.onclick=fn;return b};
  const link=(text,path)=>{let a=el('a',text);a.href=new URL(path,base);return a};
  const selectTopic=(id)=>{const s=$(id),old=s.value;s.replaceChildren(...visible().map(t=>new Option(name(t),t.id)));if([...s.options].some(o=>o.value===old))s.value=old;};
  const visible=()=>topics.filter(t=>state.exam==='all'||state.exam===t.exam);
  const accepted=id=>byId.has(id)&&(state.exam==='all'||byId.get(id).exam===state.exam);
  const name=t=>t?exams[t.exam]+' · '+(t.exam==='tai'?'B'+t.block+'.':'')+t.number+' · '+t.title:'Tema desconocido';
  const status=id=>state.progress[id]?.status||'pending';
  const emptyList=(target,text)=>target.replaceChildren(el('p',text,'st-empty'));
  const row=(title,desc,controls=[],st)=>{let r=el('div',undefined,'st-row'),caption=el('div');if(typeof title==='string')caption.append(el('strong',title));else caption.append(title);if(desc)caption.append(el('small',desc));r.append(caption,...controls);if(st)r.dataset.state=st;return r};
  const del=(collection,id)=>{state[collection]=state[collection].filter(x=>x.id!==id);save('Elemento eliminado.');render()};
  const selectedTests=()=>[{exam:'tai',data:read('tai-libre-v1')},{exam:'cas',data:read('opos-castello-v1')}].filter(x=>state.exam==='all'||x.exam===state.exam);
  const totalMisses=()=>selectedTests().reduce((n,x)=>n+Object.keys(x.data?.missed||{}).length,0);
  function dashboard(){
    const v=visible(),master=v.filter(t=>status(t.id)==='mastered').length;
    $('dominated').textContent=master+' / '+v.length;
    $('progress').max=Math.max(1,v.length);$('progress').value=master;
    $('progress-label').textContent=master+' dominados · '+v.filter(t=>status(t.id)==='studying').length+' en estudio · '+v.filter(t=>status(t.id)==='review').length+' para reforzar · '+v.filter(t=>status(t.id)==='pending').length+' pendientes';
    const start=monday(today()),end=addDays(start,6);
    const mins=state.logs.filter(x=>accepted(x.topic)&&x.date>=start&&x.date<=end).reduce((n,x)=>n+x.minutes,0);
    $('hours').textContent=Math.floor(mins/60)+' h '+(mins%60)+' min';
    $('due').textContent=v.filter(t=>state.progress[t.id]?.due&&state.progress[t.id].due<=today()).length+state.cards.filter(c=>accepted(c.topic)&&c.due<=today()).length;
    $('misses').textContent=totalMisses();
  }
  function changeStatus(id,value){
    const old=state.progress[id]||{};
    if(value==='pending')delete state.progress[id];
    else state.progress[id]={status:value,step:value==='review'?0:old.step||0,due:value==='review'?today():old.due||addDays(today(),1)};
    save('Progreso actualizado.');render();
  }
  function progress(){
    const query=$('search').value.toLocaleLowerCase('es'),filter=$('filter').value;
    let list=visible().filter(t=>name(t).toLocaleLowerCase('es').includes(query)&&(filter==='all'||status(t.id)===filter));
    let out=$('topics');out.replaceChildren();
    for(const t of list){
      const s=el('select');s.setAttribute('aria-label','Estado: '+name(t));
      for(const [k,v] of Object.entries(labels))s.append(new Option(v,k));
      s.value=status(t.id);s.onchange=()=>changeStatus(t.id,s.value);
      out.append(row(link(name(t),t.path),state.progress[t.id]?.due?'Próximo repaso: '+pretty(state.progress[t.id].due):'', [s],status(t.id)));
    }
    if(!list.length)emptyList(out,'No hay temas con esos filtros.');
  }
  function plan(){
    const end=addDays(week,6);$('week').textContent=pretty(week)+' – '+pretty(end);
    const out=$('plan-list'),log=$('log-list');out.replaceChildren();log.replaceChildren();
    const tasks=state.plan.filter(x=>accepted(x.topic)&&x.date>=week&&x.date<=end).sort((a,b)=>a.date.localeCompare(b.date));
    for(const t of tasks){
      const c=el('input');c.type='checkbox';c.checked=t.done;c.setAttribute('aria-label','Marcar como realizada: '+t.goal);c.onchange=()=>{t.done=c.checked;save();render()};
      out.append(row(t.goal,pretty(t.date)+' · '+name(byId.get(t.topic))+' · '+t.minutes+' min',[c,btn('Eliminar',()=>del('plan',t.id))],t.done?'mastered':undefined));
    }
    if(!tasks.length)emptyList(out,'No hay tareas planificadas para esta semana.');
    const logs=state.logs.filter(x=>accepted(x.topic)&&x.date>=week&&x.date<=end).sort((a,b)=>b.date.localeCompare(a.date));
    for(const x of logs)log.append(row(x.kind+' · '+x.minutes+' min',pretty(x.date)+' · '+name(byId.get(x.topic)),[btn('Eliminar',()=>del('logs',x.id))]));
    if(!logs.length)emptyList(log,'No hay sesiones registradas para esta semana.');
    else log.prepend(el('strong','Total: '+logs.reduce((n,x)=>n+x.minutes,0)+' minutos'));
  }
  function review(){
    const out=$('review-list');out.replaceChildren();
    const items=visible().filter(t=>state.progress[t.id]?.due&&($('review-filter').value==='all'||state.progress[t.id].due<=today())).sort((a,b)=>state.progress[a.id].due.localeCompare(state.progress[b.id].due));
    for(const t of items){
      const p=state.progress[t.id],input=el('input');input.type='date';input.value=p.due;input.setAttribute('aria-label','Próximo repaso: '+name(t));input.onchange=()=>{if(input.value){p.due=input.value;save();render()}};
      function rate(ok){p.step=ok?Math.min((p.step||0)+1,intervals.length-1):0;p.due=addDays(today(),intervals[p.step]);if(!ok)p.status='review';save('Repaso registrado.');render()}
      out.append(row(link(name(t),t.path),'Previsto: '+pretty(p.due),[input,btn('Recordado',()=>rate(true)),btn('Repetir',()=>rate(false))],p.status));
    }
    if(!items.length)emptyList(out,'No hay repasos en esta vista. Marca temas en estudio para empezar.');
  }
  const dueCards=()=>state.cards.filter(c=>accepted(c.topic)&&c.due<=today());
  function cards(){
    const pending=dueCards();let c=pending.find(x=>x.id===cardId);
    if(!c){c=pending[0];cardId=c?.id||null;revealed=false}
    $('card-count').textContent=pending.length+' tarjetas pendientes';
    $('card-question').textContent=c?c.front:'No tienes tarjetas pendientes hoy.';
    $('card-answer').textContent=c?c.back:'';
    $('card-answer').hidden=!c||!revealed;
    $('reveal').hidden=!c||revealed;$('card-pass').hidden=$('card-fail').hidden=!c||!revealed;$('card-skip').disabled=pending.length<2;
    const out=$('card-list');out.replaceChildren();
    for(const x of state.cards.filter(c=>accepted(c.topic)))out.append(row(x.front,name(byId.get(x.topic))+' · '+pretty(x.due),[btn('Eliminar',()=>del('cards',x.id))]));
    if(!out.children.length)emptyList(out,'Crea una tarjeta para empezar.');
  }
  function rateCard(ok){let c=state.cards.find(x=>x.id===cardId);if(!c||!revealed)return;c.step=ok?Math.min(c.step+1,intervals.length-1):0;c.due=addDays(today(),intervals[c.step]);cardId=null;revealed=false;save('Tarjeta repasada.');render()}
  function errors(){
    const summary=$('test-summary'),stats=$('test-stats'),out=$('auto-errors'),notes=$('my-errors');
    summary.replaceChildren();stats.replaceChildren();out.replaceChildren();notes.replaceChildren();
    for(const {exam,data} of selectedTests()){
      const h=(data?.history||[]).filter(x=>exam==='tai'||x.type==='test'),n=h.reduce((a,x)=>a+(x.total||0),0),c=h.reduce((a,x)=>a+(x.correct||0),0);
      const m=el('div');m.append(el('span',exams[exam]+' · '+h.length+' sesiones de test'),el('strong',n?Math.round(c/n*100)+' %':'Sin datos'),el('small',c+'/'+n+' aciertos'));summary.append(m);
      const group=new Map(),per=data?.topicStats||{};
      for(const t of topics.filter(t=>t.exam===exam)){const v=per[t.id];if(!v?.total)continue;const a=group.get(t.block)||{total:0,correct:0};a.total+=v.total;a.correct+=v.correct;group.set(t.block,a)}
      for(const [block,a] of group){let d=el('details',undefined,'st-auto-error');d.append(el('summary',exams[exam]+' · Bloque '+block+' · '+a.correct+'/'+a.total+' ('+Math.round(a.correct/a.total*100)+' %)'));
        for(const t of topics.filter(t=>t.exam===exam&&t.block===block&&per[t.id]?.total)){const a=per[t.id];d.append(row(link(name(t),t.path),a.correct+'/'+a.total+' aciertos · '+Math.round(a.correct/a.total*100)+' %'))}stats.append(d)}
      for(const x of Object.values(data?.missed||{})){
        const q=exam==='tai'?x.q:x;if(!q)continue;const question=exam==='tai'?q.enunciado:q.q,answer=exam==='tai'?q.opciones?.['ABCD'.indexOf(q.correcta)]:q.options?.[q.correct],explanation=exam==='tai'?q.explicacion:q.a;
        const id=exam==='tai'?'tai-'+q.bloque+'-'+q.tema:'cas-'+q.topic;
        const details=el('details',undefined,'st-auto-error');details.append(el('summary',exams[exam]+' · '+question),el('p','Respuesta correcta: '+(answer||'Consulta el entrenamiento.')),el('p',explanation||''));
        if(byId.has(id))details.append(link('Consultar tema',byId.get(id).path));out.append(details);
      }
    }
    if(!stats.children.length)emptyList(stats,'Completa un test para obtener estadísticas por tema y bloque.');
    if(!out.children.length)emptyList(out,'No hay fallos guardados. Se añadirán automáticamente tras corregir tests.');
    for(const x of state.notes.filter(x=>accepted(x.topic)))notes.append(row(x.what,name(byId.get(x.topic))+' · Corrección: '+x.fix,[btn('Eliminar',()=>del('notes',x.id))]));
    if(!notes.children.length)emptyList(notes,'Todavía no has anotado errores manualmente.');
  }
  function checks(){
    const out=$('checklist');out.replaceChildren();let checked=state.checks[today()]||[];
    checklist.forEach((v,i)=>{const l=el('label',undefined,'st-row'),c=el('input');c.type='checkbox';c.checked=checked.includes(i);c.onchange=()=>{let set=new Set(state.checks[today()]||[]);c.checked?set.add(i):set.delete(i);state.checks[today()]=[...set];save()};l.append(c,el('span',v));out.append(l)});
  }
  function render(){dashboard();({progress,plan,review,cards,errors,resources:checks}[active])()}
  function panel(id){active=id;root.querySelectorAll('[data-section]').forEach(x=>x.hidden=x.dataset.section!==id);root.querySelectorAll('[data-panel]').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.panel===id)));render()}
  function setup(){
    $('exam').value=state.exam;for(const id of ['plan-topic','log-topic','card-topic','error-topic'])selectTopic(id);
    $('plan-date').value=$('log-date').value=today();$('log-date').max=today();
    $('exam').onchange=()=>{state.exam=$('exam').value;cardId=null;revealed=false;for(const id of ['plan-topic','log-topic','card-topic','error-topic'])selectTopic(id);save();render()};
    root.querySelectorAll('[data-panel]').forEach(b=>b.onclick=()=>panel(b.dataset.panel));
    $('search').oninput=progress;$('filter').onchange=progress;$('review-filter').onchange=review;
    $('focus').onclick=()=>{const on=document.body.classList.toggle('st-focus-mode');$('focus').setAttribute('aria-pressed',String(on));$('focus').textContent=on?'Salir del modo concentración':'Modo concentración'};
    $('prev-week').onclick=()=>{week=addDays(week,-7);$('plan-date').value=week;plan()};$('next-week').onclick=()=>{week=addDays(week,7);$('plan-date').value=week;plan()};$('this-week').onclick=()=>{week=monday(today());$('plan-date').value=today();plan()};
    $('plan-form').onsubmit=e=>{e.preventDefault();const goal=$('plan-goal').value.trim();if(!goal)return;state.plan.push({id:uid(),topic:$('plan-topic').value,date:$('plan-date').value,goal,minutes:Number($('plan-min').value),done:false});week=monday($('plan-date').value);$('plan-goal').value='';save('Tarea añadida.');render()};
    $('log-form').onsubmit=e=>{e.preventDefault();state.logs.push({id:uid(),topic:$('log-topic').value,date:$('log-date').value,kind:$('log-kind').value,minutes:Number($('log-min').value)});week=monday($('log-date').value);save('Sesión registrada.');render()};
    $('card-form').onsubmit=e=>{e.preventDefault();const front=$('card-front').value.trim(),back=$('card-back').value.trim();if(!front||!back)return;state.cards.push({id:uid(),topic:$('card-topic').value,front,back,step:-1,due:today()});$('card-front').value=$('card-back').value='';save('Tarjeta creada.');render()};
    $('reveal').onclick=()=>{revealed=true;cards()};$('card-pass').onclick=()=>rateCard(true);$('card-fail').onclick=()=>rateCard(false);$('card-skip').onclick=()=>{const a=dueCards();cardId=a[(a.findIndex(x=>x.id===cardId)+1)%a.length]?.id;revealed=false;cards()};
    $('error-form').onsubmit=e=>{e.preventDefault();const what=$('error-what').value.trim(),fix=$('error-fix').value.trim();if(!what||!fix)return;state.notes.push({id:uid(),topic:$('error-topic').value,what,fix});$('error-what').value=$('error-fix').value='';save('Nota guardada.');render()};
    $('export').onclick=()=>{const a=el('a'),url=URL.createObjectURL(new Blob([JSON.stringify(state,null,2)],{type:'application/json'}));a.href=url;a.download='opos-progreso-'+today()+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
    $('import').onchange=async()=>{const file=$('import').files[0];$('import').value='';if(!file)return;try{if(file.size>5e6)throw Error('Archivo demasiado grande');const val=validate(JSON.parse(await file.text()));if(!confirm('¿Sustituir los datos actuales de estas herramientas por la copia?'))return;state=val;cardId=null;revealed=false;setup();save('Copia importada.');render()}catch(e){msg('No se ha importado: '+e.message)}};
    $('reset').onclick=()=>{if(!confirm('¿Eliminar el progreso de estas herramientas y restaurar las tarjetas iniciales? Los tests no se borrarán.'))return;state=empty();cardId=null;revealed=false;setup();save('Herramientas restablecidas.');render()};
  }
  function validate(v){
    const obj=x=>x&&typeof x==='object'&&!Array.isArray(x),str=(x,n)=>typeof x==='string'&&x.length>0&&x.length<=n,
      day=x=>typeof x==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(x)&&Number.isFinite(Date.parse(x+'T12:00:00')),
      steps=x=>Number.isInteger(x)&&x>=0&&x<intervals.length,minutes=(x,max)=>Number.isInteger(x)&&x>=1&&x<=max;
    if(!obj(v)||v.version!==1||!['all','tai','cas'].includes(v.exam)||!obj(v.progress)||!obj(v.checks))throw Error('Formato no reconocido');
    if(!Object.entries(v.progress).every(([k,x])=>byId.has(k)&&obj(x)&&Object.hasOwn(labels,x.status)&&x.status!=='pending'&&day(x.due)&&steps(x.step)))throw Error('Progreso no válido');
    const arr=(x,fn)=>Array.isArray(x)&&x.length<=20000&&new Set(x.map(a=>a?.id)).size===x.length&&x.every(a=>obj(a)&&str(a.id,100)&&byId.has(a.topic)&&fn(a));
    if(!arr(v.plan,x=>day(x.date)&&str(x.goal,160)&&minutes(x.minutes,600)&&typeof x.done==='boolean')||
       !arr(v.logs,x=>day(x.date)&&str(x.kind,40)&&minutes(x.minutes,720))||
       !arr(v.cards,x=>str(x.front,300)&&str(x.back,900)&&day(x.due)&&(x.step===-1||steps(x.step)))||
       !arr(v.notes,x=>str(x.what,500)&&str(x.fix,900))||
       !Object.entries(v.checks).every(([k,x])=>day(k)&&Array.isArray(x)&&x.every(i=>Number.isInteger(i)&&i>=0&&i<checklist.length)))throw Error('Datos no válidos');
    return v;
  }
  fetch(new URL('herramientas/temas.json',base)).then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(t=>{
    topics=t;byId=new Map(t.map(x=>[x.id,x]));
    try{state=validate(state)}catch{state=empty();msg('No se pudo leer el progreso anterior. No se ha sobrescrito.');}
    setup();render();
  }).catch(()=>msg('No se han podido cargar los temas. Recarga la página.'));
  window.addEventListener('storage',e=>{if(e.key==='tai-libre-v1'||e.key==='opos-castello-v1')render()});
})();
