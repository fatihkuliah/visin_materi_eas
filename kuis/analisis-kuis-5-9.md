# Analisis Soal yang Paling Sering Salah — Kuis 5–9

Data: kolom jawaban per pemain di file Kahoot `... Results.xlsx`. File `Robot Run` tidak dipakai karena skornya 0 (bukan sesi kelas yang dinilai). "Tidak menjawab" = status *Missing* di Kahoot. Persentase benar diambil dari file (dibagi semua pemain, termasuk yang tidak menjawab).

## 1. Ringkasan per kuis

| Kuis | Materi | Tanggal | Pemain | Jumlah soal | Rata-rata benar | Soal < 65% benar |
|---|---|---|---|---|---|---|
| 5 | W09 Who drives the thread | 28 Oct 2026 | 36 | 15 | 91.5% | 0 |
| 6 | W10 User studies & evaluasi | 4 Nov 2026 | 42 | 15 | 94.0% | 0 |
| 7 | W11 Aksesibilitas chart | 18 Nov 2026 | 35 | 15 | 66.5% | 8 |
| 8 | W12 Chart spec & stack | 18 Nov 2026 | 34 | 15 | 66.9% | 7 |
| 9 | W13 NL2VIS / chart hasil AI | 25 Nov 2026 | 42 | 30 | 71.0% | 11 |

Kuis 5 dan 6 hampir semua benar (di atas 90%). Kesalahan terkumpul di Kuis 7 (aksesibilitas), Kuis 8 (spec dan stack), dan Kuis 9 (chart hasil AI). Karena itu analisis di bawah hampir seluruhnya dari tiga kuis tersebut.

## 2. Peringkat soal dengan benar < 75%

| # | Soal | Pertanyaan (singkat) | Benar | Kunci | Jawaban salah terbanyak |
|---|---|---|---|---|---|
| 1 | K9 no. 29 | Room occupancy (0 to 100%) is drawn with a red-yellow-green scale. Why is that poor? | 30.95% | D | B (24 org) |
| 2 | K7 no. 11 | Which label for a kiosk button follows the four plain-wording checks best? | 31.43% | D | C (17 org) |
| 3 | K9 no. 6 | Which two habits ensure reproducible results when generating visualization specificatio... | 35.71% | A, C | D (25 org) |
| 4 | K8 no. 2 | x is month names typed nominal with no sort given. How do the months run along the axis? | 38.24% | A | B (15 org) |
| 5 | K8 no. 5 | A stacked bar uses stack "normalize". Users grew from 100 to 900. What can the reader n... | 38.24% | C | A (8 org) |
| 6 | K8 no. 1 | A spec colours points by "cluster" (1, 2, 3) typed quantitative. What does the legend s... | 44.12% | C | A (14 org) |
| 7 | K8 no. 7 | Bars use a log y scale. Bar B looks twice as long as bar A. What follows? | 44.12% | D | C (7 org) |
| 8 | K9 no. 24 | Lab wait data: 3 rows per day. The chart shows the sum of wait_min, days from A to Z. W... | 45.24% | D | B (17 org) |
| 9 | K9 no. 27 | The chart renders but ignores 'top 10' and shows all 15 courses. Which VisEval check fa... | 50.00% | B | A (14 org) |
| 10 | K7 no. 4 | A reader presses a key to move from a chart summary down to its axes. Which design dime... | 54.29% | D | B (8 org) |
| 11 | K7 no. 12 | A sonified chart starts with two short tones, one low and one high. What are they for? | 54.29% | A | C (8 org) |
| 12 | K7 no. 13 | Why is a 120 row data table a weak description of a rising trend? | 54.29% | B | C (6 org) |
| 13 | K9 no. 13 | A chart renders successfully, but its field is absent from the table; what fails first? | 54.76% | A | C (17 org) |
| 14 | K7 no. 3 | You must cut one sentence from a description for blind readers. Which one goes? | 57.14% | C | A (5 org) |
| 15 | K7 no. 9 | Alt text says "Bar chart showing data." Which rewrite helps a blind reader most? | 57.14% | A | C (8 org) |
| 16 | K9 no. 14 | A prompt requests sorted values, but the generated chart is unsorted; which repair diag... | 59.52% | D | B (8 org) |
| 17 | K7 no. 14 | A description holds only Level 1 and Level 4. What do blind readers still lack? | 60.00% | C | B (6 org) |
| 18 | K7 no. 15 | An English label sits on an Indonesian page with no language declared. What happens? | 60.00% | D | A (9 org) |
| 19 | K8 no. 6 | A heatmap shows an ordered quantity in the rainbow scheme. Which Week 2 and 3 idea does... | 61.76% | A | B (8 org) |
| 20 | K9 no. 12 | Which prompt-frame component specifies axes, ordering, and aggregation? | 61.90% | D | A (7 org) |
| 21 | K9 no. 19 | Prompt: 'Show wait time per weekday.' The data have 3 rows per day. What is left to the... | 61.90% | A | C (8 org) |
| 22 | K9 no. 25 | 40 exam scores are drawn as 40 bars of height 1 or 2. The task was the distribution. Wh... | 61.90% | A | D (8 org) |
| 23 | K9 no. 18 | A chat AI returns a clean chart with a title and tidy axes. What do you know so far? | 64.29% | C | B (8 org) |
| 24 | K9 no. 21 | 'Compare the gross of these films.' The table has local_gross and world_gross. What is ... | 64.29% | C | B (8 org) |
| 25 | K8 no. 4 | The kiosk browser is old and cannot be updated. What should make you doubt a WebGPU onl... | 64.71% | B | A (6 org) |
| 26 | K8 no. 15 | A one page printed report has 40 rows and four totals to compare. Which stack fits? | 64.71% | B | D (6 org) |
| 27 | K9 no. 7 | Why should you spend most of your limited prompt words describing encoding choices? | 66.67% | A | C (5 org) |
| 28 | K9 no. 20 | Six canteen stalls must be ranked. Which prompt line closes the riskiest default? | 66.67% | D | B (7 org) |
| 29 | K9 no. 30 | Your repair fixed the colours, but the title disappeared. What does this show? | 66.67% | C | A (7 org) |
| 30 | K8 no. 8 | A team says "We choose D3 because it is powerful." What is missing from a defensible ch... | 67.65% | B | A (10 org) |
| 31 | K8 no. 9 | A team needs a hand drawn floor plan whose shapes no chart grammar has. Which tool fits... | 67.65% | C | A (4 org) |
| 32 | K7 no. 5 | A sonified line chart rises, then one note jumps far above the rest. What does the list... | 71.43% | B | C (5 org) |
| 33 | K9 no. 8 | Which component of the prompt frame specifically dictates axis choices, ordering, and a... | 71.43% | B | D (8 org) |
| 34 | K8 no. 12 | Two million taxi trips, and the question is where pick ups are densest. Best first step? | 73.53% | B | D (4 org) |
| 35 | K6 no. 8 | Every participant tries both gesture schemes. Why do half meet scheme A first and half ... | 73.81% | C | B (5 org) |
| 36 | K9 no. 23 | The spec encodes theta with field 'share'. The CSV has only 'mode' and 'students'. Whic... | 73.81% | B | C (5 org) |
| 37 | K7 no. 1 | A chart image has no text alternative. What does a screen reader usually announce? | 74.29% | A | B (6 org) |

