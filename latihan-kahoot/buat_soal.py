"""Generate soal/kuis5.json ... kuis9.json.
Isi: soal Kahoot asli (dari kuis/data + scripts/alasan.py) + soal latihan baru (di bawah).
Pakai: python3 latihan-kahoot/buat_soal.py
Format soal baru (ringkas):
  ('q',  pertanyaan, [opsi_benar, salah1, salah2, salah3], pembahasan)  -> opsi diacak, kunci ikut
  ('tf', pernyataan, True/False, pembahasan)
  ('m',  pertanyaan, [opsi...], [index_benar...], pembahasan)          -> pilih lebih dari satu
"""
import json, os, random, sys

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from alasan import A  # (kuis, no) -> (kenapa benar, kenapa yang lain salah) dalam format LaTeX

TITLE = {5: 'Kuis 5 · W09 Who drives the thread?', 6: 'Kuis 6 · W10 Surprised on purpose',
         7: 'Kuis 7 · W11 What a chart gives', 8: 'Kuis 8 · W12 Chart spec & stack',
         9: 'Kuis 9 · W13 A generated chart is a claim'}

def plain(s):  # LaTeX -> teks biasa
    for a, b in [("``", '"'), ("''", '"'), ('\\%', '%'), ('\\_', '_'), ('$\\to$', '→'), ('--', '–'),
                 ('\\&', '&')]:
        s = s.replace(a, b)
    import re
    return re.sub(r'\\(?:emph|textbf)\{([^}]*)\}', r'\1', s)

