# Rangkuman EAS Visualisasi Informasi (Kuis 5–9)

Bahan belajar EAS mata kuliah Visualisasi Informasi (course GIGA-IV, minggu 9–14).
Materinya disusun ulang **per kuis**, bukan per minggu. Setiap file berisi materi yang
dibutuhkan untuk kuis itu, lalu semua soalnya beserta pembahasan.

Sumber materi: halaman course <https://giga-iv.github.io/course/> (W09–W14), slide/infografis
dari kelas, dan hasil Kahoot Kuis 5–9.

## Cara menjalankan web latihan (ala Kahoot)

Versi online: **<https://fatihkuliah.github.io/visin_materi_eas/>** (latihan Kahoot + semua PDF). Kalau mau jalan lokal:

Butuh Python 3 (sudah ada di Linux/macOS; di Windows install dari python.org).

```sh
cd latihan-kahoot
python3 -m http.server 8000
```

Lalu buka **<http://localhost:8000>** di browser. Pilih kuis, lalu klik **Mulai**.
Untuk mematikan server, tekan `Ctrl+C` di terminal.

> Di Windows, pakai `python` atau `py` kalau `python3` tidak dikenali.
> Kalau `index.html` dibuka langsung (double-click), daftar kuis tidak muncul otomatis. Pilih file
> `latihan-kahoot/soal/kuisN.json` lewat tombol file di halaman awal.

## Mulai dari sini

Buka folder [`rangkuman/pdf/`](rangkuman/pdf/).

| File | Materi | Kuis | Rata-rata kelas |
|---|---|---|---|
| [`kuis5.pdf`](rangkuman/pdf/kuis5.pdf) | Menjelaskan dengan chart: kata vs gambar, annotation, author/reader-driven, storyboard | Kuis 5 (W09) | 91,5% |
| [`kuis6.pdf`](rangkuman/pdf/kuis6.pdf) | User study: finding, 7 scenario Lam et al., task-based, insight-based, counterbalancing, SEQ, think-aloud | Kuis 6 (W10) | 94,0% |
| [`kuis7.pdf`](rangkuman/pdf/kuis7.pdf) | Accessibility: alt text, 4 level deskripsi, structure/navigation/description, sonification, label & WCAG | Kuis 7 (W11) | 66,5% |
| [`kuis8.pdf`](rangkuman/pdf/kuis8.pdf) | Chart spec: mark/encoding/type, aggregate, normalize, log scale, declarative vs D3, SVG/Canvas/GPU, reproducibility | Kuis 8 (W12) | 66,9% |
| [`kuis9.pdf`](rangkuman/pdf/kuis9.pdf) | NL2VIS: prompt 5 bagian, 6 failure family, gate Valid → Legal → Readable, prompt vs model failure | Kuis 9 (W13) | 71,0% |
| [`tambahan-w14.pdf`](rangkuman/pdf/tambahan-w14.pdf) | Uncertainty: quantile dotplot, reliability diagram, PCA/t-SNE/SHAP, base rate | belum ada kuis | – |

Isi setiap PDF:

1. **Kotak inti**: ide utama dalam 2–3 kalimat.
2. **Materi**: urut dari konsep dasar ke yang dipakai di soal, dengan diagram dan contoh dari kuliah.
3. **Ringkas sebelum ujian**: poin-poin untuk dibaca ulang terakhir.
4. **Soal kuis + pembahasan**: pilihan ditulis polos (tanpa tanda kunci). Kunci ada di kotak abu-abu
   di bawah soal, berisi alasan dan, untuk soal yang sering salah, kenapa pilihan populer itu salah.
   Label merah = kurang dari 75% kelas menjawab benar.

### Cara belajar yang disarankan

1. Kerjakan dulu Kuis 7, 8, 9 (yang paling sering salah). Baca kotak inti dan ringkasan, lalu jawab soal
   sambil menutup kotak jawaban.
2. Baca materi hanya di bagian soal yang salah.
3. Kuis 5 dan 6 cukup dibaca ringkasannya dan dicek soal berlabel merah.
4. W14 dibaca terakhir, karena belum pernah keluar di kuis.

## Latihan ala Kahoot

