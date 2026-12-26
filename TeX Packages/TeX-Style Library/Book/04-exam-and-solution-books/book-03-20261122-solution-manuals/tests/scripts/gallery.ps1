<#
.SYNOPSIS
  Dung "gallery" (tests/gallery.tex) cho 8 cau hinh (4 theme x full/compact) va so voi anh nen de DUYET BANG MAT.

.DESCRIPTION
  Moi cau hinh: bien dich 2 luot (pdflatex), ve tung trang thanh PNG 60 dpi vao
  tests/build/_gallery/<label>/<cau hinh>/p-N.png va ghep luoi tong quan <cau hinh>_sheet.png.
  Neu da co anh nen tests/ui-baseline/gallery/<cau hinh>/, sinh them anh [TRUOC | SAU | KHAC BIET]
  tung trang vao tests/build/_gallery/<label>/<cau hinh>/compare/ va in ty le diem anh doi.

  -Label <ten>      thu muc ket qua (mac dinh: current)
  -Only <a,b>       chi chay cac cau hinh nay (aops_full, aops_compact, zkai_full, ...)
  -SaveBaseline     luu anh vua dung lam anh nen (chi cho DIEM MOC lan dau, khi chua co nen).
  -Approve <ly do>  sau khi DUYET BANG MAT anh so sanh: luu anh vua dung lam nen MOI va ghi nhat ky
                    tests/ui-approvals.md. Khong co -Approve thi khong the ghi de anh nen da co.

  Can: pdflatex, pdftoppm, python voi Pillow (pip install pillow).

.EXAMPLE
  powershell -File tests\gallery.ps1 -SaveBaseline          # luc o v1.2
  powershell -File tests\gallery.ps1 -Label p1-mau           # sau khi sua, so voi nen
#>
param(
  [string]$Label = 'current',
  [string[]]$Only,
  [switch]$SaveBaseline,
  [string]$Approve
)
$ErrorActionPreference = 'Stop'
if ($Approve) { $SaveBaseline = $true }
$root  = Split-Path -Parent $PSScriptRoot
$build = Join-Path $PSScriptRoot "build\_gallery\$Label"
$base  = Join-Path $PSScriptRoot 'ui-baseline\gallery'
$utf8  = New-Object System.Text.UTF8Encoding $false
if ($Only) { $Only = @($Only | ForEach-Object { $_ -split ',' }) }

$cfgs = @()
foreach ($th in 'aops','zkai','cambridge','monochrome') {
  foreach ($st in 'full','compact') { $cfgs += @{ Name = "${th}_${st}"; Theme = $th; Style = $st } }
}
if ($Only) { $cfgs = $cfgs | Where-Object { $Only -contains $_.Name } }

$srcText = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'gallery.tex'), [Text.Encoding]::UTF8)
if ($srcText -notmatch 'theme=aops,style=full') { throw 'gallery.tex thieu "theme=aops,style=full"' }
if (Test-Path $build) { Remove-Item -Recurse -Force $build }

$review = @()
$summary = @()
foreach ($c in $cfgs) {
  $dir = Join-Path $build $c.Name
  New-Item -ItemType Directory -Force $dir | Out-Null
  Copy-Item (Join-Path $root 'vnsolmanual.sty') $dir
  $text = $srcText -replace 'theme=aops,style=full', ("theme={0},style={1}" -f $c.Theme, $c.Style)
  [IO.File]::WriteAllText((Join-Path $dir 'gallery.tex'), $text, $utf8)
  Push-Location $dir
  try {
    & pdflatex -interaction=nonstopmode gallery.tex | Out-Null
    & pdflatex -interaction=nonstopmode gallery.tex | Out-Null
    $log = Get-Content gallery.log -Encoding UTF8
    $errs = @($log | Where-Object { $_ -match '^!' }).Count
    $ov   = @($log | Where-Object { $_ -match '^Overfull' }).Count
    $warn = @($log | Where-Object { $_ -match '^(LaTeX|Package [\w@-]+|Class [\w@-]+) (Font )?Warning:' }).Count
    pdftoppm -r 60 -png gallery.pdf p | Out-Null
    # pdftoppm dat ten p-1.png hoac p-01.png tuy so trang: chuan hoa thanh p-N.png
    Get-ChildItem -Filter 'p-*.png' | ForEach-Object {
      $n = [int]([regex]::Match($_.Name, '\d+').Value)
      $new = "p-$n.png"
      if ($_.Name -ne $new) { Move-Item $_.FullName (Join-Path $dir $new) -Force }
    }
    $np = @(Get-ChildItem -Filter 'p-*.png').Count
  } finally { Pop-Location }

  python (Join-Path $PSScriptRoot 'montage.py') sheet $dir (Join-Path $build ($c.Name + '_sheet.png')) --cols 4 | Out-Null
  $row = [pscustomobject]@{ Config = $c.Name; Pages = $np; Errors = $errs; Warnings = $warn; Overfull = $ov; VsBaseline = '-' }

  $ref = Join-Path $base $c.Name
  if ($SaveBaseline) {
    if ((Test-Path $ref) -and -not $Approve) { $row.VsBaseline = 'TU CHOI: da co nen, can -Approve'; $summary += $row; continue }
    if (Test-Path $ref) { Remove-Item -Recurse -Force $ref }
    New-Item -ItemType Directory -Force $ref | Out-Null
    Get-ChildItem $dir -Filter 'p-*.png' | Copy-Item -Destination $ref
    $row.VsBaseline = 'da luu nen'
  } elseif (Test-Path $ref) {
    $out = Join-Path $dir 'compare'
    $res = python (Join-Path $PSScriptRoot 'montage.py') compare $ref $dir $out --label $c.Name
    $changed = @($res | Where-Object { $_ -match 'KHAC' }).Count
    $row.VsBaseline = if ($changed -eq 0) { 'giong nen' } else { "$changed trang khac" }
    if ($changed -gt 0) { $review += $out }
  } else {
    $row.VsBaseline = 'chua co nen'
  }
  $summary += $row
}

if ($Approve -and @($summary | Where-Object { $_.VsBaseline -eq 'da luu nen' }).Count -gt 0) {
  $approvalLog = Join-Path $PSScriptRoot 'ui-approvals.md'
  $rev = (& git rev-parse --short HEAD 2>$null)
  Add-Content -Encoding utf8 $approvalLog ("## {0} (HEAD {1}) gallery
- Ly do: {2}
- Cau hinh gallery: {3}
" -f (Get-Date -Format 'yyyy-MM-dd HH:mm'), $rev, $Approve, (($summary | ForEach-Object { $_.Config }) -join ', '))
}
$summary | Format-Table -AutoSize
if ($review.Count -gt 0) {
  Write-Host 'Anh so sanh can duyet:'
  $review | ForEach-Object { Write-Host "  $_" }
}
if (@($summary | Where-Object { $_.Errors -gt 0 }).Count -gt 0) { exit 1 }
