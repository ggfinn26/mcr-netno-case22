# Panduan untuk Istriku

**Dari suamimu yang sedang berlayar: aku sayang kamu. ❤️**
Pelan-pelan saja. Kamu tidak perlu menyelesaikan semuanya. Satu langkah kecil tiap hari sudah cukup.

---

## Gambaran besar (30 detik)

- Penelitian: **bagaimana penonton konser MCR Jakarta ikut mempromosikan acaranya lewat tren nostalgia**, sementara Ravel dan MCR menjual nostalgia. Rinciannya di `ARAH_PENELITIAN.md`.
- Hampir semua data **sudah ada di folder ini** (komentar, caption, 70 video). Kamu tidak perlu menjalankan program rumit.
- **Claude yang mengerjakan bagian berat.** Kalau Claude butuh bahan, dia akan minta **tangkapan layar dari HP-mu**. Itu saja. Dia sendiri yang membaca tulisan di gambarnya.
- Ada juga tugas lain: **SDMK volunteer MIWF** (repo terpisah, lihat `PANDUAN_ISTRI.md` di repo itu).

## Yang kamu butuhkan

1. Laptop Windows 10-mu dan internet.
2. HP dengan Instagram (login) untuk tangkapan layar.
3. Salah satu jalur ini:

|              | Jalur A: Claude Code di laptop                           | Jalur B: tanpa instal                                     |
| ------------ | -------------------------------------------------------- | --------------------------------------------------------- |
| Cocok bila   | Laptop cukup kuat dan Windows 10 sudah ter-update        | Laptop lambat atau instal gagal                           |
| Cara         | Instal Git for Windows dan Claude Code, buka folder repo | Pakai claude.ai di browser, unggah berkas yang dibutuhkan |
| Git otomatis | Ya                                                       | Tidak (catat manual di `PROGRESS.md`)                     |

Belum tentu laptopmu cukup untuk jalur A. Itu perlu dicoba, dan tidak apa-apa bila gagal. Pakai jalur B.

## Persiapan sekali saja (jalur A, ± 30 menit)

1. Instal **Git for Windows** (git-scm.com), terima semua pilihan bawaan.
2. Instal **Claude Code** mengikuti petunjuk resmi di situsnya (cek langkah terbarunya saat kamu mengerjakan).
3. Buka PowerShell, jalankan:
   ```
   git clone <alamat repo ini> mcr-netno-case22
   cd mcr-netno-case22
   claude
   ```
4. Ketik: **"Halo, mulai sesi. Baca CLAUDE.md dan PROGRESS.md."**

Pertama kali `git push`, GitHub meminta login. Ikuti jendela yang muncul. Suamimu perlu mengundang akunmu sebagai kolaborator lebih dulu.

## Tugas ringan pertama: tautan video TikTok yang tersimpan (50+)

Suamimu sudah menyimpan 50-an video TikTok tentang MCR Jakarta. Claude cukup butuh **tautannya**; caption, tanggal, dan jumlah suka dibaca Claude sendiri dari tautan itu. Kamu tidak perlu mengunduh video.

Pilih yang **paling mudah buatmu**:
- **Cara 1: salin tautan.** Di HP: TikTok, buka video tersimpan, **Bagikan**, **Salin tautan**, lalu tempel ke chat Claude (atau ke catatan WhatsApp dirimu sendiri). Bisa dicicil 10 video sehari.
- **Cara 2: sekali jalan.** TikTok, **Pengaturan dan privasi**, **Akun**, **Unduh data Anda**, pilih format **JSON**, lalu ajukan. Saat siap (bisa beberapa hari), unduh dan taruh di folder `inbox/`. Claude yang mengambil semua tautannya. (Nama menu bisa sedikit berbeda; tanya Claude bila bingung.)
- Pakai akun TikTok yang **menyimpan** video-video itu. Belum tahu akun siapa? Tanyakan ke suamimu atau cek di HP.

Setelah tautan ada, bilang ke Claude: *"Tautan TikTok sudah ada, tolong proses."*

## Urutan kerja (dari atas)

- [ ] **1. Kenalan dengan data (30 menit).** Minta Claude: _"Ringkas isi folder data_bersih/korpus dengan bahasa sederhana."_
- [ ] **2. Lengkapi sisi resmi.** Claude akan minta beberapa tangkapan layar (unggahan resmi @ravelentertainment dan @mychemicalromance soal konser Jakarta, plus komentar teratasnya). **Maksimal 5 gambar sekali.** Taruh di folder `inbox/`, lalu bilang ke Claude "sudah".
- [ ] **3. Verifikasi kode (± 1 jam).** Minta: _"Tunjukkan 20 komentar dari ig_komentar_kode_awal.csv, saya cek kodenya satu per satu."_ Betulkan bila salah.
- [ ] **4. Sumber untuk konsep baru.** Dari 33 pustaka di proposal, **hanya 8 yang berkasnya ada**. Sisanya ada di **`sumber/UNDUH_SABILLA.md`** (artikel dulu, 9 buah). Kamu cukup mengunduh PDF-nya (atau memfoto halaman) ke folder `sumber/`.
- [ ] **5. Sesuaikan Bab I–III** sesuai daftar di `ARAH_PENELITIAN.md`.
- [ ] **6. Tulis Bab IV–V** setelah langkah 2 dan 3 selesai.

## Kalau Claude minta kamu mengunduh sesuatu

Kadang situs menolak unduhan otomatis (ada tulisan "verify you are human" atau captcha). Itu normal dan **bukan salahmu**. Claude akan minta kamu mengunduhnya sendiri:
1. Buka tautan yang diberikan Claude (satu per satu).
2. Klik **Unduh PDF**. Simpan ke folder `sumber` dengan nama `Penulis_Tahun_katakunci.pdf`.
3. Tidak bisa diunduh? Cukup **foto atau tangkapan layar halamannya**. Claude yang membaca.
4. Butuh akses kampus? Coba lewat jaringan atau akun perpustakaan kampusmu.

## Aturan penting

- Hanya unggahan **publik**. Jangan menekan suka, ikuti, atau komentar.
- Jangan membagikan folder `arsip_CASE22/` (ada wajah dan nama akun asli). Repo ini **sedang publik sementara**: jangan menaruh video, foto berwajah, atau nama akun baru di dalamnya.
- Konser Filipina dan Malaysia tidak dipakai. Ragu? Tanya Claude.
- Claude tidak boleh menyitir sumber yang berkasnya tidak ada. Itu aturan kualitas, bukan hambatan.

## Kalau Claude bertanya "mau ditulis atau dibimbing saja?"

Itu pilihanmu. Kalau Claude menulis draf, kamu tetap perlu membaca ulang, menyesuaikan dengan gayamu, dan menaruh **catatan penggunaan AI**. Cek aturan kampusmu.

## Kalau macet

1. Simpan pekerjaanmu.
2. Minta Claude: _"Catat di PROGRESS.md di mana aku macet."_
3. Kirim isi `PROGRESS.md` ke suamimu. Dia membalas begitu ada sinyal.

Semangat ya, sayang. ❤️
