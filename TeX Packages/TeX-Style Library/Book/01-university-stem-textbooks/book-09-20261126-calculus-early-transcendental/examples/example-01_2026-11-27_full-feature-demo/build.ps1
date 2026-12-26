# Builds the demo.  Usage (from any folder):
#   powershell -File build.ps1                    LuaLaTeX: main.pdf and demo-vietnamese.pdf
#   powershell -File build.ps1 -Engine xelatex    the same with XeLaTeX
#   powershell -File build.ps1 -Variants          also main-screen.pdf, main-crop.pdf, main-nosolutions.pdf
param(
    [ValidateSet('lualatex', 'xelatex')][string]$Engine = 'lualatex',
    [switch]$Variants,
    [int]$Passes = 4
)
Set-Location -LiteralPath $PSScriptRoot
$env:TEXINPUTS = ".;../../;"            # the class files live two folders up
New-Item -ItemType Directory -Force _aux, _aux/parts | Out-Null

function Invoke-Demo([string]$job, [string]$source) {
    for ($i = 1; $i -le $Passes; $i++) {
        & $Engine -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=_aux" "-jobname=$job" $source | Out-Null
        if ($LASTEXITCODE -ne 0) {
            Write-Host "FAILED: $job (pass $i). See _aux/$job.log"
            exit 1
        }
    }
    Copy-Item -LiteralPath "_aux/$job.pdf" -Destination "$job.pdf" -Force
    Write-Host "built $job.pdf"
}

Invoke-Demo 'main' 'main.tex'
Invoke-Demo 'demo-vietnamese' 'demo-vietnamese.tex'
if ($Variants) {
    Invoke-Demo 'main-screen' '\PassOptionsToClass{screen}{calcet}\input{main.tex}'
    Invoke-Demo 'main-crop' '\PassOptionsToClass{trim=crop}{calcet}\input{main.tex}'
    Invoke-Demo 'main-nosolutions' '\PassOptionsToClass{solutions=off}{calcet}\input{main.tex}'
}