## 3. Pembahasan soal dengan benar < 65%

Diurutkan dari yang paling banyak salah.

### K9 no. 29 — 30.95% benar

**Soal:** Room occupancy (0 to 100%) is drawn with a red-yellow-green scale. Why is that poor?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Heatmaps should always use a full rainbow colour scale | 5 | 12% |
| B. Percentages cannot be shown with colour | 24 | 57% |
| C. Yellow cells cannot be printed on paper | 0 | 0% |
| D. It suggests a meaningful midpoint the data lack **(kunci)** | 13 | 31% |

**Kenapa kunci benar:** Okupansi ruangan 0–100% hanya bergerak satu arah (sedikit → penuh). Skala merah-kuning-hijau adalah skala divergen: dua warna yang bertemu di titik tengah. Skala divergen hanya tepat jika titik tengahnya punya arti (misal nol pada data untung/rugi). Di sini 50% tidak punya arti khusus, jadi skala itu "menciptakan" titik tengah palsu.

**Kenapa jawaban lain salah:** B ("persentase tidak bisa ditampilkan dengan warna") adalah generalisasi berlebihan. Persentase boleh dengan warna, asalkan pakai skala sekuensial (satu hue, terang → gelap). Masalahnya ada pada jenis skala, bukan pada pemakaian warna. A malah menyarankan rainbow, yang juga dilarang untuk nilai berurutan.

**Sumber materi:** W13 — Perceptual fault: "a diverging red-yellow-green scale on a quantity that only goes one way, which invents a meaningful middle"; glosarium Diverging scale: "two hues meeting at a meaningful midpoint".

### K7 no. 11 — 31.43% benar

**Soal:** Which label for a kiosk button follows the four plain-wording checks best?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Go | 1 | 3% |
| B. Room locator service, version two | 5 | 14% |
| C. More information and options | 17 | 49% |
| D. Show my room on the map **(kunci)** | 11 | 31% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** "Show my room on the map" lolos keempat cek: menyebut apa yang terjadi (cek 1), memakai kata pembaca (cek 2), konsisten (cek 3), kata penting di depan (cek 4). Contoh ini persis contoh di materi.

**Kenapa jawaban lain salah:** C ("More information and options") terdengar aman tetapi tidak mengatakan apa yang akan terjadi kalau ditekan; ini label generik yang gagal di cek 1 dan cek 4 (kata penting tidak di depan, karena tidak ada kata penting). B memakai istilah sistem ("service, version two"), gagal cek 2. A "Go" adalah contoh buruk yang disebut langsung di materi.

**Sumber materi:** W11 — Four checks for any label: "It says what happens, or what is there. 'Show my room on the map', not 'Go'."

### K9 no. 6 — 35.71% benar

**Soal:** Which two habits ensure reproducible results when generating visualization specifications with chat assistants?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Record the model name **(kunci)** | 31 | 74% |
| B. Use vague aesthetic terms | 4 | 10% |
| C. Start a new chat **(kunci)** | 22 | 52% |
| D. Combine multiple previous sessions | 25 | 60% |

Kombinasi yang dipilih (soal pilih dua):

| Kombinasi | Jumlah |
|---|---|
| Record the model name + Start a new chat | 15 |
| Combine multiple previous sessions + Record the model name | 13 |
| Combine multiple previous sessions + Start a new chat | 6 |
| Combine multiple previous sessions + Use vague aesthetic terms | 3 |
| Combine multiple previous sessions | 2 |
| Record the model name + Use vague aesthetic terms | 1 |
| Combine multiple previous sessions + Record the model name + Start a new chat | 1 |
| Record the model name | 1 |

