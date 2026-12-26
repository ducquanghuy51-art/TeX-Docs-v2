# `TeX-Style Library` (`tsbook` v2) — Sổ tay Cốt lõi

- **Lớp tài liệu:** `\documentclass[...]{tsbook}` · **Engine:** `lualatex` bắt buộc.
- **Đổi style / font / màu:** xem [style-catalog.md](style-catalog.md) (chỉ mở khi cần).

<!-- AUTO:BEGIN -->
## 1. Tùy chọn lớp (`\documentclass[...]{tsbook}`)

| Tùy chọn | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `style` | `text` | `plain` | Tên gói giao diện sách |
| `lang` | `vi`, `en` | `vi` | Ngôn ngữ nhãn sư phạm và siêu dữ liệu |
| `paper` | `a4`, `b5`, `17x24`, `letter` | `b5` | Khổ giấy vật lý |
| `mode` | `screen`, `print` | `screen` | Chế độ xuất màn hình hoặc in ấn (bleed và dấu xén giấy) |
| `color` | `color`, `gray`, `dark` | `color` | Chế độ không gian màu |
| `solutions` | `inline`, `chapter-end`, `book-end`, `hide`, `teacher` | `inline` | Điều khiển hiển thị lời giải, gợi ý và biểu điểm |
| `compute` | `linalg`, `prob`, `set`, `seq`, `trig`, `stat`, `graph`, `func`, `geo`, `all` | — | Danh sách gói TeX-Compute cần nạp lười |
| `draft` | `bool` | `false` | Chế độ bản nháp hiện lưới baseline mờ |

## 2. Toàn bộ thành phần `\Book...` (sinh từ `components.toml`)

### Cấu hình & Đầu sách (5)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\BookSetup{...}` | `title`, `subtitle`, `author`, `edition`, `publisher`, `year`, `isbn`, `logo`, `series`, `theme`, `on-error` | — |
| `\BookCover[...]` | `image`, `badge`, `tagline` | — |
| `\BookTitlePage[...]` | `dedication`, `note` | — |
| `\begin{BookFrontMatter}[...]` | — | — |
| `\BookBackCover[...]` | `summary`, `barcode`, `url` | — |

### Phân mục (4)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\BookPart[...]{...}` | `number`, `short`, `lead`, `image`, `label` | đếm `part` |
| `\BookChapter[...]{...}` | `number`, `short`, `lead`, `image`, `quote`, `author`, `label` | đếm `chapter` |
| `\BookSection[...]{...}` | `number`, `short`, `badge`, `time`, `label` | đếm `section` |
| `\BookSubsection[...]{...}` | `number`, `short`, `badge`, `label` | đếm `subsection` |

### Lý thuyết & Phương pháp (8)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\begin{BookObjectives}[...]` | `title`, `columns` | — |
| `\BookItem[...]{...}` | — | — |
| `\begin{BookConcept}[...]` | `title`, `kind`, `label` | kind: `concept/keypoint/notation/law` (mđ `concept`) |
| `\begin{BookTheorem}[...]` | `title`, `kind`, `numbered`, `label` | kind: `definition/theorem/lemma/corollary/proposition/axiom/remark` (mđ `theorem`); đếm `theorem` |
| `\begin{BookProof}[...]` | `title`, `of`, `qed` | — |
| `\begin{BookExample}[...]` | `title`, `level`, `source`, `topic`, `label` | đếm `example` |
| `\begin{BookSolution}[...]` | `title`, `for`, `method`, `columns` | — |
| `\BookNote[...]{...}` | `title`, `kind` | kind: `note/tip/warning/pitfall/history` (mđ `note`) |

### Bài tập & Đề thi (10)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\begin{BookExercise}[...]` | `title`, `kind`, `columns` | kind: `practice/review/challenge/mixed` (mđ `practice`) |
| `\BookChoices[...]{...}` | `columns`, `correct` | — |
| `\BookTrueFalse[...]{...}` | `correct` | — |
| `\BookShortAnswer[...]{...}` | `digits`, `unit` | — |
| `\begin{BookHint}[...]` | `for` | — |
| `\BookAnswer[...]{...}` | `for` | — |
| `\BookScore[...]{...}` | `note` | — |
| `\BookAnswerSheet[...]` | `mcq`, `tf`, `title` | — |
| `\begin{BookSummary}[...]` | `title`, `columns` | — |
| `\BookChecklist[...]` | `title`, `items`, `columns` | — |

