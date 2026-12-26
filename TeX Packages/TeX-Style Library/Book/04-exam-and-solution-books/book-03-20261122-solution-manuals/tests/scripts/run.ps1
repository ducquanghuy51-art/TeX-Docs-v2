<#
.SYNOPSIS
  Ma tran bien dich chuan cho vnsolmanual (Giai doan 0 cua ke hoach 01).

.DESCRIPTION
  Voi moi cau hinh: sao chep vnsolmanual.sty + demo_vnsolmanual.tex sang
  tests/build/<ten>/, thay tuy chon goi, bien dich 2 luot, thu thap:
  so loi, so canh bao, Overfull/Underfull, so trang, thoi gian,
  so canh bao "Font shape undefined" va so font VNR trong PDF (pdflatex).

.PARAMETER Only
  Chi chay cac cau hinh co ten nam trong danh sach nay.

.PARAMETER Report
  Duong dan tep .md de ghi bang ket qua (mac dinh: khong ghi).

.EXAMPLE
  powershell -File tests\run.ps1 -Report tests\baseline.md
#>
param(
  [string[]]$Only,
  [string]$Report
)

$ErrorActionPreference = 'Stop'
$root  = Split-Path -Parent $PSScriptRoot
$build = Join-Path $PSScriptRoot 'build'
$utf8  = New-Object System.Text.UTF8Encoding $false

# ten, engine, theme, style
$configs = @(
  @{ Name='pdf_aops_full';        Engine='pdflatex'; Theme='aops';       Style='full' },
  @{ Name='pdf_aops_compact';     Engine='pdflatex'; Theme='aops';       Style='compact' },
  @{ Name='pdf_zkai_rubriconly';  Engine='pdflatex'; Theme='zkai';       Style='rubriconly' },
  @{ Name='pdf_mono_full';        Engine='pdflatex'; Theme='monochrome'; Style='full' },
  @{ Name='pdf_cambridge_full';   Engine='pdflatex'; Theme='cambridge';  Style='full' },
  @{ Name='lua_cambridge_full';   Engine='lualatex'; Theme='cambridge';  Style='full' },
  @{ Name='xe_aops_full';         Engine='xelatex';  Theme='aops';       Style='full' },
  @{ Name='pdf_aops_classic';     Engine='pdflatex'; Theme='aops';       Style='full'; Look='classic' },
  @{ Name='pdf_mono_classic';     Engine='pdflatex'; Theme='monochrome'; Style='full'; Look='classic' },
  @{ Name='doc_pdflatex';         Engine='pdflatex'; Theme='aops';       Style='full'; Src='vnsolmanual-doc.tex' }
)
if ($Only) { $Only = @($Only | ForEach-Object { $_ -split ',' }) }   # -File khong tach dau phay
if ($Only) { $configs = $configs | Where-Object { $Only -contains $_.Name } }

foreach ($e in 'pdflatex','lualatex','xelatex') {
  if (-not (Get-Command $e -ErrorAction SilentlyContinue)) { throw "Khong tim thay $e trong PATH" }
}

$sty  = Join-Path $root 'vnsolmanual.sty'
$demo = Join-Path $root 'demo_vnsolmanual.tex'
$demoText = [IO.File]::ReadAllText($demo, [Text.Encoding]::UTF8)
if ($demoText -notmatch 'theme=aops,style=full') { throw 'Demo khong chua chuoi tuy chon "theme=aops,style=full" de thay the' }

$warnRe = '^(LaTeX|Package [\w@-]+|Class [\w@-]+) (Font )?Warning:'
$results = @()

foreach ($c in $configs) {
  $dir = Join-Path $build $c.Name
  if (Test-Path $dir) { Remove-Item -Recurse -Force $dir }
  New-Item -ItemType Directory -Force $dir | Out-Null
  Copy-Item $sty $dir
  $srcText = if ($c.Src) { [IO.File]::ReadAllText((Join-Path $root $c.Src), [Text.Encoding]::UTF8) } else { $demoText }
  $text = $srcText -replace 'theme=aops,style=full', ("theme={0},style={1}{2}" -f $c.Theme, $c.Style, $(if ($c.Look) { ",look=$($c.Look)" } else { "" }))
  [IO.File]::WriteAllText((Join-Path $dir 'demo.tex'), $text, $utf8)

  Push-Location $dir
  try {
    $sw = [Diagnostics.Stopwatch]::StartNew()
    & $c.Engine -interaction=nonstopmode demo.tex | Out-Null
    & $c.Engine -interaction=nonstopmode demo.tex | Out-Null
    $sw.Stop()
    $log = if (Test-Path demo.log) { Get-Content demo.log -Encoding UTF8 } else { @() }
    $pages = '-'
    $out = $log | Select-String 'Output written on .* \((\d+) pages?' | Select-Object -Last 1
    if ($out) { $pages = [int]$out.Matches[0].Groups[1].Value }
    $vnr = '-'
    if ($c.Engine -eq 'pdflatex' -and (Test-Path demo.pdf)) {
      $vnr = @(pdffonts demo.pdf | Select-String '\bVNR\d+').Count
    }
    $results += [pscustomobject]@{
      Config   = $c.Name
      Engine   = $c.Engine
      Pages    = $pages
      Seconds  = [int][math]::Round($sw.Elapsed.TotalSeconds)
      Errors   = @($log | Where-Object { $_ -match '^!' }).Count
      Warnings = @($log | Where-Object { $_ -match $warnRe }).Count
      FontUndef= @($log | Where-Object { $_ -match 'Font shape .* undefined' }).Count
      Overfull = @($log | Where-Object { $_ -match '^Overfull' }).Count
      Underfull= @($log | Where-Object { $_ -match '^Underfull' }).Count
      VNRfonts = $vnr
    }
  }
  finally { Pop-Location }
}

$results | Format-Table -AutoSize

if ($Report) {
  $lines = @()
  $lines += "# Duong co so bien dich vnsolmanual"
  $lines += ""
  $lines += "- Ngay chay: $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
  $lines += "- Phien ban TeX: $((pdflatex --version | Select-Object -First 1))"
  $lines += "- Tep: vnsolmanual.sty, demo_vnsolmanual.tex (2 luot moi cau hinh)"
  $lines += "- Dinh nghia canh bao: dong log bat dau bang `LaTeX/Package/Class [Font ]Warning:` (khong tinh dong nap goi infwarerr)"
  $lines += ""
  $lines += "| Cau hinh | Engine | Trang | Giay | Loi | Canh bao | Font undefined | Overfull | Underfull | Font VNR |"
  $lines += "|---|---|---|---|---|---|---|---|---|---|"
  foreach ($r in $results) {
    $lines += "| {0} | {1} | {2} | {3} | {4} | {5} | {6} | {7} | {8} | {9} |" -f `
      $r.Config,$r.Engine,$r.Pages,$r.Seconds,$r.Errors,$r.Warnings,$r.FontUndef,$r.Overfull,$r.Underfull,$r.VNRfonts
  }
  [IO.File]::WriteAllText($Report, ($lines -join "`r`n") + "`r`n", $utf8)
  Write-Host "Da ghi $Report"
}

if (@($results | Where-Object { $_.Errors -gt 0 }).Count -gt 0) { exit 1 }