**Kenapa kunci benar:** Dua kebiasaan reproducible menurut materi: mulai chat baru setiap run, dan catat nama model. Harus memilih keduanya (A + C).

**Kenapa jawaban lain salah:** Jawaban salah paling sering adalah A + D ("Record the model name" + "Combine multiple previous sessions"). D justru kebalikan dari "new chat": chat AI mengingat percakapan sebelumnya, sehingga isi sesi lama ikut memengaruhi jawaban dan hasil tidak bisa diulang orang lain. Banyak yang sudah benar memilih A tetapi menukar C dengan D.

**Sumber materi:** W13: "Start a new chat for each run. A chat AI remembers the conversation... A new chat means the prompt alone decides." dan "New chat every run. Write down the model."

### K8 no. 2 — 38.24% benar

**Soal:** x is month names typed nominal with no sort given. How do the months run along the axis?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Alphabetical, so April comes before January **(kunci)** | 13 | 38% |
| B. In calendar order, from January to December | 15 | 44% |
| C. Random, and different each time the page loads | 6 | 18% |
| D. Longest name first, then the shorter ones | 0 | 0% |

**Kenapa kunci benar:** Field nominal tidak punya urutan bawaan. Kalau spec tidak memberi `sort`, library mengurutkan nama bulan secara alfabet, jadi April muncul sebelum January.

**Kenapa jawaban lain salah:** B (urut kalender) adalah asumsi bahwa library "tahu" arti nama bulan. Library hanya melihat teks. Urutan kalender baru muncul kalau ditulis eksplisit, misal `"sort": ["Jan","Feb",...]` atau field bertipe temporal/ordinal.

**Sumber materi:** W12: "If month names are typed as nominal and nobody gave the library an order, the library will usually sort them alphabetically, and April comes before January."

### K8 no. 5 — 38.24% benar

**Soal:** A stacked bar uses stack "normalize". Users grew from 100 to 900. What can the reader not see?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Which group holds the biggest share of the users | 8 | 24% |
| B. The share of each group inside every bar | 7 | 21% |
| C. That the total of users grew nine times **(kunci)** | 13 | 38% |
| D. The order of the groups from bottom to top | 3 | 9% |
| Tidak menjawab | 3 | 9% |

**Kenapa kunci benar:** `stack: "normalize"` mengubah setiap batang menjadi 100%. Yang terlihat hanya proporsi tiap kelompok, sedangkan total absolut hilang. Pertumbuhan dari 100 ke 900 (9 kali) tidak terlihat sama sekali karena semua batang sama tinggi.

**Kenapa jawaban lain salah:** A dan B (kelompok dengan porsi terbesar, porsi tiap kelompok) justru informasi yang paling jelas di chart normalize; itu tujuan normalize. Kesalahan ini muncul karena membaca soal sebagai "apa yang ditampilkan" padahal yang ditanya "apa yang tidak bisa dilihat".

**Sumber materi:** Konsep stack normalize pada grammar Vega-Lite (W12, membaca chart spec). Tidak ada kutipan langsung di halaman W12.

### K8 no. 1 — 44.12% benar

**Soal:** A spec colours points by "cluster" (1, 2, 3) typed quantitative. What does the legend show?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Three separate hues, one for each cluster | 14 | 41% |
| B. An error, because 1, 2 and 3 are numbers | 4 | 12% |
| C. A smooth gradient, so clusters look ordered **(kunci)** | 15 | 44% |
| D. No legend, because colour needs a nominal field | 1 | 3% |

**Kenapa kunci benar:** Tipe quantitative berarti angka yang bisa dibandingkan dan dijumlah. Skala warna kuantitatif selalu gradien halus, sehingga cluster 1, 2, 3 tampil seperti terang → gelap dan cluster 2 seolah "di antara" 1 dan 3.

**Kenapa jawaban lain salah:** A (tiga hue terpisah) adalah hasil kalau field diberi tipe nominal, bukan quantitative. Jebakannya: angka 1, 2, 3 di sini hanya label (ID cluster), tetapi library mengikuti tipe yang ditulis di spec, bukan makna datanya.

**Sumber materi:** W12: "If the numbers 1, 2 and 3 identify three clusters and you mark the field as quantitative, the library will draw a smooth gradient... If you mark the field as nominal, you get three separate colours."

### K8 no. 7 — 44.12% benar

**Soal:** Bars use a log y scale. Bar B looks twice as long as bar A. What follows?

| Pilihan | Dipilih | % |
|---|---|---|
| A. B is exactly twice A, as with any bar chart | 6 | 18% |
| B. B is about half of A, because logs reverse order | 5 | 15% |
| C. Nothing can be said, because log scales hide all data | 7 | 21% |
| D. B is not twice A, since length is not proportional **(kunci)** | 15 | 44% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** Pada skala log, panjang batang sebanding dengan logaritma nilai, bukan nilainya. Batang dua kali lebih panjang tidak berarti nilainya dua kali lipat (biasanya jauh lebih besar).

**Kenapa jawaban lain salah:** A menganggap skala log sama dengan skala linear. C ("tidak bisa dikatakan apa-apa") berlebihan: nilai tetap bisa dibaca dari sumbu, hanya panjangnya yang tidak proporsional. B salah karena skala log tidak membalik urutan.

**Sumber materi:** Konsep kriteria persepsi Week 02–03 (panjang batang harus proporsional dengan nilai). Tidak ada kutipan langsung di halaman W12.

### K9 no. 24 — 45.24% benar

