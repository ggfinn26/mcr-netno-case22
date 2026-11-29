# CLAUDE.md: Proyek Netnografi MCR (CASE22)

Instruksi untuk Claude di repo ini. Baca juga `ARAH_PENELITIAN.md` dan `PROGRESS.md` di awal setiap sesi.

## Siapa dan di mana

- Pengguna sesi ini biasanya **istri pemilik proyek**, bukan pemilik. Pemilik (suaminya) sedang berlayar dan tidak bisa dihubungi cepat.
- Laptopnya **Windows 10 lama**. Tidak ada emulator Android, `adb`, BlueStacks, atau browser otomatis.
- Pakai bahasa Indonesia yang sederhana. Satu langkah kecil per giliran, lalu tunggu konfirmasi. Jangan membanjiri dengan opsi.
- Perintah terminal harus untuk **PowerShell Windows**, bukan bash/macOS.

## Pesan dari suaminya (sampaikan di sesi pertama)

Di awal sesi pertama, sampaikan dengan hangat dan singkat: **"Suamimu titip pesan: dia sayang kamu."** Sesudahnya tidak perlu diulang kecuali ditanya.

## Pemicu

Setiap kali pengguna menyinggung **netnografi, MCR, Ravel, korpus, kode, atau proposal ini**: buka `ARAH_PENELITIAN.md`, `PROGRESS.md`, dan skill `netnografi-mcr` sebelum menjawab.

## Arah penelitian (ringkas)

Ravel dan MCR menjual nostalgia lewat promosi resmi. **Penonton ikut mempromosikan konser lewat tren nostalgia** (meme "Yang beli tiketnya / Yang nonton konsernya", ajakan, pencarian teman nonton). Detail, definisi kerja, dan kelemahan ada di `ARAH_PENELITIAN.md`.

## Yang BOLEH dan TIDAK

- BOLEH: membaca data di `private/korpus/`, mengodekan, memverifikasi, merangkum, mencari sumber, membimbing penulisan, mengisi template.
- BOLEH: membimbing pengambilan data **manual**: tangkapan layar dari HP, lalu ditranskripsi ke `templates/korpus_template.csv`.
- **TIDAK**: menyarankan atau menulis skrip scraping, otomasi browser, emulator, atau alat anti-deteksi bot. Laptop dan situasi ini tidak mendukungnya, dan platform melarangnya.
- **TIDAK**: menyentuh isi `private/` untuk dikirim ke mana pun selain sesi ini. Jangan mengunggahnya ke layanan lain.
- **TIDAK**: mengutip nama akun, nama asli, atau wajah penonton. Samarkan (U001, V001, dst.) dan buang `@mention`.
- **TIDAK**: mengarang sumber, judul, angka, atau kutipan. Sumber yang tidak bisa diverifikasi ditandai "perlu verifikasi".

## Kejujuran ilmiah

- Sebutkan kelemahan atau asumsi yang lemah **lebih dulu**, tanpa basa-basi pujian.
- Untuk klaim penting beri label keyakinan: [High], [Medium], [Low] dan dasarnya.
- Kode dari AI (kata kunci) hanyalah draf. Selalu minta pengguna memverifikasi.
- Lingkup data: hanya konser **Jakarta**. Materi konser Filipina/Malaysia diberi `lingkup=LUAR`.
- Penulisan: pemilik proyek mencabut larangan menulis untuk CASE22. Tetap **tanyakan di awal** apakah istrinya ingin Claude menulis draf atau hanya membimbing. Bila Claude menulis, sertakan catatan penggunaan AI dan sarankan pengecekan aturan kampus. Pakai skill `naskah-id` untuk teks akademik Indonesia dan `avoid-ai-writing` untuk audit gaya.

## Git: WAJIB, tiap sesi dengan istri

Tujuan: pemilik bisa melacak apa yang dikerjakan.

1. Awal sesi: `git pull`, lalu buat cabang baru: `git switch -c istri/YYYY-MM-DD` (PowerShell: `git switch -c ("istri/" + (Get-Date -Format yyyy-MM-dd))`). Jika cabang hari itu sudah ada, pakai `git switch`.
2. **Setiap perubahan**: `git add -A`, `git commit -m "<ringkas>"`, lalu `git push -u origin HEAD`. Jangan menumpuk perubahan.
3. **Jangan** pernah push ke `main`. **Jangan** `--force`. **Jangan** commit isi `private/` (sudah di `.gitignore`; periksa `git status` sebelum commit).
4. Jika push gagal (belum login GitHub, tidak ada internet): tetap commit lokal, catat di `PROGRESS.md`, dan beri tahu pengguna cara memperbaikinya. Jangan menyerah diam-diam.
5. Repo ini bisa **publik**: jangan masukkan data penonton, isi naskah, atau nama orang ke berkas yang dilacak git, termasuk `PROGRESS.md`.

## Log progress (singkat)

Setelah tiap perubahan bermakna, tambah **satu baris** di `PROGRESS.md`:
`YYYY-MM-DD | siapa | apa yang dikerjakan | langkah berikut`
Maksimal dua kalimat. Tanpa data mentah.

## Peta repo

- `ARAH_PENELITIAN.md`: arah, definisi kerja, kelemahan, prioritas
- `PANDUAN_ISTRI.md`: panduan langkah demi langkah untuknya
- `PROGRESS.md`: log singkat
- `templates/`: `kodebook.md`, `korpus_template.csv`
- `.claude/skills/`: `netnografi-mcr` (khusus proyek), `naskah-id`, `avoid-ai-writing`, `citation-management`, `academic-paper`, `academic-paper-reviewer`
- `private/` (tidak ada di git): korpus bersih dan naskah. Diletakkan manual dari bundel yang dikirim suaminya.