N = {}
N[5] = [
('q', 'When you EXPLORE data, who drives the cognitive thread?', ['The reader (you, the analyst)', 'The author of the report', 'The chart library', 'The audience in the room'], 'Saat explore, kamu sendiri yang bertanya, jadi reader yang menyetir. Saat explain, author yang menyetir.'),
('q', 'A chart with only a title was given to the class. What happened?', ['Everyone wrote a different story', 'Everyone wrote the same story', 'Nobody could read the axes', 'The chart failed to render'], 'Tanpa annotation tidak ada yang menyetir, jadi tiap orang membuat cerita sendiri.'),
('q', 'Which is pictures\' strength over words?', ['Showing structure and position at a glance', 'Expressing "only" and "except"', 'Stating a cause with "because"', 'Saying what is NOT true'], 'Gambar dibaca sekaligus (gist): kuat untuk struktur, pattern, posisi. Logika (only, except, not) adalah kekuatan kata.'),
('q', 'Why did flowcharts mostly disappear from programming?', ['if/else logic reads better as words', 'Screens became too small', 'Charts cannot show order', 'Code editors banned images'], 'Logika bersyarat lebih jelas ditulis sebagai kata. Contoh dari kuliah.'),
('q', '"Jane manages Jim, Jim manages Joe…" is easiest to understand as:', ['An org chart', 'A longer paragraph', 'A table of names', 'A spoken sentence'], 'Struktur hierarki lebih cepat dibaca sebagai gambar (bagan organisasi).'),
('q', 'Working memory holds about how many visual objects (Ware)?', ['3', '7', '12', '1'], 'Sekitar 3 objek. Karena itu split attention cepat membebani pembaca.'),
('q', 'A legend sits far in the corner and readers look back and forth. This is:', ['Split attention', 'Change blindness', 'Order effect', 'Hidden state'], 'Mata bolak-balik antara teks dan mark = split attention. Solusinya: catatan di samping mark.'),
('q', 'Which annotation slot answers "says what?"', ['CLAIM', 'ANCHOR', 'NUMBER', 'LIMIT'], 'CLAIM = pesan chart. ANCHOR = mark yang mana, NUMBER = berapa, LIMIT = apa yang tidak bisa ditunjukkan.'),
('q', 'A note says "lowest in Indonesia" but gives no value. Which slot is missing?', ['NUMBER', 'CLAIM', 'ANCHOR', 'LIMIT'], 'Tanpa angka dan pembanding, klaim tidak bisa dicek. Itu slot NUMBER.'),
('q', 'What happens if the LIMIT slot is missing?', ['Readers trust the chart beyond the data', 'Readers look at the wrong bar', 'Readers invent their own story', 'Readers cannot check the claim'], 'LIMIT melindungi klaim. Tanpa LIMIT, pembaca percaya melebihi yang ditunjukkan data.'),
('tf', 'Adding a LIMIT note weakens your claim.', False, 'Salah. LIMIT justru melindungi klaim dari dibaca berlebihan.'),
('tf', 'Putting the same full paragraph on the slide AND reading it aloud helps the audience most.', False, 'Salah. Membaca teks dan melihat chart sama-sama memakai mata. Bicarakan, jangan taruh paragraf di slide.'),
('q', 'Pointing at a mark while speaking is called a:', ['Deictic gesture', 'Push cue', 'Scroll trigger', 'Anchor slot'], 'Deictic gesture = menunjuk sambil bicara.'),
('q', 'In Segel & Heer\'s spectrum, a video is:', ['Author-driven', 'Reader-driven', 'Mixed', 'Exploratory'], 'Video: author mengatur order dan pace. Dashboard: reader mengatur keduanya.'),
('q', 'A free dashboard with filters is:', ['Reader-driven', 'Author-driven', 'Mixed, author sets pace', 'A slideshow'], 'Reader mengatur order dan pace sendiri.'),
('q', 'In a "martini glass" story, the reader first…', ['Follows a few guided steps, then explores', 'Explores freely, then gets a summary', 'Only watches a video', 'Only reads a table'], 'Batang gelas yang sempit = langkah terpandu dari author, lalu terbuka untuk eksplorasi reader.'),
('q', 'Best rule for each step of a stepped story:', ['Change one thing per step', 'Change everything at once', 'Change the axis each step', 'Use a new colour per step'], 'Satu perubahan per langkah. Banyak perubahan sekaligus memicu change blindness.'),
('q', 'Roughly how fast does a pull cue (something appearing) grab attention?', ['About 100 ms', 'About 2 seconds', 'About 400 ms', 'About 5 seconds'], 'Pull cue (muncul/bergerak) ~100 ms. Push cue seperti arrow butuh 200–400 ms.'),
('q', 'An arrow pointing at a mark is a:', ['Push cue', 'Pull cue', 'Anchor', 'Limit'], 'Arrow harus dibaca dan diikuti mata, jadi push cue dan lebih lambat dari pull cue.'),
('tf', 'For learning, animation beats a set of static frames because motion holds attention.', False, 'Salah. Mayer dkk. (2005): static frames bisa dilihat ulang, animation lewat sekali lalu hilang.'),
('q', 'In a slide deck, what should stay the same across steps?', ['Axis, scale and colours', 'The highlight', 'The annotation text', 'Nothing at all'], 'Yang tetap (anchor) membuat pembaca tidak kehilangan orientasi. Yang berubah hanya satu hal.'),
('q', 'Scrollytelling: who sets the pace?', ['The reader, by scrolling', 'The author, by a timer', 'The browser', 'Nobody'], 'Author menentukan order step, reader menentukan pace lewat scroll.'),
]
N[6] = [
('q', 'Inspection (experts imagining users) can only find failures that…', ['Someone can imagine', 'Real users report', 'Appear in logs', 'Are measured in ms'], 'Inspection murah tapi terbatas pada kegagalan yang terbayangkan. User study bisa memunculkan surprise.'),
('q', 'Which is a finding, not an anecdote?', ['3 of 4 new visitors failed to find IF-105 in 60 s', 'One person looked confused', 'Users seemed to dislike it', 'The kiosk felt slow'], 'Finding menyebut who, x of n, task persis, dan rule.'),
('q', 'When must the success rule be committed?', ['Before session S01', 'After the last session', 'After seeing S01', 'When writing the report'], 'Aturan ditulis dan di-commit sebelum data ada, supaya tidak bisa dibengkokkan hasil.'),
('q', 'S05 found the right room but said the wrong floor; no rule covers it. Best move?', ['Decide by analogy, log it, declare it', 'Score 1 quietly', 'Drop S05 from data', 'Rerun S05 with a hint'], 'Ambiguity log: putuskan dengan analogi, catat, dan nyatakan terbuka di laporan.'),
('q', 'Lam et al. (2012) grouped evaluations into how many scenarios?', ['7', '5', '10', '3'], 'Tujuh scenario: UWP, VDAR, CTV, CDA, UP, UE, VA.'),
('q', '"How fast and accurately can people find a room?" fits:', ['UP', 'UE', 'CTV', 'UWP'], 'UP = User Performance: kecepatan dan ketepatan task.'),
('q', '"How does it feel to use?" fits:', ['UE', 'UP', 'VA', 'CDA'], 'UE = User Experience: rating, kuesioner.'),
('q', '"How do people work today, before our tool?" fits:', ['UWP', 'VDAR', 'UP', 'VA'], 'UWP = Understanding Environments and Work Practices: observasi, interview.'),
('q', 'Which scenario evaluates group analysis?', ['CDA', 'CTV', 'UE', 'UWP'], 'CDA = Collaborative Data Analysis.'),
('q', 'A good task wording:', ['"Your friend says the meeting is in the GIGA lab. Find it."', '"Find Lab GIGA on Lantai 3."', '"Tap Lantai 3, then Lab GIGA."', '"Is Lab GIGA on Lantai 3?"'], 'Task menyebut tujuan, tidak membocorkan jawaban atau langkahnya.'),
('q', 'In A vs B testing, the thing you change is the:', ['Independent variable', 'Dependent variable', 'Order effect', 'Base rate'], 'Independent variable = yang diubah. Dependent variable = yang diukur.'),
('q', 'Success, time and errors are:', ['Dependent variables', 'Independent variables', 'Coding rules', 'Scenarios'], 'Yang diukur adalah dependent variable.'),
('q', 'Counterbalancing needs the number of participants to be:', ['Even', 'Odd', 'Exactly 5', 'Over 100'], 'Separuh A dulu, separuh B dulu, jadi jumlahnya harus genap.'),
('q', 'SEQ is asked…', ['Once, right after each task', 'Once at the very end', 'Before the first task', 'Only if the task failed'], 'Single Ease Question: satu pertanyaan skala 1–7 tepat setelah tiap task.'),
('q', 'A task succeeded but SEQ was 2/7. This means:', ['A finding: they got there, but it was hard', 'Ignore it, the task succeeded', 'The SEQ was asked wrongly', 'The participant lied'], 'Berhasil tapi susah payah tetap finding.'),
('q', 'Good think-aloud notes record:', ['What you see: "tapped IF-105 twice"', 'Your reading: "was confused"', 'Your guess of their mood', 'Only the final answer'], 'Catat perilaku yang terlihat, bukan tafsiranmu.'),
('tf', 'Preference ("which did you like more?") should be the headline result.', False, 'Salah. Orang sering suka desain lebih baru/cantik walau hasilnya lebih buruk.'),
('tf', 'Nielsen & Landauer\'s "5 users" holds for one similar group, finding problems, in several rounds.', True, 'Benar. Di luar kondisi itu, angka 5 tidak bisa dipegang (Faulkner 2003).'),
('q', 'How many sessions did the course assignment require at minimum?', ['8', '5', '3', '20'], 'Minimal 8 sesi, karena kiosk punya beberapa jenis visitor.'),
('q', 'Max length of one session in the course rules:', ['7 minutes', '30 minutes', '1 minute', '1 hour'], 'Sesi pendek, maksimal 7 menit, di ruang publik.'),
('q', 'How are participants named in notes?', ['S01, S02, …', 'Full name', 'Student ID', 'Photo of face'], 'Tanpa data identitas. Foto hanya layar dan tangan.'),
('q', 'VLAT has how many items?', ['53', '12', '10', '7'], 'VLAT 53 soal, 12 jenis chart. Mini-VLAT 12 soal.'),
('q', 'Why run a pilot session first?', ['To fix the script and tasks before real data', 'To get extra data points', 'To train participants', 'To choose the winner early'], 'Pilot menguji naskah dan task, bukan mengumpulkan data.'),
]
N[7] = [
('q', 'A chart drawn in <canvas> with no text gives a screen reader…', ['Nothing at all', 'All data values', 'The title only', 'An auto summary'], 'Canvas tanpa teks tidak dibacakan sama sekali.'),
('q', 'WCAG SC 1.1.1 asks for a text alternative that serves:', ['The equivalent purpose', 'The exact pixel colours', 'The file name', 'A one-word label'], 'Equivalent purpose: pembaca bisa melakukan hal yang sama dengan pembaca awas.'),
('q', 'W3C\'s two-part approach for complex images:', ['Short alt + long description', 'Long alt only', 'Caption only', 'File name + title'], 'Alt pendek (gambar apa dan poin utamanya) ditambah long description (teks atau tabel).'),
('q', '"A line chart of weekly loans, weeks on the x-axis." Level?', ['Level 1', 'Level 2', 'Level 3', 'Level 4'], 'Construction: jenis chart dan axis = Level 1.'),
('q', '"Loans rise to mid-semester, then fall." Level?', ['Level 3', 'Level 2', 'Level 1', 'Level 4'], 'Pattern/trend = Level 3.'),
('q', 'Which levels can a computer generate from data alone?', ['Levels 1 and 2', 'Levels 3 and 4', 'Only Level 4', 'None'], 'L1 dan L2 bisa dihitung dari data. L3 butuh mata, L4 butuh pengetahuan dunia.'),
('tf', 'The four levels of Lundgard & Satyanarayan are a quality ranking.', False, 'Salah. Levelnya adalah jenis isi yang berbeda, bukan peringkat kualitas.'),
('q', 'In the 50-word recipe, what comes first?', ['One L1 clause (what chart)', 'The conclusion', 'All data values', 'The colour scheme'], 'Overview dulu: satu klausa L1, lalu L2, lalu L3. L4 diserahkan ke teks sekitar.'),
('q', 'Zong et al. (2022) tested their designs with how many blind readers?', ['13', '30', '5', '90'], '13 pembaca tunanetra.'),
('q', 'In Zong et al., "what is read aloud at each place" is:', ['Description', 'Structure', 'Navigation', 'Sonification'], 'Description = isi yang dibacakan. Structure = tree, navigation = cara bergerak.'),
('q', 'In a frequency of 220 Hz → 440 Hz, the pitch rises by:', ['One octave', 'Two octaves', 'Half an octave', 'No change'], 'Dua kali frekuensi = satu oktaf.'),
('q', 'Mapping value 0–100 to 220–880 Hz covers:', ['Two octaves', 'One octave', 'Four octaves', 'Ten octaves'], '220→440→880: dua oktaf, nyaman didengar.'),
('q', '"Does more mean higher pitch?" This question is about:', ['Polarity', 'Contrast', 'Navigation', 'Level 4'], 'Polarity (Walker 2002): pendengar tidak selalu sepakat, jadi harus disebutkan.'),
('q', 'Sonification can NOT give the listener:', ['The exact value, like 17.3', 'A rising trend', 'An outlier', 'A dip'], 'Pitch memberi bentuk, bukan nilai tepat atau unit.'),
('q', 'Which button label passes "say what happens"?', ['Print this room\'s timetable', 'Go', 'OK', 'Options'], 'Label menyebut apa yang terjadi kalau ditekan.'),
('q', '"Kembali" on one screen, "Mundur" on another fails:', ['SC 3.2.4 Consistent Identification', 'SC 1.1.1 Non-text', 'SC 2.5.3 Label in Name', 'SC 3.1.1 Language'], 'Fungsi sama harus punya nama sama di semua layar.'),
('q', 'A heading just says "Info". Which WCAG area?', ['2.4.6 Headings and Labels', '1.4.3 Contrast', '3.1.2 Language of Parts', '2.2.2 Pause'], 'Label/heading harus menjelaskan tujuannya.'),
('q', 'An English label inside an Indonesian page needs:', ['A language declaration (3.1.2)', 'A translation by the reader', 'Bold text', 'A tooltip'], 'Language of Parts. Tanpa itu dibaca dengan lafal Indonesia.'),
('q', 'Where should key words go in a label?', ['At the front', 'At the end', 'In brackets', 'In a tooltip'], 'Pembaca dan screen reader memindai awal label.'),
('q', 'ISO 24495-1 defines good text as text readers can…', ['Find, understand and use', 'Read in 5 seconds', 'Translate', 'Print'], 'Plain language: find, understand, use.'),
('q', 'Where should the second language label go?', ['Beside the first, same order, each declared', 'On a separate screen', 'Hidden in a menu', 'Only in audio'], 'Bahasa kedua di samping bahasa pertama, urutan sama, masing-masing dideklarasikan.'),
('tf', 'A table of all values is enough on its own for a long chart description.', False, 'Salah. Tabel memuat nilai, tapi trend dan exception harus ditulis.'),
]
N[8] = [
('q', 'The idea that charts are assembled from independent parts is the:', ['Grammar of graphics', 'Split attention', 'Martini glass', 'Base rate'], 'Wilkinson (1999). Bar vs scatter hanya beda di mark.'),
('q', 'Changing "mark": "point" to "bar" with the same data gives:', ['The same rows drawn as bars', 'An error', 'Aggregated bars', 'A pie chart'], 'Hanya bentuk mark yang berubah, satu row tetap satu mark.'),
('q', 'In a spec, which key says what column goes to which channel?', ['encoding', 'mark', 'data', 'title'], 'encoding memetakan field ke x, y, color, size.'),
('q', 'Which slot usually hides the surprise when reading a spec?', ['EXTRA', 'MARK', 'X', 'Y'], 'color, size, stack, bin ada di EXTRA, sering terlewat.'),
('q', 'Sizes S, M, L should be typed as:', ['ordinal', 'nominal', 'quantitative', 'temporal'], 'Ada urutan tapi bukan jarak angka: ordinal.'),
('q', 'A quantitative x-axis behaves like:', ['A ruler, gaps allowed', 'One slot per name', 'Alphabetical list', 'Random order'], 'Quantitative = penggaris, jarak bermakna.'),
('q', 'Months typed nominal with no sort appear:', ['Alphabetically', 'In calendar order', 'By value', 'Randomly'], 'Nominal tanpa sort = urut alfabet.'),
('q', 'Fix for months shown alphabetically:', ['Add an explicit sort, or type temporal', 'Change mark to line', 'Use a log scale', 'Add a legend'], 'Library tidak tahu urutan kalender kecuali kamu menulisnya.'),
('q', 'Six rows, aggregate mean by course (IF, SI) gives how many bars?', ['2', '6', '3', '1'], 'Satu bar per course.'),
('tf', 'A wrong field type produces an error message.', False, 'Salah. Library menggambar yang ditulis, tanpa error.'),
('q', 'Which tool is imperative?', ['D3', 'Vega-Lite', 'Altair', 'Observable Plot'], 'D3: kamu menulis cara menggambar bentuk demi bentuk.'),
('q', 'Altair is…', ['Python that writes Vega-Lite', 'A GPU renderer', 'A JS imperative library', 'A spreadsheet'], 'Altair menghasilkan spec Vega-Lite.'),
('q', 'Rule for picking a library:', ['Highest-level tool that can draw it', 'Most powerful tool always', 'Newest tool', 'Whatever the team likes'], 'Turun ke D3 hanya untuk bentuk custom.'),
('q', 'SVG\'s advantage over Canvas:', ['Each mark is an element you can click and style', 'It draws millions of points', 'It uses the GPU', 'It needs no browser'], 'SVG: satu elemen per mark, bisa diklik dan dibaca screen reader.'),
('q', 'Universal row limit where SVG stops working?', ['None; measure on your device', '1,000 rows', '10,000 rows', '1 million rows'], 'Tidak ada angka universal. Tergantung device dan browser.'),
('q', 'Deck.gl / regl-scatterplot belong to which group?', ['GPU (WebGL)', 'SVG', 'Declarative grammar', 'Notebook tools'], 'Library GPU untuk jutaan mark.'),
('q', 'Three facts to write before choosing a stack:', ['Data, task, platform', 'Colour, font, size', 'Budget, team, deadline', 'Title, axis, legend'], 'DATA, TASK, PLATFORM.'),
('q', 'A complete stack answer includes a reason, a rejected option and…', ['A limit', 'A logo', 'A vote', 'A screenshot'], 'Limit: apa yang terjadi kalau data 100× lebih besar.'),
('q', 'Which is NOT part of a reproducible pipeline?', ['A screenshot of the chart', 'Data or how to get it', 'Pinned versions', 'One command in README'], 'Empat hal: data, code, versions, one command.'),
('q', 'MaxRowsError appears because Altair…', ['Embeds the data inside the spec', 'Cannot read CSV', 'Has no bar mark', 'Needs a GPU'], 'Data ditanam di spec lalu dikirim ke browser.'),
('m', 'Which TWO fix MaxRowsError? (select two)', ['Aggregate or sample first', 'Save data to a file and point the chart to it', 'Switch mark to point', 'Delete the legend'], [0, 1], 'Tiga solusi: aggregate/sample, simpan ke file, atau VegaFusion.'),
('tf', 'A notebook that runs top to bottom after "restart & run all" has no hidden state.', True, 'Benar. Itu tesnya.'),
]
N[9] = [
('q', 'NL2VIS stands for:', ['Natural language to visualisation', 'New layout to vision', 'Numeric logic to visuals', 'Network layer to view'], 'Kalimat + tabel → model → spec → renderer → chart.'),
('q', 'Which three things does the model see?', ['Your words, pasted data, its training', 'Your screen, mouse, keyboard', 'The renderer output', 'Your previous charts only'], 'Model hanya melihat permintaan, data yang ditempel, dan hasil training.'),
('q', 'NL4DV (rule-based) on a vague prompt:', ['Fails loudly', 'Fails quietly', 'Always succeeds', 'Guesses colours'], 'Sistem berbasis aturan bilang "I did not understand". LLM gagal diam-diam.'),
('q', '"Polish is not evidence" means:', ['A clean chart can still be wrong', 'Polished charts are invalid', 'Never style charts', 'Titles are evidence'], 'Rapi hanya membuktikan valid.'),
('q', 'A vague prompt leaves about how many choices open?', ['8', '2', '20', '0'], 'Mark, x/y, aggregation, bin, order, colour, filter, text.'),
('q', 'Prompt part that should get the most words (60-word limit)?', ['ENCODING', 'STYLE', 'TASK', 'MARK'], 'Default di encoding paling mudah membelokkan maksud.'),
('q', 'Where does "filter to 2025 only" belong in the 5-part frame?', ['ENCODING', 'DATA', 'STYLE', 'TASK'], 'Menurut kuliah, filter masuk ENCODING (infografis 13a keliru menaruhnya di DATA).'),
('q', '"Title mentions the canteen" goes in:', ['STYLE', 'TASK', 'ENCODING', 'DATA'], 'Judul, label, accent colour = STYLE.'),
('q', 'Word that closes a choice:', ['"sorted"', '"nice"', '"modern"', '"clean"'], 'Kata selera tidak menutup pilihan apa pun.'),
('q', 'Model retyped a table and July 2450 became 5400. Family?', ['Hallucinated data', 'Hallucinated field', 'Misleading default', 'Task mismatch'], 'Angka di data.values berbeda dari tabel.'),
('q', '"Show top 10" but all 15 courses appear. Family?', ['Dropped instruction', 'Task mismatch', 'Hallucinated field', 'Perceptual fault'], 'Perintah eksplisit diabaikan.'),
('q', 'An extra channel nobody asked for, using a made-up column, is:', ['Hallucinated field', 'Misleading default', 'Dropped instruction', 'Perceptual fault'], 'Kolom tidak ada di tabel = hallucinated field.'),
('q', 'Pure red vs green lines for two programmes is a:', ['Perceptual fault', 'Hallucinated data', 'Dropped instruction', 'Validity failure'], 'Isinya benar, tapi viewer colour-blind tidak bisa membedakan.'),
('q', 'Which gate does a missing bracket fail?', ['Validity', 'Legality', 'Readability', 'None'], 'Spec tidak bisa di-render.'),
('q', 'Which gate is checked by comparing with the request and table yourself?', ['Legality', 'Validity', 'Readability', 'Salience'], 'Legal = sesuai permintaan dan tabel.'),
('q', '15 hues where nothing stands out fails:', ['Readability', 'Validity', 'Legality', 'Nothing'], 'Viewer tidak bisa mengerjakan task-nya.'),
('tf', 'You may judge Readability before checking Legality.', False, 'Salah. Urutannya wajib: Valid → Legal → Readable.'),
('q', 'You never mentioned colour and got red-green. Diagnosis?', ['Prompt failure', 'Model failure', 'Renderer bug', 'Data error'], 'Tidak disebut, model memilih sendiri = prompt failure.'),
('q', 'Good repair wording:', ['"Change X to Y, because the viewer must Z"', '"Make it nicer"', '"Try again"', '"Use better colours"'], 'Repair menyebut perubahan dan kriterianya.'),
('q', 'Why open a new chat for every run?', ['Chats remember earlier turns', 'New chats are faster', 'Old chats lose data', 'It is free'], 'Percakapan sebelumnya bisa mencondongkan jawaban.'),
('q', 'nvBench (2021) contains about:', ['25,750 NL–chart pairs', '2,524 queries', '7,878 ambiguous queries', '146 databases'], 'nvBench: 25.750 pasangan dari 780 tabel.'),
('q', 'Which benchmark introduced valid/legal/readable?', ['VisEval (2024)', 'nvBench (2021)', 'nvBench 2.0 (2025)', 'VLAT'], 'VisEval, Best Paper IEEE VIS 2024.'),
('q', 'Occupancy 0–100% should use:', ['A sequential single-hue scale', 'Red-yellow-green', 'A rainbow', '15 hues'], 'Data satu arah = sequential. Diverging hanya kalau midpoint bermakna.'),
('q', 'Diverging scales fit data with:', ['A meaningful midpoint, like profit/loss at zero', 'Categories', 'Only positive counts', 'Dates'], 'Dua hue bertemu di titik tengah yang bermakna.'),
('m', 'Which TWO lock reproducibility? (select two)', ['Lock the output format to one spec', 'Record model name and time', 'Use aesthetic words', 'Reuse one long chat'], [0, 1], 'Kunci format, catat model dan waktu, simpan spec mentah, chat baru.'),
]

