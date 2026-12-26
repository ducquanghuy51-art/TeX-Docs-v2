# Báo cáo Kiểm định Nền `TeX-Compute Library` (Giai đoạn A · `plan-014`)

> **Phạm vi:** CHỈ kiểm định `TeX-Compute Library` (`core` + 10 gói), **không** dùng `tsbook`/`TeX-Style Library`, **không** sửa mã nguồn trong `TeX Packages/`, **không** biên dịch TeX cục bộ. Mọi kịch bản đều là ca phức tạp (phân số âm/lớn, tam giác tù/lõm, đồ thị không liên thông/bẫy trọng số, phương trình lượng giác vô nghiệm/tan/âm, phân phối rời rạc đa dạng) trên `\documentclass[10pt]{article}` (A4 ngang, `pdflatex`).

## 1. Thông tin chạy CI & Artifact

- **Nhánh:** `feat/compute-audit-phase-a` (chưa merge vào `main`)
- **Commit kiểm định:** `a9ec6e9` (sau khi sửa lỗi harness trace/escaping ở `audit-common.tex` và tách demo theme khỏi 43 lệnh vẽ chính thức)
- **Workflow:** `.github/workflows/tc-audit.yml` — [`TeX-Compute Full Audit` · Run `51932077033`](https://github.com/ducquanghuy51-art/TeX-Docs-v2/actions/runs/51932077033)
  - Job `coverage`: **PASS** (6s) — `230/230` lệnh/môi trường (`commands=220, envs=10`), `43/43` triplet lệnh vẽ, `5/5` unit test `scripts/test_audit_compute.py`.
  - Job `audit`: **PASS** (52s) — biên dịch đủ **11/11 tệp PDF**, xuất **37 ảnh PNG** (130 DPI), `AUDIT-REPORT.md` và `audit-results.json`.
- **Artifact:** **`compute-full-audit`** (nằm ở cuối trang run `51932077033` trên tab GitHub Actions, lưu 14 ngày).
- **Lịch sử các lượt chạy trước đó:**
  - Run `51930794000` (commit `7af13a5`): lỗi `bash -e` dừng ngay khi `pdflatex` đầu tiên trả exit `1` → đã sửa bằng `set +e` (`7f9333d`).
  - Run `51931029964` (commit `7f9333d`): 8/11 PDF do 2 lỗi trong harness `audit-common.tex` (`\ExplSyntaxOn` trong `\newcommand` và raw `#3` có `^`) → đã sửa (`a9ec6e9`).

---

## 2. Bản đồ Đỏ/Xanh tổng hợp (11 tệp · 230/230 lệnh)

- **`AUDIT-CHECK`:** `172` kiểm tra — **152 PASS**, **14 EMPTY**, **6 MISMATCH** (trong đó 1 `MISMATCH` là định dạng kỳ vọng `CONTAINS:14693` so với phân số chính xác đúng `229582512/15625`, và 1 `MISMATCH` do `linear={3,-2}` ghi đè trực tiếp `RV.mean`).
- **Anti-Stub Draw Audit (43/43 lệnh vẽ chính thức):**
  - Theo phân loại tự động từ log: `14 DATA_DRIVEN` · `0 PARTIAL_STUB` · `29 HARDCODED_STUB` · `0 NO_DRAW_OUTPUT`.
  - **Hiệu chỉnh trung thực sau khi đối chiếu mã nguồn & ảnh PNG:**
    - **13/43 `DATA_DRIVEN` thật** (`fastlinalg` 3/3, `fastprob` 8/8, `fastsample` 1/1, `fasttrig/Angle` 1/3).
    - **1/43 `PARTIAL_STUB`** (`\TrigDrawWave` — bị script xếp nhầm thành `DATA_DRIVEN` vì 2/3 đầu vào `wv1`/`wv2` lỗi parse nên xuất `0` primitive trong khi `wv3` xuất `4` primitive; mã nguồn chỉ đọc `amplitude` để chỉnh khung dọc rồi vẫn vẽ `sin(x)` cố định!).
    - **29/43 `HARDCODED_STUB`** (`fastfunc` 4/4, `fastgeo` 8/8, `fastgraph` 4/4, `fastseq` 4/4, `fastset` 4/4, `faststat` 4/4, `fasttrig/Triangle` 1/3).
- **Trục tọa độ (`axes`):** Trace báo `29/43` lệnh vẽ có `draw axes axis xy`, nhưng **kiểm tra trực quan PNG xác nhận 0/43 hình thực sự hiển thị trục tọa độ hay vạch chia!** (Chi tiết ở P0-1.)
- **Demo Theme & Override (`00-core-and-themes`):** 11/11 ô demo render đầy đủ (3 theme `audit-*`, `audit-child`, `mode=bw`, `TCStyle`+`TCSetRenderer`, 5 theme sẵn có).
- **Kiểm tra `Clear` (`unknown-id`):** Đạt **12/12** lượt trên 11 tệp (sau `Clear`, lệnh `Show` đều phát cảnh báo `Không có đối tượng`).

| Tệp | Exit | Trang | PNG | CHECK (P/E/M) | DRAW (DD/PS/HS/NO)* | Lỗi TeX | Lỗi/Cảnh báo `tccore` | `Show` (cmd/obj) | `Clear` hit | Đánh giá nhanh |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `00-core-and-themes` | 0 | 3 | 3 | 8/0/0 | — (11 demo) | 0 | 0/0 | 1/3 | 2 | Xanh API; thiếu trục `axes`, nhãn tối trên nền tối |
| `01-fastfunc` | 1 | 3 | 3 | 11/5/3 | 0/0/4/0 | 2 | 2/4 | 0/2 | 1 | **Đỏ nặng**: `Function.value` sai, 4/4 vẽ stub |
| `02-fastgeo` | 1 | 6 | 6 | 10/2/1 | 0/0/8/0 | 2 | 2/1 | 0/2 | 1 | **Đỏ nặng**: `is-convex`/`orthocenter` sai, 8/8 vẽ stub |
| `03-fastgraph` | 1 | 3 | 3 | 12/2/0 | 0/0/4/0 | 2 | 2/1 | 0/2 | 1 | **Đỏ**: `prufer`/`colors` rỗng, 4/4 vẽ stub |
| `04-fastlinalg` | 0 | 3 | 3 | 29/0/0 | 3/0/0/0 | 0 | 0/0 | 0/2 | 1 | **Tốt nhất**: 29/29 tính đúng, 3/3 vẽ thật (nhưng thiếu trục & lỗi tương phản theme tối) |
| `05-fastprob` | 0 | 6 | 6 | 25/0/1 | 8/0/0/0 | 0 | 0/0 | 0/2 | 1 | **Khá tốt**: 8/8 vẽ thật (lỗi bố cục cây/Venn/nền tối, `linear` ghi đè `RV.mean`) |
| `06-fastseq` | 0 | 3 | 3 | 12/0/1 | 0/0/4/0 | 0 | 0/0 | 0/2 | 1 | Tính đúng (`229582512/15625` đúng = `14693.280768`), nhưng 4/4 vẽ stub |
| `07-fastset` | 0 | 3 | 3 | 15/0/0 | 0/0/4/0 | 0 | 0/0 | 0/2 | 1 | 15/15 tính đúng, nhưng 4/4 vẽ stub (`Finite Set` cứng!) |
| `08-faststat` | 0 | 3 | 3 | 11/1/0 | 0/0/4/0 | 0 | 0/0 | 0/2 | 1 | `row-totals` rỗng, 4/4 vẽ stub |
| `09-fasttrig` | 1 | 3 | 3 | 14/4/0 | 1/1/1/0 | 8 | 8/6 | 0/2 | 1 | **Đỏ**: parser `Angle`/`Equation`/`Wave` cứng, rò chữ `6 4` ra PDF, `Wave` stub một phần, `Triangle` stub cứng |
| `10-fastsample` | 0 | 1 | 1 | 5/0/0 | 1/0/0/0 | 0 | 0/0 | 0/2 | 1 | 5/5 tính đúng, vẽ thật nhưng chỉ có 2 chấm lơ lửng không trục |

\* Cột `DRAW` đã hiệu chỉnh trung thực `\TrigDrawWave` từ `DATA_DRIVEN` (nhiễu do 2/3 lỗi parse) về `PARTIAL_STUB`.

---

## 3. Bảng Anti-Stub chi tiết (43/43 lệnh vẽ chính thức)

| Gói | Lệnh vẽ | Trạng thái thực | Geom khác nhau | Begin khác nhau | Primitive (A/B/C) | Trace `axes` | Thực tế trên PNG |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `fastfunc` | `\CalcDrawFunction` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cả 3 hàm đều vẽ cùng 1 parabol $y=x^2$, không trục |
| `fastfunc` | `\CalcDrawCalculus` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cả `deriv`, `area`, `limit` đều vẽ parabol $y=x^2$ + điểm `P` |
| `fastfunc` | `\CalcDrawCurve` | **HARDCODED_STUB** | 1/3 | 1/3 | 2/2/2 | Y (không vẽ!) | Giống hệt nhau giữa elip/hypebol/tham số |
| `fastfunc` | `\CalcDrawODE` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Giống hệt nhau giữa 3 PTVP |
| `fastgeo` | `\GeoDrawPoint` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawLine` | **HARDCODED_STUB** | 1/3 | 1/3 | 4/4/4 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawCircle` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cả 3 bán kính/tâm đều vẽ 1 đường tròn tâm `O` giống hệt |
| `fastgeo` | `\GeoDrawTriangle` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawPolygon` | **HARDCODED_STUB** | 1/3 | 1/3 | 2/2/2 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawConic` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawTransform` | **HARDCODED_STUB** | 1/3 | 1/3 | 4/4/4 | Y (không vẽ!) | Cố định |
| `fastgeo` | `\GeoDrawSolid` | **HARDCODED_STUB** | 1/3 | 1/3 | 6/6/6 | N | Cố định |
| `fastgraph` | `\GraphDrawGraph` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | N | Cả 3 đồ thị (6 đỉnh, 2 cụm, có hướng) đều vẽ tam giác `A-B-C` |
| `fastgraph` | `\GraphDrawPath` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | N | Cả 3 đều vẽ `A-B-C` thẳng; A/B chữ đen trên ô đen (mù chữ!) |
| `fastgraph` | `\GraphDrawTree` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | N | Cố định |
| `fastgraph` | `\GraphDrawLattice` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | N | Cố định |
| `fastlinalg` | `\LPDrawSystem` | **DATA_DRIVEN** | 3/3 | 2/3 | 5/8/5 | Y (không vẽ!) | Đúng đường/giao điểm (kể cả tham số `m`); thiếu trục, chữ đè đường, tối ở C |
| `fastlinalg` | `\LPDrawRegion` | **DATA_DRIVEN** | 3/3 | 3/3 | 18/10/12 | Y (không vẽ!) | Đúng miền ngũ giác/tứ giác/không bị chặn; nhãn đỉnh `A..E` trắng đọc tốt ở C |
| `fastlinalg` | `\LPDrawObjective` | **DATA_DRIVEN** | 3/3 | 2/3 | 7/7/7 | Y (không vẽ!) | Đúng điểm `max`/`min` & đường mức; nhãn `max`/`min` đè cạnh ở B, `min` tối & `max` tràn mép ở C |
| `fastprob` | `\ProbDrawNewton` | **DATA_DRIVEN** | 3/3 | 3/3 | 13/15/11 | Y (không vẽ!) | Đẹp ở A/B (cột âm/dương rõ); ở C cột tô tối trùng nền `#18222D` |
| `fastprob` | `\ProbDrawClassical` | **DATA_DRIVEN** | 3/3 | 1/3 | 6/6/6 | N | Tỷ lệ `A` / $\bar{A}$ đúng; C hơi tối |
| `fastprob` | `\ProbDrawUrn` | **DATA_DRIVEN** | 3/3 | 1/3 | 7/7/7 | N | Phân biệt có/không hoàn lại/thứ tự; chú thích `r=3 (...)` sát/cắt mép dưới ở C |
| `fastprob` | `\ProbDrawIncExc` | **DATA_DRIVEN** | 3/3 | 1/3 | 16/10/16 | N | Đúng Venn 2/3 tập (nền C vàng nổi bật, dễ đọc); nhãn `C` đè lên cạnh dưới hộp |
| `fastprob` | `\ProbDrawEvents` | **DATA_DRIVEN** | 3/3 | 1/3 | 15/9/9 | N | Đúng vùng xác suất 2/3 biến cố; nhãn `C` đè cạnh hộp, phân số hơi chật |
| `fastprob` | `\ProbDrawTree` | **DATA_DRIVEN** | 3/3 | 2/3 | 28/19/28 | N | Đúng cấu trúc Bayes/toàn phần; nhãn xác suất đè đường nhánh; ở C chữ trong nút tròn đen-trên-đen (mất hẳn!) |
| `fastprob` | `\ProbDrawDistribution` | **DATA_DRIVEN** | 3/3 | 2/3 | 25/15/25 | Y (không vẽ!) | Đúng cột + đường CDF; thiếu trục Y, nhãn `0..10 X` bị cắt ngoài nền tối ở C (trắng-trên-trắng!) |
| `fastprob` | `\ProbDrawRV` | **DATA_DRIVEN** | 3/3 | 3/3 | 18/18/18 | Y (không vẽ!) | A bị bẹt vì miền `-11..16` (sau `linear={3,-2}`); B cột đè đường bậc thang; C nhãn `-5 0 2 4 Z` bị cắt trắng-trên-trắng |
| `fastsample` | `\SampleDrawPair` | **DATA_DRIVEN** | 3/3 | 3/3 | 3/3/3 | Y (không vẽ!) | Do mất trục `axes`, chỉ còn 2 chấm `a`, `b` lơ lửng trên nền trống; chữ tối ở C |
| `fastseq` | `\SeqDrawProgression` | **HARDCODED_STUB** | 1/3 | 1/3 | 10/10/10 | Y (không vẽ!) | Cả CSC giảm, CSN đan dấu, CSN tăng đều vẽ 5 cột tăng `a_1..a_5` giống hệt |
| `fastseq` | `\SeqDrawFormula` | **HARDCODED_STUB** | 1/3 | 1/3 | 8/8/8 | Y (không vẽ!) | Cả `1/n`, `2n²-n`, `(-1)^n/n` đều vẽ đường chéo thẳng `u_1..u_5` |
| `fastseq` | `\SeqDrawSum` | **HARDCODED_STUB** | 1/3 | 1/3 | 9/9/9 | Y (không vẽ!) | Cố định |
| `fastseq` | `\SeqDrawFinance` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | Y (không vẽ!) | Cố định |
| `fastset` | `\SetDrawFinite` | **HARDCODED_STUB** | 1/3 | 1/3 | 2/2/2 | N | Chỉ vẽ hộp chữ `"Finite Set"` giống hệt cho cả 3 phép toán |
| `fastset` | `\SetDrawRealSet` | **HARDCODED_STUB** | 1/3 | 1/3 | 4/4/4 | Y (không vẽ!) | Cả nửa mở, rỗng, vô cực đều vẽ đoạn thẳng `[a, b]` giống hệt |
| `fastset` | `\SetDrawVenn` | **HARDCODED_STUB** | 1/3 | 1/3 | 6/6/6 | N | Cố định |
| `fastset` | `\SetDrawKarnaugh` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | N | Cố định |
| `faststat` | `\StatDrawDataset` | **HARDCODED_STUB** | 1/3 | 1/3 | 6/6/6 | Y (không vẽ!) | Chỉ vẽ 5 chấm đen cách đều không trục, không nhãn |
| `faststat` | `\StatDrawGrouped` | **HARDCODED_STUB** | 1/3 | 1/3 | 3/3/3 | Y (không vẽ!) | Cả 5 lớp/3 lớp/4 lớp đều vẽ 2 cột cố định |
| `faststat` | `\StatDrawContingency` | **HARDCODED_STUB** | 1/3 | 1/3 | 6/6/6 | Y (không vẽ!) | Cố định |
| `faststat` | `\StatDrawRV` | **HARDCODED_STUB** | 1/3 | 1/3 | 5/5/5 | Y (không vẽ!) | Cố định |
| `fasttrig` | `\TrigDrawAngle` | **DATA_DRIVEN** | 3/3 | 1/3 | 5/5/5 | Y (không vẽ!) | Đúng góc Q3/Q1/Q2; riêng `420°` vẽ vòng tròn khép kín 360° thay vì vòng xoắn $360^\circ+60^\circ$; thiếu trục, chữ `P` tối ở C |
| `fasttrig` | `\TrigDrawWave` | **PARTIAL_STUB** | 2/3* | 2/3* | 0/0/4 | N/N/Y | A/B **trống trơn** (do parser lỗi); C vẽ **`sin(x)` cố định** dù đầu vào là `0.5*sin(3x)`, chữ `A` trắng-trên-trắng |
| `fasttrig` | `\TrigDrawTriangle` | **HARDCODED_STUB** | 1/3 | 1/3 | 4/4/4 | N | Cả tam giác tù/vuông/nhọn đều vẽ 1 tam giác vuông `ABC` giống hệt |

---

## 4. Danh sách lỗi P0 / P1 / P2 (trung thực, có dẫn chứng mã nguồn & log)

### P0 — Lỗi nghiêm trọng phá vỡ tính đúng đắn cốt lõi

1. **P0-1 · `\tc_draw_axes:n` im lặng không vẽ BẤT KỲ trục tọa độ hay vạch chia nào trên toàn thư viện (nhưng vẫn ghi trace `axes axis xy`!)**
   - **Vị trí:** `TeX Packages/TeX-Compute Library/core/src/tccore-draw.dtx` dòng 371–383.
   - **Nguyên nhân:** Dòng 374 chuyển đối số bằng `\tl_to_str:n {#1}` (catcode 12), sau đó dòng 377/379 lại kiểm tra `\tl_if_in:NnT \l_@@_draw_arg_tl { x }` và `{ y }` (catcode 11) → **luôn sai**. Tuy nhiên dòng 382 vẫn ghi `\@@_draw_trace:nnn { axes } { axis } { \l_@@_draw_arg_tl }` vô điều kiện, đánh lừa cả kiểm tra log tự động (`29/43` báo có `axes` nhưng ảnh PNG thực tế là `0/43`).
   - **Bằng chứng PNG:** `00-core-and-themes/page-2.png`, `04-fastlinalg/page-2.png`, `04-fastlinalg/page-3.png`, `05-fastprob/page-6.png`, `09-fasttrig/page-2.png`, `10-fastsample/page-1.png`.

2. **P0-2 · `Function.value` tính sai hoàn toàn (ghi đè bởi vòng quét nghiệm `[-5, 5]`)**
   - **Vị trí:** `TeX Packages/TeX-Compute Library/FuncCompute/src/fastfunc-function.dtx` dòng 148–173 (`\fastfunc_function_solve:` gọi `\@@_fn_scan:` sau khi đã tính `\l_@@_fn_val_tl`, mà `\@@_fn_eval:Nn` bên trong ghi đè `\l_@@_fn_val_tl`!).
   - **Bằng chứng log (`01-fastfunc`):**
     - `x^3 - 3x^2 - x + 3` tại `param=2`: `GOT=48` (= $f(5)$!), `EXPECT=-3`.
     - `-2(x+1)^2 + 5` tại `param=-1`: `GOT=-67` (= $f(5)$!), `EXPECT=5`.

3. **P0-3 · 29/43 lệnh vẽ là stub cứng (`HARDCODED_STUB`) và 1/43 là stub một phần (`PARTIAL_STUB`)**
   - Bỏ qua hoàn toàn dữ liệu đối tượng: `FuncCompute` (4/4), `GeoCompute` (8/8), `GraphCompute` (4/4), `SeqCompute` (4/4), `SetCompute` (4/4), `StatCompute` (4/4), `TrigCompute/Triangle` (1/3), cộng `TrigCompute/Wave` (1/3 chỉ dùng `amplitude` để đặt khung Y, vẫn vẽ `sin(x)` cố định — `TrigCompute/drivers/fasttrig-draw-wave.dtx`).

### P1 — Lỗi tính toán sai, hợp đồng API lệch `package.toml` & xử lý lỗi kém

4. **P1-1 · `Curve.conic-type` nhận diện sai elip dịch tâm thành `line`**
   - **Vị trí:** `FuncCompute/src/fastfunc-curve.dtx` dòng 52–67 (regex chỉ tìm `x\^2` và `y\^2`, không hiểu `(x-1)^2`, `(y+2)^2`).
   - **Bằng chứng:** `(x-1)^2/9 + (y+2)^2/4 = 1` trả `GOT=line`, `EXPECT=ellipse`.

5. **P1-2 · `Polygon.is-convex` hardcode `true`, `Triangle.orthocenter`/`circumcenter`/`incenter` hardcode `(0,0)`**
   - **Vị trí:** `GeoCompute/src/fastgeo-polygon.dtx` (gán cứng `true`), `GeoCompute/src/fastgeo-triangle.dtx:107-109` (gán cứng `(0,0)`).
   - **Bằng chứng (`02-fastgeo`):** Tứ giác lõm `{(0,0), (4,0), (1,1), (0,4)}` trả `is-convex = true`; tam giác tù `{(-2,0), (4,0), (0,1.5)}` trả `orthocenter = (0,0)` (đúng phải là `(0, 16/3)`).

6. **P1-3 · Khóa đầu vào khai báo trong `package.toml` nhưng chưa cài đặt / bị bỏ qua**
   - `GeoSolveLine`: `eq={3x - 2y + 6 = 0}` bị bỏ qua → `Line.slope` rỗng (`02-fastgeo`).
   - `GraphSolveTree`: `prufer={1, 2, 1, 3}` không được cài → `Tree.edges` rỗng (`03-fastgraph`).
   - `CalcSolveCalculus`: `package.toml` ghi tiếp tuyến/Taylor/`order`/`line`/`points`/`inflections`, nhưng `fastfunc-calculus.dtx:133` chỉ hỗ trợ `deriv|area|limit` → `op=taylor` lỗi (`01-fastfunc`).

7. **P1-4 · Các trường output rỗng (`empty_puts`) đã xác nhận live trên CI**
   - `01-fastfunc`: `Function.asymptotes`, `Function.inverse`, `Calculus.line`, `Calculus.expr` (taylor), `Curve.path`.
   - `02-fastgeo`: `Triangle.angles`.
   - `03-fastgraph`: `Tree.colors`.
   - `08-faststat`: `Contingency.row-totals`.

8. **P1-5 · Parser `fasttrig` quá cứng nhắc + rò chữ lạ `6 4` ra PDF**
   - `TrigCompute/src/fasttrig-angle.dtx`: không nhận dấu `*` (`-5*pi/6` lỗi dù `-5pi/6` chạy được).
   - `TrigCompute/src/fasttrig-equation.dtx`: chỉ nhận `(sin|cos|tan)(x)=c`, không nhận phương trình tuyến tính `2*sin(x)-1=0`.
   - `TrigCompute/src/fasttrig-wave.dtx:45-50`: regex chỉ nhận hệ số thập phân thuần `\d+(\.\d+)?`, từ chối cả `3*sin(2*x - pi/3)` và `-1.5*cos(x/2)` (gây trắng trơn hình A/B trong `09-fasttrig/page-2.png`!).
   - Rò chuỗi lạ **`6 4`** ngay trên đầu trang `09-fasttrig/page-1.png` (sau `\AuditHeader`, trước bảng kiểm tra).

9. **P1-6 · `<P>Val` gây hard TeX error (`! Use of \??? doesn't match its definition.`) dù đã đặt `on-error=warning`**
   - Xảy ra ở `01-fastfunc` (`ca4.expr`), `02-fastgeo` (`ln3_eq.slope`), `03-fastgraph` (`t_prufer.edges`), `09-fasttrig` (`ag_star.quadrant`, `eq_lin.status`, `wv1.amplitude`, `wv2.amplitude`). Khi đối tượng lỗi/thiếu trường, `<P>Val` không rơi về rỗng an toàn mà làm TeX dừng với lỗi `!`.

10. **P1-7 · `ProbSolveRV` với `linear={3,-2}` ghi đè trực tiếp trường `mean` (và miền `dist`)**
    - Trên `rv1`, `E[X] = 31/20 = 1.55`, nhưng do `\@@_rv_linear_apply:` (`ProbCompute/src/fastprob-rv.dtx:263`) sửa trực tiếp `\l_@@_rv_x_prop`, `rv1.mean` trở thành `53/20 = 2.65` (= $3 E[X] - 2$) và biểu đồ `ProbDrawRV` vẽ miền `-11..16` thay vì `-3..6`. Nên tách rõ `linear-mean`/`linear-variance` hoặc ghi rõ hợp đồng API.

### P2 — Vấn đề hiển thị, tương phản nền tối & thẩm mỹ trên PNG

11. **P2-1 · Nhãn điểm/nút bị đen-trên-đen trên nền tối (cả theme `audit-chalkboard` lẫn theme sẵn có `chalkboard-edu`!)**
    - `tctheme-default.dtx:55` không gán `text=tcInk` cho vai trò `label`; nhiều driver vẽ nhãn bằng vai trò không kế thừa `text` → `(1,-2)`, `(-2.32,2.79)`, `min`, `P`, `a/b`, và toàn bộ chữ trong nút tròn của `ProbDrawTree` C biến mất trên nền tối (`00-core-and-themes/page-2.png`, `page-3.png`, `04-fastlinalg/page-2.png`, `05-fastprob/page-5.png`, `09-fasttrig/page-2.png`, `10-fastsample/page-1.png`). Tương tự `GraphDrawPath` A/B chữ đen trên ô đen.
    - (Lưu ý trung thực: một phần độ tương phản cột ở `ProbDrawNewton` C do token `color.highlight=#334155` trong `audit-chalkboard` của bộ kiểm định chọn hơi tối so với nền `#18222D`.)

12. **P2-2 · Cắt/tràn nền canvas & chồng đè nhãn ở các gói vẽ thật**
    - `05-fastprob/page-6.png` (`ProbDrawDistribution` C, `ProbDrawRV` C): nhãn trục X (`0..10 X`, `-5 0 2 4 Z`) bị vẽ **ngoài** nền tối, trở thành chữ trắng-trên-trắng.
    - `05-fastprob/page-3.png` (`ProbDrawUrn` C): dòng `r=3 (red:4, blue:3, green:2)` sát/đè mép dưới canvas.
    - `05-fastprob/page-4.png` (`ProbDrawIncExc`, `ProbDrawEvents`): chữ `C` đè lên cạnh dưới hộp bao `U=100`; phân số vùng trong hơi chật.
    - `05-fastprob/page-5.png` (`ProbDrawTree`): nhãn xác suất (`1/50`, `3/10`, `2/5`, `1/5`, ...) đè xuyên qua đường nhánh.
    - `04-fastlinalg/page-2.png`, `page-3.png`: nhãn giao điểm `(1,-2)` và `max`/`min` đè cạnh đường thẳng; `max` ở `LPDrawObjective` C nằm ngoài mép canvas tối.
    - `09-fasttrig/page-2.png` (`TrigDrawAngle` B): `420°` vẽ vòng tròn khép kín 360° nên không phân biệt được với `60°` hay `360°`.

13. **P2-3 · In số thập phân xấp xỉ thành phân số xấu ở chế độ mặc định**
    - Ví dụ `02-fastgeo/page-1.png`: `Line.slope` in $\frac{666667}{1000000}$, `Circle.area` in $\frac{14137167}{500000}$, `Solid.volume` in $\frac{65449847}{1000000}$; `09-fasttrig/page-1.png`: `Triangle.area` in $\frac{4090767}{500000}$.

14. **P2-4 · Định dạng `EXPECT` trong `06-fastseq.tex`**
    - `Finance.future-value` (lãi kép `10000, 8/100, 5`) trả đúng tuyệt đối `229582512/15625` (= `14693.280768`). Cần cập nhật `EXPECT` ở bộ test (không phải lỗi gói).

---

## 5. Đề xuất thứ tự ưu tiên cho Giai đoạn B

1. **Ưu tiên 1 (Sửa nhanh tác động toàn thư viện):**
   - Sửa `\tc_draw_axes:n` (P0-1) + chỉ ghi trace khi trục thực sự được vẽ.
   - Sửa `fastfunc-function.dtx` không ghi đè `\l_@@_fn_val_tl` (P0-2).
   - Sửa màu chữ `label`/node/canvas padding ở `tccore` & các driver `fastlinalg`, `fastprob`, `fasttrig` (P2-1, P2-2).
   - Sửa `<P>Val` tôn trọng `on-error=warning` (P1-6) và dò bỏ chuỗi rò `6 4` ở `fasttrig` (P1-5).
2. **Ưu tiên 2 (Sửa sai toán học & parser):**
   - `Curve.conic-type` (P1-1), `Polygon.is-convex` & `Triangle.orthocenter/circumcenter/incenter` (P1-2), parser `fasttrig` `Angle`/`Equation`/`Wave` (P1-5), làm rõ `RV.linear` (P1-7), format số thực mặc định (P2-3).
3. **Ưu tiên 3 (Thay thế 29 stub cứng + 1 stub một phần bằng driver vẽ dữ liệu thật):**
   - Đợt 3a: `fastfunc` (4) + `fasttrig/Wave, Triangle` (2).
   - Đợt 3b: `fastgeo` (8) + `fastgraph` (4).
   - Đợt 3c: `fastseq` (4) + `fastset` (4) + `faststat` (4).
   - Mỗi đợt chạy lại `tc-audit.yml` trên nhánh làm việc để xác nhận chuyển từ `HARDCODED_STUB` sang `DATA_DRIVEN` và kiểm tra trực quan PNG.
4. **Ưu tiên 4 (Bổ sung các khóa/trường API còn trống — P1-3, P1-4):**
   - Cài đặt hoặc đồng bộ lại `package.toml` cho `eq=`, `prufer=`, `op=taylor`, `asymptotes`, `inverse`, `path`, `angles`, `colors`, `row-totals`.
