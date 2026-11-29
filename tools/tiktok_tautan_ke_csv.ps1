# Versi PowerShell dari tiktok_tautan_ke_csv.py (BELUM DIUJI di Windows 10; Claude boleh memperbaikinya bila error).
# Pakai:  .\tools\tiktok_tautan_ke_csv.ps1 -Masuk inbox\tiktok_tautan.txt -Keluar data_bersih\korpus\tiktok_tersimpan.csv
# Aturan: satu permintaan biasa per tautan, jeda 2-5 detik, tanpa trik menghindari blokir.
#         Berhenti bila 3 kegagalan berturut-turut. Nama akun TIDAK disimpan.
param(
  [string]$Masuk = "inbox\tiktok_tautan.txt",
  [string]$Keluar = "data_bersih\korpus\tiktok_tersimpan.csv"
)
$ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
$teks = Get-Content -Raw -Encoding UTF8 $Masuk
$tautan = [regex]::Matches($teks, 'https?://(?:www\.|vm\.|vt\.|m\.)?tiktok\.com/[^\s"''<>\\]+') |
  ForEach-Object { $_.Value.TrimEnd('.', ',', ';') } |
  Where-Object { $_ -match '/video/' -or $_ -match 'vm\.tiktok|vt\.tiktok' } |
  Select-Object -Unique
Write-Host "$($tautan.Count) tautan ditemukan"
$baris = New-Object System.Collections.Generic.List[object]
$gagal = 0
foreach ($u in $tautan) {
  try {
    $r = Invoke-WebRequest -Uri $u -UserAgent $ua -UseBasicParsing -TimeoutSec 30
    $m = [regex]::Match($r.Content, '<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', 'Singleline')
    if (-not $m.Success) { throw "blok data tidak ada (kemungkinan halaman penghalang)" }
    $it = ($m.Groups[1].Value | ConvertFrom-Json).'__DEFAULT_SCOPE__'.'webapp.video-detail'.itemInfo.itemStruct
    $tgl = [DateTimeOffset]::FromUnixTimeSeconds([long]$it.createTime).ToString('yyyy-MM-dd')
    $cap = ([regex]::Replace([string]$it.desc, '@[\w.]+', '@[akun]')) -replace "`r?`n", ' '
    $baris.Add([pscustomobject]@{
      id_video = $it.id; tanggal = $tgl; caption = $cap
      putar = $it.stats.playCount; suka = $it.stats.diggCount; komentar = $it.stats.commentCount
      bagikan = $it.stats.shareCount; simpan = $it.stats.collectCount; musik = $it.music.title
    })
    $gagal = 0
  } catch {
    $baris.Add([pscustomobject]@{ id_video = ''; tanggal = ''; caption = "GAGAL: $($_.Exception.Message)"; putar = ''; suka = ''; komentar = ''; bagikan = ''; simpan = ''; musik = '' })
    $gagal++
    Write-Host "  gagal: $($_.Exception.Message)"
    if ($gagal -ge 3) { Write-Host "3 kegagalan berturut-turut: berhenti. Jangan dipaksa; beri tahu Claude."; break }
  }
  Start-Sleep -Seconds (Get-Random -Minimum 2 -Maximum 6)
}
$baris | Export-Csv -Path $Keluar -NoTypeInformation -Encoding UTF8
Write-Host "selesai -> $Keluar"
