import os
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(H)
import json,sys
sys.path.insert(0,H)
from notes import N,S
d=json.load(open(f'{ROOT}/kuis/data/ringkasan-kuis.json')); L='ABCDEF'
MAT={5:'W09 Who drives the thread',6:'W10 User studies & evaluasi',7:'W11 Aksesibilitas chart',8:'W12 Chart spec & stack',9:'W13 NL2VIS / chart hasil AI'}
Q={}
for i,z in enumerate(d,5):
    for q in z['questions']: Q[(i,q['num'])]=q
pc=lambda q: float(q['pct_correct'].rstrip('%'))
def trap(q):
    w=[(q['counts'][o],o) for o in q['options'] if o not in q['correct']]
    n,o=max(w); return f"{L[q['options'].index(o)]} ({n} org)"
def tot(q): return sum(q['status'].values())
o=['# Analisis Soal yang Paling Sering Salah — Kuis 5–9\n',
'Data: kolom jawaban per pemain di file Kahoot `... Results.xlsx`. File `Robot Run` tidak dipakai karena skornya 0 (bukan sesi kelas yang dinilai). \"Tidak menjawab\" = status *Missing* di Kahoot. Persentase benar diambil dari file (dibagi semua pemain, termasuk yang tidak menjawab).\n',
'## 1. Ringkasan per kuis\n','| Kuis | Materi | Tanggal | Pemain | Jumlah soal | Rata-rata benar | Soal < 65% benar |','|---|---|---|---|---|---|---|']
for i,z in enumerate(d,5):
    ps=[pc(q) for q in z['questions']]
    o.append(f"| {i} | {MAT[i]} | {z['played_on']} | {z['players'].split()[0]} | {len(ps)} | {z['overall_correct']*100:.1f}% | {sum(p<65 for p in ps)} |")
o.append('\nKuis 5 dan 6 hampir semua benar (di atas 90%). Kesalahan terkumpul di Kuis 7 (aksesibilitas), Kuis 8 (spec dan stack), dan Kuis 9 (chart hasil AI). Karena itu analisis di bawah hampir seluruhnya dari tiga kuis tersebut.\n')
hard=sorted([k for k in Q if pc(Q[k])<75],key=lambda k:pc(Q[k]))
o+=['## 2. Peringkat soal dengan benar < 75%\n','| # | Soal | Pertanyaan (singkat) | Benar | Kunci | Jawaban salah terbanyak |','|---|---|---|---|---|---|']
for r,k in enumerate(hard,1):
    q=Q[k]; key=', '.join(L[q['options'].index(c)] for c in q['correct'])
    qq=q['question'] if len(q['question'])<90 else q['question'][:87]+'...'
    o.append(f"| {r} | K{k[0]} no. {k[1]} | {qq.replace('|','/')} | {q['pct_correct']} | {key} | {trap(q)} |")
o.append('\n## 3. Pembahasan soal dengan benar < 65%\n\nDiurutkan dari yang paling banyak salah.\n')
for k in [k for k in hard if pc(Q[k])<65]:
    q=Q[k]; benar,salah,src=N[k]; T=tot(q)
    o.append(f"### K{k[0]} no. {k[1]} — {q['pct_correct']} benar\n\n**Soal:** {q['question']}\n")
    o+=['| Pilihan | Dipilih | % |','|---|---|---|']
    for j,opt in enumerate(q['options']):
        mark=' **(kunci)**' if opt in q['correct'] else ''
        o.append(f"| {L[j]}. {opt}{mark} | {q['counts'][opt]} | {q['counts'][opt]/T*100:.0f}% |")
    miss=q['status'].get('Missing',0)
    if miss: o.append(f"| Tidak menjawab | {miss} | {miss/T*100:.0f}% |")
    if q['combos']:
        o+=['','Kombinasi yang dipilih (soal pilih dua):','','| Kombinasi | Jumlah |','|---|---|']
        o+=[f"| {c} | {n} |" for c,n in q['combos'].items()]
    o.append(f"\n**Kenapa kunci benar:** {benar}\n\n**Kenapa jawaban lain salah:** {salah}\n\n**Sumber materi:** {src}\n")
o+=['## 4. Soal 65–75% benar (catatan singkat)\n','| Soal | Benar | Kunci | Catatan |','|---|---|---|---|']
for k in [k for k in hard if pc(Q[k])>=65]:
    q=Q[k]; key=', '.join(f"{L[q['options'].index(c)]}. {c}" for c in q['correct'])
    o.append(f"| K{k[0]} no. {k[1]} | {q['pct_correct']} | {key} | {S[k]} |")
o.append(open(f'{H}/pola.md').read())
open(sys.argv[1],'w').write('\n'.join(o))
missing=[k for k in hard if (pc(Q[k])<65 and k not in N) or (pc(Q[k])>=65 and k not in S)]
print('missing notes:',missing)
