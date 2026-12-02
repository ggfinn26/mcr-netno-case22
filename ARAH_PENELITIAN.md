# Arah Penelitian (versi 4.1, diperbarui 2026-12-02)

**Inti:** Ravel Entertainment menjual nostalgia lewat promosi resmi yang sempat terputus dan diarsipkan/*take down* akibat perubahan skema acara (dari festival Hammersonic Mei 2026 menjadi konser tunggal JIS 22 November 2026). Di tengah jeda 16 bulan dan sifat fana (*ephemerality*) promosi resmi itu, **penonton bersama ekosistem media komunitas ikut mempromosikan konser, menjaga kesinambungan informasi tiket/jadwal, dan merawat antusiasme lewat tren serta interaksi nostalgia buatan mereka sendiri.**

Status: korpus data media sosial telah dikunci (**5.283 unit relevan `DALAM` bebas hitung ganda** lintas Instagram, TikTok, dan Threads; lihat rincian lengkap di `data_bersih/korpus/rekap_korpus.md`). Naskah Bab I–III (`data_bersih/naskah/proposal_v3_netnografi.md`) siap diselaraskan ke arah ini.

## Judul kerja (usulan, boleh dipertajam)

Nostalgia Dijual, Penonton Ikut Menjajakan: Netnografi Promosi Resmi dan Partisipasi Penonton pada Konser My Chemical Romance Live in Jakarta 2026

*(Catatan judul: fokus resmi diarahkan ke promotor Ravel Entertainment karena akun resmi MCR tidak mengunggah promosi khusus Jakarta di feed utama).*

## Rumusan masalah

1. Bagaimana Ravel Entertainment mengemas nostalgia sebagai materi promosi konser di tengah perubahan skema acara dari festival ke konser tunggal?
2. Bagaimana penonton membuat dan menyebarkan konten nostalgia di TikTok, Instagram, dan Threads yang berfungsi sebagai promosi tidak resmi konser?
3. Bagaimana interaksi antarpenonton di kolom komentar dan utas percakapan memperluas promosi serta menyambung informasi konser sejak pengumuman awal hingga pasca-konser?

## Definisi kerja "penonton ikut mempromosikan"

Sebuah konten buatan penonton dihitung sebagai **promosi tidak resmi** bila memenuhi minimal dua dari tiga syarat:

- menyebut atau menampilkan konser Jakarta (tiket, tanggal, venue JIS/Hammersonic Jakarta, atau tagar);
- mengajak, memberi informasi, atau memamerkan keikutsertaan (beli tiket, kategori kursi, ajakan `@mention` ikut *war*, atau distribusi dokumentasi pengalaman);
- memakai penanda MCR (lagu, lirik/meme lokal seperti *"Ifan Sorong / wasey wasey"*, atribut era *The Black Parade*, atau narasi *inner child*) sebagai pemicu nostalgia.

Yang diukur: **bentuk dan fungsi komunikatif** promosi di teks, video, dan interaksi. **Bukan** dampak kausal terhadap jumlah penjualan tiket.

## Pemetaan korpus final (bebas hitung ganda, per 2026-12-02)

Rincian lengkap dan aturan anti-hitung-ganda tersedia di `data_bersih/korpus/rekap_korpus.md`.

| Rumusan | Berkas Utama di `data_bersih/korpus/` | Isi & Cakupan `DALAM` | Kekuatan |
|---|---|---|---|
| **1 (Resmi)** | `ravel_posts_bersih.csv`, `ravel_rv03_video_catatan.md` + 4 berkas di `sumber/` | **4 unggahan primer** `@ravelentertainment` H-1 s.d. pasca-konser (`PR1`–`PR5`), ditambah triangulasi 4 berita/dokumen `ADA_TERBACA` & 7 unggahan media untuk fase pra-konser yang telah di-*take down* promotor | **Utuh secara kronologis** (primer hari-H + rekaman sekunder pra-konser) |
| **2 (Konten Penonton)** | `video_coding.csv`, `tiktok_tren_kode_awal.csv`, `tiktok_caption.csv`, `ig_reel_meta.csv`, `threads_3utas_komentar.csv` | **165 unit unggahan penonton unik**: 56 video lokal (templat *dulu vs kini* `UP1`), 44 video tren TikTok (`DALAM`), 51 caption TikTok non-overlap, 11 Reel IG, dan 3 utas induk Threads | **Kuat & lintas pelantar** |
| **3 (Interaksi)** | `ig_media_7postingan_komentar.csv`, `ravel_rv02_komentar_lengkap.csv`, `ravel_rv03_komentar_lengkap.csv`, `ravel_komentar.csv` (`RV07`), `ig_komentar_kode_awal.csv`, `threads_3utas_komentar.csv` | **5.114 baris komentar/balasan unik `DALAM`**: 4.106 komentar IG lintas 3 fase pra-konser (Jul 2025–Feb 2026; `IN4`=1.093, `IN2`=702, `IN5`=569, `IN3`=156, `UP3`=73), 268 komentar di akun Ravel (`RV02`+`RV03`+`RV07`), 108 komentar Reel penonton, dan 632 balasan utas Threads pasca-konser (`IN2`=386, `IN3`=149, `IN5`=87, `N-V`=18) | **Sangat kuat (longitudinal 16 bulan)** |

## Kelemahan & batasan yang wajib diakui jujur di naskah

1. **Klaim promosi dibatasi pada bentuk dan fungsi komunikatif, bukan dampak penjualan.** Tidak ada data angka konversi penjualan tiket dari unggahan penonton.
2. **Unggahan pra-konser resmi promotor sudah di-*take down*.** Akibat pembatalan slot MCR di Hammersonic Mei 2026 dan peralihan ke konser tunggal JIS 22 Nov 2026, materi pra-konser `@ravelentertainment` tidak lagi tersisa di *feed* resmi dan direkonstruksi melalui sumber berita kontemporer serta akun media komunitas; akun resmi `@mychemicalromance` juga tidak memiliki unggahan khusus Jakarta.
3. **Keterbatasan visual pada sebagian korpus TikTok.** Pada `video_coding.csv` (70 video) visual terbaca tetapi satu templat meme mendominasi (66/70); sebaliknya pada `tiktok_tren_beli_tiket.csv` (80 baris) pengodean hanya membaca teks *caption* dan judul audio tanpa *overlay* visual.
4. **Cakupan komentar per unggahan tidak 100% dari angka penghitung platform.** Komentar yang disembunyikan, dihapus, atau dibatasi sistem tidak ikut terekspor (mis. `RV02` 84 dari 107 tertulis; `RV03` 101 dari 120 tertulis; `ig_komentar_*` sekitar 70%).
5. **Pengodean berbantuan AI masih memerlukan verifikasi sampel manusia** (dan 83 baris `RV07` serta 108 baris komentar Reel masih memakai format awal bila hendak digabung ke tabel frekuensi kode v4).
6. **Penyesuaian pelantar dari proposal v3.** Proposal v3 menyebut Instagram, X, dan TikTok; realisasi data mencakup **Instagram, TikTok, dan Threads** (X tidak dipakai).

## Kesiapan literatur Bab II (patuhi `sumber/daftar_sumber.csv`)

**Aturan mutlak:** hanya berkas berstatus `ADA_TERBACA` di `sumber/daftar_sumber.csv` yang boleh disitir. Saat ini terdapat **10 sumber `ADA_TERBACA`** (antara lain Putri & Febriyanti, 2026 untuk budaya partisipatif/netnografi TikTok; Moss et al., 2026 untuk memori kolektif festival musik; Rahman, 2026 untuk nostalgia & loyalitas penggemar; Wu & Abdullah, 2026 untuk memori kultural musik; Doshi et al., 2026; ditambah 4 sumber berita/resmi konser).
- Buku/artikel yang masih berstatus `TIDAK_ADA` (termasuk Kozinets, 2020; Braun & Clarke, 2022; Tuten, 2021; Sedikides & Wildschut, 2018) **tidak boleh disitir** sebelum berkasnya tersedia dan terbaca di repo, atau diganti dengan literatur jurnal akses terbuka (OA) yang diunduh legal dan diverifikasi ke `daftar_sumber.csv`.
- Konsep tambahan yang perlu dicarikan jurnal OA `ADA_TERBACA`: *electronic word-of-mouth (eWOM)* / *user-generated content (UGC)* dalam pemasaran konser/acara, penonton sebagai *prosumer/co-creator* promosi, dan landasan metodologi netnografi/analisis tematik berstatus OA.

## Prioritas kerja selanjutnya (urut)

1. **Verifikasi sampel kode** yang sudah disajikan (TikTok tren, `RV02`, `RV03`, IG 7 postingan, dan Threads) + seragamkan kode v4 untuk `RV07` (83 baris) & `ig_komentar_kode_awal.csv` (108 baris) bila diperlukan.
2. **Cari, verifikasi DOI, dan unduh jurnal OA legal** (`cari-unduh-sumber`) untuk menambal pustaka Bab II & Bab III yang masih `TIDAK_ADA`.
3. **Selaraskan Bab I–III** di berkas baru `data_bersih/naskah/proposal_v4_netnografi.md` (judul, kronologi Hammersonic → JIS, tiga rumusan baru, pelantar Instagram–TikTok–Threads, definisi kerja, dan etika/metodologi jujur).
4. **Susun Bab IV–V** berbasis 5.283 unit `DALAM` yang sudah terkunci.
