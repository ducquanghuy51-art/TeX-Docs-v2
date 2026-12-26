# TỪ ĐIỂN ÁNH XẠ TỔNG API — 14 GÓI & LỚP SÁCH LATEX (`API-UNIFICATION-MATRIX`)

> Tài liệu tổng hợp tự động từ khối `API-CANONICAL-MAP` của toàn bộ 14 `docs/api-reference.md` (`book-01` → `book-14`), dùng làm chuẩn tra cứu chéo và cơ sở thống nhất API.

---

## 1. Tổng quan 14 Gói & Lớp (`book-01` → `book-14`)

| Mã dự án | Gói / Lớp | Loại | Engine | Tiền tố API | Tài liệu chi tiết |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `book-01` | `stewartvn` | Package (`.sty`) | pdfLaTeX (`T5`) | `\st...` | [book-01/docs/api-reference.md](01-university-stem-textbooks/book-01-20261122-stewart-textbooks/docs/api-reference.md) |
| `book-02` | `pearson-cp1` | Package (`.sty`) | LuaLaTeX | `\cp...` + PascalCase | [book-02/docs/api-reference.md](02-curriculum-textbooks/book-02-20261122-pearson-as-textbooks/docs/api-reference.md) |
| `book-03` | `vnsolmanual` | Package (`.sty`) | LuaLaTeX / pdfLaTeX | `\sm...` | [book-03/docs/api-reference.md](04-exam-and-solution-books/book-03-20261122-solution-manuals/docs/api-reference.md) |
| `book-04` | `vnthptbook` | Package (`.sty`) | LuaLaTeX | `\vnthpt...` + `\SetBook...` | [book-04/docs/api-reference.md](04-exam-and-solution-books/book-04-20261122-vietnamese-high-school-textbooks/docs/api-reference.md) |
| `book-05` | `olympiadbook` | Package (`.sty`) | LuaLaTeX / pdfLaTeX | Không tiền tố + `\OB...` | [book-05/docs/api-reference.md](04-exam-and-solution-books/book-05-20261122-olympiad-contest-books/docs/api-reference.md) |
| `book-06` | `vnolympiad` | Package (`.sty`) | LuaLaTeX / pdfLaTeX | `\olymp...` | [book-06/docs/api-reference.md](03-olympiad-monographs/book-06-20261122-olympiad-topic-books/docs/api-reference.md) |
| `book-07` | `cornellnote` | Package (`.sty`) | LuaLaTeX | `\Cornell...` + `\QC*` / `\CS*` | [book-07/docs/api-reference.md](05-cornell-notebooks/book-07-20261122-cornell-notebooks/docs/api-reference.md) |
| `book-08` | `pearson_physics` | Package (`.sty`) | LuaLaTeX | `\PT...` + PascalCase | [book-08/docs/api-reference.md](01-university-stem-textbooks/book-08-20261122-university-physics/docs/api-reference.md) |
| `book-09` | `calcet` | Class (`.cls`) | LuaLaTeX | `\calcet...` + không tiền tố | [book-09/docs/api-reference.md](01-university-stem-textbooks/book-09-20261126-calculus-early-transcendental/docs/api-reference.md) |
| `book-10` | `alevelpm1` | Class (`.cls`) | LuaLaTeX | `\apm...` | [book-10/docs/api-reference.md](02-curriculum-textbooks/book-10-20261127-a-level-pure-mathematics-1/docs/api-reference.md) |
| `book-11` | `ib-physics` | Class (`.cls`) | LuaLaTeX | `\ib...` | [book-11/docs/api-reference.md](02-curriculum-textbooks/book-11-20261127-physics-for-the-ib-diploma - claude/docs/api-reference.md) |
| `book-12` | `igcsemath` | Class (`.cls`) | LuaLaTeX | `\igc...` + không tiền tố | [book-12/docs/api-reference.md](02-curriculum-textbooks/book-12-20261127-cambridge-igcse-mathematics/docs/api-reference.md) |
| `book-13` | `mcs` | Class (`.cls`) | LuaLaTeX | `\mcs...` | [book-13/docs/api-reference.md](02-curriculum-textbooks/book-13-20261128-mathematics-for-cambridge-secondary-book-1-claude/docs/api-reference.md) |
| `book-14` | `igcsebook` | Class (`.cls`) | LuaLaTeX | `\Igm...` + không tiền tố | [book-14/docs/api-reference.md](02-curriculum-textbooks/book-14-20261128-igcsebook/docs/api-reference.md) |

