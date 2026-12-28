"""Datos reproducibles para la práctica web. Sin paquetes externos."""
from pathlib import Path
import collections, json, random
from build_training import assemble, COUNTS, ROOT, load_groups
REVIEW = ROOT / 'data/entrenamiento/revisado'
def revised():
    rng=random.Random(2862026)
    def item(line, ident, b=None,t=None):
        stem,correct,*rest=line.lstrip('!').split('|')
        wrong=rest[:3]; explanation,source=rest[3:]
        opts=[correct,*wrong]; assert len(set(opts))==4
        rng.shuffle(opts)
        return dict(id=ident,enunciado=stem,opciones=opts,correcta='ABCD'[opts.index(correct)],explicacion=explanation,fuente=source,bloque=b,tema=t,tipo='Redacción individual')
    bank=[];held=[]
    for b,n in COUNTS.items():
        t=0;i=0
        for line in (REVIEW/f'bloque-{b:02}.txt').read_text().splitlines():
            if line.startswith('# '): t=int(line[2:]); i=0
            elif line.strip():
                i+=1; q=item(line,f'N{b}.{t:02}.{i:02}',b,t)
                (held if line.startswith('!') else bank).append(q)
        assert t==n
    cases=[]
    for line in (REVIEW/'casos.txt').read_text().splitlines():
        if line.startswith('# '):
            track,title=line[2:].split(' | ');case=dict(title=title,track=track,context=[],questions=[],reserve=5,number=1);cases.append(case)
        elif line.startswith('@ '): case['context'].append(line[2:])
        elif line.strip():
            case['questions'].append(item(line,f'NP-{len(cases)}-{len(case["questions"])+1:02}'))
    assert len(bank)==170 and len(held)==102 and all(len(c['questions'])==25 for c in cases)
    assert len({q['enunciado'] for q in bank+held+sum([c['questions'] for c in cases],[])})==322
    theory=[]
    for b,c in zip(COUNTS,[21,14,24,26]):
        pool=[q for q in held if q['bloque']==b];rng.shuffle(pool);theory+=pool[:c]
    rng.shuffle(theory)
    return bank,held,cases,theory
def build(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    volumes,t,h,cases=assemble()
    bank,held,newcases,theory=revised()
    titles={b:{g['t']:g['title'] for g in load_groups() if g['b']==b} for b in COUNTS}
    # All generated test sets and their original identifiers; answers are client-side.
    original=[q for li in t.values() for q in li]
    data=dict(titles=titles,bank=original,reviewed=bank,reviewedCases=newcases,reviewedExam=dict(title='Simulacro de redacción individual',questions=theory,reserve=5,cases=newcases),
              cases=[dict(c,track=track,reserve=5) for track,li in cases.items() for c in li[:20]],
              exams=[])
    for v,_,sections in volumes:
        if v.startswith('Simulacros'):
            for i in range(0,len(sections),3):
                a,b,c=sections[i:i+3]
                data['exams'].append(dict(title=a['title'].split(' · ')[0],questions=a['questions'],reserve=5,cases=[dict(**b,track='Desarrollo'),dict(**c,track='Sistemas')]))
    for q in original+bank+held+sum([c['questions'] for c in data['cases']+newcases],[])+sum([e['questions']+sum([c['questions'] for c in e['cases']],[]) for e in data['exams']],[]):
        assert len(q['opciones'])==4 and q['correcta'] in 'ABCD'
    (out/'bank.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    print(f"Web: {len(original)} generadas, {len(bank)} nuevas de estudio, {len(data['cases'])} casos generados, {len(data['exams'])} simulacros generados y una edición de redacción individual.")
if __name__=='__main__':
    import sys
    build(sys.argv[1] if len(sys.argv)>1 else ROOT/'docs/practica/data')