Folder [`latihan-kahoot/`](latihan-kahoot/) berisi simulasi Kahoot: 304 soal (90 asli + 214 latihan baru),
timer 30 detik, pause, skip, pilih soal, dan pembahasan. Jalankan `python3 -m http.server` di folder itu,
lalu buka di browser. Detailnya ada di [README-nya](latihan-kahoot/README.md).

## Struktur folder

```
EAS/
├── README.md
├── latihan-kahoot/          ← simulasi Kahoot (index.html + soal/*.json)
├── rangkuman/
│   ├── pdf/                 ← hasil jadi, baca ini
│   └── tex/                 ← source LaTeX
│       ├── gaya.sty         style bersama (warna, kotak, format soal)
│       ├── kuis5.tex … kuis9.tex, tambahan-w14.tex
│       └── soal/            daftar soal per kuis (di-generate, jangan diedit manual)
├── kuis/
│   ├── soal-kuis-5-9.md     semua soal, pilihan, dan kunci (polos, tanpa pembahasan)
│   ├── analisis-kuis-5-9.md soal yang paling sering salah dan pola kesalahannya
│   └── data/                file Kahoot asli (.xlsx) + ringkasan-kuis.json hasil ekstraksi
├── materi/
│   ├── web/                 halaman course W09–W14 hasil scraping (Markdown)
│   └── slide/               slide dan infografis dari kelas
└── scripts/                 script untuk scraping dan generate file di atas
```

## Build ulang

Butuh TeX Live (pdflatex, latexmk) dengan paket `XCharter`, `sourcesanspro`, `tcolorbox`, `tikz`,
dan `hyphenat`. Python 3 hanya diperlukan kalau mau generate ulang soal.

```sh
# 1. (opsional) generate ulang daftar soal dari data + pembahasan di scripts/alasan.py
python3 scripts/gen_tex.py

# 2. compile semua PDF
cd rangkuman/tex
for f in kuis5 kuis6 kuis7 kuis8 kuis9 tambahan-w14; do
  latexmk -pdf -interaction=nonstopmode -outdir=build $f.tex
done
cp build/*.pdf ../pdf/
```

Script lain di `scripts/`:

| Script | Fungsi | Contoh |
|---|---|---|
| `extract.py` | baca `*Results.xlsx` Kahoot → JSON (butuh `openpyxl`) | `python3 scripts/extract.py kuis/data kuis/data/ringkasan-kuis.json` |
| `gen_soal.py` | JSON → `soal-kuis-5-9.md` | `python3 scripts/gen_soal.py kuis/soal-kuis-5-9.md` |
| `gen_analisis.py` | JSON + `notes.py` + `pola.md` → `analisis-kuis-5-9.md` | `python3 scripts/gen_analisis.py kuis/analisis-kuis-5-9.md` |
| `gen_tex.py` | JSON + `alasan.py` → `rangkuman/tex/soal/*.tex` | `python3 scripts/gen_tex.py` |
| `scrape.mjs` | scraping halaman course dengan headless Chrome (butuh `puppeteer-core`, `turndown`) | `node scripts/scrape.mjs materi/web w09-who-drives-the-thread` |

## Catatan

- **Tidak ada Kuis 4.** Datanya tidak tersedia, jadi rangkuman mulai dari Kuis 5.
- **Kuis 7 dimainkan di minggu 12**, tapi materinya W11. Nama file Kahoot-nya memang "Quiz 7 W12".
- **Slide/infografis kadang bertentangan dengan halaman web.** Rangkuman ini mengikuti halaman web
  (kuis juga mengikutinya). Setiap perbedaan ditandai di kotak merah di PDF terkait, misalnya:
  - infografis 11a menyebut Level 1 sebagai "Fact vs Editorialising" (seharusnya Construction);
  - infografis 13a menaruh filter di DATA (seharusnya ENCODING);
  - confusion matrix di PDF 14b beda dengan web (dipakai angka web).
- **Kunci Kuis 9 no. 13** ("renders successfully" tapi kuncinya Validity) memang janggal. Penjelasannya ada di
  pembahasan soal itu.
- Beberapa penjelasan adalah kesimpulan dari definisi di kuliah, bukan kutipan langsung. Semuanya diberi
  keterangan di PDF (misalnya penempatan "sum bukan mean" di gate LEGAL).
- Bahasa: Indonesia, dengan istilah teknis tetap dalam bahasa Inggris seperti di kuliah.
