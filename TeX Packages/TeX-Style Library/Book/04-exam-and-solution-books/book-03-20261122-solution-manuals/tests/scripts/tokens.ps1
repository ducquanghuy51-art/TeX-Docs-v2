<#
.SYNOPSIS
  Dem so gia tri KHAC NHAU cua cac "token thiet ke" duoc go tay trong vnsolmanual.sty (P0 cua ke hoach 02).

.DESCRIPTION
  Chi dem gia tri LITERAL (so + don vi) nam trong cac khoa/lenh nhu rounded corners=, arc=, boxrule=,
  line width=, left/right=, top/bottom=, before/after skip=, \vspace/\vskip, \fontsize/\sm@fs, tint !N.
  Sau P2, cac gia tri nay duoc thay bang token co ten (\smR@m, \smS@2, ...) nen so literal giam.

  -Report <tep.md>  ghi bang Markdown (vi du tests\tokens-baseline.md)
  -Check            so voi DICH cua ke hoach 02 (muc 5, T2.6); thoat 1 neu vuot dich
                    (chi co y nghia tu sau P2)

.EXAMPLE
  powershell -File tests\tokens.ps1 -Report tests\tokens-baseline.md
  powershell -File tests\tokens.ps1 -Check
#>
param(
  [string]$Report,
  [switch]$Check
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$sty  = Join-Path $root 'vnsolmanual.sty'
$t = [IO.File]::ReadAllText($sty, [Text.Encoding]::UTF8)

function Tally([string]$re, [int]$g = 1) {
  [regex]::Matches($t, $re) | ForEach-Object { $_.Groups[$g].Value } |
    Group-Object | Sort-Object @{e={[int]$_.Count};Descending=$true}, @{e={[double]($_.Name -replace '[^\d.]','0')}}
}

# Ten | regex (nhom 1 = gia tri literal) | Allow = ngoai le co chu y (khong dem) | Target = so gia tri LITERAL toi da con lai
#   Sau P2 moi gia tri hinh hoc di qua \smtk{token}{gia tri cu}, nen "literal" chi con la ngoai le cau truc:
#   Allow: kich thuoc theo hinh hoc (tab le, o OMR, timeline 34/42/18pt, vien 2.6pt cua LCD, kich thuoc hien thi 19/22/28pt...)
$defs = @(
  @{ Name='Co chu literal (pt)';               Re='\\(?:fontsize|sm@fs)\{([\d.]+)\}';                                  Allow=@('5.5','8','8.5','19','22','28'); Target=0 },
  @{ Name='rounded corners (pt)';              Re='rounded corners=([\d.]+)pt';                                         Allow=@();                              Target=0 },
  @{ Name='arc (pt)';                          Re='[^a-z]arc=([\d.]+)pt';                                               Allow=@();                              Target=0 },
  @{ Name='boxrule (pt)';                      Re='boxrule=([\d.]+)pt';                                                 Allow=@('0','2.6');                     Target=0 },
  @{ Name='line width (pt)';                   Re='line width=([\d.]+)pt';                                              Allow=@();                              Target=-1 },
  @{ Name='Dem trai/phai hop (pt)';            Re='(?:left|right)=([\d.]+)pt';                                          Allow=@('0','4','5','6','14','15','18','34','42'); Target=0 },
  @{ Name='Dem tren/duoi hop (pt, gom \sm@sp)'; Re='(?:top|bottom|toptitle|bottomtitle)=(?:\\sm@sp\{)?([\d.]+)(?:pt|cm)'; Allow=@('0','0.8','1.1','2.0','1.6'); Target=0 },
  @{ Name='before/after skip (pt, gom \sm@sp)'; Re='(?:before|after) skip=(?:\\sm@sp\{)?([\d.]+)pt';                  Allow=@('0');                           Target=0 },
  @{ Name='\vspace / \vskip (pt)';             Re='\\(?:vspace|vskip)\{?([\d.]+)pt';                                    Allow=@('0','1');                       Target=0 },
  @{ Name='Tint nen (colback/fill !N)';        Re='(?:colback|colbacktitle|fill)=(?:sm\w+)!(\d+)(?![\d!])';             Allow=@();                              Target=0 }
)
$rows = @()
foreach ($d in $defs) {
  $g = @(Tally $d.Re)
  $gl = @($g | Where-Object { $d.Allow -notcontains $_.Name })
  $ga = @($g | Where-Object { $d.Allow -contains $_.Name })
  $total = ($gl | Measure-Object Count -Sum).Sum
  $list = ($gl | ForEach-Object { if ($_.Count -gt 1) { "{0} (x{1})" -f $_.Name, $_.Count } else { $_.Name } }) -join ', '
  $allow = ($ga | ForEach-Object { if ($_.Count -gt 1) { "{0} (x{1})" -f $_.Name, $_.Count } else { $_.Name } }) -join ', '
  $rows += [pscustomobject]@{ Name=$d.Name; Distinct=$gl.Count; Uses=[int]$total; Target=$d.Target; List=$list; Allowed=$allow }
}

$tk = [regex]::Matches($t, '\\smtk\{([A-Z]@\w+)\}') | ForEach-Object { $_.Groups[1].Value } | Group-Object | Sort-Object Name
$rows | Format-Table Name, Distinct, Uses, Target -AutoSize
Write-Host ('Token dang dung: ' + (($tk | ForEach-Object { '{0} x{1}' -f $_.Name, $_.Count }) -join ', '))

if ($Report) {
  $L = @('# Thong ke token thiet ke (literal) trong vnsolmanual.sty', '',
         "- Ngay do: $(Get-Date -Format 'yyyy-MM-dd HH:mm')",
         "- Tep: vnsolmanual.sty ($(([IO.File]::ReadAllLines($sty)).Count) dong)",
         '- Dich = so gia tri khac nhau toi da sau P2 (ke hoach 02, T2.6); `-` = chua co dich', '',
         '| Loai | Literal con lai (khac nhau) | So lan dung | Dich | Literal con lai (so lan) | Ngoai le cho phep |',
         '|---|---|---|---|---|---|')
  foreach ($r in $rows) {
    $tg = if ($r.Target -ge 0) { $r.Target } else { '-' }
    $L += "| $($r.Name) | $($r.Distinct) | $($r.Uses) | $tg | $($r.List) | $($r.Allowed) |"
  }
  $L += ''
  $L += 'Token dang dung (so vi tri \smtk): ' + (($tk | ForEach-Object { '`{0}` x{1}' -f $_.Name, $_.Count }) -join ', ')
  [IO.File]::WriteAllText($Report, ($L -join "`r`n") + "`r`n", (New-Object Text.UTF8Encoding $false))
  Write-Host "Da ghi $Report"
}

if ($Check) {
  $over = @($rows | Where-Object { $_.Target -ge 0 -and $_.Distinct -gt $_.Target })
  if ($over.Count -gt 0) {
    Write-Host "VUOT DICH ($($over.Count)):" -ForegroundColor Red
    $over | ForEach-Object { Write-Host ("  {0}: {1} > {2}" -f $_.Name, $_.Distinct, $_.Target) }
    exit 1
  }
  Write-Host 'Tat ca token dat dich.'
}
