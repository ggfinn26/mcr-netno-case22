# Rekap Induk Korpus Netnografi MCR Jakarta 2026

Dokumen ini mengunci inventaris seluruh berkas di `data_bersih/korpus/` per **2026-12-02** beserta aturan pencegahan hitung ganda (*anti-double-counting*) untuk pelaporan di Bab III dan Bab IV.

## 1. Kronologi Empiris Lapangan (16 Bulan)

| Fase | Rentang Waktu | Peristiwa Kunci | Jejak Data di Repo |
|---|---|---|---|
| **Fase 1** | 7–9 Juli 2025 | MCR diumumkan sebagai *headliner* Hammersonic 2026 (3 Mei 2026) & pembukaan tiket awal | `ig_media_7postingan_komentar.csv` (`IGM01`–`IGM02`: 892 baris; 854 `DALAM`) |
| **Fase 2** | 20 Desember 2025 | MCR batal tampil di festival Hammersonic; Ravel mengubahnya menjadi konser tunggal di JIS (22 Nov 2026). Unggahan awal di `@ravelentertainment` di-*take down*/diarsipkan | `sumber/Rantung_2025_chemical_romance_batal.md`, `sumber/JPNN_2026_memori_hammersonic_https.md`, `ig_media_7postingan_komentar.csv` (`IGM03`–`IGM05`: 2.902 baris; 2.795 `DALAM`) |
| **Fase 3** | 31 Jan – 7 Feb 2026 | Pengumuman harga resmi konser tunggal JIS (mulai Rp1.059.000) & *war* tiket 7 Feb 2026 pukul 15.00 WIB | `sumber/IDXChannel_2026_daftar_harga_tiket.md`, `ig_media_7postingan_komentar.csv` (`IGM06`–`IGM07`: 468 baris; 457 `DALAM`) |
| **Fase 4** | Okt – 22 Nov 2026 | Tren video nostalgia penonton (*dulu vs kini*, *inner child*, kategori kursi) & promosi resmi hari-H di JIS | `ravel_posts_bersih.csv` (`RV08`, `RV02`, `RV03`), `ravel_rv03_video_catatan.md`, `video_coding.csv` (70 video), `tiktok_tren_beli_tiket.csv` (80 baris), `tiktok_caption.csv` (56 baris), `ig_reel_meta.csv` (18 reel) |
| **Fase 5** | 23 – 28 Nov 2026 | Residu emosional pasca-konser (*post-concert depression*, distribusi *fancam*, refleksi penantian 18 tahun) | `ravel_posts_bersih.csv` (`RV07`), `threads_3utas_komentar.csv` (642 baris; 635 `DALAM`), sebagian unggahan pasca-22 Nov di `tiktok_tren_beli_tiket.csv` & `tiktok_caption.csv` |

---

## 2. Tabel Inventaris Berkas & Aturan Anti-Hitung-Ganda

### A. Rumusan 1 — Promosi Resmi (`@ravelentertainment`)

| Berkas Acuan | Total Baris | Unit Unik `DALAM` | Status & Aturan Pakai |
|---|---:|---:|---|
| `ravel_posts_bersih.csv` | 4 | **4** | **Acuan utama RM1** (`RV08`, `RV02`, `RV03`, `RV07`). Hasil dedup dari 11 baris `ravel_posts.csv` (`RV04`=`RV08`, `RV01`=`RV07`, 6 baris lain non-MCR). |
| `ravel_rv03_video_catatan.md` | 1 dok | *(bagian dari `RV03`)* | Catatan isi video resmi 3m35d (`DgCZh2xIyHu`): atribut penonton, wawancara lagu, *sing-along* Helena ("Ifan Sorong"), dan kartu akhir poster resmi JIS (`PR1`–`PR5`). |
| `ravel_posts.csv` | 11 | *(digantikan)* | **Jangan dijumlahkan lagi**; disimpan hanya sebagai jejak sebelum dedup. |

> **Catatan metodologis RM1:** Unggahan pra-konser resmi di `@ravelentertainment` telah di-*take down* pasca-perubahan skema Hammersonic ke konser tunggal JIS, sedangkan akun `@mychemicalromance` tidak memuat unggahan khusus Jakarta di *feed* utama. Materi promosi resmi pra-konser ditriangulasi lewat 4 dokumen `ADA_TERBACA` di `sumber/` dan 7 unggahan akun media (`IGM01`–`IGM07`).

### B. Rumusan 2 — Konten Nostalgia & Promosi Tidak Resmi oleh Penonton

