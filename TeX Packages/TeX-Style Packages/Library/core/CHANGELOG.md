# Changelog — `tsbook` core

## 2.0.0 — 2026-12-25

- Rebuilt `tsbook` v2 architecture around `expl3` + 6 pure Lua engines (`tscolor`, `tsstate`, `tsframe`, `tspage`, `tsmargin`, `tsqrcode`).
- Implemented bilingual `vi`/`en` labels (`tscore-lang`) and 9 direct `.otf` font presets (`tscore-fonts`).
- Implemented layout/paper/print-bleed engine (`tscore-layout`) and PDF Form XObject page chrome (`tscore-page`).
- Implemented 6 frame archetypes, 6 vector icons, and 2-level nesting (`tscore-frame`).
- Implemented `l3coffins` headings (`tscore-headings`), 9 theory blocks (`tscore-blocks`), 21 exercise/exam handlers (`tscore-exercises`), margin/floats/nav (`tscore-margin`, `tscore-floats`, `tscore-nav`), PDF/UA-2 metadata & contrast helpers (`tscore-a11y`), and lazy `tccore` bridge (`tscore-compute`).
- Added 22 blessed `l3build` regression tests covering all core modules and contracts.