**Soal:** Lab wait data: 3 rows per day. The chart shows the sum of wait_min, days from A to Z. Which family?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Hallucinated data | 3 | 7% |
| B. Hallucinated field | 17 | 40% |
| C. Perceptual fault | 3 | 7% |
| D. Misleading default **(kunci)** | 19 | 45% |

**Kenapa kunci benar:** Kolom wait_min memang ada di data, jadi tidak ada yang dikarang. Masalahnya adalah default: dijumlah (sum) padahal seharusnya rata-rata (3 baris per hari), dan hari diurutkan A–Z, bukan Senin–Jumat. Dua-duanya contoh misleading default.

**Kenapa jawaban lain salah:** B (hallucinated field) dipilih 17 orang. Hallucinated field berarti spec memakai kolom yang tidak ada di tabel. Di soal ini kolomnya ada; yang salah adalah agregasi dan urutan, bukan nama field.

**Sumber materi:** W13 — Misleading default: "categories in alphabetical order instead of by value or by weekday; sum where a mean was needed". Hallucinated field: "The model refers to a column that does not exist".

### K9 no. 27 — 50.00% benar

**Soal:** The chart renders but ignores 'top 10' and shows all 15 courses. Which VisEval check fails?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Validity | 14 | 33% |
| B. Legality **(kunci)** | 21 | 50% |
| C. Readability | 6 | 14% |
| D. None, it rendered | 1 | 2% |

**Kenapa kunci benar:** Chart ter-render, jadi lolos Validity. Tetapi chart tidak sesuai permintaan ("top 10" diabaikan), jadi gagal di Legality, yaitu pemeriksaan kesesuaian dengan permintaan dan tabel.

**Kenapa jawaban lain salah:** A (Validity) dipilih 14 orang. Validity hanya menanyakan "apakah spec menghasilkan chart"; jawabannya ya. D ("none, it rendered") adalah kesalahan yang justru diperingatkan materi: chart rapi bukan bukti benar. Catatan: family-nya dropped instruction, tetapi yang ditanya adalah check VisEval, yaitu Legality.

**Sumber materi:** W13: "The renderer does the validity check for you; legality is where you compare against the request and against the table." Dropped instruction: "The prompt said 'top 10'... and the output ignores it."

### K7 no. 4 — 54.29% benar

**Soal:** A reader presses a key to move from a chart summary down to its axes. Which design dimension is this?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Description, what the screen reader says at each place | 3 | 9% |
| B. Structure, how the information is organised as a tree | 8 | 23% |
| C. Sonification, turning values into pitch | 1 | 3% |
| D. Navigation, how the reader moves between places **(kunci)** | 19 | 54% |
| Tidak menjawab | 4 | 11% |

**Kenapa kunci benar:** Berpindah dari ringkasan ke sumbu dengan menekan tombol adalah cara pembaca bergerak antar-tempat, jadi termasuk Navigation.

**Kenapa jawaban lain salah:** B (Structure) dipilih 8 orang. Structure adalah bagaimana informasi disusun sebagai pohon (ringkasan → sumbu → nilai). Struktur itu yang dilalui; aksi menekan tombol untuk berpindah adalah navigasi. Tiga dimensi Zong et al. memang saling terkait, jadi mudah tertukar.

**Sumber materi:** W11: Zong et al. (2022) — tiga design dimensions: structure, navigation, description. Pilihan jawaban di soal sendiri memberi definisinya.

### K7 no. 12 — 54.29% benar

**Soal:** A sonified chart starts with two short tones, one low and one high. What are they for?

| Pilihan | Dipilih | % |
|---|---|---|
| A. They act like the bottom and top of the y-axis **(kunci)** | 19 | 54% |
| B. They tell the listener which language to expect | 4 | 11% |
| C. They show where each new data series begins | 8 | 23% |
| D. They test that the speakers are loud enough | 3 | 9% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** Dua nada pendek di awal adalah nada acuan: nada terendah (220 Hz) dan tertinggi (880 Hz). Fungsinya seperti dasar dan puncak sumbu y, supaya pendengar tahu batas skala sebelum data diputar.

**Kenapa jawaban lain salah:** C (penanda awal seri baru) dipilih 8 orang. Nada itu diputar sekali di awal setiap klip, bukan di antara seri. D (tes volume) terdengar masuk akal tetapi tidak disebut di materi.

**Sumber materi:** W11: "The two reference tones at the start of every clip are the bottom and the top of that axis."

### K7 no. 13 — 54.29% benar

**Soal:** Why is a 120 row data table a weak description of a rising trend?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Screen readers cannot read the cells of a table aloud at all | 5 | 14% |
| B. The listener must hold the values and work out the trend **(kunci)** | 19 | 54% |
| C. WCAG 1.1.1 forbids using any table as a description | 6 | 17% |
| D. A table always hides the highest and lowest values | 3 | 9% |
| Tidak menjawab | 2 | 6% |

**Kenapa kunci benar:** Tabel 120 baris memaksa pendengar mengingat nilai satu per satu lalu menyimpulkan tren sendiri. Tren, bentuk, dan pengecualian adalah hal yang paling sulit didapat dari tabel yang dibacakan.

**Kenapa jawaban lain salah:** C (WCAG 1.1.1 melarang tabel) salah: tabel boleh dipakai, bahkan disebut sebagai bentuk long description. A salah: screen reader bisa membaca tabel. D salah: tabel tidak menyembunyikan nilai, justru semua nilai ada tetapi pola tidak.

**Sumber materi:** W11: "Sonification is good at exactly what a table is bad at: trends, shapes and exceptions"; glosarium Long description: "A fuller text or table...".

