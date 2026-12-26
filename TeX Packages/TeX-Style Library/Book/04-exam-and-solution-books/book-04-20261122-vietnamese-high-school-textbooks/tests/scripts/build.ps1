param([string]$Target = "main")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$Allowed = @("main","print","a4","print-a4","print-simplex","cover-crowded","cover-long","cover-long-a4","cover-long-print","cover-long-a4-print","cover-dense","jacket-long","jacket-long-print","teacher","keyonly","omr-start","compact","relaxed","legacy-math","scorecard-compact","semantic-test","columns-test","analytics-test","omr-long","omr-long-a4","omr-long-teacher","navigation-minimal","jacket","jacket-a4","jacket-print","jacket-thin","profile-metrics","profile-metrics-print","profile-metrics-a4","profile-metrics-print-a4","reading","reading-a4","reading-keyonly","accessibility-test","design-test","data-proof-a","data-proof-b","query-test")
if ($Target -notin $Allowed) { throw "Choose a demo basename from README.md." }
1..3 | ForEach-Object {
 & xelatex -interaction=nonstopmode -halt-on-error "$Target.tex"
 if ($LASTEXITCODE -ne 0) { throw "XeLaTeX failed" }
}
