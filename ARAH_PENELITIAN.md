# Arah Penelitian (versi 4, disepakati 2026-11-29)

**Inti:** Ravel Entertainment dan My Chemical Romance (MCR) menjual nostalgia lewat promosi resmi. Penonton ikut mempromosikan konser lewat tren nostalgia buatan mereka sendiri.

Status: arah ini baru disepakati lisan oleh pemilik proyek. Judul, rumusan, dan konsep di bawah ini **usulan kerja** yang boleh diubah. Naskah Bab I–III (v3) belum disesuaikan.

## Judul kerja (usulan, bukan final)

Nostalgia Dijual, Penonton Ikut Menjajakan: Netnografi Promosi Konser My Chemical Romance Live in Jakarta 2026

## Rumusan masalah (usulan)

1. Bagaimana Ravel Entertainment dan MCR mengemas nostalgia sebagai materi promosi konser?
2. Bagaimana penonton membuat dan menyebarkan konten nostalgia yang berfungsi sebagai promosi tidak resmi konser?
3. Bagaimana interaksi antarpenonton di kolom komentar memperluas promosi itu (mencari teman nonton, memberi informasi tiket, saling menyemangati)?

## Definisi kerja "penonton ikut mempromosikan"

Sebuah konten buatan penonton dihitung sebagai **promosi tidak resmi** bila memenuhi minimal dua dari tiga syarat:

- menyebut atau menampilkan konser Jakarta (tiket, tanggal, venue, atau tagar);
- mengajak, memberi informasi, atau memamerkan keikutsertaan (beli tiket, kategori, "sampai ketemu November");
- memakai penanda MCR (lagu, atribut, estetika) sebagai pemicu nostalgia.

Yang diukur: **bentuk dan fungsi** promosi di teks dan interaksi. **Bukan** dampak ke penjualan tiket, karena tidak ada data penjualan.

## Pemetaan data yang sudah ada

| Rumusan | Data                                     | Isi singkat                                                                               | Kekuatan                           |
| ------- | ---------------------------------------- | ----------------------------------------------------------------------------------------- | ---------------------------------- |
| 1       | `ravel_posts.csv`, `ravel_komentar.csv`  | 4 postingan MCR unik dari akun Ravel (foto dan reel, 76–120 komentar)                     | Tipis, tapi inti                   |
| 1       | Akun resmi MCR                           | Belum ada. Hanya 6 postingan tur Eropa terpindai, tidak ada yang soal Jakarta             | **Kosong**                         |
| 2       | `video_coding.csv`                       | 70 video lokal; 66 memakai satu templat meme "Yang beli tiketnya / Yang nonton konsernya" | Banyak, tapi homogen               |
| 2       | `ig_reel_meta.csv`, `tiktok_caption.csv` | 18 reel IG dan 56 caption TikTok                                                          | Cukup                              |
| 3       | `ig_komentar_*.csv`                      | 108 komentar dalam lingkup; 55 dari satu reel (R14)                                       | **Rapuh**, bertumpu pada satu reel |

Bukti paling kuat untuk arah baru, semuanya dari R14: seorang pengguna menjawab "Masih banyak itu stock tiketnya" (menjadi agen informasi tiket), penonton saling mencari teman sesama kategori tiket (CAT 3 right/left/center, VVIP), dan "demi inner child".

## Kelemahan yang harus diakui di naskah

1. **Klaim promosi tanpa data dampak.** Tidak ada data jumlah tiket terjual atau jangkauan. Klaim dibatasi pada "berfungsi sebagai promosi" (bentuk dan ajakan), bukan "berhasil menjual".
2. **Satu templat dominan.** 66 dari 70 video memakai satu meme. Itu bukti tren, tapi juga berarti variasi bentuk promosi sedikit.
3. **Sisi MCR kosong.** Tanpa akun resmi MCR, rumusan 1 hanya berdiri di atas Ravel (promotor). Itu masih sah, tapi kalimat "Ravel dan MCR" di judul harus disesuaikan, atau data MCR dikumpulkan manual.
4. **Lingkup Jakarta.** Banyak materi bertema MCR berasal dari konser Filipina dan Malaysia. Setiap unit data wajib dicek ke Jakarta.
5. **Cakupan komentar sekitar 70%.** Balasan tertutup dan komentar berisi emoji tidak terambil.
6. **Kode awal dari aturan kata kunci (bantuan AI).** Harus diverifikasi manusia sebelum dipakai.
7. **Pelantar.** Proposal v3 menjanjikan Instagram, X, dan TikTok. Data hanya dari Instagram dan TikTok. Sesuaikan naskah atau akui sebagai batasan.

## Konsep yang perlu ditambah di Bab II (sumber BELUM diverifikasi)

Arah baru butuh landasan yang belum ada di proposal v3. **Jangan menyitir dari ingatan.** Cari sumbernya dulu, verifikasi, baru dimasukkan.

- komunikasi dari mulut ke mulut elektronik (_electronic word-of-mouth_) dalam pemasaran pertunjukan;
- penonton sebagai _prosumer_ atau _co-creator_ promosi (proposal v3 sudah memuat Tuten, 2021, tentang _co-creation_, bisa jadi pijakan);
- budaya partisipatif (sudah ada lewat Putri & Febriyanti, 2026);
- meme sebagai bentuk komunikasi pemasaran.

## Yang perlu diubah di naskah (daftar, bukan tulisan ulang)

1. Judul dan Bab I: tambah argumen bahwa penonton adalah promotor, bukan hanya penerima promosi.
2. Rumusan dan tujuan (1.2, 1.3): selaraskan dengan tiga rumusan di atas.
3. Bab II: tambah konsep eWOM/prosumer. Perbarui tabel celah penelitian.
4. Bab III: definisi kerja di atas, kriteria inklusi (Jakarta), kode baru (lihat `templates/kodebook.md`), keterangan pelantar, dan satu kalimat jujur tentang cara pengumpulan data (sebagian otomatis, sebagian manual).
5. Bab IV–V: tulis setelah korpus RM1 dan verifikasi kode selesai.

## Prioritas kerja (urut)

1. Lengkapi sisi resmi (rumusan 1): tangkapan layar manual dari HP, lihat `PANDUAN_ISTRI.md`.
2. Verifikasi kode awal (20 komentar teratas dulu).
3. Cari dan verifikasi sumber untuk konsep baru.
4. Sesuaikan Bab I–III.
5. Tulis Bab IV–V.
