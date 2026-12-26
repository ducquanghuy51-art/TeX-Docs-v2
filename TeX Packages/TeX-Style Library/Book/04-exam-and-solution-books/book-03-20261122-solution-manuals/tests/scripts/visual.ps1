<#
.SYNOPSIS
  So sanh hinh anh tung trang PDF (demo) voi anh chuan, dung cho Giai doan 3 (hop nhat ma).

.DESCRIPTION
  Doc tests/build/<cau hinh>/demo.pdf (do tests/run.ps1 sinh ra), ve tung trang thanh PNG 50 dpi
  bang pdftoppm, tinh SHA1 moi trang.
    -Save    : luu bo hash hien tai lam chuan vao tests/ui-baseline/hashes/<cau hinh>.txt (co trong git).
               Neu anh chuan DA CO va hien tai KHAC no thi TU CHOI (thoat 2) tru khi co -Approve.
    -Approve <ly do> : cho phep luu anh chuan khac cu (thay doi thiet ke co chu y); ghi nhat ky
               tests/ui-approvals.md (ngay, cau hinh, trang doi, ly do). Dung -Save -Approve "..." hoac chi -Approve.
    (mac dinh): so sanh voi bo hash chuan, in cac trang khac nhau.
  Hai PDF ve cung mot raster thi hash trung nhau, nen "khong doi" nghia la giong het tung diem anh.

.EXAMPLE
  powershell -File tests\run.ps1 ; powershell -File tests\visual.ps1 -Save
  (sua ma)
  powershell -File tests\run.ps1 ; powershell -File tests\visual.ps1
#>
param(
  [switch]$Save,
  [string]$Approve,
  [string[]]$Only
)
$ErrorActionPreference = 'Stop'
$build = Join-Path $PSScriptRoot 'build'
$refDir = Join-Path $PSScriptRoot 'ui-baseline\hashes'   # ban duoc theo doi bang git (khac build/)
$imgDir = Join-Path $build '_img'
New-Item -ItemType Directory -Force $refDir | Out-Null
if ($Only) { $Only = @($Only | ForEach-Object { $_ -split ',' }) }

$cfgs = Get-ChildItem $build -Directory | Where-Object { $_.Name -notlike '_*' -and $_.Name -ne 'neg' -and (Test-Path (Join-Path $_.FullName 'demo.pdf')) }
if ($Only) { $cfgs = $cfgs | Where-Object { $Only -contains $_.Name } }

$bad = 0
if ($Approve) { $Save = $true }
$approvalLog = Join-Path $PSScriptRoot 'ui-approvals.md'
$approved = @()
foreach ($c in $cfgs) {
  $out = Join-Path $imgDir $c.Name
  if (Test-Path $out) { Remove-Item -Recurse -Force $out }
  New-Item -ItemType Directory -Force $out | Out-Null
  pdftoppm -r 50 -png (Join-Path $c.FullName 'demo.pdf') (Join-Path $out 'p')
  $hashes = Get-ChildItem $out -Filter 'p-*.png' | Sort-Object Name | ForEach-Object {
    '{0} {1}' -f $_.Name, (Get-FileHash $_.FullName -Algorithm SHA1).Hash
  }
  $refFile = Join-Path $refDir ($c.Name + '.txt')
  if ($Save) {
    $changedPages = @()
    if (Test-Path $refFile) {
      $old = @(Get-Content $refFile)
      for ($i = 0; $i -lt [math]::Max($old.Count, @($hashes).Count); $i++) {
        $a = if ($i -lt $old.Count) { $old[$i] } else { '(thieu)' }
        $b = if ($i -lt @($hashes).Count) { @($hashes)[$i] } else { '(thieu)' }
        if ($a -ne $b) { $changedPages += ($i + 1) }
      }
    }
    if ($changedPages.Count -gt 0 -and -not $Approve) {
      "{0,-22} TU CHOI luu: anh chuan se doi o trang {1}. Duyet bang mat roi chay lai voi -Approve `"ly do`"" -f $c.Name, ($changedPages -join ',')
      $bad++
      continue
    }
    $hashes | Set-Content -Encoding ascii $refFile
    "{0,-22} da luu {1} trang chuan{2}" -f $c.Name, @($hashes).Count, $(if ($changedPages.Count -gt 0) { " (doi o trang " + ($changedPages -join ',') + ")" } else { '' })
    if ($changedPages.Count -gt 0) { $approved += ("{0}: trang {1}" -f $c.Name, ($changedPages -join ',')) }
  } elseif (-not (Test-Path $refFile)) {
    "{0,-22} CHUA CO anh chuan (chay -Save truoc)" -f $c.Name
  } else {
    $ref = @(Get-Content $refFile)
    $diff = @()
    for ($i = 0; $i -lt [math]::Max($ref.Count, @($hashes).Count); $i++) {
      $a = if ($i -lt $ref.Count) { $ref[$i] } else { '(thieu)' }
      $b = if ($i -lt @($hashes).Count) { @($hashes)[$i] } else { '(thieu)' }
      if ($a -ne $b) { $diff += ($i + 1) }
    }
    if ($diff.Count -eq 0) { "{0,-22} GIONG HET ({1} trang)" -f $c.Name, $ref.Count }
    else { "{0,-22} KHAC o trang: {1}" -f $c.Name, ($diff -join ','); $bad++ }
  }
}
if ($Approve -and $approved.Count -gt 0) {
  if (-not (Test-Path $approvalLog)) {
    "# Nhat ky duyet anh chuan`n`nMoi dong ghi mot lan luu anh chuan KHAC cu (co chu y). Nguon: tests/visual.ps1 -Approve.`n" | Set-Content -Encoding utf8 $approvalLog
  }
  $rev = (& git rev-parse --short HEAD 2>$null)
  Add-Content -Encoding utf8 $approvalLog ("## {0} (HEAD {1})`n- Ly do: {2}`n- Thay doi: {3}`n" -f (Get-Date -Format 'yyyy-MM-dd HH:mm'), $rev, $Approve, ($approved -join '; '))
  "Da ghi $approvalLog"
}
if ($bad -gt 0) { exit $(if ($Save) { 2 } else { 1 }) }