### K9 no. 13 — 54.76% benar

**Soal:** A chart renders successfully, but its field is absent from the table; what fails first?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Validity **(kunci)** | 23 | 55% |
| B. Colour contrast | 0 | 0% |
| C. Readability | 17 | 40% |
| D. Salience | 0 | 0% |
| Tidak menjawab | 2 | 5% |

**Kenapa kunci benar:** Menurut materi, chart yang memakai field yang tidak ada di tabel berhenti di gerbang pertama, VALID, karena hasilnya rusak atau kosong (tergantung library). Urutan gerbangnya Valid → Legal → Readable.

**Kenapa jawaban lain salah:** C (Readability) dipilih 17 orang. Readability adalah gerbang terakhir, jadi tidak mungkin "gagal pertama" jika masalahnya di data. Catatan: kalimat soal "renders successfully" memang bertentangan dengan kunci Validity, sehingga membingungkan. Kunci mengikuti contoh pie chart di materi.

**Sumber materi:** W13: "The pie stops at VALID: its field is not in the data, so the chart breaks or comes out empty."

### K7 no. 3 — 57.14% benar

**Soal:** You must cut one sentence from a description for blind readers. Which one goes?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Highest loans are in week 7, at about 900 | 5 | 14% |
| B. Loans rise to mid semester, then fall, with one dip | 4 | 11% |
| C. So the library should add staff in the middle weeks **(kunci)** | 20 | 57% |
| D. A line chart of weekly loans, weeks across the bottom | 5 | 14% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** Kalimat "So the library should add staff..." adalah Level 4 (konteks/kesimpulan penulis). Pembaca tunanetra menilai Level 4 paling tidak berguna; mereka butuh fakta.

**Kenapa jawaban lain salah:** Jawaban salah tersebar rata (A 5, B 4, D 5). A adalah Level 2 (angka), B Level 3 (pola), D Level 1 (konstruksi). Ketiganya isi yang dibutuhkan pembaca. Yang membuang salah satunya kemungkinan menganggap kesimpulan adalah bagian terpenting, padahal penulis berpenglihatan cenderung menulis ceritanya sendiri.

**Sumber materi:** W11: "Blind readers rated Level 4 among the least useful and asked for facts."

### K7 no. 9 — 57.14% benar

**Soal:** Alt text says "Bar chart showing data." Which rewrite helps a blind reader most?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Loans by week: peak 900 in week 7, low 150 in week 1, one dip **(kunci)** | 20 | 57% |
| B. A tall, colourful bar chart with a legend and a grey title bar | 4 | 11% |
| C. Bar chart of loans by week; it proves the library needs more staff | 8 | 23% |
| D. Figure 3: see the report for the chart of loans by week | 2 | 6% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** A memberi isi chart: variabel (loans by week), angka ekstrem (puncak 900 minggu 7, terendah 150 minggu 1), dan pola (one dip). Itu Level 1–3.

**Kenapa jawaban lain salah:** C dipilih 8 orang: menyebut jenis chart tetapi isinya kesimpulan ("it proves the library needs more staff"). Itu Level 4, bukan data, dan kata "proves" klaim berlebihan. B hanya deskripsi tampilan visual (warna, legend). D hanya merujuk ke tempat lain.

**Sumber materi:** W11 — empat level Lundgard & Satyanarayan (2022); contoh deskripsi perpustakaan Level 1–3.

### K9 no. 14 — 59.52% benar

**Soal:** A prompt requests sorted values, but the generated chart is unsorted; which repair diagnosis fits best?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Data hallucination | 2 | 5% |
| B. Readability fault | 8 | 19% |
| C. Prompt fault | 7 | 17% |
| D. Model fault **(kunci)** | 25 | 60% |

**Kenapa kunci benar:** Permintaan "sorted" sudah ditulis di prompt, tetapi model tidak mengikutinya. Itu MODEL failure (dropped instruction).

**Kenapa jawaban lain salah:** B (Readability fault) bukan diagnosis PROMPT/MODEL; itu nama gerbang pengecekan. C (Prompt fault) berlaku kalau kamu tidak pernah menyebut pilihan itu; di sini sudah disebut.

**Sumber materi:** W13: "PROMPT failures: a choice you never made, which the model made for you... MODEL failures: you said it, and the model did something else."

### K7 no. 14 — 60.00% benar

**Soal:** A description holds only Level 1 and Level 4. What do blind readers still lack?

| Pilihan | Dipilih | % |
|---|---|---|
| A. The chart title, which they never hear read | 2 | 6% |
| B. More of the author's own conclusions | 6 | 17% |
| C. Statistics and trends, Levels 2 and 3 **(kunci)** | 21 | 60% |
| D. The colour of each bar and the font used | 4 | 11% |
| Tidak menjawab | 2 | 6% |

**Kenapa kunci benar:** Level 1 = konstruksi, Level 4 = konteks/kesimpulan. Yang hilang adalah Level 2 (statistik: nilai tertinggi/terendah) dan Level 3 (pola/tren), dan itulah yang paling dibutuhkan pembaca tunanetra.

**Kenapa jawaban lain salah:** B (lebih banyak kesimpulan penulis) dipilih 6 orang, padahal itu Level 4 yang sudah ada dan dinilai paling tidak berguna. D (warna dan font) bukan informasi data.

**Sumber materi:** W11 — empat level deskripsi; "four separate things a description can contain, and four separate things it can forget."

### K7 no. 15 — 60.00% benar

**Soal:** An English label sits on an Indonesian page with no language declared. What happens?

