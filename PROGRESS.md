# Log Progress (singkat)

Format: `tanggal | siapa | apa | langkah berikut`. Maksimal dua kalimat per baris. Tanpa data mentah.

2026-11-29 | pemilik+Claude | Korpus awal: TikTok 56 caption, 70 video lokal, IG 18 reel (165 komentar), Ravel 4 postingan MCR unik (±229 komentar). Arah diubah ke "penonton ikut mempromosikan lewat nostalgia" | Lengkapi sisi resmi MCR secara manual (belum ada), verifikasi kode awal.
2026-11-29 | pemilik+Claude | Pengambilan otomatis dihentikan: platform memblokir login otomatis; pemindaian akun resmi MCR macet (6 postingan tur Eropa, tak ada Jakarta) | Ganti ke tangkapan layar manual dari HP.
2026-11-29 | pemilik+Claude | Repo dibuat, skill (netnografi-mcr, naskah-id, avoid-ai-writing, citation-management, academic-paper, academic-paper-reviewer) dan panduan untuk istri ditambahkan | Istri mulai dari `PANDUAN_ISTRI.md`.
2026-11-29 | catatan | `ravel_posts.csv` masih punya baris duplikat (gulir berulang); `ig_komentar_*` ±70% dari komentar tertulis | Dedup dan periksa saat verifikasi.
2026-11-29 | pemilik+Claude | Seluruh isi CASE22 dimasukkan ke `arsip_CASE22/`; korpus tersamarkan di `data_bersih/`; registri sumber dibuat: dari 33 pustaka proposal v3 hanya 3 yang berkasnya ada dan terbaca | Cari dan kirim PDF untuk pustaka yang akan dipakai; jangan menyitir yang TIDAK_ADA.
2026-11-29 | pemilik+Claude | Repo kedua `sdmk-volunteer-miwf` dibuat untuk tugas SDMK volunteer MIWF (BRIEF masih kosong) | Istri memotret instruksi tugas.
2026-11-29 | pemilik+Claude | Ditambahkan: tanya identitas di awal sesi (Sabilla/Ahnaf), skill cari-unduh-sumber (cari, verifikasi DOI, unduh legal; bila diblokir minta Sabilla mengunduh) | Sabilla mulai dari PANDUAN_ISTRI.md.
2026-11-29 | pemilik+Claude | Sumber dicari lewat OpenAlex dan diunduh jalur akses terbuka: pustaka proposal v3 yang ADA_TERBACA naik dari 3 ke 8 dari 33 (1 PDF, 4 halaman web, 3 sudah ada). Klaim harga, 7 Februari, JIS, dan 22 Nov terdukung sumber | Sabilla: kerjakan `sumber/UNDUH_SABILLA.md` (artikel dulu).
2026-11-29 | pemilik+Claude | Alat baru `tools/tiktok_tautan_ke_csv.py` (teruji, 3 dari 3 tautan) dan versi `.ps1` (belum teruji) untuk mengubah tautan TikTok tersimpan jadi CSV caption/tanggal/statistik; oEmbed TikTok tak lagi memberi caption | Sabilla kirim tautan TikTok (atau ekspor data); proses ke `data_bersih/korpus/tiktok_tersimpan.csv`.
2026-11-29 | pemilik+Claude | Pencarian kata kunci TikTok (bukan tagar; tanpa login) untuk tren yang beli tiketnya + MCR: 4 kueri, 80 video unik, 79 terbaca (66 terbit Nov 2026; median 63 suka; total 4,27 juta putar; audio Helena 15 video) di data_bersih/korpus/tiktok_tren_beli_tiket.csv | Kodekan (UP1-UP4, IN1-IN4), cek lingkup Jakarta, cocokkan dengan 56 caption sebelumnya.
