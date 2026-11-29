# Panduan untuk Istriku

**Dari suamimu yang sedang berlayar: aku sayang kamu. ❤️**
Pelan-pelan saja. Kamu tidak perlu menyelesaikan semuanya. Satu langkah kecil tiap hari sudah cukup.

---

## Gambaran besar (30 detik)

- Penelitian: **bagaimana penonton konser MCR Jakarta ikut mempromosikan acaranya lewat tren nostalgia**, sementara Ravel dan MCR menjual nostalgia.
- Sebagian besar data **sudah dikumpulkan** (komentar Instagram, caption TikTok, 70 video). Kamu tidak perlu menjalankan program rumit.
- Yang tersisa: **melengkapi data resmi** (manual dari HP), **memeriksa kode**, lalu **menulis**.
- Semua rinci arah penelitian ada di `ARAH_PENELITIAN.md`.

## Yang kamu butuhkan

1. Laptop Windows 10-mu dan koneksi internet.
2. HP dengan Instagram (login) untuk tangkapan layar.
3. Folder `private/` dari suamimu (lewat Google Drive atau flashdisk). **Wajib**, karena datanya tidak ada di GitHub.
4. Salah satu dari dua jalur ini:

|              | Jalur A: Claude Code di laptop                           | Jalur B: tanpa instal                                         |
| ------------ | -------------------------------------------------------- | ------------------------------------------------------------- |
| Cocok bila   | Laptop kuat dan Windows 10 sudah ter-update              | Laptop lambat atau instal gagal                               |
| Cara         | Instal Git for Windows dan Claude Code, buka folder repo | Pakai claude.ai di browser, unggah berkas CSV yang dibutuhkan |
| Git otomatis | Ya                                                       | Tidak (catat manual di `PROGRESS.md`)                         |

Belum tentu laptopmu cukup kuat untuk jalur A. Itu perlu dicoba dan tidak apa-apa bila gagal. Pakai jalur B saja.

## Persiapan sekali saja (jalur A, ± 30 menit)

1. Instal **Git for Windows** (git-scm.com), terima semua pilihan bawaan.
2. Instal **Claude Code** mengikuti petunjuk resmi di situs Claude Code (perlu dicek langkah terbarunya saat kamu mengerjakan).
3. Buka PowerShell, jalankan:
   ```
   git clone <alamat repo ini> mcr-netno-case22
   cd mcr-netno-case22
   ```
4. Letakkan folder **`private`** dari suamimu ke dalam folder `mcr-netno-case22`.
5. Ketik `claude`, lalu ketik: **"Halo, mulai sesi. Baca CLAUDE.md dan PROGRESS.md."**

Pertama kali `git push`, GitHub akan meminta login. Ikuti saja jendela yang muncul. Pastikan suamimu sudah mengundang akunmu sebagai kolaborator repo.

## Urutan kerja (kerjakan dari atas)

- [ ] **1. Kenalan dengan data (30 menit).** Minta Claude: _"Ringkas isi folder private/korpus, jelaskan tiap berkas dengan bahasa sederhana."_
- [ ] **2. Lengkapi sisi resmi (HP, ± 1 jam).** Buka Instagram di HP:
  - akun **@ravelentertainment**: cari unggahan tentang MCR Jakarta (tersimpan di `ravel_posts.csv`, cek yang belum ada);
  - akun **@mychemicalromance**: cari unggahan tentang **Jakarta / Indonesia / tur Asia Tenggara** (target 3–5 unggahan, tanggal Desember 2025 sampai November 2026);
  - tangkap layar unggahan **dan** kolom komentar teratas, lalu kirim ke laptop (WhatsApp Web atau kabel);
  - minta Claude membantu mengisi `templates/korpus_template.csv`.
- [ ] **3. Verifikasi kode (± 1 jam).** Minta: _"Tunjukkan 20 komentar dari ig_komentar_kode_awal.csv, saya cek kodenya satu per satu."_ Betulkan bila salah.
- [ ] **4. Sumber untuk konsep baru.** Minta Claude mencari sumber tentang _electronic word-of-mouth_ dan penonton sebagai promotor. **Cek setiap sumber** (judul, penulis, tahun) sebelum dipakai.
- [ ] **5. Sesuaikan Bab I–III** sesuai daftar di `ARAH_PENELITIAN.md`.
- [ ] **6. Tulis Bab IV–V** setelah langkah 2 dan 3 selesai.

## Aturan pengambilan data manual (penting)

- Hanya unggahan **publik**. Jangan menekan suka, ikuti, atau komentar.
- Jangan menyimpan nama akun, nama asli, atau foto wajah di berkas yang akan dibagikan. Di CSV tulis `U001`, `U002`.
- Jika ragu apakah unggahan itu soal konser **Jakarta**, tulis `?` di kolom catatan. Konser Filipina dan Malaysia tidak dipakai.
- Jangan unggah data atau video ke GitHub atau layanan lain.

## Kalau Claude bertanya "mau ditulis atau dibimbing saja?"

Itu pilihanmu. Kalau Claude yang menulis draf, kamu tetap perlu membaca ulang, menyesuaikan dengan gayamu, dan menaruh **catatan penggunaan AI**. Cek aturan kampusmu tentang itu.

## Kalau macet

1. Jangan panik. Simpan pekerjaanmu.
2. Minta Claude: _"Catat di PROGRESS.md di mana aku macet."_
3. Kirim isi `PROGRESS.md` ke suamimu lewat pesan. Dia akan membalas begitu ada sinyal.

Semangat ya, sayang. ❤️
