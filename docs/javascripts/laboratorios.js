(()=>{
'use strict';const root=document.getElementById('lab-app');if(!root)return;
const $=id=>document.getElementById('lab-'+id),e=(tag,txt)=>{let x=document.createElement(tag);x.textContent=txt;return x},rand=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
const bank={
linux:[
 ['Muestra el directorio de trabajo actual.','Usuario en /home/tecnico.',['pwd'],'/home/tecnico','pwd muestra el directorio actual.'],
 ['Lista todos los ficheros, incluidos los ocultos, en formato largo.','Directorio: .config, informe.txt, datos.csv.',['ls -la','ls -al','ls -l -a','ls -a -l'],'drwx------ .config\n-rw-r--r-- informe.txt\n-rw-r--r-- datos.csv','-l es formato largo; -a incluye ocultos.'],
 ['Busca líneas que contienen ERROR en el fichero app.log.','Contenido: INFO inicio\nERROR conexión\nINFO fin',['grep ERROR app.log','grep "ERROR" app.log',"grep 'ERROR' app.log"],'ERROR conexión','grep busca coincidencias textuales.'],
 ['Muestra el espacio libre de los sistemas de archivos en formato legible.','Montajes ficticios: / y /home.',['df -h','df --human-readable'],'Filesystem  Size Used Avail\n/dev/sda1   80G  34G  46G','df consulta sistemas de archivos; du calcula uso de directorios.'],
 ['Consulta la IP de las interfaces.','eth0: 192.168.10.15/24.',['ip addr','ip address','ip a','ip addr show'],'eth0 inet 192.168.10.15/24','ip addr consulta direcciones sin cambiar configuración.']
],
powershell:[
 ['Lista los procesos en ejecución.','Equipo ficticio con explorer y powershell.',['Get-Process','gps'],'Handles  ProcessName\n  202    explorer\n  120    powershell','Get-Process devuelve objetos de proceso.'],
 ['Consulta el estado del servicio Spooler.','Impresión: servicio detenido.',['Get-Service Spooler','Get-Service -Name Spooler'],'Status   Name\nStopped  Spooler','Get-Service consulta servicios sin alterarlos.'],
 ['Muestra la configuración IP del equipo.','Equipo Windows de laboratorio.',['Get-NetIPConfiguration','ipconfig'],'Interface: Ethernet\nIPv4: 192.168.10.20','El cmdlet obtiene objetos de configuración; ipconfig es una alternativa de consola.'],
 ['Lista el contenido de C:\\Temp.','C:\\Temp contiene informe.txt.',['Get-ChildItem C:\\Temp','Get-ChildItem -Path C:\\Temp','dir C:\\Temp'],'Mode  Name\n-a--- informe.txt','Get-ChildItem enumera elementos del contenedor.']
],
normal:[
 ['¿Qué forma normal exige atributos atómicos y elimina grupos repetidos?','Alumno(id, nombre, teléfonos como lista)',['1fn','1nf','primera forma normal'],'1FN','Representa cada teléfono como fila en una tabla relacionada.'],
 ['¿Qué forma normal elimina dependencias parciales de una clave compuesta?','Matrícula(alumno, curso, nombreAlumno, nota); clave (alumno, curso).',['2fn','2nf','segunda forma normal'],'2FN','nombreAlumno depende solo de alumno; debe estar en Alumno.'],
 ['¿Qué forma normal elimina dependencias transitivas de atributos no clave?','Equipo(id, idDepartamento, nombreDepartamento).',['3fn','3nf','tercera forma normal'],'3FN','Departamento debe ser tabla independiente; el nombre depende de su clave, no del equipo.']
],
structures:[
 ['¿Qué devuelve pop() si se insertan A, B y C en una pila en ese orden?','Pila vacía al comienzo.',['c'],'C','LIFO: último en entrar, primero en salir.'],
 ['¿Qué elemento sale primero de una cola FIFO al insertar A, B y C?','Cola vacía al comienzo.',['a'],'A','FIFO: primero en entrar, primero en salir.'],
 ['¿Qué estructura de datos admite relaciones padre e hijo?','Nodos con una raíz, sin ciclos.',['arbol','árbol'],'Árbol','La jerarquía se expresa con aristas entre padres e hijos.']
],
flow:[
 ['¿Qué valor final toma s?','Inicio → s=0 → i=1\n¿i ≤ 4? Sí → s=s+i → i=i+1 → volver\nNo → mostrar s → Fin',['10'],'10','Suma 1+2+3+4 = 10.'],
 ['¿Qué rama sigue el flujo si n vale 7?','Inicio → ¿n % 2 == 0? → Sí: par; No: impar → Fin',['impar'],'impar','El resto de 7/2 es 1.'],
 ['¿Cuántas llamadas recursivas adicionales realiza f(3) antes de llegar al caso base?','f(n): si n==0 devuelve 1; si no devuelve n*f(n-1)',['3'],'3','f(3) llama a f(2), f(1) y f(0).']
],
ntfs:[
 ['¿Qué permiso efectivo resulta al acceder por red?','Compartición: Lectura. NTFS: Modificar. Sin denegaciones, mismo usuario.',['lectura','leer'],'Lectura','El acceso remoto debe superar tanto compartición como NTFS; se aplica la combinación más restrictiva.'],
 ['¿Puede un usuario leer un archivo local si solo tiene permiso NTFS Lectura?','No hay denegaciones ni otras restricciones.',['si','sí'],'Sí','La lectura permite consultar contenido; no modificarlo.'],
 ['¿Qué principio recomienda dar solo los permisos necesarios?','Empleado necesita leer informes, no editarlos.',['minimo privilegio','mínimo privilegio','principio de minimo privilegio'],'Mínimo privilegio','Asigna acceso conforme a necesidad y revisa pertenencia a grupos.']
],
osi:[
 ['¿En qué capa OSI opera principalmente el direccionamiento IP?','Paquetes entre redes.',['3','red','capa 3'],'Capa 3, red','IP proporciona direccionamiento lógico y enrutamiento.'],
 ['¿Qué capa usa puertos TCP y UDP?','Identifica servicio o flujo de aplicación.',['4','transporte','capa 4'],'Capa 4, transporte','Los puertos pertenecen a los protocolos de transporte.'],
 ['¿Qué capa usa direcciones MAC en Ethernet?','Tramas de LAN.',['2','enlace','capa 2','enlace de datos'],'Capa 2, enlace','Las tramas se entregan en el enlace local mediante MAC.']
],
regex:[
 ['¿Qué cadena coincide completamente con ^[0-9]{3}$?','Opciones: 12, 123, A123, 1234.',['123'],'123','Los anclajes exigen exactamente tres dígitos.'],
 ['¿Qué cadena coincide con ^a+b$?','Opciones: b, abba, aaab, axb.',['aaab'],'aaab','+ exige una o más a, seguidas de b.'],
 ['¿Qué patrón representa una cadena de tres letras ASCII mayúsculas?','Ejemplos válidos: ABC, XYZ.',['^[A-Z]{3}$'],'^[A-Z]{3}$','El rango y el cuantificador limitan el total a tres caracteres.']
],
support:[
 ['¿Qué servicio comprobarías primero?','El equipo alcanza 8.8.8.8 por IP, pero falla al resolver nombres; otros equipos funcionan.',['dns','resolucion dns','resolución dns'],'DNS','Comprueba configuración DNS, nslookup y conectividad al resolvedor.'],
 ['¿Qué comprobarías primero en el equipo?','Una impresora de red funciona para otros usuarios, pero un usuario no puede imprimir.',['cola de impresion','cola de impresión','spooler','configuracion local','configuración local'],'Cola y configuración local','Acota el fallo al equipo: cola, servicio, conexión y permisos antes de modificar la impresora.'],
 ['¿Qué acción inmediata es prudente ante un mensaje de phishing?','Correo solicita credenciales con enlace no esperado.',['reportar','notificar','no abrir y reportar','reportar phishing'],'No pulsar y reportar','Utiliza canal oficial de seguridad; no introduzcas credenciales.']
]
};
const rows=[{id:1,estado:'Abierto',dias:6},{id:2,estado:'Cerrado',dias:2},{id:3,estado:'Abierto',dias:4},{id:4,estado:'Abierto',dias:1},{id:5,estado:'Cerrado',dias:8}];
const sqls=[
 ['Devuelve el id de los tickets con dias >= 4, ordenados por id.','SELECT id FROM tickets WHERE dias >= 4 ORDER BY id'],
 ['Cuenta las filas cuyo estado es Abierto.','SELECT COUNT(*) FROM tickets WHERE estado = \'Abierto\''],
 ['Suma los días de los tickets cerrados.','SELECT SUM(dias) FROM tickets WHERE estado = \'Cerrado\''],
 ['Devuelve id y dias de todos los tickets, de mayor a menor dias.','SELECT id, dias FROM tickets ORDER BY dias DESC']
];
function query(s){let m=s.trim().replace(/;$/,'').match(/^SELECT\s+(.+?)\s+FROM\s+tickets(?:\s+WHERE\s+(id|estado|dias)\s*(>=|<=|<>|!=|=|>|<)\s*(\d+|'[^']*'))?(?:\s+ORDER\s+BY\s+(id|estado|dias)(?:\s+(ASC|DESC))?)?$/i);if(!m)throw Error('Solo se admite SELECT de tickets, filtro WHERE simple y ORDER BY.');let [,cols,key,op,val,sort,dir]=m;let a=[...rows];if(key){key=key.toLowerCase();val=val.startsWith("'")?val.slice(1,-1):Number(val);if(typeof rows[0][key]!==typeof val)throw Error('Tipo de dato incompatible con la columna.');a=a.filter(r=>({'>=':r[key]>=val,'<=':r[key]<=val,'<>':r[key]!==val,'!=':r[key]!==val,'=':r[key]===val,'>':r[key]>val,'<':r[key]<val})[op])}if(sort){sort=sort.toLowerCase();a.sort((x,y)=>(typeof x[sort]==='number'?x[sort]-y[sort]:x[sort].localeCompare(y[sort]))*(dir?.toUpperCase()==='DESC'?-1:1))}let ag=cols.match(/^(COUNT|SUM|AVG)\s*\(\s*(\*|id|dias|estado)\s*\)$/i);if(ag){let [,f,col]=ag;f=f.toUpperCase();col=col.toLowerCase();if(f==='COUNT')return [[a.length]];if(!['id','dias'].includes(col))throw Error('SUM y AVG necesitan una columna numérica.');let sum=a.reduce((n,r)=>n+r[col],0);return [[a.length?(f==='SUM'?sum:sum/a.length):null]]}let fields=cols==='*'?['id','estado','dias']:cols.toLowerCase().split(',').map(x=>x.trim());if(fields.some(k=>!Object.hasOwn(rows[0],k)))throw Error('Columna no admitida.');return a.map(r=>fields.map(k=>r[k]));}
let index={},current=null,done=false,stats={correct:0,total:0};try{stats=JSON.parse(localStorage.getItem('opos-labs-v1')||'null')||stats}catch{}
const normalize=s=>s.trim().toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu,'').replace(/\s+/g,' ');
function count(){ $('count').textContent=stats.correct+'/'+stats.total+' ejercicios acertados en esta sección.'}
function set(){let k=$('kind').value;done=false;$('feedback').replaceChildren();$('context').replaceChildren();$('answer').value='';$('form').hidden=k==='web';$('web').hidden=k!=='web';let i=index[k]??=0;
 if(k==='sql'){let q=sqls[i%sqls.length];current={k,q:q[0],solution:q[1]};$('context').append(e('pre','tickets(id, estado, dias)\n'+rows.map(r=>Object.values(r).join(' | ')).join('\n')))}
 else if(k==='bases'){let n=rand(16,255),base=[2,8,16][i%3];current={k,q:'Convierte '+n+' decimal a base '+base+' (sin prefijo).',answers:[n.toString(base)],solution:n.toString(base).toUpperCase(),why:'Divide sucesivamente entre la base; lee los restos de último a primero.'}}
 else if(k==='network'){let p=rand(24,30),size=2**(32-p),a=rand(1,240),h=rand(1,254),network=Math.floor(h/size)*size;current={k,q:'Calcula la dirección de red de 192.168.'+a+'.'+h+'/'+p,answers:['192.168.'+a+'.'+network],solution:'192.168.'+a+'.'+network,why:'Tamaño de bloque '+size+'; broadcast '+(network+size-1)+'.'}}
 else if(k==='web'){current={k,q:'Crea una página con un encabezado, un botón y un contador que aumente al pulsarlo.'};$('code').value='<h1>Contador</h1>\n<button id="incrementar">Sumar</button>\n<p id="n">0</p>\n<style>button { padding: .5rem; }</style>\n<script>\n// Añade aquí un manejador de clic.\n<\/script>';$('frame').srcdoc='';}
 else{let q=bank[k][i%bank[k].length];current={k,q:q[0],answers:q[2],solution:q[3],why:q[4]};$('context').append(e('pre',q[1]))}
 $('question').textContent=current.q;count()}
function check(show){let q=current;if(!q||q.k==='web')return;let ans=$('answer').value,ok=false,result='';
 if(q.k==='sql'){try{let got=query(show?q.solution:ans),expected=query(q.solution);ok=JSON.stringify(got)===JSON.stringify(expected);result='Filas devueltas: '+JSON.stringify(got); }catch(err){result=err.message}}
 else{ok=q.answers.some(a=>q.k==='regex'?a===ans.trim():q.k==='linux'?a===ans.trim().replace(/\s+/g,' '):normalize(a)===normalize(ans));result=q.why||''}
 $('feedback').replaceChildren(e('strong',show?'Solución':ok?'Correcto':'Revisa el resultado'),e('p','Respuesta esperada: '+q.solution),e('p',result));
 if(!show&&!done){stats.total++;if(ok)stats.correct++;done=true;try{localStorage.setItem('opos-labs-v1',JSON.stringify(stats))}catch{}count()}if(show)done=true;
}
$('kind').onchange=set;$('new').onclick=()=>{let k=$('kind').value;index[k]=(index[k]??0)+1;set()};$('form').onsubmit=ev=>{ev.preventDefault();check(false)};$('solution').onclick=()=>check(true);
$('preview').onclick=()=>{$('frame').srcdoc='<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; img-src data:; connect-src \'none\'; form-action \'none\'; base-uri \'none\'">'+$('code').value;};set();
})();