from soal_tambahan import T
for _k in T: N[_k] += T[_k]

def build(k, z):
    qs = []
    for q in z['questions']:
        n = q['num']
        why, wrong = A[(k, n)]
        t = {'True or False': 'truefalse', 'Multiple-select Quiz': 'multi'}.get(q['type'], 'quiz')
        opts = q['options']
        item = {'id': f'k{k}-asli-{n:02d}', 'type': t, 'question': q['question'], 'options': opts,
                'answer': [opts.index(c) for c in q['correct']], 'explanation': plain(why), 'origin': 'kahoot',
                'classPct': float(q['pct_correct'][:-1])}
        if wrong: item['wrongWhy'] = plain(wrong)
        qs.append(item)
    rnd = random.Random(k)
    for i, x in enumerate(N[k], 1):
        item = {'id': f'k{k}-lat-{i:02d}', 'question': x[1], 'origin': 'latihan'}
        if x[0] == 'q':
            opts = x[2][:]; right = opts[0]; rnd.shuffle(opts)
            item.update(type='quiz', options=opts, answer=[opts.index(right)], explanation=x[3])
        elif x[0] == 'tf':
            item.update(type='truefalse', options=['True', 'False'], answer=[0 if x[2] else 1], explanation=x[3])
        else:
            item.update(type='multi', options=x[2], answer=x[3], explanation=x[4])
        qs.append(item)
    return {'id': f'kuis{k}', 'title': TITLE[k], 'timeLimit': 30, 'questions': qs}

d = json.load(open(os.path.join(ROOT, 'kuis/data/ringkasan-kuis.json')))
for k, z in enumerate(d, 5):
    json.dump(build(k, z), open(os.path.join(H, f'soal/kuis{k}.json'), 'w'), ensure_ascii=False, indent=1)
json.dump([f'kuis{k}.json' for k in range(5, 10)], open(os.path.join(H, 'soal/daftar.json'), 'w'))
print('ok')
