# Theo dõi chất lượng thị giác Pearson CP1

Mốc đầu: **A4 — 05/11/2026**, trước thiết kế lại. Giai đoạn A đã hoàn thành. Hướng dẫn nguồn thử: [A3-NOTES.md](A3-NOTES.md).

### Tiến độ sau mốc

**C4 — 07/11/2026:** bốn vai trò chú thích có hình thức riêng, thêm callouts.tex 3 trang với 10 mốc kiểm chứng và các cách đặt. Hồi quy C1/C3 đạt; mẫu chính 11 trang. [Báo cáo C4](../../validation/C4-2026-11-07/README.md). Không tràn mới; các cảnh báo nền và S06 giữ nguyên, S04 vẫn mở.

**C3 — 05/11/2026:** làm nhẹ KeyPoint/Links, thêm knowledge.tex 4 trang để thử cách đặt và KeyPoint dài 32 mục. Bộ thử giữ 11/20/1/6/1 trang, thêm knowledge 4 trang; mẫu chính 11 trang. [Bằng chứng C3](../../validation/C3-2026-11-05/README.md). Không phát sinh cảnh báo tràn mới; S06 của bộ C1 vẫn được ghi riêng.

**C2 — 05/11/2026:** ba vai trò nhãn đã áp dụng, thêm labels.tex một trang để xem màu/xám, tên lệnh cũ và màu tùy chọn. Bộ thử 11/20/1/6/1 trang; mẫu chính 11 trang. [Bằng chứng C2](../../validation/C2-2026-11-05/README.md). Giữ các cảnh báo đã biết, gồm S06 ở mục lục bộ C1.

**C1 — 05/11/2026:** đóng Q01 trên P06 và bộ thử mới section-headings.tex: tên mục nhiều dòng căn cùng trục, kể cả ngắt chủ động; ô số giữ cùng tên và đoạn đầu. [Bằng chứng](../../validation/C1-2026-11-05/README.md). S06 mới: ô số mục lục mặc định hẹp với nhãn 12.10; bốn cảnh báo tràn nhỏ trong mục lục của bộ thử mới được ghi riêng, chưa xử lý. Các nhận xét A4 phía dưới vẫn là lịch sử.

**B5 — 05/11/2026:** mặc định sản xuất chuyển sang 11 TeX pt; mẫu chính 11 trang. Đã xác nhận khớp hồ sơ B4 11 pt và hai đường nạp chuẩn `.sty`/`.cls` khớp PDF đầy đủ; 19 trường hợp tùy chọn đạt. [Bằng chứng B5](../../validation/B5-2026-11-05/README.md), [hướng dẫn cỡ chữ](../../FONT-SIZE-OPTIONS.md). Giữ các vấn đề B4; bổ sung S05 về khoảng trắng/đường chia trong Challenge trang 9, dành cho E3. Chưa thực hiện B6.

**B4 — 05/11/2026:** đã dựng ba hồ sơ 10,5/11/12 TeX pt bằng lớp thử riêng, cùng nội dung/khổ/lề. Components 10/11/11 trang; pagination đều 20; typography đều 1. Không Overfull; 11 pt có một Underfull ở context (lặp ở hai tài liệu). [Báo cáo, đánh giá khả năng đọc và các phát hiện S01–S04](../../B4-SIZE-COMPARISON.md). Chưa đổi cỡ mặc định hoặc sửa các vấn đề được phát hiện.

Chạy phép so sánh B4: `python tests/visual/compare-sizes.py`, rồi `python tests/visual/analyze-sizes.py`. Lớp `size-comparison.sty` chỉ dành cho phép thử, không được gói chính nạp.

**B3 — 05/11/2026:** diễn giải chuyển sang Heros, công thức giữ cấu hình Termes Math; chuẩn hóa 5 lệnh vai trò chữ. Thêm `typography.tex` để kiểm tra kiểu thường/đậm/nghiêng/đậm nghiêng và các font thực tế. Bộ thử vẫn 9/20 trang, thêm 1 trang typography; điểm ngắt Summary dài có thay đổi theo metric chữ, vẫn đủ 35 mục. [Bằng chứng B3](../../validation/B3-2026-11-05/README.md).

Chạy cả phép thử chữ từ B3: `python tests/visual/build.py --out validation/<ten-dot-moi> --documents components pagination typography`. Nếu không có `--documents`, trình chạy vẫn dùng hai tài liệu chính như A3.

**B2 — 05/11/2026:** Q05 đã xử lý trong cấu hình màu mặc định; các cặp chữ/nền kiểm tra đạt ít nhất 4,5:1, đã xem lại màu/xám. Q01–Q04 vẫn mở. [Bằng chứng B2](../../validation/B2-2026-11-05/README.md). Các bảng phía dưới mô tả trạng thái tại A4 và được giữ làm lịch sử, không phải trạng thái mới nhất sau B2.

## Bản mốc cố định