---

## 2. Ma trận Tùy chọn Nạp gói / lớp (Options Crosswalk)

| Nhóm tùy chọn | Biến thể key đang dùng trên 14 gói |
| :--- | :--- |
| **Chế độ hiển thị / biên soạn** | `mode` (`book-01, 04, 05, 06, 07, 14`), `style` (`book-03`), `solutions` (`book-09`), `answers` (`book-10`), `draft` (`book-02, 10, 14`), `proof` (`book-10, 12`) |
| **Bảng màu / Giao diện** | `theme` (`book-01, 03, 04, 05, 06, 07`), `palette` (`book-06`), `chaptercolor` (`book-12`), `reviewcolor` (`book-02`) |
| **Màn hình vs. Bản in** | `screen` / `print` (`book-04, 05, 07, 09, 10`), `mode=screen\|print` (`book-14`), `bleed` / `nobleed` (`book-05, 10`), `trim` (`book-09, 13`), `cropmarks` (`book-05`) |
| **Cấu hình phông chữ** | `fonts` (`book-09, 10, 11`), `font` (`book-05`), `fontprofile` (`book-14`), `autofont` / `mathfont` (`book-04`), `fontsetup` (`book-07`) |
| **Ngôn ngữ** | `lang` (`book-05, 09`) |
| **Khổ giấy & Đóng gáy** | `paper` (`book-04, 05`), `a4` (`book-02`), `twoside` / `oneside` (`book-01, 14`), `sides` (`book-04`), `binding` / `bindingoffset` (`book-01, 04, 05`) |
| **Lưới kiểm tra dàn trang** | `debuggrid` (`book-10, 12`), `draftgrid` (`book-11`), `grid` (`book-07, 09`), `showframe` (`book-14`) |

---

## 3. Từ điển Ánh xạ 9 Nhóm Chức năng Chuẩn

### 1. Cấu hình động (`setup`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\stsetbook`, `\stnumbering` |
| `book-02` | `pearson-cp1` | `\cpsetup` |
| `book-03` | `vnsolmanual` | `\smsetup`, `\smsettoken` |
| `book-04` | `vnthptbook` | `\vnthptsetup`, `\vnthptsettheme`, `\SetBookTitle`, `\vnthptsetexam` |
| `book-05` | `olympiadbook` | `\settopicorder` |
| `book-06` | `vnolympiad` | `\olympsetup` |
| `book-07` | `cornellnote` | `\CornellHeader` |
| `book-08` | `pearson_physics` | `\PTSetChapter`, `\PTRunningHead` |
| `book-09` | `calcet` | `\calcetsetup`, `\calcetdefcolor`, `\calcetdeftyp` |
| `book-10` | `alevelpm1` | `\apmsetup`, `\apmmetric`, `\apmmathsetup` |
| `book-11` | `ib-physics` | `\ibSetChapterColors`, `\ibSetChapterSquare`, `\ibDeclareType` |
| `book-12` | `igcsemath` | `\igcSetContext`, `\igcChapterColor`, `\igcRunningHead` |
| `book-13` | `mcs` | `\mcsTheme`, `\mcsRunningTitle`, `\mcsRunningChapter`, `\mcsSetMetric`, `\mcsDeclareFace`, `\mcsDeclareType` |
| `book-14` | `igcsebook` | `\IgmSetPageTopic`, `\IgmSetTopicColour`, `\IgmMarkChapter`, `\IgmMarkSection` |

