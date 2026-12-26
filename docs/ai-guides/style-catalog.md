# Danh mục 15 Style, 9 Font Preset & Token (`tsbook` v2)

> Chỉ mở tệp này khi cần chọn hoặc tùy biến giao diện. Xem lệnh `\Book...` tại [tex-style-core.md](tex-style-core.md).

<!-- AUTO:BEGIN -->
## 1. 15 Style (`style=<tên>`)
|Style|Nhóm|Bố cục|Font|Chương|Màu|
|:---|:---|:---|:---|:---|:---|
|`calculus-classic`|university-stem|asymmetric-margin|pagella|split-hero|#9B1B30|
|`calculus-modern`|university-stem|asymmetric-margin|libertinus-heros|number-tab|#0B5E96|
|`cornell`|notebook|cornell-split|libertinus-fira|giant-numeral|#3B31B8|
|`further-pure`|highschool|asymmetric-margin|termes|giant-numeral|#006375|
|`highschool-vn`|highschool|classic-wide|latin-modern|giant-numeral|#163040|
|`math-coursebook`|highschool|asymmetric-margin|source-libertinus|pill-frame|#006661|
|`math-lower-secondary`|highschool|asymmetric-margin|schola-franklin|pill-frame|#015584|
|`math-topics`|highschool|asymmetric-margin|pagella-fira|pill-frame|#475E00|
|`olympiad-contest`|olympiad|classic-wide|latin-modern|academic-centered|#14274E|
|`olympiad-topic`|olympiad|classic-wide|pagella|banner|#0A3D6B|
|`physics-diploma`|highschool|asymmetric-margin|source-libertinus|pill-frame|#33690F|
|`physics-university`|university-stem|asymmetric-margin|source-libertinus|split-hero|#0F3D5E|
|`plain`|general|classic-wide|termes|academic-centered|#1D4ED8|
|`pure-mathematics`|highschool|asymmetric-margin|source-libertinus|split-hero|#0E637C|
|`solution-manual`|highschool|classic-wide|sans-modern|banner|#14325F|

