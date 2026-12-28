#!/usr/bin/env python3
"""Genera material de práctica reproducible desde asociaciones revisables y casos parametrizados.
No equivale a 7.100 preguntas conceptualmente independientes. Semilla estable, sin servicios externos.
"""
from pathlib import Path
import random, re, json, itertools, math, ipaddress, sqlite3, collections
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'/'entrenamiento'
R=random.Random(20261228)
BLET='ABCD'
COUNTS={1:9,2:6,3:9,4:10}
def q(stem, correct, wrong, exp, source, kind='asociación', difficulty='media'):
    correct=str(correct)
    opts=[correct]+list(dict.fromkeys(str(x) for x in wrong if str(x)!=correct))
    if len(opts)<4: raise ValueError((stem, opts))
    opts=opts[:4]; R.shuffle(opts)
    return dict(enunciado=stem, opciones=opts, correcta=BLET[opts.index(correct)], explicacion=exp, fuente=source, tipo=kind, dificultad=difficulty)
def num(stem, value, wrong, explain, source, kind='cálculo'):
    return q(stem,str(value),[str(x) for x in wrong],explain,source,kind,'alta')
def number_options(v):
    return [v+1,max(0,v-1),v+2,v+3,v+4]
def load_groups():
    groups=[]
    for b,n in COUNTS.items():
        topic=None; g=None; per=collections.Counter()
        for line in (DATA/f'bloque-{b:02}.txt').read_text().splitlines():
            if line.startswith('# '):
                s,t=line[2:].split(' | ',1); topic=int(s); title=t
            elif line.startswith('@ '):
                g=dict(b=b,t=topic,title=title,group=line[2:],pairs=[])
                groups.append(g);per[topic]+=1
            elif line.strip():
                a,c=line.split(' | ',1);g['pairs'].append((a,c))
        assert per=={i:5 for i in range(1,n+1)},per
    assert len(groups)==170
    assert all(len(g['pairs'])==4 and len(set(a for a,c in g['pairs']))==4 and len(set(c for a,c in g['pairs']))==4 for g in groups)
    return groups
def generate_group(g):
    a,d=map(list,zip(*g['pairs'])); prefix=g['group']; source=f"Bloque {g['b']}, tema {g['t']} · {prefix}"
    train=[]; held=[]
    def explanation(indices): return '; '.join(f'{a[i]}: {d[i]}' for i in indices)+'.'
    def association(i,j): return a[i]+' — '+d[j]
    # eight direct recall / mapping tasks
    for i in range(4):
        others=[j for j in range(4) if j!=i]
        train.append(q(f'{prefix}. ¿Qué concepto o referencia corresponde a «{d[i]}»?',a[i],[a[j] for j in others],explanation([i]),source,'reconocimiento','básica'))
        train.append(q(f'{prefix}. ¿Qué descripción corresponde a {a[i]}?',d[i],[d[j] for j in others],explanation([i]),source,'comprensión','básica'))
    # six pair comparisons, exact assignments instead of mere option order
    for i,j in itertools.combinations(range(4),2):
        k,l=[x for x in range(4) if x not in (i,j)]
        f=lambda u,v: f'{a[i]}: {d[u]}; {a[j]}: {d[v]}'
        train.append(q(f'{prefix}. Selecciona la asignación correcta para {a[i]} y {a[j]}.',f(i,j),[f(j,i),f(i,k),f(l,j)],explanation([i,j]),source,'comparación','media'))
    # four mistaken associations; each wrong relation unique
    for i in range(4):
        j=(i+1)%4; others=[k for k in range(4) if k!=i]
        train.append(q(f'{prefix}. Señala la asociación INCORRECTA (serie {i+1}).',association(i,j),[association(k,k) for k in others],f'{a[i]} corresponde a {d[i]}, no a {d[j]}.',source,'contraste','media'))
    # two ordered triple tasks
    for i,j,k in [(0,1,2),(1,2,3)]:
        f=lambda u,v,w: f'{a[u]} / {a[v]} / {a[w]}'
        train.append(q(f'{prefix}. Identifica, en este orden, los tres elementos: (1) {d[i]}; (2) {d[j]}; (3) {d[k]}.',f(i,j,k),[f(j,i,k),f(i,k,j),f(k,j,i)],explanation([i,j,k]),source,'relación múltiple','alta'))
    # ten exam variants, held-out question stems, shared conceptual base disclosed
    for i in range(4):
        j,k,l=[x for x in range(4) if x!=i]
        f=lambda v,w: f'{a[v]} — {d[w]}'
        held.append(q(f'{prefix}. ¿Cuál de estas relaciones es correcta para {a[i]}?',f(i,i),[f(i,j),f(i,k),f(i,l)],explanation([i]),source,'relación reservada','media'))
    for i,j in itertools.combinations(range(4),2):
        k,l=[x for x in range(4) if x not in (i,j)]
        f=lambda x,y: f'{a[x]} y {a[y]}'
        held.append(q(f'{prefix}. ¿Qué dos elementos corresponden respectivamente a «{d[i]}» y «{d[j]}»?',f(i,j),[f(j,i),f(k,j),f(i,l)],explanation([i,j]),source,'comparación reservada','media'))
    assert len(train)==20 and len(held)==10
    return train,held
