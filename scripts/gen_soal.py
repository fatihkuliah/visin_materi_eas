import os
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(H)
import json,sys
d=json.load(open(f'{ROOT}/kuis/data/ringkasan-kuis.json')); L='ABCDEF'; o=['# Kumpulan Soal Kuis 5–9 (GIGA-IV, Visualisasi Informasi)\n','Sumber: file Kahoot "Results" di folder `kuis/data`. Urutan soal dan pilihan sesuai file asli.\n']
for i,z in enumerate(d,5):
    o.append(f"\n---\n\n## Kuis {i} — {z['title']}\n\nTanggal: {z['played_on']} · {len(z['questions'])} soal\n")
    for q in z['questions']:
        t={'Quiz':'Pilihan ganda','True or False':'Benar/Salah','Multiple-select Quiz':'Pilih lebih dari satu'}.get(q['type'],q['type'])
        o.append(f"\n### {q['num']}. {q['question']}\n\n_{t} · {q['duration']}_\n")
        for k,opt in enumerate(q['options']): o.append(f"- {L[k]}. {opt}")
        keys=[f"{L[q['options'].index(c)]}. {c}" for c in q['correct']]
        o.append(f"\n**Kunci:** {' ; '.join(keys)}\n")
open(sys.argv[1],'w').write('\n'.join(o))
