# Rebuilds the single-file pearson-cp1.sty from the eight modules in modules/.
# Run from any directory:  powershell -ExecutionPolicy Bypass -File build-sty.ps1
# Add -Compile to also run lualatex on sample.tex (three passes).

param(
    [switch]$Compile
)

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot

# Load order matters: each module relies on the ones before it.
$modules = @(
    @('cp-core',      'Core: options, dependencies, fonts, colours, dimension tokens, counters'),
    @('cp-badges',    'Badges: pill, rectangular badge, page tab, dot, margin badge'),
    @('cp-pagestyle', 'Page style: geometry, running headers, page tabs'),
    @('cp-chapter',   'Chapter opener and sectioning'),
    @('cp-boxes',     'Boxes: KeyPoint, callouts, Challenge'),
    @('cp-example',   'Worked examples with annotation connectors'),
    @('cp-exercise',  'Exercises: question list, margin badges, marks, tasks'),
    @('cp-review',    'Mixed exercise, Review exercise, Summary of key points')
)

# Per-module package plumbing that must not appear in the merged file.
$skip = '^\\(NeedsTeXFormat|ProvidesPackage|RequirePackage\{modules/|endinput)'
$rule = '% ' + ('=' * 75)

$out = New-Object System.Collections.Generic.List[string]
$out.Add('\NeedsTeXFormat{LaTeX2e}')
$out.Add('\ProvidesPackage{pearson-cp1}[2026/11/05 Pearson Edexcel Further Maths Core Pure 1 Style]')
$out.Add('')
$out.Add('% Single-file build of the eight modules in modules/ (same order as they are')
$out.Add('% loaded there). Package options: a4, debug, draft, nocalc, reviewcolor=...,')
$out.Add('% chapterimage=...  Compile with LuaLaTeX (or XeLaTeX), twice.')

foreach ($m in $modules) {
    $path = Join-Path $root ('modules\' + $m[0] + '.sty')
    if (-not (Test-Path $path)) { throw "Missing module: $path" }

    $body = @(Get-Content -Path $path -Encoding UTF8 | Where-Object { $_ -notmatch $skip })
    while ($body.Count -gt 0 -and $body[0].Trim() -eq '')  { $body = @($body | Select-Object -Skip 1) }
    while ($body.Count -gt 0 -and $body[-1].Trim() -eq '') { $body = @($body | Select-Object -First ($body.Count - 1)) }

    $out.Add('')
    $out.Add($rule)
    $out.Add('% ' + $m[0] + ' -- ' + $m[1])
    $out.Add($rule)
    $out.Add('')
    foreach ($line in $body) { $out.Add($line) }
}

$out.Add('')
$out.Add($rule)
$out.Add('% Document defaults')
$out.Add($rule)
$out.Add('')
$out.Add('\setlength{\parindent}{0pt}')
$out.Add('\setlength{\parskip}{\cpParagraphSep}')
$out.Add('% Unbreakable worked examples and exercise rows would otherwise make the')
$out.Add('% two-sided \flushbottom default stretch the vertical glue on short pages.')
$out.Add('\raggedbottom')
$out.Add('')
$out.Add('\endinput')

# UTF-8 without BOM: a BOM at the start of a .sty file can leak into the output.
$target = Join-Path $root 'pearson-cp1.sty'
[System.IO.File]::WriteAllLines($target, $out, (New-Object System.Text.UTF8Encoding($false)))
Write-Host "Wrote $target ($($out.Count) lines)"

if ($Compile) {
    Push-Location $root
    try {
        for ($pass = 1; $pass -le 3; $pass++) {
            & lualatex -interaction=nonstopmode -halt-on-error sample.tex | Out-Null
            if ($LASTEXITCODE -ne 0) { throw "lualatex failed on pass $pass; see sample.log" }
        }
        Write-Host 'Compiled sample.pdf (3 passes)'
    }
    finally {
        Pop-Location
    }
}