def bank():
    train=collections.defaultdict(list); held=collections.defaultdict(list)
    for g in load_groups():
        a,b=generate_group(g)
        train[g['b'],g['t']].extend(a);held[g['b'],g['t']].extend(b)
    for pool,tag in [(train,'B'),(held,'R')]:
        for (b,t),items in pool.items():
            R.shuffle(items)
            for i,item in enumerate(items,1):
                item.update(id=f'{tag}{b}.{t:02}.{i:03}',bloque=b,tema=t)
    assert sum(map(len,train.values()))==3400 and sum(map(len,held.values()))==1700
    return train,held
def choose_count(stem, value, exp, src):
    return num(stem,value,number_options(value),exp,src)
def dev_case(n):
    # variable records, all SQL evaluated in SQLite; no external data
    rng=random.Random(12000+n); dep=['Registro','Contratación','Personal','Archivo','Ayudas'][n%5]
    names=['Alta','Revisión','Resuelto']; rows=[]
    for i in range(1,9):
        rows.append((i,1+(i+n)%3, names[(i*2+n)%3], rng.randint(8,99)))
    db=sqlite3.connect(':memory:')
    db.executescript('CREATE TABLE unidad(id INTEGER PRIMARY KEY, nombre TEXT); INSERT INTO unidad VALUES (1,"Norte"),(2,"Centro"),(3,"Sur"); CREATE TABLE expediente(id INTEGER PRIMARY KEY, unidad_id INTEGER NOT NULL REFERENCES unidad(id), estado TEXT NOT NULL, dias INTEGER NOT NULL CHECK(dias>=0));')
    db.executemany('INSERT INTO expediente VALUES (?,?,?,?)',rows)
    db.execute('PRAGMA foreign_keys=ON')
    lim=30+n%25; u=1+n%3; target=names[n%3]
    title=f'Desarrollo {n:02} · Plataforma de {dep.lower()}'
    ctx=[f'La unidad de {dep.lower()} mantiene un aplicativo de expedientes con API HTTP, frontend HTML/JavaScript, Git y SQLite 3 en este laboratorio. Se trabaja con una copia de pruebas ficticia. La tabla unidad tiene identificadores 1 (Norte), 2 (Centro), 3 (Sur).',
         'expediente(id INTEGER PRIMARY KEY, unidad_id INTEGER NOT NULL REFERENCES unidad(id), estado TEXT NOT NULL, dias INTEGER NOT NULL CHECK(dias>=0))',
         'Datos: id | unidad_id | estado | dias']
    ctx.extend(' | '.join(map(str,row)) for row in rows)
    ctx.append(f'Para las consultas se usa el umbral {lim} días y unidad {u}; el estado de referencia es {target}. Los lenguajes y herramientas se indican en cada pregunta. No se suponen filas adicionales.')
    out=[]; src='II.5 / III.1–3 · SQL y modelado'
    def scalar(sql):
        v=db.execute(sql).fetchone()[0]; return v
    for sql,label,why in [
        (f'SELECT COUNT(*) FROM expediente WHERE dias>{lim}', 'número de filas', 'COUNT(*) cuenta las filas filtradas.'),
        (f'SELECT SUM(dias) FROM expediente WHERE unidad_id={u}', 'suma de días', 'SUM agrega dias solo en la unidad filtrada.'),
        (f'SELECT MAX(dias) FROM expediente WHERE estado=\'{target}\'', 'máximo', 'MAX encuentra el valor mayor en el subconjunto.'),
        (f'SELECT COUNT(DISTINCT estado) FROM expediente WHERE unidad_id={u}', 'conteo de estados distintos', 'DISTINCT elimina duplicados antes del conteo.'),
        (f'SELECT MIN(dias) FROM expediente WHERE unidad_id={u}', 'mínimo', 'MIN devuelve el valor menor de la unidad.'),
        (f'SELECT COUNT(*) FROM expediente WHERE dias<={lim} AND estado=\'{target}\'', 'conteo filtrado','AND exige cumplir ambas condiciones.'),
        ('SELECT COUNT(*) FROM expediente e INNER JOIN unidad u ON e.unidad_id=u.id','número de filas de la unión','Cada expediente referencia exactamente una unidad existente.'),
        (f'SELECT COUNT(*) FROM (SELECT unidad_id FROM expediente GROUP BY unidad_id HAVING SUM(dias)>{lim*2})','número de grupos','HAVING filtra las unidades tras calcular la suma.')
    ]:
        v=scalar(sql);out.append(choose_count(f'¿Qué {label} devuelve {sql}; ?',v,f'{why} Con los datos del caso el resultado es {v}.',src))
    db.close()
    out.extend([
        q('Se intenta registrar otro expediente con id=1. ¿Qué restricción lo impide?', 'PRIMARY KEY',['CHECK de dias','FOREIGN KEY de unidad_id','ORDER BY'],'La clave primaria impide repetir el identificador.',src,'aplicación'),
        q('Se introduce un expediente con unidad_id=99. Con claves foráneas activadas, ¿qué ocurre?', 'Se rechaza porque la unidad no existe',['Se crea automáticamente la unidad','Se cambia a unidad 1','Se ignora la restricción'],'La clave foránea exige una unidad existente.',src,'aplicación'),
        q('Se intenta guardar dias=-1. ¿Qué restricción impide el registro?', 'CHECK(dias>=0)',['PRIMARY KEY','FOREIGN KEY','DISTINCT'],'La condición de dominio exige un valor no negativo.',src,'aplicación'),
    ])
    x=rows[0][3];y=rows[1][3];k=2+n%4
    src2='III.2 · Evaluación de código'
    val=sum(i*k for i in range(1,4))
    out.append(choose_count(f'Python 3: ¿qué imprime print(sum(i*{k} for i in range(1,4)))?',val,f'Los tres términos son {k}, {2*k} y {3*k}; suman {val}.',src2))
    v=x%k+y//k
    out.append(choose_count(f'Python 3: con a={x}, b={y}, ¿qué devuelve a % {k} + b // {k}?',v,f'Resto de a: {x%k}; división entera de b: {y//k}; suma {v}.',src2))
    v=(x+y)%7
    out.append(choose_count(f'Java: int a={x}, b={y}; ¿cuál es el valor de (a+b)%7?',v,f'La suma es {x+y}; el resto entero al dividir por 7 es {v}.',src2))
    v=len([r for r in rows if r[3]>lim])
    out.append(choose_count(f'Python: expedientes contiene las 8 filas como tuplas. ¿Qué devuelve len([e for e in expedientes if e[3]>{lim}])?',v,f'La comprensión conserva {v} filas que superan el umbral.',src2))
    extra=[
        ('La API debe recuperar el expediente sin modificarlo. ¿Qué método es apropiado?','GET',['POST','PATCH','DELETE'],'GET solicita una representación con intención de lectura.','III.6'),
        ('La API crea un expediente y devuelve URI del recurso creado. ¿Qué código expresa la creación?','201',['204','304','404'],'201 indica creación de recurso.','III.6'),
        ('El cliente autenticado carece del permiso requerido y servidor rechaza la petición. ¿Qué estado corresponde?','403',['201','304','502'],'403 indica rechazo a petición entendida.','III.6'),
        ('Para evitar que datos del formulario alteren estructura de consulta SQL, ¿qué técnica corresponde?','Consultas parametrizadas',['Concatenación de cadenas','Ordenación de filas','Formato CSS'],'Separa valores de la consulta.','III.8'),
        ('El campo de estado debe identificarse mediante su etiqueta al navegar con tecnología de asistencia. ¿Qué asociación HTML procede?','label for con id del control',['div con color','placeholder como único nombre','br antes del input'],'label asociado aporta nombre accesible al control.','III.7–8'),
        ('Se quiere registrar una instantánea del índice Git tras revisar los cambios. ¿Qué orden se utiliza?','git commit',['git fetch','git pull','git status'],'commit crea la instantánea a partir de cambios preparados.','III.9'),
        ('Se quiere verificar que API y repositorio de datos interactúan correctamente. ¿Qué prueba es la más específica?','Integración',['Unitaria de función aislada','Prueba de tipografía','Prueba estática de nombres'],'Integración verifica interacción de componentes.','III.9'),
        ('Una respuesta con datos personales no debe almacenarse en cachés. ¿Qué directiva HTTP es apropiada?','Cache-Control: no-store',['Cache-Control: public','Cache-Control: max-age=86400','Vary: Accept-Language'],'no-store indica no almacenamiento.','III.6 / IV.8'),
        ('El frontend recibe un resultado asíncrono JavaScript. ¿Qué objeto representa el resultado futuro?','Promise',['ArrayBuffer','HTMLLabelElement','RegExp'],'Promise representa resolución o rechazo futuro.','III.7'),
        ('Antes de mostrar texto procedente de ciudadanos como contenido de una página, ¿qué medida previene interpretarlo como script?','Codificación contextual o API segura de texto',['Concatenar HTML sin tratar','Cambiar color del texto','Eliminar hoja CSS'],'Tratar el dato como texto impide interpretarlo como marcado activo.','III.8'),
    ]
    # choose a deterministic varied ordering for the scenario questions
    rng.shuffle(extra)
    for s,c,w,e,t in extra: out.append(q(s,c,w,e,'Tema '+t,'aplicación','media'))
    assert len(out)==25,len(out)
    # question order non-constant, keep first 20 and last 5 as reserves
    rng.shuffle(out)
    return dict(title=title,context=ctx,questions=out,track='desarrollo',number=n)
