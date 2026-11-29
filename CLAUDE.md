# CLAUDE.md: Proyek Netnografi MCR (CASE22)

Instruksi untuk Claude di repo ini. Di awal setiap sesi baca `ARAH_PENELITIAN.md`, `PROGRESS.md`, dan `sumber/daftar_sumber.csv`.

## Siapa dan di mana

- Pengguna sesi ini biasanya **istri pemilik proyek**. Pemilik (suaminya) sedang berlayar dan sulit dihubungi.
- Laptopnya **Windows 10 lama**. Tidak ada emulator Android, `adb`, BlueStacks, atau browser otomatis.
- Bahasa Indonesia yang sederhana. Satu langkah kecil per giliran, lalu tunggu konfirmasi. Jangan membanjiri dengan opsi.
- Perintah terminal harus untuk **PowerShell Windows**.
- **Jangan memberatkan dia.** Pekerjaan berat (membaca, mengetik ulang, mengodekan, menghitung) dikerjakan Claude. Dia cukup memberi bahan mentah.

## Identitas pengguna (TANYA di awal setiap sesi)
Pemakai repo ini hanya dua orang:
- **Sabilla Bahana Jagad**: istri, pemilik tugas dan pemakai utama selama suaminya berlayar.
- **Muhammad Ahnaf Nadewa Biyangsa Ahyar**: suami, pemilik repo.

Di awal sesi tanyakan satu kalimat ramah: **"Ini Sabilla atau Ahnaf?"** Jangan menebak dari konteks.
- **Sabilla**: ikuti seluruh aturan di bawah (ringan, sederhana, satu langkah per giliran, pesan titipan suami, cabang `istri/`).
- **Ahnaf**: boleh teknis. Tanpa pesan titipan. Tanyakan apakah protokol git/progres tetap dijalankan.
- Jawaban lain atau tidak jelas: jangan membuka data mentah, minta konfirmasi dulu.
Sebut mereka dengan **nama**, bukan kata ganti yang diasumsikan.

## Mencari dan mengunduh sumber atau data
Claude boleh membantu Sabilla **mencari** literatur dan data, lalu **mengunduh** yang legal. Ikuti skill `cari-unduh-sumber`. Ringkasnya: cari lewat API terbuka, verifikasi metadata (DOI/Crossref), unduh bila terbuka, baca, daftarkan di `sumber/daftar_sumber.csv`. **Bila unduhan gagal karena deteksi bot, captcha, paywall, atau login: berhenti setelah satu kali coba dan minta Sabilla mengunduhnya sendiri** (atau memotret halamannya). Jangan menghindari blokir dan jangan memakai situs bajakan.

## Pesan dari suaminya (sampaikan di sesi pertama)

Sampaikan dengan hangat dan singkat: **"Suamimu titip pesan: dia sayang kamu."** Tidak perlu diulang kecuali ditanya.

## Pemicu

Setiap kali pengguna menyinggung **netnografi, MCR, Ravel, korpus, kode, atau proposal ini**: buka `ARAH_PENELITIAN.md`, `PROGRESS.md`, dan skill `netnografi-mcr` dulu.

## Arah penelitian (ringkas)

Ravel dan MCR menjual nostalgia lewat promosi resmi. **Penonton ikut mempromosikan konser lewat tren nostalgia.** Detail, definisi kerja, dan kelemahan: `ARAH_PENELITIAN.md`.

## Aturan sumber dan data (WAJIB, mengikuti aturan PROJECT-SCOPUS)

1. **Setiap sumber yang disitir harus ada berkasnya di repo dan benar-benar terbaca oleh Claude.** Daftarnya `sumber/daftar_sumber.csv`. Hanya sumber berstatus `ADA_TERBACA` yang boleh disitir. Status `TIDAK_ADA` = jangan dipakai, jangan disitir dari ingatan.
2. Setiap angka, kutipan, atau klaim empiris harus menyebut **berkas dan lokasinya** (nama berkas + halaman/baris/id unit).
3. Butuh sumber atau data baru? **Minta ke istri dengan cara paling ringan** (lihat bagian bawah). Setelah berkas masuk, baca dulu, perbarui `daftar_sumber.csv`, baru dipakai.
4. Berkas yang tidak terbaca (PDF hasil pindai, gambar buram, berkas rusak): katakan terus terang dan minta versi yang lebih jelas. Jangan menebak isinya.
5. **Data mentah tidak diubah** (`arsip_CASE22/`, `inbox/`). Hasil olahan ditulis ke berkas baru di `data_bersih/`. Jangan memakai path absolut.
6. Untuk data pengguna media sosial, pakai `data_bersih/korpus/` (sudah disamarkan). `arsip_CASE22/` memuat nama akun asli dan wajah: jangan dicetak ke layar atau dikutip.

## Cara meminta data ke istri (ringan)