### 2. Trang bìa / Đầu sách (`frontmatter` / `cover`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\sttitlepage`, `\stfrontmatter`, `\sttoc` |
| `book-02` | `pearson-cp1` | — (kế thừa lớp `book`) |
| `book-03` | `vnsolmanual` | `\smtableofexams`, `\smresetpage` |
| `book-04` | `vnthptbook` | `\makebookcover`, `\makebooktitlepage`, `\makebookbackcover` |
| `book-05` | `olympiadbook` | `\makecover`, `\maketitlepage` |
| `book-06` | `vnolympiad` | `\olymptitlepage`, `\olympfrontmatter`, `\olymplistoftheorems` |
| `book-07` | `cornellnote` | `\CornellCover`, `\CornellBackCover`, `\IndexRow` |
| `book-08` | `pearson_physics` | `\TOCFront`, `\TOCPart`, `\TOCChapter`, `\TOCSection`, `\TOCRow` |
| `book-09` | `calcet` | `\frontmatter`, `\frontmattertitle`, `\calcettocentry` |
| `book-10` | `alevelpm1` | `\frontmatter`, `\apmaddtoc` |
| `book-11` | `ib-physics` | `\ibFrontMatterHeads`, `\ibtocentry`, `\ibindexstyle` |
| `book-12` | `igcsemath` | `igctocpage`, `\igcTOC`, `\igcTOCTitle`, `\igcTOCFront`, `\igcTOCBack` |
| `book-13` | `mcs` | `\mcsTocPage`, `\mcsTocUnit`, `\mcsTocChapter`, `\mcsTocSection`, `\mcsIndexPage` |
| `book-14` | `igcsebook` | `\tocfront`, `\tocback`, `\IgmTocLine`, `\printbookindex` |

### 3. Mở chương / Chủ đề / Đề thi (`opener`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\stchapter`, `\stsection`, `\stsubsection` |
| `book-02` | `pearson-cp1` | `\cpChapterOpener`, `\cpSectionHeader` |
| `book-03` | `vnsolmanual` | `\smheader` |
| `book-04` | `vnthptbook` | `\partdescription`, `\vnthptexamstart`, `\vnthptexamend` |
| `book-05` | `olympiadbook` | `examset`, `\partdescription` |
| `book-06` | `vnolympiad` | `\olympsection` |
| `book-07` | `cornellnote` | `\CornellChapterDivider`, `\CornellSection` |
| `book-08` | `pearson_physics` | `\ChapterOpenerPage`, `\ChapterOpenerKit`, `\ChapterOpenerSidebar`, `\PTBriefChapter` |
| `book-09` | `calcet` | `\chapterimage`, `\chapternote`, `\chaptersummary` |
| `book-10` | `alevelpm1` | `\chapterimage` |
| `book-11` | `ib-physics` | `\ibchapter`, `\ibChapterHeads`, `\ibanschapter` |
| `book-12` | `igcsemath` | `\chapterfigure` |
| `book-13` | `mcs` | `\mcsChapterOpener`, `\mcsHero` |
| `book-14` | `igcsebook` | `\topic`, `topicopener`, `\panelchapter`, `\IgmEndChapter` |

### 4. Mục tiêu / Yêu cầu cần đạt (`objectives`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `stobjectives` |
| `book-02` | `pearson-cp1` | Key `objectives`, `prior` trong `\cpChapterOpener` |
| `book-03` | `vnsolmanual` | — |
| `book-04` | `vnthptbook` | — |
| `book-05` | `olympiadbook` | — |
| `book-06` | `vnolympiad` | — |
| `book-07` | `cornellnote` | `\CornellCSPriority`, `\CSPriority` |
| `book-08` | `pearson_physics` | `\PTGoalsLead` |
| `book-09` | `calcet` | `focusonconcepts` |
| `book-10` | `alevelpm1` | `apmobjectives` |
| `book-11` | `ib-physics` | `ibessential` |
| `book-12` | `igcsemath` | — |
| `book-13` | `mcs` | `\mcsOpenBox`, `\mcsOpenBoxTwo` |
| `book-14` | `igcsebook` | `syllabus` |