| Berkas Acuan | Pelantar | Total Baris | Unit Unik `DALAM` | Keterangan & Pencegahan Duplikasi |
|---|---|---:|---:|---|
| `video_coding.csv` (+ `video_index.csv`) | TikTok / IG | 70 | **56** *(dalam/tak jelas)* | 66 dari 70 memakai templat *dulu vs kini* (`UP1`), 12 menampilkan tiket (`UP2`); 8 `periksa`, 6 `LUAR_JAKARTA`. |
| `tiktok_tren_kode_awal.csv` (+ `tiktok_tren_beli_tiket.csv`) | TikTok | 80 | **44** | 79 terbaca (1 gagal unduh); 44 `DALAM` (38 memenuhi syarat promosi tidak resmi), 22 `?`, 14 `LUAR`. |
| `tiktok_caption.csv` | TikTok | 56 | **51** *(non-overlap)* |Seluruhnya bertagar/konteks konser Jakarta; **5 baris** (`T09`, `T15`, `T21`, `T28`, `T38`) cocok persis dengan `tiktok_tren_beli_tiket.csv` sehingga dikurangkan agar tidak terhitung ganda. |
| `ig_reel_meta.csv` | Instagram | 18 | **11** | 11 `DALAM`, 1 `PERIKSA` (bahasa Filipina), 6 `LUAR`. |
| `threads_3utas_komentar.csv` *(khusus `unggahan utama`)* | Threads | 3 | **3** | Tiga utas induk pasca-konser (`TH01`, `TH02`, `TH03`). |
| **Subtotal Konten Penonton Unik (`DALAM`)** | **3 pelantar** | — | **165** *(atau **109** di luar 56 video lokal)* | Bebas tumpang tindih antarberkas. |

### C. Rumusan 3 — Interaksi Antarpenonton di Kolom Komentar & Utas

| Berkas Acuan | Pelantar & Konteks | Total Baris | Unit Unik `DALAM` | Akun Unik | Aturan Anti-Hitung-Ganda |
|---|---|---:|---:|---:|---|
| `ig_media_7postingan_komentar.csv` | IG — 7 unggahan 5 akun media lintas 3 fase pra-konser (Jul 2025–Feb 2026) | 4.262 | **4.106** | 3.652 | **Acuan utama pra-konser.** Memuat tanggal eksak `YYYY-MM-DD`; 156 baris `LUAR` (spam jastip/luar negeri) dikeluarkan. |
| `ig_media_hammersonic_mcr_komentar.csv` | IG — 2 unggahan awal Hammersonic (`HAI01`, `VLX01`) | 912 | *(digantikan)* | *(767)* | **JANGAN dijumlahkan lagi**; 100% tercakup lebih bersih pada `IGM01`–`IGM02` di `ig_media_7postingan_komentar.csv`. |
| `ravel_rv02_komentar_lengkap.csv` | IG — Komentar unggahan resmi `RV02` (`DgCyw7EoUyJ`) | 85 | **84** *(tanpa caption)* | 77 | **Acuan utama `RV02`.** Menggantikan 65 baris OCR lama `RV02` di `ravel_komentar.csv`. |
| `ravel_rv03_komentar_lengkap.csv` | IG — Komentar unggahan resmi `RV03` (`DgCZh2xIyHu`) | 102 | **101** *(tanpa caption)* | 82 | **Acuan utama `RV03`.** Menggantikan 81 baris OCR lama `RV03` di `ravel_komentar.csv`. |
| `ravel_komentar.csv` *(khusus `post == 'RV07'`)* | IG — Komentar unggahan resmi pasca-konser `RV07` | 229 *(total berkas)* | **83** *(hanya `RV07`)* | — | **Hanya ambil 83 baris `RV07`**; abaikan baris `RV02` (65) dan `RV03` (81) di berkas ini. *(Belum dikodekan ke skema v4).* |
| `ig_komentar_kode_awal.csv` (+ `ig_komentar_bersih.csv`) | IG — Komentar pada Reel penonton (`R01`–`R18`) | 165 | **108** | — | 108 `DALAM` (55 dari `R14`), 8 `PERIKSA`, 49 `LUAR`. *(Masih berskema kode v3 lama).* |
| `threads_3utas_komentar.csv` *(balasan)* | Threads — Balasan pada 3 utas pasca-konser (23–28 Nov 2026) | 639 *(balasan)* | **632** | 457 *(penonton)* | 635 `DALAM` total dikurangi 3 `unggahan utama` yang sudah dihitung di Tabel B; 7 spam `LUAR` dikeluarkan. |
| **Subtotal Interaksi Komentar/Balasan Unik (`DALAM`)** | **IG & Threads** | — | **5.114** | — | **0 baris duplikat antarberkas.** |

---

## 3. Ringkasan Total Korpus Bersih (Tanpa Hitung Ganda)

- **Promosi Resmi Primer (`DALAM`):** **4 unggahan** `@ravelentertainment` (+ 4 sumber berita/resmi `ADA_TERBACA` & 7 unggahan media untuk fase pra-konser yang di-*take down*).
- **Konten Unggahan Penonton (`DALAM`):** **165 unit** (56 video lokal, 44 video tren TikTok, 51 caption TikTok unik, 11 Reel IG, 3 utas utama Threads).
- **Interaksi Komentar & Balasan (`DALAM`):** **5.114 baris** (4.106 komentar IG pra-konser, 268 komentar pada akun resmi Ravel, 108 komentar pada Reel penonton, 632 balasan utas Threads).
- **Total Keseluruhan Unit Analisis Relevan (`DALAM`):** **5.283 unit** bebas tumpang tindih lintas **Instagram, TikTok, dan Threads** (rentang 7 Juli 2025 – 28 November 2026).