[Hồ sơ A4](../../baselines/2026-11-05-A4/README.md) lưu PDF, nguồn, nhật ký cuối, ảnh trang màu/xám 144 dpi, ảnh cặp trang, bảng băm và kiểm kê. [Danh mục ảnh](../../baselines/2026-11-05-A4/gallery.md) dẫn tới từng trang. Bản này giữ cả các hạn chế hiện tại để có cơ sở so sánh; không phải mẫu đã nghiệm thu thẩm mỹ.

Số trang mốc: **components 9; pagination 20**. Không dùng hai số này làm yêu cầu cố định cho thiết kế mới.

Trạng thái: **Đạt** = đạt trên nội dung đã thử; **Cần sửa** = có bằng chứng cụ thể; **Dự kiến** = hành vi chủ đích của bộ thử; **Chưa thử** = chưa đủ bằng chứng. Nhật ký sạch không đồng nghĩa trang không chồng chữ.

## Bảng theo dõi chất lượng

| ID | Hạng mục | Kết quả mốc A4 | Bằng chứng / vị trí | Điều kiện đối chiếu ở phiên bản sau |
|---|---|---|---|---|
| T01 | Số trang và khổ | 9 / 20 trang; 195 × 265 mm | `inventory.json` trong bản mốc | Ghi số mới và nguyên nhân thay đổi, không ép giữ số cũ |
| T02 | Biên dịch và tham chiếu | Đạt; hai cảnh báo nền unicode-math/mathtools mỗi tài liệu | `diagnostics.json`, `final.log` | Không lỗi mới, ký tự thiếu, nhãn trùng hoặc tham chiếu chưa xác định |
| T03 | Tràn hộp | 0 Overfull; 0 Underfull trong cả hai nhật ký cuối | `diagnostics.json` | Kiểm tra nhật ký và ảnh; không dùng số 0 để phủ nhận lỗi overlay |
| T04 | Tiêu đề/nhãn cô lập | Không quan sát thấy nhãn section/Example/Exercise/Summary đứng riêng khỏi phần đầu nội dung ở bộ thử | Toàn bộ ảnh; pagination 2–7, 11 | Giữ tiêu đề với phần đầu; không bọc toàn bộ nội dung dài thành khối không ngắt |
| T05 | Example thiếu chỗ | Đạt; chuyển nguyên ví dụ sang trang 2 | P01, pagination 1–2 | Nhãn, đề và đầu lời giải cùng trang |
| T06 | Example qua trang | Đạt; continued đúng số và không che chữ | components 4–5; P02: 3–4; P08: 14–15 | Theo dõi lại quan hệ bước giải/chú giải và nền mỗi mảnh |
| T07 | Method gần điểm ngắt | Đạt trên ca hiện tại; Method 2 có hàng giải đầu ở trang 14 rồi mới tiếp tục | pagination 14–15 | Không để tên Method nằm riêng ở cuối trang |
| T08 | Chú giải nhiều dòng | Đạt trên P03; nằm cùng phép tính và đề | pagination 5 | Không tràn cột, đường nối không cắt chữ |
| T09 | Summary ngắn | Đạt; nguyên khối tại components 8 và pagination 7 | P04: pagination 6–7 | Thiếu chỗ thì chuyển nguyên khối, không tách chỉ một mục |
| T10 | Summary dài | Đạt; mục 1–35 liên tục, continued ở trang 9 | P05: pagination 8–9 | Đủ mục, đúng số, không mất nội dung khi ngắt |
| T11 | Tiêu đề mục dài | Cần sửa Q01 | pagination 11 | Dòng tiếp căn dưới tên mục, không dưới ô số; tránh ngắt từ vụn |
| T12 | Mở chương dài | Cần sửa Q02 | pagination 17, 19 | Không để Objectives che tiêu đề; giữ đủ chữ và mục tiêu |
| T13 | Bài nhiều cột và ma trận | Không tràn hộp trong ca thử; còn ngắt câu khó đọc Q03 | components 9; pagination 12–13 | Giữ câu ngắn khi qua cột; công thức rộng có bố cục đủ chỗ |
| T14 | Đầu trang và số trang | Đúng bên chẵn/lẻ trên các trang có nội dung; Q04 cần xử lý ở trang chèn trống | pagination 16; các cặp trang | Ghi rõ quy tắc trang trống và kiểm tra ngữ cảnh theo loại nội dung |
| T15 | Bộ đếm qua chương | Đạt trên hai lần mở chương liên tiếp | pagination 18, 20 | section 2.1/3.1, Example 1, Exercise 2A/3A; tham chiếu đúng |
| T16 | Chữ, nền và ảnh xám | Văn bản thân giữ được; chữ trắng trên cam yếu Q05 | components 2, 5; bản màu và xám | Chữ nhỏ đủ tương phản; chức năng không chỉ phân biệt bằng màu |
| T17 | Nhịp trang / khoảng trắng | Có khoảng trắng chủ đích ở tài liệu stress; không coi là lỗi dàn sách | pagination 1, 3, 5, 6, 10, 16 | Đánh giá mật độ sách bằng components, không tối ưu mất tình huống stress |
| T18 | Cặp trang đối diện | Đã lưu đúng thứ tự: 1 bên phải, 2–3, 4–5… | Các thư mục `spreads/` | Lề trong/ngoài, trục ngang, đầu trang và điểm nối giữa trang hợp lý |
| T19 | Bản in và trình biên dịch khác | Chưa thử trong A4 | Không có bằng chứng bản in/XeLaTeX/pdfLaTeX | Ghi riêng kết quả khi thực hiện; ảnh xám không phải mô phỏng mực in |

