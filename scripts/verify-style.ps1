# All gates of the TeX-Style library in one command (plan-002, P1-05).
#   G0/G2 check-style, G1/G4 style-ci, visual baseline, G3 l3build check.
# Usage: .\scripts\verify-style.ps1 [-Library <dir>] [-Out <dir>]
param(
    [string]$Library,
    [string]$Out
)

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $Library) {
    $Library = Join-Path (Split-Path -Parent $scriptDir) "TeX Packages\TeX-Style Library"
}
$Library = (Resolve-Path -LiteralPath $Library).Path
if (-not $Out) { $Out = Join-Path $Library "build\ci" }

$failed = @()
function Invoke-Gate {
    param([string]$Name, [scriptblock]$Command)
    Write-Host "`n=== $Name ===" -ForegroundColor Cyan
    & $Command
    if ($LASTEXITCODE -ne 0) { $script:failed += $Name }
}

Invoke-Gate "check-style" { node (Join-Path $scriptDir "check-style.mjs") --library $Library }
Invoke-Gate "style-ci" { node (Join-Path $scriptDir "style-ci.mjs") --library $Library --out $Out }
Invoke-Gate "style-visual" { node (Join-Path $scriptDir "style-visual.mjs") check --library $Library --out $Out }

$projects = @(Join-Path $Library "core")
$stylesDir = Join-Path $Library "styles"
if (Test-Path -LiteralPath $stylesDir) {
    $projects += Get-ChildItem -LiteralPath $stylesDir -Directory | ForEach-Object { $_.FullName }
}
foreach ($project in $projects) {
    $hasTests = (Test-Path -LiteralPath (Join-Path $project "build.lua")) -and
        (Test-Path -LiteralPath (Join-Path $project "testfiles"))
    if (-not $hasTests) { continue }
    Push-Location -LiteralPath $project
    Invoke-Gate "l3build check: $(Split-Path -Leaf $project)" { l3build check }
    Pop-Location
}

if ($failed.Count -gt 0) {
    Write-Host "`nverify-style FAILED: $($failed -join ', ')" -ForegroundColor Red
    exit 1
}
Write-Host "`nverify-style passed" -ForegroundColor Green
exit 0
