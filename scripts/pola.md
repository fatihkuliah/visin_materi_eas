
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