| Pilihan | Dipilih | % |
|---|---|---|
| A. The screen reader skips the label as foreign text | 9 | 26% |
| B. The screen reader translates it into Indonesian first | 4 | 11% |
| C. The label is read in perfect English | 0 | 0% |
| D. It is read with Indonesian pronunciation **(kunci)** | 21 | 60% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** Screen reader membaca teks dengan aturan bahasa halaman. Kalau label Inggris tidak diberi deklarasi bahasa, label itu dibaca dengan lafal Indonesia.

**Kenapa jawaban lain salah:** A (dilewati) dipilih 9 orang. Screen reader tidak melewati teks asing; ia tetap membacanya, hanya dengan lafal yang salah. B salah: screen reader tidak menerjemahkan. C (lafal Inggris sempurna) hanya terjadi kalau bahasanya dideklarasikan.

**Sumber materi:** W11: "declare the language of each so that a screen reader pronounces each correctly" (WCAG SC 3.1.1, 3.1.2).

### K8 no. 6 — 61.76% benar

**Soal:** A heatmap shows an ordered quantity in the rainbow scheme. Which Week 2 and 3 idea does it break?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Hue steps do not read as an ordered change in lightness **(kunci)** | 21 | 62% |
| B. Colour must never be used to carry a quantity on any heatmap | 8 | 24% |
| C. A good colour scale needs at least ten clearly separate hues | 4 | 12% |
| D. Warm colours must always be used for the larger values | 0 | 0% |
| Tidak menjawab | 1 | 3% |

**Kenapa kunci benar:** Rainbow memakai perubahan hue. Mata tidak membaca urutan hue sebagai urutan nilai; urutan dibaca dari perubahan lightness. Untuk nilai berurutan dipakai skala sekuensial (satu hue, terang → gelap).

**Kenapa jawaban lain salah:** B ("warna tidak boleh membawa kuantitas di heatmap") adalah generalisasi berlebihan. Heatmap memang memakai warna untuk kuantitas; yang salah hanya pilihan skalanya.

**Sumber materi:** W13 (mengulang W02–03): "Ordered values need a lightness ramp in one hue (a sequential scale), not a rainbow".

### K9 no. 12 — 61.90% benar

**Soal:** Which prompt-frame component specifies axes, ordering, and aggregation?

| Pilihan | Dipilih | % |
|---|---|---|
| A. The chart title | 7 | 17% |
| B. The viewer description | 2 | 5% |
| C. The task statement | 6 | 14% |
| D. The encoding specification **(kunci)** | 26 | 62% |
| Tidak menjawab | 1 | 2% |

**Kenapa kunci benar:** ENCODING adalah bagian prompt frame yang berisi x, y, urutan, agregasi, bin, warna, dan filter.

**Kenapa jawaban lain salah:** A (judul) dan C (task) dipilih 7 dan 6 orang. TASK menyatakan apa yang harus dilakukan penonton, tetapi tidak menetapkan sumbu atau agregasi. Judul masuk STYLE. Soal ini hampir sama dengan K9 no. 8 (71% benar); di sana jebakannya juga TASK.

**Sumber materi:** W13: "TASK (what the viewer must do) · DATA (exact column names) · MARK · ENCODING (x, y, order, aggregate, bin, colour, filter) · STYLE (title, labels, colours)."

### K9 no. 19 — 61.90% benar

**Soal:** Prompt: 'Show wait time per weekday.' The data have 3 rows per day. What is left to the model?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Whether to use the mean or the sum **(kunci)** | 26 | 62% |
| B. The exact column names used in the data | 5 | 12% |
| C. How many weekdays the data table holds | 8 | 19% |
| D. The numbers in the data table | 2 | 5% |
| Tidak menjawab | 1 | 2% |

**Kenapa kunci benar:** Prompt tidak menyebut agregasi, padahal ada 3 baris per hari. Model harus memilih sendiri: mean atau sum. Itu pilihan yang "tersisa" untuk model.

**Kenapa jawaban lain salah:** C (jumlah hari) dipilih 8 orang dan B (nama kolom) 5 orang. Keduanya sudah ditentukan oleh data yang ditempel, bukan oleh model.

**Sumber materi:** W13 (soal latihan): "Name two choices the model must make that you did not." → "The aggregate, for example mean or sum; and the order of the weekdays."

### K9 no. 25 — 61.90% benar

**Soal:** 40 exam scores are drawn as 40 bars of height 1 or 2. The task was the distribution. Which family?

| Pilihan | Dipilih | % |
|---|---|---|
| A. Task mismatch **(kunci)** | 26 | 62% |
| B. Hallucinated data | 0 | 0% |
| C. Dropped instruction | 8 | 19% |
| D. Perceptual fault | 8 | 19% |

**Kenapa kunci benar:** Tugasnya melihat distribusi, tetapi chart menampilkan 40 batang tiap skor. Chart menjawab pertanyaan lain, sehingga termasuk task mismatch.

**Kenapa jawaban lain salah:** C (dropped instruction) dan D (perceptual fault) masing-masing 8 orang. Dropped instruction berarti ada perintah eksplisit (mis. "bin 10") yang diabaikan; soal tidak menyebut perintah itu. Perceptual fault berarti chart sudah benar secara isi tetapi sulit dibaca.

**Sumber materi:** W13 — Task mismatch: "Forty exam scores drawn as forty separate bars of height one or two show every score but hide the distribution, which was the question."

### K9 no. 18 — 64.29% benar

**Soal:** A chat AI returns a clean chart with a title and tidy axes. What do you know so far?