### Lề, Hình, Bảng & Cornell (8)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\BookMarginNote[...]{...}` | `offset`, `title` | — |
| `\BookMarginFigure[...]{...}` | `caption`, `alt!`, `offset` | đếm `figure` |
| `\BookFigure[...]{...}` | `caption`, `short`, `width`, `alt!`, `source`, `float`, `label` | đếm `figure` |
| `\begin{BookTable}[...]` | `caption`, `short`, `alt`, `source`, `float`, `label` | đếm `table` |
| `\begin{BookCueLayout}[...]` | `title`, `width` | — |
| `\BookCue[...]{...}` | `badge` | — |
| `\BookFlashcard{...}{...}` | `title`, `tag` | — |
| `\BookWriteSpace[...]` | `lines`, `grid` | — |

### Điều hướng, Tham chiếu & Khác (20)
| Thành phần | Khóa tùy chọn | Ghi chú |
| :--- | :--- | :--- |
| `\begin{BookFormula}[...]` | `title`, `important`, `label` | đếm `formula` |
| `\begin{BookFeature}[...]` | `type!`, `title`, `source`, `image`, `label` | đếm `feature` |
| `\begin{BookStrategy}[...]` | `title`, `kind` | kind: `strategy/explain/check/similar/method` (mđ `strategy`) |
| `\BookStep{...}{...}` | `note`, `tag` | đếm `step` |
| `\begin{BookProblem}[...]` | `title`, `level`, `score`, `source`, `topic`, `answer`, `id`, `label` | đếm `problem` |
| `\BookQuestion[...]{...}` | `level`, `score`, `answer`, `id`, `label` | đếm `question` |
| `\BookSubquestion[...]{...}` | `score`, `answer` | đếm `subquestion` |
| `\begin{BookEssay}[...]` | `lines`, `grid`, `score` | — |
| `\begin{BookExam}[...]` | `title`, `code`, `duration`, `subject`, `grade`, `institution`, `total` | đếm `exam` |
| `\BookExamPart[...]{...}` | `score`, `instruction` | đếm `exampart` |
| `\begin{BookMarkScheme}[...]` | `for`, `total` | — |
| `\BookPrintHints[...]` | `scope`, `columns`, `title` | — |
| `\BookPrintSolutions[...]` | `scope`, `kind`, `columns`, `title` | — |
| `\BookPrintAnswers[...]` | `scope`, `columns`, `title` | — |
| `\BookBeside{...}{...}` | `ratio`, `valign`, `gap` | — |
| `\BookContents[...]` | `title`, `depth` | — |
| `\BookTerm[...]{...}` | `en`, `def`, `index` | — |
| `\BookGlossary[...]` | `title`, `columns` | — |
| `\BookPrintIndex[...]` | `title`, `columns` | — |
| `\BookLink{...}{...}` | `qr`, `label` | — |
<!-- AUTO:END -->

## 3. Mẫu khung 15 dòng chạy ngay
```latex
\documentclass[style=math-coursebook, lang=vi, paper=b5, mode=screen, solutions=inline]{tsbook}
\BookSetup{title={Đại số 10}, author={Nhóm Toán}}
\begin{document}
\BookChapter{Hàm số bậc hai}
\begin{BookObjectives}
  \BookItem Nắm khái niệm đỉnh và trục đối xứng.
\end{BookObjectives}
\begin{BookTheorem}[title={Đỉnh parabol}, kind=theorem]
  Đồ thị $y=ax^2+bx+c$ ($a\neq 0$) có đỉnh $I\bigl(-\frac{b}{2a};-\frac{\Delta}{4a}\bigr)$.
\end{BookTheorem}
\begin{BookExercise}[title={Bài 1 (2 điểm)}]
  Tìm đỉnh của parabol $y=x^2-2x+3$.
  \begin{BookSolution} Đỉnh là $I(1;2)$. \end{BookSolution}
\end{BookExercise}
\end{document}
```

## 4. Cấm & Bẫy hay gặp
- **Không** có `\begin{BookWarning}` / `\begin{BookTip}` → dùng `\BookNote[kind=warning]{...}` hoặc `kind=tip/info/danger`.
- **Không** dùng `style=dots` trong `\BookWriteSpace` → dùng `\BookWriteSpace[lines=4, grid=dots]`.
- **Không** truyền văn bản vào `\BookScore{...}` → chỉ truyền số (`\BookScore{2}`).
- `\BookLink{Nhãn}{https://...}` nhận **2 đối số** bắt buộc (tránh ký tự tiếng Việt trong font mono).
- `\BookChoices` tự chia cột; dùng `\BookItem` bên trong `BookObjectives`, `BookChoices`, `BookChecklist`.
- **Không** tự nạp `hyperref`, `bookmark`, `geometry`, `fontspec` — `tsbook` đã quản lý toàn bộ.
- **Không** tự sửa `TeX Editor/builtin_packages/ts*`; nguồn gốc nằm ở `TeX Packages/TeX-Style Library/`.
