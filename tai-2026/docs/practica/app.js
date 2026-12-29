'use strict';
const $=id=>document.getElementById(id);
const STORE='tai-libre-v1';
let data, mode='test', session=null, tick=null, state={history:[],missed:{}};
function read(key){try{return localStorage.getItem(key)}catch{return null}}
function write(key,value){try{localStorage.setItem(key,value)}catch{}}
try{const saved=JSON.parse(read(STORE)||'null');if(saved?.history&&saved?.missed)state=saved}catch{}
document.documentElement.dataset.theme=read(STORE+'-theme')||'light';
$('theme').onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;write(STORE+'-theme',t)};
const show=(id,on=true)=>$(id).hidden=!on;
const txt=(id,v)=>$(id).textContent=v;
const make=(tag,cls,text)=>{const a=document.createElement(tag);if(cls)a.className=cls;if(text!==undefined)a.textContent=text;return a};
const choice=(select,value,label)=>select.append(new Option(label,value));
const shuffle=arr=>{const a=[...arr];for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const pct=(a,b)=>b?Math.round(a/b*100)+' %':'—';
const record=()=>write(STORE,JSON.stringify(state));
function history(){
 const h=state.history;txt('sessions',h.length);txt('accuracy',pct(h.reduce((n,x)=>n+x.correct,0),h.reduce((n,x)=>n+x.total,0)));txt('misses',Object.keys(state.missed).length);
 $('history').replaceChildren(); if(!h.length){$('history').append(make('p','notice','Todavía no has terminado ninguna sesión.'));return}
 for(const x of h.slice(0,20)){const row=make('div','history-row');row.append(make('strong','',x.title),make('span','',x.correct+'/'+x.total+' aciertos · '+x.net.toFixed(2)+' netas'),make('small','',new Date(x.date).toLocaleString('es-ES')));$('history').append(row)}
}
$('clear').onclick=()=>{if(confirm('¿Borrar todos los resultados y fallos guardados en este navegador?')){state={history:[],missed:{}};record();history();configure()}};
function bank(){return $('edition').value==='reviewed'?data.reviewed:data.bank}
function cases(){return $('edition').value==='reviewed'?data.reviewedCases:data.cases}
function exams(){return $('edition').value==='reviewed'?[data.reviewedExam]:data.exams}
function pool(){const b=+$('block').value,t=+$('topic').value;return bank().filter(q=>(!b||q.bloque===b)&&(!t||q.tema===t))}
function topicChoices(){const b=$('block').value;$('topic').replaceChildren();choice($('topic'),0,'Todos los temas');if(b!=='0')for(const [id,title] of Object.entries(data.titles[b]))choice($('topic'),id,id+' · '+title)}
function configure(){
 if(!data)return;
 const isTest=mode==='test',isCase=mode==='case',isExam=mode==='exam',isError=mode==='errors';
 for(const [id,visible] of Object.entries({'block-field':isTest,'topic-field':isTest,'count-field':isTest||isError,'case-field':isCase,'exam-field':isExam,'track-field':isExam,'feedback-field':!isExam,edition:!isError}))show(id,visible);
 $('edition').closest('.field').hidden=isError;
 if(isCase){const old=$('case-select').value;$('case-select').replaceChildren();cases().forEach((c,i)=>choice($('case-select'),i,c.track+' · '+c.title));if(Number(old)<cases().length)$('case-select').value=old||'0'}
 if(isExam){const old=$('exam-select').value;$('exam-select').replaceChildren();exams().forEach((e,i)=>choice($('exam-select'),i,e.title));if(Number(old)<exams().length)$('exam-select').value=old||'0'}
 let n=0;if(isTest)n=pool().length;if(isError)n=Object.keys(state.missed).length;if(isCase)n=cases()[+$('case-select').value]?.questions.length||0;if(isExam)n=110;
 const requested=+$('count').value;
 let label=isExam?'120 minutos · 100 evaluables + 10 de reserva':isCase?'20 evaluables + 5 de reserva':n+' disponibles · '+(requested?Math.min(requested,n):n)+' seleccionadas';
 txt('available',label);$('start').disabled=!n;
}
document.querySelectorAll('.mode').forEach(button=>button.onclick=()=>{mode=button.dataset.mode;document.querySelectorAll('.mode').forEach(b=>{b.classList.toggle('active',b===button);b.setAttribute('aria-pressed',String(b===button))});configure()});
$('block').onchange=()=>{topicChoices();configure()};['edition','topic','count','case-select','exam-select','track','feedback'].forEach(id=>$(id).onchange=configure);
function fromQuestions(questions,options={}){return questions.map((q,i)=>({q,reserve:!!options.reserve&&i>=questions.length-options.reserve,part:options.part||'Test',context:options.context||[]}))}
$('config').onsubmit=e=>{
 e.preventDefault();if(!data)return;
 let items=[],title='',instant=$('feedback').value==='instant',seconds=0;
 if(mode==='test'){const p=pool(),n=+$('count').value||p.length;items=fromQuestions(shuffle(p).slice(0,n));title='Test · '+($('block').value==='0'?'Todos los bloques':'Bloque '+$('block').value)+($('topic').value==='0'?'':' · Tema '+$('topic').value)}
 if(mode==='errors'){const p=Object.values(state.missed),n=+$('count').value||p.length;items=shuffle(p).slice(0,n).map(x=>({...x,reserve:false}));title='Repaso de fallos'}
 if(mode==='case'){const c=cases()[+$('case-select').value];items=fromQuestions(c.questions,{part:c.track,context:c.context,reserve:c.reserve});title=c.title}
 if(mode==='exam'){const ex=exams()[+$('exam-select').value],c=ex.cases.find(x=>x.track===$('track').value);if(!c)return;items=[...fromQuestions(ex.questions,{part:'Primera parte · Teoría',reserve:ex.reserve}),...fromQuestions(c.questions,{part:'Segunda parte · '+c.track,context:c.context,reserve:c.reserve})];title=ex.title+' · '+c.track;instant=false;seconds=7200}
 if(!items.length)return;
 session={title,items,i:0,answers:Array(items.length).fill(null),flags:new Set(),instant,mode,seconds,deadline:seconds?Date.now()+seconds*1000:0,started:Date.now()};
 show('home',false);show('result',false);show('quiz');txt('quiz-title',title);txt('quiz-mode',mode==='exam'?'SIMULACRO CRONOMETRADO':mode==='case'?'SUPUESTO PRÁCTICO':'SESIÓN DE ESTUDIO');
 clearInterval(tick);show('timer',!!seconds);if(seconds){timer();tick=setInterval(timer,1000)}render();window.scrollTo(0,0);
};
function timer(){if(!session?.deadline)return;const s=Math.max(0,Math.ceil((session.deadline-Date.now())/1000));txt('timer',String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0'));if(!s)finish(true)}
function render(){
 const s=session,{q,reserve,part,context}=s.items[s.i],a=s.answers[s.i],correct='ABCD'.indexOf(q.correcta);
 txt('progress-text','Pregunta '+(s.i+1)+' de '+s.items.length);txt('answered',s.answers.filter(x=>x!==null).length+' contestadas');$('progress').max=s.items.length;$('progress').value=s.answers.filter(x=>x!==null).length;
 txt('question-meta',part+(reserve?' · Reserva':'')+(q.bloque?' · B'+q.bloque+' / T'+q.tema:''));txt('question',q.enunciado);
 show('context',context.length>0);$('context-text').replaceChildren(...context.map(c=>make('p','',c)));
 $('options').replaceChildren();
 q.opciones.forEach((v,i)=>{const b=make('button','option'+(i===a?' selected':''));b.type='button';b.setAttribute('aria-pressed',String(a===i));b.append(make('span','','ABCD'[i]),make('span','',v));if(s.instant&&a!==null){b.disabled=true;if(i===correct)b.classList.add('correct');if(i===a&&i!==correct)b.classList.add('wrong')}b.onclick=()=>{s.answers[s.i]=i;render()};$('options').append(b)});
 show('feedback-box',s.instant&&a!==null);if(s.instant&&a!==null){$('feedback-box').replaceChildren(make('strong',a===correct?'right':'wrong-text',a===correct?'Correcta. ':'Incorrecta. '),document.createTextNode(q.explicacion),make('div','notice','Referencia: '+q.fuente))}
 $('prev').disabled=s.i===0;$('blank').disabled=a===null||(s.instant&&a!==null);txt('flag',s.flags.has(s.i)?'Quitar marca':'Marcar para revisar');txt('next',s.i===s.items.length-1?'Finalizar →':'Siguiente →');
 $('numbers').replaceChildren();s.items.forEach((x,i)=>{const b=make('button','number'+(s.answers[i]!==null?' done':'')+(s.flags.has(i)?' flagged':'')+(i===s.i?' current':''),(i+1)+(x.reserve?'R':'')+(s.flags.has(i)?'◆':''));b.setAttribute('aria-label','Pregunta '+(i+1)+(x.reserve?', reserva':'')+(s.answers[i]!==null?', contestada':'')+(s.flags.has(i)?', marcada':''));if(i===s.i)b.setAttribute('aria-current','true');b.onclick=()=>{s.i=i;render()};$('numbers').append(b)});
}
$('prev').onclick=()=>{if(session.i>0){session.i--;render()}};
$('next').onclick=()=>{if(session.i<session.items.length-1){session.i++;render()}else finish()};
$('flag').onclick=()=>{const {flags,i}=session;flags.has(i)?flags.delete(i):flags.add(i);render()};
$('blank').onclick=()=>{session.answers[session.i]=null;render()};
$('finish').onclick=()=>finish();
$('leave').onclick=()=>{if(confirm('¿Abandonar esta sesión sin guardar resultados?')){clearInterval(tick);session=null;show('quiz',false);show('home');window.scrollTo(0,0)}};
function finish(auto=false){
 if(!session)return;const s=session;
 if(!auto&&!confirm('¿Finalizar y corregir? Las preguntas sin contestar se contabilizarán como blancas.'))return;
 clearInterval(tick);let correct=0,wrong=0,blank=0,reserveCorrect=0,reserveTotal=0;
 const breaks={};
 s.items.forEach((x,i)=>{
 const a=s.answers[i],ok=a==='ABCD'.indexOf(x.q.correcta),b=breaks[x.part]??=( {correct:0,wrong:0,blank:0});
 if(!x.reserve&&x.q.bloque&&x.q.tema){const key='tai-'+x.q.bloque+'-'+x.q.tema;const stat=(state.topicStats??={})[key]??={total:0,correct:0};stat.total++;if(ok)stat.correct++}
 if(x.reserve){reserveTotal++;if(ok)reserveCorrect++}else if(ok){correct++;b.correct++}else if(a===null){blank++;b.blank++}else{wrong++;b.wrong++}
 if(ok)delete state.missed[x.q.id];else if(a!==null)state.missed[x.q.id]=x;
 });
 const total=correct+wrong+blank,net=correct-wrong/3;s.result={correct,wrong,blank,total,net,reserveCorrect,reserveTotal,breaks};
 state.history.unshift({title:s.title,date:Date.now(),correct,total,net});state.history=state.history.slice(0,300);record();history();
 show('quiz',false);show('result');txt('result-title',s.title);$('score').replaceChildren();
 for(const [label,value] of [['Aciertos',correct+' / '+total],['Errores / blancas',wrong+' / '+blank],['Puntuación neta',net.toFixed(2)]]){let a=make('article');a.append(make('span','',label),make('strong','',value));$('score').append(a)}
 const parts=Object.entries(breaks).filter(([_,v])=>v.correct+v.wrong+v.blank).map(([k,v])=>k+': '+(v.correct-v.wrong/3).toFixed(2)+' netas').join(' · ');
 txt('score-note','Acierto +1, error −1/3, blanco 0. '+(reserveTotal?'Reservas aparte: '+reserveCorrect+'/'+reserveTotal+' aciertos. ':'')+parts+'. Puntuación de práctica, no nota oficial transformada ni corte de aprobado.');
 $('filter').value='all';review();window.scrollTo(0,0)
}
function review(){
 const f=$('filter').value,s=session;if(!s)return;$('review-list').replaceChildren();
 s.items.forEach((x,i)=>{const q=x.q,a=s.answers[i],k='ABCD'.indexOf(q.correcta),ok=a===k;if((f==='wrong'&&ok)||(f==='reserve'&&!x.reserve))return;
 const c=make('article','review-card');c.append(make('small','',x.part+(x.reserve?' · Reserva':'')+(q.bloque?' · B'+q.bloque+'/T'+q.tema:'')),make('h3','',(i+1)+'. '+q.enunciado),make('p',ok?'right':'wrong-text','Tu respuesta: '+(a===null?'En blanco':'ABCD'[a]+'. '+q.opciones[a])),make('p','right','Correcta: '+q.correcta+'. '+q.opciones[k]),make('p','',q.explicacion),make('small','','Referencia: '+q.fuente));$('review-list').append(c);
 });
}
$('filter').onchange=review;$('back').onclick=()=>{session=null;show('result',false);show('home');configure();window.scrollTo(0,0)};
history();
fetch('data/bank.json').then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.json()}).then(d=>{data=d;txt('total',d.reviewed.length);txt('load-status','Banco cargado');topicChoices();configure();if(location.hash==='#errores')document.querySelector('[data-mode=errors]').click()}).catch(e=>{txt('load-status','No se pudo cargar el banco. Recarga la página.');console.error(e)});
