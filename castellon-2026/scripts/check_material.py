"""Comprobaciones reproducibles del material de Castellón; sin dependencias externas."""
import ast
import json
import re
import sqlite3
from pathlib import Path
from build_data import ROOT, load

def check(data):
    assert {k: len(data[k]) for k in ('bank','open','cases','exams')} == {
        'bank':467, 'open':402, 'cases':85, 'exams':10}
    all_questions=data['bank']+data['open']+data['cases']
    assert len({x['id'] for x in all_questions})==len(all_questions)
    assert all(x['q'].strip() and x['a'].strip() for x in all_questions)
    assert all(len(set(x['options']))==4 and 0<=x['correct']<=3
               and not x['a'].startswith('Respuesta:') for x in data['bank'])
    for item in data['cases']:
        for field in ('q','a'):
            text=item[field]
            assert text.count('~~~')%2==0, (item['id'],field)
            for match in re.finditer(r'^~~~python\n(.*?)^~~~',text,re.M|re.S):
                ast.parse(match[1])
    case=next(x for x in data['cases'] if x['id']=='C-10-1')
    assert '    def cerrar(self):' in case['a'] and 'print(i.estado)' in case['a']
    source=(ROOT/'docs/temes/12.md').read_text()
    schema=re.search(r'^~~~sql\n(CREATE TABLE departamentos.*?)(?=^~~~)',source,re.M|re.S)[1]
    expected={'C-12-1':[('PC-003',32),('PC-002',16)], 'C-12-5':[('Activo',3)]}
    for key, result in expected.items():
        case=next(x for x in data['cases'] if x['id']==key)
        sql=re.search(r'^~~~sql\n(.*?)^~~~',case['a'],re.M|re.S)[1]
        with sqlite3.connect(':memory:') as conn:
            conn.executescript(schema)
            assert conn.execute(sql).fetchall()==result
    for exam in data['exams']:
        assert sum(t['points'] for t in exam['tasks'])==10
        assert all('Rúbrica orientativa:' in t['a'] for t in exam['tasks'])
    print('Castellón: explicaciones, soluciones de código, ejemplos SQL y rúbricas comprobados.')

if __name__=='__main__':
    check(load())
