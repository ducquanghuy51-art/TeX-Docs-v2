# Nhật ký quyết định — kế hoạch 02 (UI/UX)

Nguồn: [02_2026-11-13_0736_ke-hoach-khac-phuc-ui-ux-review-02.md](02_2026-11-13_0736_ke-hoach-khac-phuc-ui-ux-review-02.md), mục 1.
Ngày chốt: 2026-11-13. Người quyết định: chủ dự án ("Đồng ý D1-D8"), tức **chấp nhận toàn bộ phương án mặc định** của kế hoạch.

| # | Câu hỏi | Quyết định | Ghi chú thực hiện |
|---|---|---|---|
| D1 | Đổi diện mạo mặc định của v1.2? | **Đổi mặc định**, thêm `look=classic` khôi phục diện mạo v1.2 trong suốt v1.3 | Mọi thay đổi hình ảnh từ P1 qua cổng "duyệt bằng mắt", không phải "giống hệt" |
| D2 | `minfontsize` mặc định | **8 pt** (hiện 7,5) | Đổi giá trị mặc định ở P5 (T5.1); có thể sớm hơn nếu cần |
| D3 | Giữ `look=classic`? | **Giữ đến v1.4 rồi bỏ** | Mỗi thay đổi hình ảnh phải có nhánh `classic`; thêm chi phí kiểm thử (khoảng +20%) |
| D4 | Breadcrumb thay nhãn thương hiệu? | **Thay**; thương hiệu chuyển xuống chân trang trái; `\smsettext{brand}` vẫn đổi được | P4, T4.3 |
| D5 | Phạm vi mục lục | **Chỉ danh sách đề** (mã, tên, trang); chưa mục lục theo câu | P4, T4.2 |
| D6 | Màu theo vai trò | **Thêm tên vai trò mới, giữ tên cũ làm bí danh** | P6, T6.1; `zkai`: `smRoleSuccess` về xanh lục tối |
| D7 | Làm tròn token | **Chấp nhận đổi nhỏ (≤ 1,5 pt)** khi gom về token | P2, T2.2 |
| D8 | Màu điểm cộng | **Navy (`smPrimary`)**, không dùng emerald | P1, T1.2 |

Hệ quả cần nhớ:

- `look=classic` (D1 + D3) nghĩa là gói phải còn nhánh mã cho diện mạo v1.2 đến hết v1.3. Thiết kế nhánh này **ngay từ P1** (cờ `\ifsm@classic`), không để dồn về cuối.
- Mốc khôi phục diện mạo: thẻ git `v1.2-ui-baseline` và ảnh trong `tests/ui-baseline/`.
- D2 làm `minfontsize` mặc định 8 pt nên bản `classic` phải đặt lại 7,5 pt.
