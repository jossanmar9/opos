"""Generate study cards & topic outline from repository-owned existing practice questions and headings."""
import json,re,hashlib,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
def build(docs):
    docs=Path(docs)
    topics=json.loads((docs/'herramientas/temas.json').read_text())
    tai=json.loads((docs/'tai-2026/practica/data/bank.json').read_text())
    cas=json.loads((docs/'castellon-2026/entrenament/data/bank.json').read_text())
    cards=[]; glossary={}; outlines=[]
    for t in topics:
        id=t['id']; pool=[]; seen=set()
        def add(front,back,source,kind):
            front=re.sub(r'\s+',' ',front).strip();back=re.sub(r'\s+',' ',back).strip()
            k=front.casefold().strip(' .¿?')
            if not front or not back or len(front)>300 or len(back)>900 or k in seen:return
            seen.add(k);pool.append(dict(id='bank-'+hashlib.sha256((id+front).encode()).hexdigest()[:16],topic=id,front=front,back=back,source=source,kind=kind))
        if t['exam']=='tai':
            qlist=[q for q in tai['reviewed'] if q['bloque']==t['block'] and q['tema']==t['number']]
            for q in qlist:
                if not re.search(r'\b(opciones|afirmaciones|siguientes)\b',q['enunciado'],re.I):add(q['enunciado'],q['opciones']['ABCD'.index(q['correcta'])]+'. '+q['explicacion'],q['id'],'Aplicación')
            generated=[q for q in tai['bank'] if q['bloque']==t['block'] and q['tema']==t['number']]
            direct=[q for q in generated if '¿Qué descripción corresponde a ' in q['enunciado']]
            for q in direct:
                a=q['opciones']['ABCD'.index(q['correcta'])]
                add(q['enunciado'],a,q['id'],'Definición')
                term=q['enunciado'].split('¿Qué descripción corresponde a ',1)[1].rstrip('?')
                if len(term)<90 and len(a)<300:glossary.setdefault(term.casefold(),dict(term=term,definition=a,topic=id))
            for q in generated:
                if '¿Qué concepto o referencia corresponde a ' in q['enunciado']:
                    add(q['enunciado'],q['opciones']['ABCD'.index(q['correcta'])],q['id'],'Recuerdo inverso')
            # Multi-element associations are made self-contained without options.
            for q in generated:
                if 'Selecciona la asignación correcta para ' in q['enunciado'] or 'Identifica, en este orden' in q['enunciado']:
                    add(q['enunciado'].replace('Selecciona la asignación correcta para','Explica qué corresponde a'),q['opciones']['ABCD'.index(q['correcta'])],q['id'],'Relación')
        else:
            for q in cas['bank']:
                if q['topic']==t['number'] and not re.search(r'\b(opciones|afirmaciones|siguientes)\b',q['q'],re.I):
                    add(q['q'],q['options'][q['correct']],q['id'],'Definición')
                    m=re.match(r'¿Qué (?:es|significa|define) (.+?)\?$',q['q'],re.I)
                    if m and len(m[1])<90:
                        term=m[1];answer=q['options'][q['correct']]
                        glossary.setdefault('cas:'+term.casefold(),dict(term=term,definition=answer,topic=id))
            for q in cas['open']:
                if q['topic']==t['number']:add(q['q'],q['a'],q['id'],'Desarrollo')
        assert len(pool)>=30,(id,len(pool))
        # Mix concise recall and applied items; avoid identical wording.
        chosen=pool[:30]
        cards.extend(chosen)
        src=docs/(t['path'].rstrip('/')+'.md')
        headings=[];in_code=False
        for line in src.read_text().splitlines():
            if line.lstrip().startswith(('~~~','```')):in_code=not in_code;continue
            if not in_code and line.startswith('## '):
                title=line[3:].strip()
                if not re.search('fuentes|bibliograf|referencias|licencia|autoevaluación|repaso final',title,re.I):
                    headings.append(title)
        outlines.append(dict(topic=id,branches=headings[:12],recall=[{'front':c['front'],'back':c['back']} for c in chosen[:4]]))
    assert len(cards)==52*30 and len({c['id'] for c in cards})==len(cards)
    write(docs/'repaso/tarjetas.json',cards);write(docs/'repaso/glosario.json',sorted(glossary.values(),key=lambda x:x['term'].casefold()))
    write(docs/'repaso/esquemas.json',outlines)
    print(f'Repaso: {len(cards)} tarjetas, {len(glossary)} entradas, {len(outlines)} esquemas.')
if __name__=='__main__':build(ROOT/'docs')