## 2. 9 Font preset (`fonts.toml`)
|Preset|Serif|Sans|Mono|
|:---|:---|:---|:---|
|`termes`|['texgyretermes-regular.otf', 'texgyretermes-bold.otf', 'texgyretermes-italic.otf', 'texgyretermes-bolditalic.otf']|['texgyreheros-regular.otf', 'texgyreheros-bold.otf', 'texgyreheros-italic.otf', 'texgyreheros-bolditalic.otf']|['texgyrecursor-regular.otf', 'texgyrecursor-bold.otf']|
|`pagella`|['texgyrepagella-regular.otf', 'texgyrepagella-bold.otf', 'texgyrepagella-italic.otf', 'texgyrepagella-bolditalic.otf']|['texgyreheros-regular.otf', 'texgyreheros-bold.otf', 'texgyreheros-italic.otf', 'texgyreheros-bolditalic.otf']|['texgyrecursor-regular.otf', 'texgyrecursor-bold.otf']|
|`pagella-fira`|['texgyrepagella-regular.otf', 'texgyrepagella-bold.otf', 'texgyrepagella-italic.otf', 'texgyrepagella-bolditalic.otf']|['FiraSans-Regular.otf', 'FiraSans-Bold.otf', 'FiraSans-Italic.otf', 'FiraSans-BoldItalic.otf']|['FiraMono-Regular.otf', 'FiraMono-Bold.otf']|
|`libertinus-heros`|['LibertinusSerif-Regular.otf', 'LibertinusSerif-Bold.otf', 'LibertinusSerif-Italic.otf', 'LibertinusSerif-BoldItalic.otf']|['texgyreheroscn-regular.otf', 'texgyreheroscn-bold.otf', 'texgyreheroscn-italic.otf', 'texgyreheroscn-bolditalic.otf']|['LibertinusMono-Regular.otf', 'LibertinusMono-Regular.otf']|
|`libertinus-fira`|['LibertinusSerif-Regular.otf', 'LibertinusSerif-Bold.otf', 'LibertinusSerif-Italic.otf', 'LibertinusSerif-BoldItalic.otf']|['FiraSans-Regular.otf', 'FiraSans-Bold.otf', 'FiraSans-Italic.otf', 'FiraSans-BoldItalic.otf']|['FiraMono-Regular.otf', 'FiraMono-Bold.otf']|
|`source-libertinus`|['SourceSerif4-Regular.otf', 'SourceSerif4-Bold.otf', 'SourceSerif4-RegularIt.otf', 'SourceSerif4-BoldIt.otf']|['SourceSans3-Regular.otf', 'SourceSans3-Bold.otf', 'SourceSans3-RegularIt.otf', 'SourceSans3-BoldIt.otf']|['FiraMono-Regular.otf', 'FiraMono-Bold.otf']|
|`schola-franklin`|['texgyreschola-regular.otf', 'texgyreschola-bold.otf', 'texgyreschola-italic.otf', 'texgyreschola-bolditalic.otf']|['LibreFranklin-Regular.otf', 'LibreFranklin-Bold.otf', 'LibreFranklin-Italic.otf', 'LibreFranklin-BoldItalic.otf']|['texgyrecursor-regular.otf', 'texgyrecursor-bold.otf']|
|`latin-modern`|['lmroman10-regular.otf', 'lmroman10-bold.otf', 'lmroman10-italic.otf', 'lmroman10-bolditalic.otf']|['lmsans10-regular.otf', 'lmsans10-bold.otf', 'lmsans10-oblique.otf', 'lmsans10-boldoblique.otf']|['lmmono10-regular.otf', 'lmmono10-regular.otf']|
|`sans-modern`|['SourceSans3-Regular.otf', 'SourceSans3-Bold.otf', 'SourceSans3-RegularIt.otf', 'SourceSans3-BoldIt.otf']|['SourceSans3-Regular.otf', 'SourceSans3-Bold.otf', 'SourceSans3-RegularIt.otf', 'SourceSans3-BoldIt.otf']|['FiraMono-Regular.otf', 'FiraMono-Bold.otf']|

## 3. 35 Token (`style.toml`)
` surface.canvas=#FFFFFF | surface.subtle=#F4F6F9 | surface.elevated=#EDF1F7 | surface.highlight=#FEF6DC | surface.inverse=#111827 | ink.primary=#111827 | ink.secondary=#334155 | ink.muted=#4B5563 | ink.on-accent=#FFFFFF | ink.on-inverse=#F9FAFB | accent.primary=#1D4ED8 | accent.secondary=#0F6B63 | accent.tertiary=#8A3B0C | accent.danger=#B91C1C | stroke.axis=#374151 | stroke.grid=#CBD5E1 | stroke.hairline=0.35pt | stroke.thin=0.55pt | stroke.medium=0.90pt | stroke.thick=2.50pt | space.baseline=13.5pt | space.block=9.0pt | page.inner=20mm | page.outer=22mm | page.top=22mm | page.bottom=22mm | page.bleed=3mm | margin.sep=5mm | margin.width=34mm | margin.gap=4.5pt | cue.width=40mm | write.step=6.5mm | box.pad-x=9pt | box.pad-y=7pt | box.radius=2.5pt `
<!-- AUTO:END -->

## Gợi ý chọn nhanh theo loại tài liệu
- **Sách giáo khoa / bài giảng phổ thông:** `math-coursebook`, `math-lower-secondary`, `math-topics`.
- **Giải tích / Toán cao cấp đại học:** `calculus-modern`, `calculus-classic`, `further-pure`, `pure-mathematics`.
- **Đề thi THPT / Olympic:** `highschool-vn`, `olympiad-contest`, `olympiad-topic`.
- **Sách lời giải / Ghi chú:** `solution-manual`, `cornell`.
- **Vật lý:** `physics-university`, `physics-diploma`.
- **Tối giản / nền tảng kiểm thử:** `plain`.
