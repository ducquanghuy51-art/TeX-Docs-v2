<#
.SYNOPSIS
  Chay bo test am/duong cua vnsolmanual (tests/neg/*.tex) bang pdflatex, 2 luot.

.DESCRIPTION
  Moi tep co dong dau tien:   %EXPECT: <MA>   hoac   %EXPECT: NONE
  va tuy chon dong:           %FLAGS: noerror   (log khong duoc co dong bat dau bang "!")
                              %LOG: <chuoi>     (log phai chua chuoi; co the nhieu dong)
                              %PAGES: <n>       (PDF phai co dung n trang)
                              %TITLE: <chuoi>   (pdfinfo Title phai bang chuoi)
  Dat khi:
    - <MA>   : log co thong bao "[<MA>]" cua goi vnsolmanual
    - NONE   : log khong co thong bao "[MA]" nao cua vnsolmanual va khong co loi "!"
  Thong bao cua goi luon co dang "Package vnsolmanual Warning|Error: [MA] ...".

.EXAMPLE
  powershell -NoProfile -ExecutionPolicy Bypass -File tests\run-neg.ps1
  powershell -NoProfile -ExecutionPolicy Bypass -File tests\run-neg.ps1 -Only 'neg_tf_bad,pos_tf_ok'
#>
param([string[]]$Only)

$ErrorActionPreference = 'Stop'
$root  = Split-Path -Parent $PSScriptRoot
$src   = Join-Path $PSScriptRoot 'neg'
$build = Join-Path $PSScriptRoot 'build\neg'
if ($Only) { $Only = @($Only | ForEach-Object { $_ -split ',' }) }

if (Test-Path $build) { Remove-Item -Recurse -Force $build }
New-Item -ItemType Directory -Force $build | Out-Null

$files = Get-ChildItem $src -Filter '*.tex' | Sort-Object Name
if ($Only) { $files = $files | Where-Object { $Only -contains $_.BaseName } }

$results = @()
foreach ($f in $files) {
  $text = [IO.File]::ReadAllText($f.FullName, [Text.Encoding]::UTF8)
  $m = [regex]::Match($text, '(?m)^%EXPECT:\s*(\S+)')
  if (-not $m.Success) { throw "$($f.Name): thieu dong %EXPECT:" }
  $expect  = $m.Groups[1].Value
  $noerror = $text -match '(?m)^%FLAGS:.*\bnoerror\b'

  $dir = Join-Path $build $f.BaseName
  New-Item -ItemType Directory -Force $dir | Out-Null
  Copy-Item (Join-Path $root 'vnsolmanual.sty') $dir
  Copy-Item $f.FullName (Join-Path $dir 't.tex')

  Push-Location $dir
  try {
    & pdflatex -interaction=nonstopmode t.tex | Out-Null
    & pdflatex -interaction=nonstopmode t.tex | Out-Null
    $log = if (Test-Path t.log) { Get-Content t.log -Encoding UTF8 -Raw } else { '' }
  } finally { Pop-Location }

  # log tu pdftex ngat dong o cot 79: gop lai truoc khi tim ma
  $flat = $log -replace "`r?`n", ''
  $tags = @([regex]::Matches($flat, 'Package vnsolmanual (?:Warning|Error): \[([A-Z-]+)\]') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique)
  $hasErr = [regex]::IsMatch($log, '(?m)^!')

  $ok = $true; $why = ''
  foreach ($lm in [regex]::Matches($text, '(?m)^%LOG:\s*(.+?)\s*$')) {
    if (-not $flat.Contains($lm.Groups[1].Value)) { $ok = $false; $why += "log thieu '" + $lm.Groups[1].Value + "'; " }
  }
  $pm = [regex]::Match($text, '(?m)^%PAGES:\s*(\d+)')
  $tm = [regex]::Match($text, '(?m)^%TITLE:\s*(.+?)\s*$')
  if ($pm.Success -or $tm.Success) {
    $info = if (Test-Path (Join-Path $dir 't.pdf')) { pdfinfo (Join-Path $dir 't.pdf') } else { @() }
    if ($pm.Success) { $np = ($info | Where-Object { $_ -match '^Pages:' }) -replace '\D',''; if ($np -ne $pm.Groups[1].Value) { $ok = $false; $why += "so trang $np != $($pm.Groups[1].Value); " } }
    if ($tm.Success) { $ti = (($info | Where-Object { $_ -match '^Title:' }) -replace '^Title:\s*',''); if ($ti -ne $tm.Groups[1].Value) { $ok = $false; $why += "Title '$ti' != '$($tm.Groups[1].Value)'; " } }
  }
  if ($expect -eq 'NONE') {
    if ($tags.Count -gt 0) { $ok = $false; $why += 'co thong bao ngoai y muon: ' + ($tags -join ',') }
    elseif ($hasErr)       { $ok = $false; $why += 'co loi "!" trong log' }
  } else {
    if ($tags -notcontains $expect) { $ok = $false; $why += "khong thay [$expect]; co: " + ($tags -join ',') }
    elseif ($noerror -and $hasErr)   { $ok = $false; $why += 'co loi "!" du da gan noerror' }
  }
  $results += [pscustomobject]@{ Test=$f.BaseName; Expect=$expect; Found=($tags -join ','); Result=$(if($ok){'PASS'}else{'FAIL'}); Note=$why }
}

$results | Format-Table -AutoSize
$fail = @($results | Where-Object { $_.Result -eq 'FAIL' }).Count
"{0} test, {1} that bai" -f $results.Count, $fail
if ($fail -gt 0) { exit 1 }
