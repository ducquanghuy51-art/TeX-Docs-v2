# Biên bản duyệt mắt hình vectơ ở 400% (plan-004 Task 1.4)

- **Ngày:** 2026-11-27 · **Bản kiểm:** `src/` hiện hành (còn plan-003) · XeLaTeX, render 288 dpi, mỗi hình một trang.
- **Tiêu chí:** (1) đủ nhãn, nhãn gắn đúng đối tượng; (2) nhãn không bị nét cắt; (3) mỗi vectơ thấy trọn gốc–ngọn; (4) số đo/góc đúng hình học; (5) chi tiết không đè, không thò ra ngoài.
- **Giới hạn:** soi trên màn hình, chưa in; một người soi (chính tác tử đã dựng hình). Hình sẽ đổi nét nhẹ sau khi hoàn tác plan-003: **phải soi lại** ở QG-7.

| Hình | Kết quả | Ghi nhận | Mã |
|---|---|---|---|
| 1.2 | KHÔNG ĐẠT | Đầu cung xoáy cắt ngang thân vectơ trọng lực | BUG-57 (nhãn thiếu: BUG-40) |
| 1.8 | KHÔNG ĐẠT | Vạch chia thò ra ngoài khối trụ bên trái và chạm bàn tay; hai đường chấm bi không nối với số đo nào | BUG-57, BUG-20 |
| 1.12 | KHÔNG ĐẠT | (b): B vẽ đè lên A | BUG-19 |
| 1.13 | KHÔNG ĐẠT | (a) nhãn B và C dễ gán nhầm; (b) **thiếu nhãn B**; (c) **thiếu nhãn C**, nhãn R đặt xa vectơ R và sát vectơ C | BUG-53 |
| 1.14 | KHÔNG ĐẠT | Phương pháp 1: −B đè nửa A ở cả hai hàng | BUG-19 |
| 1.33 | KHÔNG ĐẠT | Chữ W, E chạm vòng la bàn; la bàn đè khối nhà; nhãn START đè đường; tuyến có mũi tên giữa chừng | BUG-57 |
| 1.34 | KHÔNG ĐẠT | **Sai hình học:** cung vẽ từ 90° đến 120° (30°) nhưng ghi `120°` (`fig_1_34.tikz`) | BUG-54 |
| 1.35 | ĐẠT | – | – |
| 1.36 | ĐẠT | – | – |
| 1.37 | ĐẠT | – | – |
| 1.38 | ĐẠT | – | – |
| S1 hình bình hành | ĐẠT | – | – |
| S2 thành phần | KHÔNG ĐẠT | Nhãn A nằm trên thân vectơ A; ngoặc R_x chạy sát đè vùng nhãn A_x | BUG-56 |
| S3 vectơ đơn vị | KHÔNG ĐẠT | Nhãn A bị nét cắt; vectơ đơn vị vẽ đè lên thành phần cùng màu nên không tách được | BUG-56 |
| S4 tích vô hướng | KHÔNG ĐẠT | **Nhãn A đặt cạnh đầu mút B** (chồng dưới nhãn B), cách xa vectơ A | BUG-55 |
| S5 tích có hướng | KHÔNG ĐẠT | Nhãn B bị vectơ A×B gạch xuyên | BUG-56 |

**Tổng: 5 đạt / 11 không đạt.**

---

## Lần soi thứ hai — QG-7 (plan-004 Phase 7), 2026-11-27

- **Bản kiểm:** `src/` sau Phase 7 · XeLaTeX · mỗi hình một trang (`tests/edge/e45_figures.tex`), render 288 dpi (400%). Cùng năm tiêu chí ở trên.
- **Giới hạn:** soi trên màn hình, chưa in; người soi vẫn là tác tử đã dựng hình. Chưa phải duyệt độc lập.
- **Đo tự động** (`e45`): nhãn không bị nét cắt hoặc đầu mũi tên chạm; hai nhãn không chồng nhau; hai vectơ không nằm đè trên cùng một đường; góc ghi bằng góc quét của cung; nhãn ≥ 7pt (chỉ số ≥ 6pt); bề rộng không vượt cột. **Không đo được:** nét cắt nét, và nhãn gắn đúng vectơ hay không (hai việc này chỉ soi bằng mắt).

| Hình | Kết quả | Đã sửa |
|---|---|---|
| 1.2 | ĐẠT | Đủ 4 nhóm nhãn, đường gióng, nhãn (b) mới; cung Spin ở khoảng trống giữa hai vectơ |
| 1.8 | ĐẠT | Vạch chia nằm trong thước; thêm đoạn chú thích xanh, 2 đường gióng thẳng, 2 mũi chấm bi xuất phát từ từng số đo |
| 1.12 | ĐẠT | (b): B ở hàng riêng, nối bằng đường nét đứt |
| 1.13 | ĐẠT | Đủ nhãn từng ô. Lần soi đầu của phase còn bắt được nhãn B ở (c) đọc nhầm thành của R và nhãn D sát A; đã dời |
| 1.14 | ĐẠT | Thêm hàng hình `A − B = A + (−B)`; −B ở hàng riêng; 3 dòng chú thích mỗi phương pháp |
| 1.33 | ĐẠT | La bàn nhỏ ở chỗ trống, chữ sans; START rời đường; tuyến một mũi tên; dời khối nhà khỏi tuyến |
| 1.34 | ĐẠT | Cung 120° quét đúng 120° từ trục +x |
| 1.35–1.38 | ĐẠT | Chỉ bỏ khoảng trắng thừa làm hình rộng quá cột |
| S1 | ĐẠT | – |
| S2 | ĐẠT | Nhãn A rời thân; ngoặc R_x hạ xuống; **thêm nhãn R** (lần soi trước bỏ sót) |
| S3 | ĐẠT | Vectơ đơn vị vẽ cạnh trục, không đè thành phần |
| S4 | ĐẠT | Nhãn A nằm cạnh vectơ A |
| S5 | ĐẠT | Nhãn B rời vectơ A×B |

**Tổng: 16 đạt / 0 không đạt.**