| Pilihan | Dipilih | % |
|---|---|---|
| A. That it matches your data | 4 | 10% |
| B. That a viewer can read it easily | 8 | 19% |
| C. Only that its spec is valid **(kunci)** | 27 | 64% |
| D. That it answers the viewer's task | 3 | 7% |

**Kenapa kunci benar:** Chart yang ter-render rapi hanya membuktikan spec-nya valid. Legality (cocok dengan data/permintaan) dan readability belum dicek.

**Kenapa jawaban lain salah:** B ("mudah dibaca penonton") dipilih 8 orang. Tampilan rapi tidak sama dengan readable untuk tugasnya. Materi menegaskan bahwa polish is not evidence.

**Sumber materi:** W13: "If it draws, you know only that the spec is valid; legality and readability are not yet checked."

### K9 no. 21 — 64.29% benar

**Soal:** 'Compare the gross of these films.' The table has local_gross and world_gross. What is the issue?

| Pilihan | Dipilih | % |
|---|---|---|
| A. A chat AI cannot read data given as CSV text | 5 | 12% |
| B. Gross is not a quantitative field | 8 | 19% |
| C. The prompt allows more than one right chart **(kunci)** | 27 | 64% |
| D. Films can only be shown as a pie chart | 2 | 5% |

**Kenapa kunci benar:** Tabel punya dua kolom gross (local dan world), dan prompt tidak menyebut yang mana. Lebih dari satu chart bisa dianggap benar, jadi prompt-nya ambigu.

**Kenapa jawaban lain salah:** B (gross bukan kuantitatif) dipilih 8 orang. Gross adalah angka pendapatan, jelas kuantitatif. Masalahnya ada di prompt, bukan tipe data.

**Sumber materi:** W13 — prompt frame bagian DATA: "exact column names"; glosarium ambiguous prompt.

### K8 no. 4 — 64.71% benar

**Soal:** The kiosk browser is old and cannot be updated. What should make you doubt a WebGPU only stack?

| Pilihan | Dipilih | % |
|---|---|---|
| A. WebGPU only works for flat charts, never for maps or 3D scenes | 6 | 18% |
| B. Support depends on browser and device, so check them first **(kunci)** | 22 | 65% |
| C. WebGPU was removed from every major browser earlier this year | 2 | 6% |
| D. WebGPU needs a paid licence for every kiosk that runs it | 4 | 12% |

**Kenapa kunci benar:** WebGPU antarmuka GPU yang lebih baru. Dukungannya bergantung pada browser dan perangkat, jadi untuk kiosk dengan browser lama yang tidak bisa di-update, dukungan harus dicek dulu.

**Kenapa jawaban lain salah:** A ("WebGPU hanya untuk chart datar") salah secara fakta; WebGPU justru untuk grafis GPU termasuk 3D. C dan D juga klaim yang tidak benar.

**Sumber materi:** W12 — glosarium WebGPU: "The newer browser interface to the GPU, now in major browsers." Fakta PLATFORM menentukan pilihan stack.

### K8 no. 15 — 64.71% benar

**Soal:** A one page printed report has 40 rows and four totals to compare. Which stack fits?

| Pilihan | Dipilih | % |
|---|---|---|
| A. D3, because it is the most powerful tool for every chart | 4 | 12% |
| B. A declarative library: no custom shape and no GPU needed **(kunci)** | 22 | 65% |
| C. A GPU library, to be safe in case the data grows | 2 | 6% |
| D. Any tool at all, because the stack never matters with 40 rows | 6 | 18% |

**Kenapa kunci benar:** 40 baris dan empat total untuk laporan cetak: tidak perlu bentuk kustom dan tidak perlu GPU. Library deklaratif sudah cukup dan paling sederhana.

**Kenapa jawaban lain salah:** D ("tool apa saja") dipilih 6 orang. Stack tetap harus dipilih dengan alasan. A (D3 karena powerful) adalah alasan yang dikritik materi: alat yang lebih khusus dan lebih sulit tanpa keuntungan.

**Sumber materi:** W12: "Choosing C buys a more specialised tool and a steeper learning curve for no gain"; pilihan stack dimulai dari DATA, TASK, PLATFORM.

## 4. Soal 65–75% benar (catatan singkat)

| Soal | Benar | Kunci | Catatan |
|---|---|---|---|
| K9 no. 7 | 66.67% | A. Defaults easily distort intent | Default library mudah membelokkan maksud; jebakan C ("model tidak paham style"). |
| K9 no. 20 | 66.67% | D. Sort bars by portions, largest first | Default paling berisiko untuk ranking adalah urutan; jebakan B (palet warna) adalah soal style. |
| K9 no. 30 | 66.67% | C. Each repair is a new chart, so check it all | Setiap regenerasi adalah chart baru, jadi cek semuanya; jebakan A (repair hanya mengubah satu baris). |
| K8 no. 8 | 67.65% | B. Data size, task and platform, a rejected option, a limit | Pilihan stack perlu data, task, platform, opsi yang ditolak, dan batasan; jebakan A (daftar fitur lebih panjang). |
| K8 no. 9 | 67.65% | C. D3, because it draws every shape you tell it to | Bentuk kustom yang tidak ada di grammar chart → D3; jawaban salah tersebar. |
| K7 no. 5 | 71.43% | B. The trend is rising, and one value is an outlier | Sonifikasi memberi tren dan outlier, bukan nilai tepat; jebakan C (unit dan skala sumbu). |
| K9 no. 8 | 71.43% | B. ENCODING | Sama dengan K9 no. 12: ENCODING; jebakan D (TASK). |
| K8 no. 12 | 73.53% | B. Count trips in each map cell, then draw the cells | Untuk kepadatan 2 juta titik: hitung per sel (binning) dulu; jawaban salah tersebar. |
| K6 no. 8 | 73.81% | C. Practice helps whatever comes second, so orders are balanced | Counterbalancing: yang kedua diuntungkan latihan; jebakan A dan B masing-masing 5 orang. |
| K9 no. 23 | 73.81% | B. Hallucinated field | Field 'share' tidak ada di CSV → hallucinated field; jebakan C (misleading default). |
| K7 no. 1 | 74.29% | A. "Image", or the file name, with no data at all | Gambar tanpa alt dibaca "image" atau nama file; jebakan B (judul dan label sumbu dibacakan). |