### 5. Định nghĩa / Định lý / Trọng tâm (`concept` / `theorem`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\stthm*`, `\stformula`, `\stcformula`, `\stconcept` |
| `book-02` | `pearson-cp1` | `KeyPoint` |
| `book-03` | `vnsolmanual` | `\smformula`, `\smscore`, `\smtotalscore` |
| `book-04` | `vnthptbook` | `\scoring`, `\VNDecorative` |
| `book-05` | `olympiadbook` | `lemma`, `claim`, `\score` |
| `book-06` | `vnolympiad` | `claim`, `\listoftheorems` |
| `book-07` | `cornellnote` | `\CornellFormulaSplit`, `\CornellCueFlashcard`, `\CornellCueTag` |
| `book-08` | `pearson_physics` | `\KeyTermsBlock` |
| `book-09` | `calcet` | `definition`, `theorem`, `\calcetrule` |
| `book-10` | `alevelpm1` | `apmkeypoint` |
| `book-11` | `ib-physics` | `\ibWithMarginCaption` |
| `book-12` | `igcsemath` | `\definitiontable`, `\defrow`, `\learnbox` |
| `book-13` | `mcs` | `\mcsUnitHeading`, `\mcsIntroRhythm` |
| `book-14` | `igcsebook` | `core`, `extended`, `\keyterm` |

### 6. Ví dụ mẫu (`example`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `stexample` |
| `book-02` | `pearson-cp1` | `WorkedExample` |
| `book-03` | `vnsolmanual` | `\smwVD`, `\smwVDC` |
| `book-04` | `vnthptbook` | — |
| `book-05` | `olympiadbook` | — |
| `book-06` | `vnolympiad` | — |
| `book-07` | `cornellnote` | `\CornellGraphSketchPad` |
| `book-08` | `pearson_physics` | `\WorkedExample` |
| `book-09` | `calcet` | `example` |
| `book-10` | `alevelpm1` | `apmworked` |
| `book-11` | `ib-physics` | `ibExample` |
| `book-12` | `igcsemath` | `workedexample`, `\webox` |
| `book-13` | `mcs` | `mcsexample` |
| `book-14` | `igcsebook` | `workedexample`, `\example` |

### 7. Bài tập / Câu hỏi / Đề thi (`exercise` / `problem`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\stpractice`, `\stexercises`, `stmcq`, `sttfq`, `stsaq`, `stessay` |
| `book-02` | `pearson-cp1` | `ExerciseSet`, `ExProblem`, `cpQuestions`, `Challenge`, `\cpTasks` |
| `book-03` | `vnsolmanual` | `\smfinalmcq`, `\smfinalsaq`, `\smfinalessay`, `smextend`, `smexamreport` |
| `book-04` | `vnthptbook` | `\exampart`, `\choices`, `\tfchoices`, `\drawsaqbox` |
| `book-05` | `olympiadbook` | `problem`, `probfigure`, `similarprob`, `\probfig` |
| `book-06` | `vnolympiad` | `olympproblem`, `\olympexercises` |
| `book-07` | `cornellnote` | `\CornellCueQuestion`, `\CueQuestion` |
| `book-08` | `pearson_physics` | `ProblemsGrid`, `\ProblemsTitle`, `\ProblemSection`, `\ProblemItem`, `\TestYourUnderstanding` |
| `book-09` | `calcet` | `exerciseset`, `\exercise`, `quickcheck`, `reviewers` |
| `book-10` | `alevelpm1` | `apmexercise` |
| `book-11` | `ib-physics` | `ibQuestions`, `ibExamSection`, `\ibExamHead`, `\ibexampaper` |
| `book-12` | `igcsemath` | `exercise`, `exampractice`, `\examsection`, `\examdisplay` |
| `book-13` | `mcs` | `mcsexercise`, `\mcsq`, `\mcsp` |
| `book-14` | `igcsebook` | `exercise`, `\question`, `\task` |