def sys_case(n):
    rng=random.Random(24000+n)
    dep=['Biblioteca','Registro','Archivo','Formación','Servicios'][n%5]
    p=24+n%5; octet=(n*7)%240; hostoffset=2+n%(2**(32-p)-3)
    base=ipaddress.IPv4Network(f'10.{octet}.{n%200}.0/{p}',strict=False)
    ip=base.network_address+hostoffset
    disk=4+n%5; size=2+n%5; raid=5 if n%2 else 6
    backup=200+11*n; speed=100+25*(n%5)
    dur=backup*8*1000/speed
    perm=0o600+(2*(n%4))*0o10+2*(n%4)
    users=20+n*3
    title=f'Sistemas {n:02} · Infraestructura de {dep.lower()}'
    ctx=[f'Sede de {dep.lower()}, {users} puestos. La VLAN de usuarios usa {base}; un puesto dispone de {ip}/{p}. Puerta de enlace {base.network_address+1}. El servidor Linux usa systemd y Docker; el servidor Windows pertenece a un dominio.',
         f'Almacenamiento: {disk} discos de {size} TB iguales, RAID {raid}, sin reserva adicional (ignorar overhead). Copia: {backup} GB decimales, tasa útil constante {speed} Mbit/s, sin compresión. Un fichero de ensayo tiene permisos octales {perm:o}.',
         'Se aplican segmentación, control de accesos y procedimientos de cambio. Para IPv4 se usan subredes convencionales con red y broadcast reservados. Unidades decimales excepto permisos octales.']
    out=[]; src='IV.7 · IPv4 y routing'
    addr=str(base.network_address); broadcast=str(base.broadcast_address); first=str(base.network_address+1); last=str(base.broadcast_address-1)
    out.append(q(f'¿Cuál es la dirección de red del puesto {ip}/{p}?',addr,[str(ip),broadcast,first],f'AND entre dirección y máscara da {addr}.',src,'cálculo','alta'))
    out.append(q(f'¿Cuál es el broadcast de {base}?',broadcast,[addr,first,last],f'Activar los bits de host produce {broadcast}.',src,'cálculo','alta'))
    hosts=base.num_addresses-2
    out.append(num(f'¿Cuántas direcciones de host convencionales admite {base}?',hosts,[hosts+2,hosts+1,hosts//2],f'2^(32−{p}) − 2 = {hosts}.',src))
    out.append(q(f'¿Qué máscara decimal corresponde a /{p}?',str(base.netmask),[str(ipaddress.IPv4Network(f'0.0.0.0/{x}').netmask) for x in range(24,30) if x!=p],f'El prefijo de {p} bits equivale a {base.netmask}.',src,'cálculo','alta'))
    out.append(q(f'¿Cuál es el último host utilizable de {base}?',last,[broadcast,addr,first],f'Es una dirección inferior al broadcast: {last}.',src,'cálculo','alta'))
    newp=p+2
    out.append(num(f'Si se divide {base} en cuatro subredes iguales, ¿qué prefijo resultante se usa?',newp,[p,p+1,p+3],f'Cuatro subredes requieren dos bits adicionales; /{newp}.',src))
    out.append(num(f'¿Cuántos hosts convencionales caben en cada subred /{newp}?',2**(32-newp)-2,[2**(32-newp),2**(32-newp)-1,2**(32-newp+1)-2],f'2^(32−{newp})−2 = {2**(32-newp)-2}.',src))
    capacity=(disk-(1 if raid==5 else 2))*size
    out.append(num(f'En el RAID {raid} de {disk} discos, ¿cuántos TB útiles teóricos hay?',capacity,[disk*size,(disk-(2 if raid==5 else 1))*size,capacity+1],f'RAID {raid} reserva capacidad equivalente a {1 if raid==5 else 2} discos; quedan {capacity} TB.','IV.2'))
    secs=round(dur)
    out.append(num(f'¿Tiempo mínimo aproximado de la copia de {backup} GB a {speed} Mbit/s, en segundos redondeados?',secs,[round(dur/8),round(dur*8),round(dur*1.024)],f'{backup}×8000/{speed} = {dur:.2f} s; redondeo {secs}.','IV.6'))
    targetperm=perm|0o100
    out.append(q(f'¿Qué permiso octal tendrá el fichero {perm:o} después de chmod u+x?',f'{targetperm:o}',[f'{perm:o}',f'{perm|0o010:o}',f'{perm|0o001:o}',f'{perm|0o111:o}'],f'u+x añade 100 octal al propietario; resultado {targetperm:o}.','IV.1','cálculo','alta'))
    extra=[
        ('Se investiga la ruta efectiva a una IP en Linux. ¿Qué comando consulta el encaminamiento concreto?','ip route get DIRECCION',['ip addr show','df -h','journalctl -b'],'ip route get calcula la selección de ruta para el destino.','IV.7'),
        ('La aplicación nginx no arranca. ¿Qué orden muestra sus registros systemd?','journalctl -u nginx',['docker images','ip neigh','free -h'],'-u filtra por unidad nginx.','IV.1'),
        ('El servicio debe arrancar automáticamente en futuros arranques. ¿Qué orden configura esa habilitación?','systemctl enable nginx',['systemctl status nginx','systemctl stop nginx','journalctl -u nginx'],'enable crea enlaces de habilitación conforme a la unidad.','IV.1'),
        ('Un contenedor activo presenta una incidencia. ¿Qué orden consulta su salida de logs?','docker logs ID',['docker pull ID','docker images','docker network ls'],'docker logs consulta salida que el driver de logs conserva.','IV.3'),
        ('Se necesita identificar sockets TCP en escucha en Linux. ¿Qué comando sirve?','ss -ltn',['ip addr','df -h','chmod u+x fichero'],'-l escucha, -t TCP, -n numérico.','IV.4'),
        ('Se exige separar invitados de recursos internos. ¿Qué combinación es apropiada?','VLAN separada y reglas de firewall entre zonas',['SSID nuevo sin VLAN','Mismo segmento con otra IP estática','Desactivar autenticación'],'Separación L2 y política L3/L4 limitan accesos.','IV.9–10'),
        ('Se necesita evitar bucle por enlaces redundantes de capa 2. ¿Qué mecanismo se emplea?','STP/RSTP',['DHCP','NTP','SMTP'],'Spanning Tree mantiene topología de reenvío sin bucles.','IV.10'),
        ('La red debe llevar datos de varias VLAN entre switches. ¿Qué configuración procede?','Trunk 802.1Q con VLAN autorizadas',['Puerto access exclusivo de usuarios','Hub sin gestión','DNS recursivo'],'El troncal transporta etiquetas de VLAN.','IV.10'),
        ('La dirección de un equipo remoto se conoce, pero se necesita resolver la MAC del siguiente salto IPv4 local. ¿Qué protocolo interviene?','ARP',['SMTP','NTP','TLS'],'ARP resuelve IP a MAC del enlace local.','IV.7'),
        ('Se requiere un canal de acceso remoto que negocie asociaciones IPsec. ¿Qué componente corresponde?','IKEv2',['IMAP','SNMP','HTTP'],'IKEv2 negocia asociaciones y autentica pares.','IV.9'),
        ('En la planificación de recuperación se admite perder como máximo una hora de datos. ¿Qué objetivo se está definiendo?','RPO',['RTO','MTTR','MTBF'],'RPO mide ventana de pérdida tolerable.','IV.2'),
        ('El administrador comprueba servicios de Windows mediante PowerShell. ¿Qué cmdlet consulta su estado?','Get-Service',['Get-ChildItem','Get-Date','Get-Content'],'Get-Service enumera servicios y estado.','IV.1'),
        ('Se recibe un certificado TLS cuyo nombre no coincide con el servidor solicitado. ¿Qué acción es correcta?','Investigar nombre, certificado y configuración sin ignorar validación',['Aceptar siempre certificado','Desactivar DNSSEC sin análisis','Cambiar permisos de todos los archivos'],'Validación de identidad debe mantenerse.','IV.8'),
        ('Un usuario reporta sospecha de malware. ¿Qué acción inicial es apropiada según procedimiento?','Comunicar, identificar y contener de forma autorizada preservando registros',['Borrar todos los registros','Desactivar protección permanentemente','Publicar credenciales de prueba'],'Contención y preservación de evidencias limitan impacto y permiten investigar.','IV.5'),
        ('Se debe comprobar que una copia permite recuperar servicio. ¿Qué evidencia es más útil?','Restauración probada y validación funcional',['Existencia de un snapshot únicamente','Nombre del archivo de copia','Ausencia de alertas de ping'],'La prueba real verifica recuperabilidad y objetivos.','IV.2'),
    ]
    rng.shuffle(extra)
    for s,c,w,e,t in extra: out.append(q(s,c,w,e,'Tema '+t,'aplicación','media'))
    assert len(out)==25,len(out)
    rng.shuffle(out)
    return dict(title=title,context=ctx,questions=out,track='sistemas',number=n)

def partition(items,k):
    return [items[i:i+k] for i in range(0,len(items),k)]
def section(title,questions,context=None,reserve=0):
    return dict(title=title,questions=questions,context=context or [],reserve=reserve)
def assemble():
    t,h=bank()
    volumes=[]
    for b,n in COUNTS.items():
        sections=[]
        for topic in range(1,n+1):
            for i,chunk in enumerate(partition(t[b,topic],25),1):
                sections.append(section(f'Tema {topic:02} · Test {i}',chunk))
        # balance theme coverage over 20 tests. Cycle shuffled pool per topic; avoid duplicates inside each test.
        pools={i:list(t[b,i]) for i in range(1,n+1)}
        for p in pools.values():R.shuffle(p)
        offsets={i:0 for i in pools}
        for j in range(20):
            chunk=[]
            for topic in pools:
                count=50//n+int((topic-1-j)%n<50%n)
                p=pools[topic];start=offsets[topic]
                chunk.extend(p[(start+k)%len(p)] for k in range(count))
                offsets[topic]=(start+count)%len(p)
            R.shuffle(chunk); assert len(chunk)==50 and len({x['id'] for x in chunk})==50
            sections.append(section(f'Test mixto de bloque {j+1:02}',chunk))
        volumes.append((f'Bloque_{b:02}',f'Bloque {b} · Banco y test',sections))
    sections=[]
    allblock={b:[q for (bb,tt),li in t.items() if b==bb for q in li] for b in COUNTS}
    for l in allblock.values():R.shuffle(l)
    offset={b:0 for b in COUNTS}
    for j in range(10):
        chunk=[]
        for b,count in zip(COUNTS,[20,14,23,23]):
            p=allblock[b];start=offset[b]
            chunk.extend(p[(start+k)%len(p)] for k in range(count));offset[b]=(start+count)%len(p)
        R.shuffle(chunk);sections.append(section(f'Test acumulativo {j+1:02}',chunk))
    volumes.append(('Acumulativos','Test acumulativos · 10 × 80',sections))
    cases={}
    for track,func in [('Desarrollo',dev_case),('Sistemas',sys_case)]:
        cases[track]=[func(i) for i in range(1,41)]
        for ca in cases[track]:
            for i,item in enumerate(ca['questions'],1):
                item['id']=f'P-{track[:1]}-{ca["number"]:02}-{i:02}'
        volumes.append((f'Casos_{track}',f'Supuestos · {track}',[section(c['title'],c['questions'],c['context'],5) for c in cases[track][:20]]))
    reserved={b:[x for (bb,tt),li in h.items() if b==bb for x in li] for b in COUNTS}
    for l in reserved.values():R.shuffle(l)
    used=collections.Counter(); sim=[]
    for j in range(20):
        theory=[]
        for b,count in zip(COUNTS,[22+j%2,15,23-j%2,25]):
            start=used[b];theory.extend(reserved[b][start:start+count]);used[b]+=count
        assert len(theory)==85
        R.shuffle(theory)
        sim.append(section(f'Simulacro {j+1:02} · Primera parte',theory,
            ['Tiempo conjunto: 120 minutos. 80 preguntas evaluables + 5 de reserva. Elige un único supuesto de la segunda parte. Acierto +1, error −1/3, blanco 0.'],5))
        for letter,track in [('A','Desarrollo'),('B','Sistemas')]:
            c=cases[track][j+20]
            sim.append(section(f'Simulacro {j+1:02} · Supuesto {letter} · {c["title"]}',c['questions'],c['context'],5))
    assert all(used[b]==len(reserved[b]) for b in COUNTS)
    for i,li in enumerate(partition(sim,15),1):
        volumes.append((f'Simulacros_{i:02}',f'Simulacros {5*i-4:02}–{5*i:02}',li))
    ids=[x['id'] for group in t.values() for x in group]+[x['id'] for group in h.values() for x in group]+[x['id'] for ll in cases.values() for case in ll for x in case['questions']]
    assert len(set(ids))==7100
    return volumes,t,h,cases
def validation(volumes,t,h,cases):
    allq=[x for pool in (t,h) for li in pool.values() for x in li]+[x for vs in cases.values() for c in vs for x in c['questions']]
    assert all(len(set(x['opciones']))==4 and x['correcta'] in BLET and x['explicacion'] for x in allq)
    cnt=collections.Counter(x['tipo'] for x in allq)
    # identify repetition based on underlying fact base, not pretend wording unique
    return {'instancias':len(allq),'asociaciones_base':680,'grupos':170,
            'preguntas_banco':3400,'variantes_reservadas':1700,'items_casos_parametrizados':2000,
            'enunciados_distintos_textualmente':len({x['enunciado'] for x in allq}),
            'tipos':dict(cnt),'volumenes':{v:sum(len(s['questions']) for s in secs) for v,title,secs in volumes},
            'validaciones':['7100 IDs únicos','cuatro opciones diferentes por ítem','solución y explicación no vacías','consultas de casos ejecutadas en SQLite','cálculos IPv4 mediante ipaddress','no revisión independiente de todas las afirmaciones']}
def write_all():
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether, Table, TableStyle
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_LEFT,TA_JUSTIFY
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from html import escape
    from scripts.build_pdf import furniture,STYLE,MARGIN,NAVY,TEAL,GRAY
    import zipfile
    volumes,t,h,cases=assemble()
    out=ROOT/'pdf/entrenamiento';out.mkdir(parents=True,exist_ok=True)
    pack=out/'TAI_Entrenamiento_Markdown.zip'
    question=ParagraphStyle('Question',fontName='Study-Bold',fontSize=9.4,leading=12.4,spaceAfter=4,textColor=NAVY,alignment=TA_JUSTIFY)
    option=ParagraphStyle('Option',fontName='Study',fontSize=9.1,leading=11.6,leftIndent=10,spaceAfter=2,alignment=TA_LEFT)
    sol=ParagraphStyle('Solution',fontName='Study',fontSize=9.3,leading=12.4,spaceAfter=4,alignment=TA_JUSTIFY)
    ctxstyle=ParagraphStyle('Context',fontName='Study',fontSize=9.3,leading=12.6,spaceAfter=4,textColor=GRAY,alignment=TA_JUSTIFY)
    head=ParagraphStyle('SectionTitle',fontName='Study-Bold',fontSize=15,leading=19,spaceAfter=12,textColor=TEAL,keepWithNext=True)
    def P(s,style): return Paragraph(escape(str(s)),style)
    intro='Material de entrenamiento independiente. Variantes generadas a partir de 680 asociaciones curadas y casos parametrizados; no son 7.100 preguntas conceptualmente inéditas. Consulta el temario para ampliar y verificar.'
    def render(path,title,sections,solutions):
        story=[Spacer(1,100),P('TAI LIBRE · ENTRENAMIENTO',STYLE['cover_label']),P(title,STYLE['cover_title']),
               P('Solucionario razonado' if solutions else 'Cuaderno de preguntas',STYLE['cover_sub']),P(intro,STYLE['cover_small']),
               P('Convocatoria de referencia: noviembre de 2026. Acierto +1; error −1/3; blanco 0. Material no oficial.',STYLE['cover_small']),P('https://github.com/jossanmar9/opos/tree/main/tai-2026',STYLE['cover_small']),PageBreak()]
        for idx,s in enumerate(sections):
            if idx:story.append(PageBreak())
            story.append(P(s['title'],head))
            if not solutions:
                for c in s['context']:story.append(P(c,ctxstyle))
                if s['context']:story.append(Spacer(1,8))
            for i,x in enumerate(s['questions'],1):
                if s['reserve'] and i==len(s['questions'])-s['reserve']+1:
                    story.append(P('Preguntas de reserva',head))
                if solutions:
                    answer=x['opciones'][BLET.index(x['correcta'])]
                    story.append(KeepTogether([Paragraph(f'<b>{i:02}. {x["correcta"]}.</b> '+escape(answer),sol),P(x['explicacion']+' ['+x['fuente']+']',ctxstyle),Spacer(1,3)]))
                else:
                    block=[P(f'{i:02}. {x["enunciado"]}',question)]
                    block.extend(P(f'{l}) {op}',option) for l,op in zip(BLET,x['opciones']))
                    block.append(Spacer(1,7));story.append(KeepTogether(block))
            if not solutions:
                story.append(Spacer(1,10));story.append(P('Hoja de respuestas (marca A, B, C o D)',head))
                grid=[]
                for j in range(0,len(s['questions']),5):
                    row=[f'{k+1:02}. ____' for k in range(j,min(j+5,len(s['questions'])))]
                    grid.append(row+['']*(5-len(row)))
                tb=Table(grid,colWidths=[90]*5,style=[('FONTNAME',(0,0),(-1,-1),'Study'),('FONTSIZE',(0,0),(-1,-1),9),('BOX',(0,0),(-1,-1),.4,colors.HexColor('#C4D8DB')),('INNERGRID',(0,0),(-1,-1),.3,colors.HexColor('#C4D8DB')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)])
                story.append(tb)
        doc=SimpleDocTemplate(str(path),pagesize=A4,leftMargin=MARGIN,rightMargin=MARGIN,topMargin=55,bottomMargin=48,title=title,author='TAI Libre')
        doc.build(story,onFirstPage=furniture,onLaterPages=furniture)
    def md(title,secs,solutions):
        lines=['# '+title,'',intro,'']
        for s in secs:
            lines+=['## '+s['title'],'']
            if not solutions:lines+=s['context']+['']
            for i,x in enumerate(s['questions'],1):
                if s['reserve'] and i==len(s['questions'])-s['reserve']+1: lines+=['### Preguntas de reserva','']
                if solutions:lines += [f'{i}. **{x["correcta"]}** — {x["opciones"][BLET.index(x["correcta"])]}',f'   {x["explicacion"]} ({x["fuente"]}; ID {x["id"]})','']
                else:lines += [f'{i}. **{x["enunciado"]}**',*[f'   - {l}) {op}' for l,op in zip(BLET,x['opciones'])],'']
        return '\n'.join(lines)
    report=validation(volumes,t,h,cases)
    (DATA/'validacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(pack,'w',zipfile.ZIP_DEFLATED) as z:
        for name,title,secs in volumes:
            for solutions in (False,True):
                suffix='Soluciones' if solutions else 'Preguntas'
                filename=f'TAI_{name}_{suffix}'
                z.writestr(filename+'.md',md(title,secs,solutions))
                render(out/(filename+'.pdf'),title,secs,solutions)
                print(filename,flush=True)
        z.writestr('validacion.json',json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':write_all()