## 5. Pola kesalahan

Sebagian besar soal yang sulit jatuh ke salah satu dari lima pola berikut.

### 5.1 Mengira library atau model "tahu maksud" data

Library mengikuti tipe dan pengaturan yang ditulis di spec, bukan arti datanya.

| Soal | Yang diasumsikan | Yang sebenarnya terjadi |
|---|---|---|
| K8 no. 2 | Nama bulan otomatis urut kalender | Nominal tanpa `sort` → urut alfabet |
| K8 no. 1 | Angka cluster 1, 2, 3 jadi tiga warna | Tipe quantitative → gradien |
| K9 no. 24 | Sum dan urutan A–Z dianggap kolom karangan | Kolom ada; yang salah default agregasi dan urutan |
| K9 no. 19 | Model tidak perlu memilih apa-apa | Agregasi (mean/sum) tidak disebut, jadi model yang memilih |

### 5.2 Menukar istilah yang berdekatan

Ini pola paling sering di Kuis 9. Pasangan yang tertukar:

| Pasangan | Bedanya | Soal |
|---|---|---|
| Validity vs Legality vs Readability | Valid = spec menghasilkan chart. Legal = cocok dengan permintaan dan tabel. Readable = penonton bisa mengerjakan tugasnya. Dicek berurutan. | K9 no. 13, 18, 27 |
| Prompt fault vs Model fault | Prompt = kamu tidak menyebut pilihannya. Model = kamu sudah menyebut, model tidak mengikuti. | K9 no. 14 |
| Hallucinated field vs Misleading default | Hallucinated = kolom tidak ada di data. Misleading default = kolom ada, tetapi sort/agregasi/skala bawaan menyesatkan. | K9 no. 23, 24 |
| Task mismatch vs Dropped instruction vs Perceptual fault | Task mismatch = chart menjawab pertanyaan lain. Dropped = perintah eksplisit diabaikan. Perceptual = isi benar tetapi sulit dibaca. | K9 no. 25, 27 |
| TASK vs ENCODING (prompt frame) | TASK = apa yang dilakukan penonton. ENCODING = x, y, urutan, agregasi, bin, warna, filter. | K9 no. 8, 12 |
| Structure vs Navigation | Structure = susunan pohon informasi. Navigation = cara berpindah di dalamnya. | K7 no. 4 |

### 5.3 Menganggap kesimpulan sebagai deskripsi yang baik

Di Kuis 7, pilihan yang berisi kesimpulan penulis (Level 4) sering dipilih sebagai deskripsi yang baik, atau dipertahankan saat harus membuang kalimat. Materi W11 menyatakan sebaliknya: pembaca tunanetra menilai Level 4 paling tidak berguna dan meminta fakta (Level 2 angka, Level 3 pola). Soal: K7 no. 3, 9, 14.

### 5.4 Generalisasi berlebihan ("tidak bisa", "tidak boleh")

Pilihan yang melarang sesuatu secara total cukup sering dipilih, padahal masalahnya hanya pada pilihan skala atau cara pakai:

- K9 no. 29: "persentase tidak bisa dengan warna" (24 orang) → yang salah skala divergennya.
- K8 no. 6: "warna tidak boleh membawa kuantitas di heatmap" → yang salah rainbow-nya.
- K7 no. 13: "WCAG melarang tabel" → tabel boleh, hanya lemah untuk menyampaikan tren.
- K8 no. 7: "skala log menyembunyikan semua data" → hanya panjang batang yang tidak proporsional.

### 5.5 Skala yang menyembunyikan informasi

Soal yang menanyakan apa yang hilang karena transformasi skala: normalize menghilangkan total (K8 no. 5), log membuat panjang tidak proporsional (K8 no. 7). Banyak yang menjawab apa yang terlihat, bukan apa yang hilang.

## 6. Yang perlu diulang sebelum EAS

Urut dari yang paling banyak menyumbang kesalahan:

1. **W13:** tiga gerbang VisEval (valid → legal → readable), enam failure family, prompt vs model fault, lima bagian prompt frame, kebiasaan reproducible (chat baru, catat model).
2. **W12:** tipe field (nominal/ordinal/quantitative) dan efeknya pada warna dan urutan, `sort`, `stack: normalize`, skala log, memilih stack dari DATA–TASK–PLATFORM dengan alasan dan opsi yang ditolak.
3. **W11:** empat level deskripsi dan mana yang dibutuhkan pembaca tunanetra, tiga dimensi Zong et al., nada acuan sonifikasi, empat cek label, deklarasi bahasa.
4. **W02–03 (muncul lagi di K8 dan K9):** skala sekuensial vs divergen vs rainbow, kapan titik tengah bermakna.