### 8. Lời giải / Gợi ý / Đáp án / Barem (`solution` / `hint` / `answer`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `stsolution`, `\loigiai`, `\stkey`, `\stprintsolutions`, `\stshowanswers`, `\sthideanswers` |
| `book-02` | `pearson-cp1` | `ExSolution`, `Hint`, `ProblemSolving`, `\cpMarks` |
| `book-03` | `vnsolmanual` | `\smkeysection`, `\smkeymcq`, `\smkeytf`, `\smkeysaq`, `\smrubrichead`, `\smrubricitem`, `\smkey` |
| `book-04` | `vnthptbook` | `solution`, `hint`, `\printallsolutions`, `\printanswersheet`, `\vnthptprintscorecard`, `\True` |
| `book-05` | `olympiadbook` | `solution`, `hint`, `markscheme`, `proofofclaim`, `\printallanswers`, `\printallsolutions`, `\printallhints`, `\OBifanswers` |
| `book-06` | `vnolympiad` | `proof`, `subproof`, `keyestimate`, `\exhint` |
| `book-07` | `cornellnote` | `\CornellQCAnswerSheet`, `\CornellPrintAnswerKey`, `\QCAnswerSheet`, `\QCShortAnswer`, `\CSKey` |
| `book-08` | `pearson_physics` | `\PTAnswerHead`, `\PTOpeningAnswer` |
| `book-09` | `calcet` | `\solution`, `\qcanswer`, `quickcheckanswers`, `\ifcalcetsolutions` |
| `book-10` | `alevelpm1` | `apmsoltext`, `\apmanswer`, `\apmmark`, `\apmmarker`, `\apmsolrow` |
| `book-11` | `ib-physics` | `ibSolution`, `\ibkey`, `\ibkeygrid` |
| `book-12` | `igcsemath` | `\hint`, `\exammarks`, `\extendedmark`, `\calckey` |
| `book-13` | `mcs` | `\mcsSolution`, `\mcskey` |
| `book-14` | `igcsebook` | `\IgmBulletMark`, `\IgmQuestionContext` |

### 9. Ghi chú / Cảnh báo / Lề / Tóm tắt (`note` / `callout` / `summary`)

| Dự án | Gói / Lớp | Lệnh / Môi trường tương ứng |
| :--- | :--- | :--- |
| `book-01` | `stewartvn` | `\stmarginnote`, `\stwarningmargin`, `\stbiobox`, `\sttipcasio`, `stchapterreview` |
| `book-02` | `pearson-cp1` | `\cpMarginBadge`, `\cpSideBySide`, `ChapterSummary` |
| `book-03` | `vnsolmanual` | `\smnote`, `smfasttip`, `\smcheck` |
| `book-04` | `vnthptbook` | `\remarkbox`, `\immini`, `\vnthpttocbadge` |
| `book-05` | `olympiadbook` | `remark`, `\printexamstats`, `\printtopicindex` |
| `book-06` | `vnolympiad` | `techniqueatlas`, `\olympgeocheck` |
| `book-07` | `cornellnote` | `WatchOutBox`, `\CornellHandwritingSpace`, `\PrintAutoIndex`, `\PrintTagIndex` |
| `book-08` | `pearson_physics` | `\CautionBox`, `\StrategyBox`, `ChapterSummary`, `\SummaryRow`, `\SummaryFig` |
| `book-09` | `calcet` | `\marginbox`, `\marginfigure`, `\marginphoto`, `\techmastery`, `chapterreview` |
| `book-10` | `alevelpm1` | `\apmtip`, `\apmboxfigure`, `apmchecklist`, `\apmchecktable` |
| `book-11` | `ib-physics` | `\ibMargin`, `\ibglnote`, `\ibToKLead`, `\ibtocnote` |
| `book-12` | `igcsemath` | `\tip`, `\numberbox`, `chaptersummary`, `\summarycolumn` |
| `book-13` | `mcs` | `\mcsnote`, `\mcsbubble`, `\mcsNoteLabel`, `\mcsSignature`, `mcsdual` |
| `book-14` | `igcsebook` | `\callout`, `\calloutanchor`, `\marginfig`, `\investigation`, `historycard`, `factorladder` |

---

## 4. Danh mục Trùng tên Trực tiếp (Exact Name Collisions)

Các lệnh/môi trường trùng tên trực tiếp khi xét ghép nhiều gói cùng lúc:

