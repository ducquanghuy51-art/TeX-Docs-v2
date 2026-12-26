$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$GeoCompute = "D:\1. TexLive Wrapper\Package_Sources\GeoCompute"
$env:TEXINPUTS = "$Root;$GeoCompute;" + $env:TEXINPUTS

$tests = Get-ChildItem -Path $PSScriptRoot -Filter "t*.tex" | Sort-Object Name
$failed = 0

foreach ($t in $tests) {
  foreach ($engine in @("xelatex", "pdflatex")) {
    Write-Host "[$engine] $($t.Name)..." -NoNewline
    & $engine -interaction=nonstopmode -halt-on-error -output-directory="$PSScriptRoot" "$($t.FullName)" | Out-Null
    if ($LASTEXITCODE -eq 0) {
      Write-Host " PASS" -ForegroundColor Green
    } else {
      Write-Host " FAIL (exit $LASTEXITCODE)" -ForegroundColor Red
      $failed++
    }
  }
}

if ($failed -gt 0) { exit 1 }
Write-Host "All geofast verification tests passed!" -ForegroundColor Cyan
