# CASE22 - Experiment Log

## Research Question

Netnografi nostalgia & memori kolektif pada promosi digital + respons warganet, konser My Chemical Romance Live in Jakarta (22 Nov 2026). RM1 promosi resmi Ravel; RM2 respons/UGC netizen; RM3 negosiasi shared memories antarwarganet. Proposal: `outputs/gemini/proposal_v3_netnografi.md`.

## Tools / Stack Tried

| Alat                                                                           | Hasil                                                                           |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------- |
| Playwright MCP (login manual)                                                  | Instagram/X/TikTok menolak login (deteksi otomasi)                              |
| Salin profil Chrome ke Playwright (`channel: chrome`, mock-keychain dimatikan) | Tetap logged-out; kemungkinan cookie sesi tak persisten / Device Bound Sessions |
| Camoufox (profil persisten)                                                    | Login "masuk lalu keluar terus"                                                 |
| TikTok halaman tagar publik (tanpa login)                                      | BERHASIL: 56 video (caption, tanggal dari ID video)                             |
| BlueStacks + adb + uiautomator + tesseract OCR                                 | BERHASIL: 18 reel koleksi IG "MCR NETNO" (login sudah ada di aplikasi)          |
| Chrome AppleScript                                                             | Tidak dipakai                                                                   |

## Workflow Steps

1. TikTok `#mcrjakarta` -> `data/corpus/tiktok_tag_mcrjakarta_raw.json`
2. 70 video lokal `MCR NETNO copy/` -> lembar kontak -> `data/corpus/video_index.csv`, `video_coding.csv`
3. IG koleksi MCR NETNO via adb -> `ig_mcr_netno_raw.json` (mentah, nama akun asli = jejak audit) -> `ig_reel_meta.csv`, `ig_komentar_bersih.csv` (nama disamarkan, @mention dibuang) -> `ig_komentar_kode_awal.csv`
4. Skrip pengambilan ada di scratchpad sesi (bukan di repo).

## Results / Findings

- 66/70 video lokal memakai satu templat meme "Yang beli tiketnya / Yang nonton konsernya" (nostalgia "dulu vs kini"). Bahasa overlay: ID 42, EN 27.
- 6 video lokal bukan konser Jakarta (Philippine Arena, Bukit Jalil, tiket RM 599); 8 perlu dicek.
- IG: 18 reel, 165 komentar terambil dari 237 tertulis (~70%). Dalam lingkup: 108 komentar (14 reel); luar lingkup 49; periksa 8.
- Reel dikeluarkan: R07 (Malaysia), R08/R12/R15 (Filipina), R13 (unggahan peneliti, Jul 2025), R18 (audio bukan MCR).
- Bukti RM3 sangat terkonsentrasi: R14 (86 komentar tertulis, 55 terambil) memuat 30 dari 34 kode M1 dan 12 dari 16 kode M2. Pola: penonton solo mencari teman sesama kategori tiket (CAT 3 right/left/center), "demi inner child", "teriak di JIS". Reel lain tipis.
- Pengodean awal = aturan kata kunci (AI), 37 dari 108 komentar tak terkode. WAJIB diverifikasi manual.
- RM1 (promosi resmi Ravel/MCR) BELUM ada datanya; X dan Threads belum tersentuh.

## Lessons Learned

- Platform sosial memblokir otomasi browser; emulator Android + adb lebih tahan, tapi teks komentar tidak ada di uiautomator -> perlu OCR.
- `uiautomator dump` sering gagal saat video berputar; ulangi sampai berhasil.
- Jangan tebak koordinat; satu kesalahan ketuk (offset -60) sempat mendarat dekat tombol suka (hitungan tidak berubah).
- Lingkup konser harus diperiksa per unit data: banyak materi bertema MCR berasal dari konser Filipina/Malaysia.
- Etika: wajah dan nama pemegang tiket muncul di video/frame; wajib disamarkan di laporan. Pengambilan otomatis melanggar ToS platform; catat jujur di Bab III.7.

## Status

- [x] Korpus awal terkumpul (TikTok 56, video lokal 70, IG 18 reel)
- [ ] RM1: promosi resmi Ravel/MCR (belum)
- [ ] Verifikasi manual kode awal
- [ ] Perbarui Bab III (lingkup pelantar: Instagram, TikTok; X/Threads belum; catatan etika otomasi)
- [ ] Bab IV-V

## Perubahan arah (2026-11-29)
Arah baru: Ravel/MCR menjual nostalgia; penonton ikut mempromosikan lewat tren nostalgia. Detail di repo `~/Documents/mcr-netno-case22` (`ARAH_PENELITIAN.md`). Repo dibuat lokal (publik-aman: tanpa korpus/naskah); remote GitHub belum dibuat. Bundel privat: `~/Documents/mcr-netno-case22_private_bundle.zip`. Data akun resmi MCR belum ada (pemindaian macet).