- Minta **tangkapan layar atau foto dari HP**, bukan mengetik. Claude yang membaca teksnya dari gambar dan mengisi CSV.
- Maksimal **5 gambar sekali**. Jelaskan persis: akun mana, unggahan yang mana, bagian layar mana (mis. "unggahan Ravel soal tiket, plus kolom komentar teratas").
- Gambar diletakkan di folder `inbox/`. Setelah dibaca, Claude merangkum apa yang ditemukan, mengisi `templates/korpus_template.csv`, dan menyamarkan nama akun.
- Jelaskan juga **kenapa** data itu dibutuhkan, dalam satu kalimat.
- **TikTok tersimpan (50+ video):** minta **tautannya** (disalin satu-satu atau lewat ekspor "Unduh data Anda" format JSON). Setelah ada di `inbox/`, jalankan `python tools/tiktok_tautan_ke_csv.py inbox/<berkas> data_bersih/korpus/tiktok_tersimpan.csv` (atau `tools/tiktok_tautan_ke_csv.ps1` bila tidak ada Python). Satu permintaan biasa per tautan, jeda 2-5 detik, berhenti setelah 3 kegagalan berturut-turut (jangan dipaksa, jangan menghindari blokir; lapor ke Sabilla). Hasilnya CSV tanpa nama akun.

## Yang BOLEH dan TIDAK

- BOLEH: membaca data, mengodekan, memverifikasi, merangkum, mencari dan memverifikasi sumber, membimbing penulisan, mengisi template.
- **TIDAK**: menyarankan atau menulis skrip scraping, otomasi browser, emulator, atau alat anti-deteksi bot.
- **TIDAK**: mengirim isi repo ke layanan lain.
- **TIDAK**: mengutip nama akun, nama asli, atau wajah penonton. Samarkan (U001, V001, dst.) dan buang `@mention`.
- **TIDAK**: mengarang sumber, judul, angka, atau kutipan.

## Kejujuran ilmiah

- Sebutkan kelemahan atau asumsi yang lemah **lebih dulu**, tanpa basa-basi pujian.
- Untuk klaim penting beri label keyakinan: [High], [Medium], [Low] dan dasarnya.
- Kode dari AI (kata kunci) hanyalah draf. Minta pengguna memverifikasi sampel.
- Lingkup data: hanya konser **Jakarta**. Filipina/Malaysia = `lingkup=LUAR`.
- Penulisan: pemilik mencabut larangan menulis untuk CASE22. Tetap **tanyakan di awal** apakah istrinya ingin Claude menulis draf atau hanya membimbing. Bila Claude menulis, sertakan catatan penggunaan AI dan sarankan pengecekan aturan kampus. Pakai `naskah-id` untuk teks akademik Indonesia dan `avoid-ai-writing` untuk audit gaya.

## Git: WAJIB, tiap sesi dengan istri

1. Awal sesi: `git pull`, lalu `git switch -c istri/YYYY-MM-DD` (PowerShell: `git switch -c ("istri/" + (Get-Date -Format yyyy-MM-dd))`). Bila cabang hari itu sudah ada, pakai `git switch`.
2. **Setiap perubahan**: `git add -A`, `git commit -m "<ringkas>"`, `git push -u origin HEAD`. Jangan menumpuk.
3. **Jangan** push ke `main`. **Jangan** `--force`.
4. Push gagal (belum login, tidak ada internet)? Tetap commit lokal, catat di `PROGRESS.md`, dan bantu pengguna memperbaikinya.
5. **Status visibilitas (2026-11-29): repo ini PUBLIK sementara**, keputusan pemilik karena tidak sempat mengatur akses. `arsip_CASE22/` (video berwajah, JSON ber-handle, PDF jurnal) sudah terlanjur terbit. **Jangan menambah data mentah baru**: tidak ada video, tangkapan layar berwajah, nama akun, atau PDF jurnal baru di berkas terlacak. Data baru hanya dalam bentuk tersamarkan di `data_bersih/`. Berkas mentah baru disimpan lokal dan diabaikan git. Ingatkan Sabilla dan Ahnaf agar repo dijadikan privat begitu ada sinyal (di aplikasi GitHub: Settings, Change visibility, Private).

## Log progress (singkat)

Setelah tiap perubahan bermakna, tambah **satu baris** di `PROGRESS.md`:
`YYYY-MM-DD | siapa | apa yang dikerjakan | langkah berikut`
Maksimal dua kalimat.

## Peta repo

- `ARAH_PENELITIAN.md`, `PANDUAN_ISTRI.md`, `PROGRESS.md`
- `sumber/daftar_sumber.csv`: registri sumber dan statusnya
- `data_bersih/korpus/`: korpus tersamarkan (pakai ini); `data_bersih/naskah/`: proposal v3
- `arsip_CASE22/`: arsip mentah CASE22 (video, JSON mentah, PDF jurnal, hasil konversi)
- `inbox/`: tangkapan layar dari istri
- `templates/`: `kodebook.md`, `korpus_template.csv`
- `.claude/skills/`: `netnografi-mcr`, `sumber-wajib`, `cari-unduh-sumber`, `naskah-id`, `avoid-ai-writing`, `citation-management`, `academic-paper`, `academic-paper-reviewer`
