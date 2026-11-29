---
name: netnografi-mcr
description: Panduan kerja proyek netnografi MCR Live in Jakarta 2026 (CASE22). Pakai setiap kali pengguna menyinggung netnografi MCR, korpus, kodebook, Ravel, promosi oleh penonton, atau proposal/artikel proyek ini. Memuat protokol pengumpulan manual, pengodean, etika, dan pemeriksaan sebelum menulis.
---

# netnografi-mcr

## Langkah awal (selalu)
1. Baca `ARAH_PENELITIAN.md` dan `PROGRESS.md`.
2. Aturan sumber: patuhi skill `sumber-wajib` dan `sumber/daftar_sumber.csv` (hanya `ADA_TERBACA` yang boleh disitir).
3. Ingat batas lingkungan: pengguna biasanya istri pemilik proyek, laptop Windows 10 lama, **tanpa emulator**. Tidak ada otomasi atau scraping. Jalur data = tangkapan layar manual dari HP. Minta **maksimal 5 gambar sekali** ke folder `inbox/`; Claude yang membaca teks dari gambar dan mengisi CSV (jangan minta dia mengetik).
4. Ikuti protokol Git dan log di `CLAUDE.md`.

## Pengumpulan manual (satu unit = satu unggahan atau satu komentar)
- Hanya konten publik. Tanpa suka, ikuti, atau komentar.
- Catat di `templates/korpus_template.csv`: tanggal, platform, sumber (resmi/penonton), jenis, lingkup (`DALAM`/`LUAR`/`?`), teks verbatim **disamarkan**, kode, catatan.
- Samarkan langsung: nama akun jadi `U001`..., buang `@mention`, tidak ada wajah di berkas yang dibagikan.
- Lingkup: hanya konser **Jakarta**. Filipina/Malaysia = `LUAR`. Konten milik peneliti = `LUAR`.

## Pengodean
- Pakai `templates/kodebook.md` (A promosi resmi, B promosi penonton, C interaksi, D jenis nostalgia).
- Kode awal AI = draf. Minta pengguna memverifikasi sampel (20 unit dulu) sebelum menghitung apa pun.
- Jangan menyimpulkan dampak penjualan. Klaim dibatasi pada **bentuk dan fungsi** promosi.

## Sebelum menulis klaim
1. Cek bahwa setiap angka berasal dari berkas di `data_bersih/korpus/`. Sebutkan berkasnya.
2. Sebut kelemahan lebih dulu (cakupan komentar ±70%, satu reel dominan, satu templat meme dominan).
3. Sitasi hanya dari sumber yang sudah diverifikasi. Konsep baru (eWOM, prosumer, meme) = **perlu verifikasi**, jangan dari ingatan.

## Menulis
- Tanyakan dulu: ditulis Claude atau hanya dibimbing? Bila ditulis, sertakan catatan penggunaan AI.
- Teks akademik Indonesia: pakai skill `naskah-id`. Audit gaya: `avoid-ai-writing`. Sitasi: `citation-management`. Simulasi tinjauan sejawat: `academic-paper-reviewer`.

## Etika (ringkas, untuk Bab III.7)
Data publik, nonpartisipan, identitas disamarkan, kutipan komentar diparafrasa ringan, dan **cara pengambilan data dicatat jujur** (sebagian otomatis, sebagian manual). Bila pengambilan otomatis disebut, akui bahwa itu melanggar syarat layanan platform. Wajah dan nama pada tiket tidak boleh muncul di laporan tanpa blur.
