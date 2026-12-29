"""Construye los datos de práctica desde el Markdown del repositorio."""
from pathlib import Path
import re, json, random
from textwrap import dedent
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
GROUPS=[('Sistemas informáticos',[1,2,3,4]),('Productividad y soporte',[5,6,7]),('Programación',[8,9,10]),('Bases de datos',[11,12]),('Web y aplicaciones',[13,14]),('Seguridad y Administración',[15,16,17,18])]
def admonitions(text, kind):
    # Las líneas vacías dentro de un bloque y la sangría del código forman parte de la solución.
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.fullmatch(r'\?\?\? '+kind+r' "([^"]+)"\s*', line)
        if not m:
            continue
        chunk = []
        for following in lines[i+1:]:
            if following.strip() and not following.startswith(('    ', '\t')):
                break
            chunk.append(following)
        yield m.group(1), dedent('\n'.join(chunk)).strip()

def get_sections(p,topic=None):
    text=p.read_text()
    for chunk in re.split(r'^## ',text,flags=re.M)[1:]:
        title=chunk.splitlines()[0]
        t=topic or int(re.match(r'Tema (\d+)',title).group(1))
        for m in re.finditer(r'^### (\d+)\. (.+?)\n(.*?)(?=^### |\Z)',chunk,re.M|re.S):
            yield t,m.group(1),m.group(2).strip(),m.group(3).strip(),p
def answer(text):
    return next((body for _, body in admonitions(text, 'success')), '')
def load():
    topics={n:re.match(r'^# (.+)',(DOCS/'temes'/f'{n:02}.md').read_text()).group(1) for n in range(1,19)}
    bank=[];opens=[];cases=[];seen=set();rng=random.Random(372026)
    def add(q):
        norm=re.sub(r'\W+','',q['q'].casefold())
        if norm in seen:return
        seen.add(norm);bank.append(q)
    for p in [DOCS/'practica/tests.md',*sorted((DOCS/'practica/banc').glob('*.md'))]:
        prefix='T' if p.stem=='tests' else 'B'+p.stem
        for t,no,q,rest,path in get_sections(p,None if prefix=='T' else int(p.stem)):
            opts=re.findall(r'^- ([ABCD])\. (.+)',rest,re.M)
            a=answer(rest)
            if not opts:
                if a:opens.append(dict(id=f'{prefix}-O{t}-{no}',topic=t,q=q,a=a,source=path.relative_to(DOCS).as_posix()))
                continue
            key=re.search(r'^(?:\*\*)?([ABCD])\.',a)
            if len(opts)!=4 or not key or len(set(v for _,v in opts))!=4:raise ValueError((p,no,q,opts,a))
            correct=key.group(1);o=[v for _,v in opts];keytext=o['ABCD'.index(correct)]
            assert a.splitlines()[0] == f'**{correct}. {keytext}**', (p,no,a,keytext)
            explanation = re.sub(r'^\*\*[ABCD]\. .+?\*\*\s*', '', a, count=1).strip()
            add(dict(id=f'{prefix}-{t}-{no}',topic=t,q=q,options=o,correct='ABCD'.index(correct),a=explanation or f'Respuesta: {keytext}. Consulta la teoría del tema para la justificación.',source=path.relative_to(DOCS).as_posix(),edition='existente'))
    for t,no,q,rest,path in get_sections(DOCS/'practica/desenrotllament.md'):
        a=answer(rest);assert a and a!='undefined',(q,a)
        opens.append(dict(id=f'D-{t}-{no}',topic=t,q=q,a=a,source=path.relative_to(DOCS).as_posix()))
    for line in (ROOT/'data/preguntes-noves.txt').read_text().splitlines():
        if line.startswith('# '): t=int(line[2:]);i=0
        elif line.strip():
            i+=1;q,c,w1,w2,w3,a=line.split('|');o=[c,w1,w2,w3];rng.shuffle(o)
            add(dict(id=f'N-{t}-{i}',topic=t,q=q,options=o,correct=o.index(c),a=a,source=f'temes/{t:02}.md',edition='nueva'))
    for t in range(1,19):
        p=DOCS/'temes'/f'{t:02}.md';s=p.read_text()
        for i,(heading,a) in enumerate(admonitions(s, 'question'),1):
            q=re.sub(r'^\d+\.\s*','',heading)
            opens.append(dict(id=f'A-{t}-{i}',topic=t,q=q,a=a,source=p.relative_to(DOCS).as_posix()))
        for i,m in enumerate(re.finditer(r'^### ((?:Caso|Cas) \d+\.[^\n]+)\n(.*?)(?=^#{1,3} |\Z)',s,re.M|re.S),1):
            title,rest=m.groups();a=answer(rest)
            if a:
                q=title+'. '+rest.split('??? success',1)[0].strip()
                if not rest.split('??? success',1)[0].strip(): q += ' Describe el diagnóstico, el procedimiento y la comprobación de la resolución.'
                cases.append(dict(id=f'C-{t}-{i}',topic=t,title=title,q=q,a=a,source=p.relative_to(DOCS).as_posix()))
    # Tema 1: caso adicional de diagnóstico, separado de la teoría.
    cases.append(dict(id='C-1-1',topic=1,title='Lentitud y paginación',q='Un ordenador tiene 4 GB de RAM, HDD, CPU al 20 %, memoria disponible mínima y disco muy ocupado. Otro tiene CPU al 95 %, 6 GB libres y disco inactivo. Propón un diagnóstico y decisiones diferentes.',a='En el primero, identificar paginación, procesos y compatibilidad de RAM/SSD; en el segundo, carga de CPU, aplicación y temperatura. Comprobar con tareas representativas, proteger los datos y verificar después de los cambios.',source='temes/01.md'))
    assert len({q['id'] for q in bank})==len(bank)
    assert all(len(q['options'])==4 and 0<=q['correct']<=3 for q in bank)
    assert {q['topic'] for q in bank}==set(topics)
    assert all(q['q'].strip() and q['a'].strip() for q in bank+opens+cases)
    exams=json.loads((ROOT/'data/simulacres.json').read_text())
    return dict(topics=topics,groups=GROUPS,bank=bank,open=opens,cases=cases,exams=exams)
def build(out):
    data=load();out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/'bank.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    print({k:len(data[k]) for k in ['bank','open','cases','exams']})
    return data
if __name__=='__main__':build(DOCS/'entrenament/data')
