"""Baca tautan video TikTok publik (dari berkas teks atau ekspor data TikTok) dan simpan caption + tanggal + statistik ke CSV.

Pakai: python tools/tiktok_tautan_ke_csv.py inbox/tiktok_tautan.txt data_bersih/korpus/tiktok_tersimpan.csv
Aturan: satu permintaan biasa per tautan, jeda 2-5 detik, tanpa trik menghindari blokir. Berhenti bila 3 kegagalan berturut-turut.
Nama akun TIDAK disimpan. @mention di caption diganti @[akun].
"""

import csv
import json
import random
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
LINK = re.compile(r"https?://(?:www\.|vm\.|vt\.|m\.)?tiktok\.com/[^\s\"'<>\\]+")
DATA = re.compile(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.DOTALL)


def baca(url):
    """Satu permintaan; kembalikan (baris_csv, None) atau (None, alasan)."""
    try:
        html = (
            urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30)
            .read()
            .decode("utf-8", "replace")
        )
    except Exception as e:
        return None, f"{type(e).__name__}: {str(e)[:60]}"
    m = DATA.search(html)
    if not m:
        return None, "blok data tidak ada (kemungkinan halaman penghalang)"
    try:
        it = json.loads(m.group(1))["__DEFAULT_SCOPE__"]["webapp.video-detail"]["itemInfo"]["itemStruct"]
    except (KeyError, ValueError):
        return None, "video tidak tersedia atau struktur halaman berubah"
    st = it.get("stats", {})
    tgl = datetime.fromtimestamp(int(it["createTime"]), timezone.utc).strftime("%Y-%m-%d")
    cap = re.sub(r"@[\w.]+", "@[akun]", it.get("desc", "")).replace("\n", " ")
    return [
        it["id"],
        tgl,
        cap,
        st.get("playCount"),
        st.get("diggCount"),
        st.get("commentCount"),
        st.get("shareCount"),
        st.get("collectCount"),
        it.get("music", {}).get("title", ""),
    ], None


def main(masuk, keluar):
    """Baca semua tautan di berkas masuk, tulis CSV keluar."""
    teks = open(masuk, encoding="utf-8", errors="replace").read()
    tautan = list(
        dict.fromkeys(
            u.rstrip(".,;") for u in LINK.findall(teks) if "/video/" in u or "vm.tiktok" in u or "vt.tiktok" in u
        )
    )
    print(f"{len(tautan)} tautan ditemukan")
    baris, gagal_beruntun = [], 0
    for i, u in enumerate(tautan, 1):
        r, err = baca(u)
        if r:
            baris.append(r)
            gagal_beruntun = 0
        else:
            baris.append(["", "", f"GAGAL: {err}", "", "", "", "", "", ""])
            gagal_beruntun += 1
            print(f"  [{i}] gagal: {err}")
            if gagal_beruntun >= 3:
                print("3 kegagalan berturut-turut: berhenti. Jangan dipaksa; beri tahu Claude.")
                break
        time.sleep(random.uniform(2, 5))
    with open(keluar, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id_video", "tanggal", "caption", "putar", "suka", "komentar", "bagikan", "simpan", "musik"])
        w.writerows(baris)
    print(f"selesai: {sum(1 for b in baris if b[0])} berhasil dari {len(tautan)} -> {keluar}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