## Các vấn đề cần xử lý

Mức độ dưới đây là ưu tiên biên tập, không phải lỗi bảo mật. Mỗi ID giữ ổn định khi chuyển sang các bước sau.

| ID | Mức độ | Vấn đề đã thấy | Ảnh bằng chứng | Bước dự kiến | Điều kiện đóng |
|---|---|---|---|---|---|
| Q01 | Vừa | Tiêu đề mục dài xuống dòng dưới nhãn số; tiêu đề không số có ngắt từ khó đẹp | [pagination 11](../../baselines/2026-11-05-A4/pagination/color/page-11.png) | C1 | Tên mục nhiều dòng có cùng trục trái; giữ nguyên nội dung và mạch đọc |
| Q02 | Cao | Tiêu đề chương dài bị Objectives chồng lên, có phần không nhìn thấy | [pagination 17](../../baselines/2026-11-05-A4/pagination/color/page-17.png), [19](../../baselines/2026-11-05-A4/pagination/color/page-19.png) | D1/D3/D5 | Toàn bộ tiêu đề và danh sách đọc được, không va chạm, có xử lý khi quá trang |
| Q03 | Vừa | Câu 4 của Review bắt đầu cuối cột trái, phần yêu cầu ở đầu cột phải | [components 9](../../baselines/2026-11-05-A4/components/color/page-09.png), pagination 13 | E6 | Câu ngắn được giữ hoặc ngắt tại điểm có nghĩa, không đổi nội dung để né lỗi |
| Q04 | Thấp | Trang chẵn chèn trước mở chương vẫn có CHAPTER 1 và số trang | [pagination 16](../../baselines/2026-11-05-A4/pagination/color/page-16.png) | E7 | Chốt quy tắc trang trống rồi thực hiện nhất quán; không tự coi trang chèn là nội dung bị mất |
| Q05 | Vừa | Chữ trắng nhỏ trên cam sáng thiếu độ nổi; yếu hơn khi chuyển xám | [components 5 màu](../../baselines/2026-11-05-A4/components/color/page-05.png), [xám](../../baselines/2026-11-05-A4/components/gray/page-05.png) | B2/C8 | Đổi cặp màu chữ/nền phù hợp; đo tương phản và kiểm tra lại ảnh |

## Quy trình dùng cho mỗi đợt sửa

1. Giữ nguyên nội dung thử và thư mục mốc A4. Không cập nhật ảnh mốc chỉ để làm mất khác biệt.
2. Chạy `python tests/visual/build.py --out validation/<ten-dot-moi>` từ gốc dự án; kiểm tra kết quả đã ổn định.
3. Nếu nội dung thử đã đổi có chủ đích, ghi rõ thay đổi trước khi so sánh; không coi mọi khác biệt ảnh là do thiết kế.
4. Kết xuất cùng độ phân giải và xem cả ảnh màu/xám. So sánh theo ca P01–P09 hoặc đoạn nội dung, không chỉ theo số trang cũ khi phân trang đã đổi.
5. Ghi số trang, cảnh báo mới, nhãn cô lập, ngữ cảnh đầu trang, điểm ngắt Example/Summary và các ID Q01–Q05. Chỉ đóng một ID khi có bằng chứng phiên bản sau.
6. Xem thêm cặp trang ở các điểm nối; ghi giới hạn chưa kiểm tra. Ghi kết quả mới vào hồ sơ đợt sửa, không sửa ngược các nhận xét A4.

Để lưu một mốc mới từ kết quả đã ổn định, dùng `python tests/visual/capture-baseline.py --build validation/<ten-dot-moi> --out baselines/<ten-moc-moi>`. Công cụ từ chối ghi đè thư mục đích đã có và kiểm tra mã băm nguồn trước khi chụp mốc. Nó lưu dữ liệu/ảnh; đánh giá bằng mắt và bảng vấn đề vẫn cần ghi riêng.

Mốc A4 là hoàn thành việc **đo và ghi nhận trạng thái nền**, chưa phải hoàn thành các sửa Q01–Q05. Không thay đổi `pearson-cp1.sty`, các mô-đun, `sample.tex` hay `sample.pdf` trong bước này.


## B6 — 05/11/2026

Đã gom khoảng cách, nét và hình học vào core. Bộ thử giữ 11/20/1 trang, mẫu chính 11 trang. Xem [kết quả B6](../../validation/B6-2026-11-05/README.md) và [hệ quy chuẩn](../../SPACING-GEOMETRY.md). B6 giữ các vấn đề bố cục đã ghi nhận; sai số làm tròn khi thay biểu thức được định lượng riêng.