### Lệnh trùng tên
| Lệnh | Các gói sở hữu | Ghi chú |
| :--- | :--- | :--- |
| `\immini` | `book-01`, `book-04` | Dàn hình bên cạnh đề/đoạn văn |
| `\choices`, `\tfchoices`, `\True` | `book-01`, `book-04` | Trắc nghiệm 4 lựa chọn & Đúng/Sai |
| `\printallsolutions` | `book-04`, `book-05` | Xuất toàn bộ lời giải về cuối |
| `\partdescription` | `book-04`, `book-05` | Mô tả đầu phần thi/chương |
| `\lcm`, `\ord` | `book-05`, `book-06` | Toán tử số học Olympic |
| `\chapterimage` | `book-09`, `book-10` | Ảnh mở đầu chương |
| `\runin` | `book-09`, `book-12` | Tiêu đề chạy liền dòng |

### Môi trường trùng tên
| Môi trường | Các gói sở hữu | Ghi chú |
| :--- | :--- | :--- |
| `ChapterSummary` | `book-02`, `book-08` | Khung tóm tắt cuối chương |
| `solution`, `hint` | `book-04`, `book-05` | Lời giải & gợi ý bài tập |
| `claim` | `book-05`, `book-06` | Bổ đề phụ trong chứng minh |
| `exercise`, `workedexample` | `book-12`, `book-14` | Bài tập & ví dụ mẫu IGCSE |

---

## 5. Đề xuất Bộ Tên Chuẩn Hóa (Cơ sở cho Bước 3 — Layer Alias)

Nếu triển khai lớp giao diện thống nhất (facade/alias layer) ở Bước 3, khuyến nghị dùng namespace chung `\Book...` / `book...` cho 9 nhóm:

| Nhóm chuẩn | Đề xuất API thống nhất | Ghi chú |
| :--- | :--- | :--- |
| 1. `setup` | `\BookSetup{...}` | Ánh xạ tới `\stsetbook`, `\cpsetup`, `\smsetup`, `\vnthptsetup`, `\olympsetup`, `\calcetsetup`, `\apmsetup`, `\igcSetContext`, ... |
| 2. `frontmatter` / `cover` | `\BookTitlePage`, `\BookFrontMatter` | Ánh xạ tới `\sttitlepage`, `\makebooktitlepage`, `\maketitlepage`, `\olymptitlepage`, `\CornellCover`, ... |
| 3. `opener` | `\BookChapterOpener` | Ánh xạ tới `\stchapter`, `\cpChapterOpener`, `\smheader`, `\ChapterOpenerPage`, `\ibchapter`, `\mcsChapterOpener`, `\topic`, ... |
| 4. `objectives` | `BookObjectives` | Ánh xạ tới `stobjectives`, `apmobjectives`, `ibessential`, `focusonconcepts`, `syllabus`, ... |
| 5. `concept` / `theorem` | `BookConcept`, `BookTheorem` | Ánh xạ tới `KeyPoint`, `\stthm*`, `definition`, `theorem`, `apmkeypoint`, `core`, ... |
| 6. `example` | `BookExample` | Ánh xạ tới `stexample`, `WorkedExample`, `example`, `apmworked`, `ibExample`, `workedexample`, `mcsexample` |
| 7. `exercise` / `problem` | `BookExercise`, `BookProblem` | Ánh xạ tới `stexercises`, `ExerciseSet`, `problem`, `olympproblem`, `exerciseset`, `apmexercise`, `ibQuestions`, `exercise` |
| 8. `solution` / `hint` | `BookSolution`, `BookHint`, `\BookPrintSolutions` | Ánh xạ tới `stsolution`, `ExSolution`, `solution`, `hint`, `proof`, `ibSolution`, `apmsoltext`, `\printallsolutions` |
| 9. `note` / `summary` | `BookNote`, `BookSummary` | Ánh xạ tới `\stmarginnote`, `\CautionBox`, `\marginbox`, `\apmtip`, `\ibMargin`, `\tip`, `\callout`, `ChapterSummary` |
