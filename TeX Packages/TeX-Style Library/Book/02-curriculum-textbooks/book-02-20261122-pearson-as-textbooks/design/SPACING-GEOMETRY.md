# B6 — Khoảng cách, nét và hình học

Nguồn cấu hình: `modules/cp-core.sty`; `pearson-cp1.sty` được sinh bằng `build-sty.ps1`. Sửa mô-đun rồi dựng lại gói đơn tệp, không duy trì hai bộ giá trị riêng.

## Nhịp nội dung

| Vai trò | Thông số | Mặc định |
|---|---|---|
| Hai hàng giải thông thường | `\cpRowSep` | 2 pt |
| Hàng giải tiếp nối | `\exstepcont` | 0 pt, cố ý không thêm khoảng |
| Đoạn và câu hỏi | `\cpParagraphSep` | 4 pt |
| Danh sách gọn | `\cpListCompactSep` | 2 pt |
| Mục Summary | `\cpSummaryItemSep` | 3 pt |
| Mục Objectives | `\cpObjectiveItemSep` | 1 pt |
| Hai khối nội dung | `\cpBoxSep` | 3 mm |
| Trước section / subsection | `\cpSectionBefore`, `\cpSubsectionBefore` | 6 / 4 mm |

Các mức khác nhau của danh sách có lý do: Objectives ngắn và dày, Summary cần phân tách ý, câu hỏi cần chỗ cho công thức. Không ép chúng về cùng một trị số. Khoảng cách hàng giải là phần thêm ngoài chiều cao hàng thực đo và `\parskip`; không đồng nghĩa khoảng cách giữa hai đường cơ sở.

## Phần đệm và đường nét

- `\cpInsetTiny/Small/Medium/Label/Large`: 1 / 2 / 3 / 3,5 / 5 mm; `\cpBoxPad`: 4 mm.
- `\cpGapSmall/Medium`: 1,5 / 2,5 mm.
- `\cpRuleFine`: 0,5 pt cho chú thích; `\cpRuleOutline`: 0,6 pt cho callout; `\cpRuleConnector`: 0,65 pt cho đường nối; `\cpRuleBadge`: 0,8 pt cho huy hiệu/thẻ; `\cpRuleThick`: 1 pt cho ranh giới cấu trúc.
- `\cpRadiusSmall/Card/Callout`: 1,2 / 1,5 / 2 mm; bán kính pill tiếp tục dùng `\cpPillRad`.

Giữ riêng nét nối và nét viền: nét nối phải nhìn được khi chạy ngang vùng trắng dài, trong khi viền chú thích cần nhẹ hơn công thức. B6 gom các chỗ cùng vai trò, giữ phân cấp đã có; không tự nhận đã hoàn tất thiết kế từng thành phần.

## Bố cục thành phần

- Ví dụ: `\cpExampleTop`, `\cpExampleReserve`, `\cpExampleContinuationTop`; Summary: `\cpSummaryTop`; callout: `\cpCalloutTop`.
- Cột lời giải: `\cpSolutionLeftRatio=0.58`, `\cpSolutionRightRatio=0.38`; hai phương pháp: `\cpMethodPairRatio=0.485`; phần văn bản cạnh callout: `\cpSideContentRatio=0.55`.
- Khe cột: `\cpColumnGap=4mm`; Review: `\cpReviewColumnGap=10mm`. Chiều rộng nội dung chú thích trừ trực tiếp hai phần đệm và hai nét viền, tránh một con số bù độc lập.
- Câu hỏi: `\cpQuestionIndent`, `\cpQuestionLabelW`, `\cpQuestionBadgeGap`; Summary: `\cpSummaryIndent`.
- Mở chương: `\cpObjectivesRatio`, `\cpContextRatio`, `\cpPriorRatio`, `\cpOpenerTitleRatio` và ba độ lệch `\cpOpenerCardOffset`, `\cpOpenerNumberOffset`, `\cpOpenerObjectivesOffset`.
- Review: `\cpReviewTilesRatio`, `\cpReviewTileGap/Top/H`, `\cpReviewHeight`; tổng khe giữa bốn ô được tính từ ba khe.
- Điều hướng: `\cpHeadHeight`, `\cpHeadSep`, `\cpFootSkip`, `\cpFooterOffset`; kích thước tab và lề trang tiếp tục dùng các thông số core có sẵn.

Tỷ lệ là macro số, được nhân với chiều rộng tại nơi sử dụng, tránh đóng băng chiều rộng toàn trang vào một thành phần nằm trong danh sách hoặc cột hẹp. Các kích thước mm/pt là kích thước vật lý, không tự phóng theo tùy chọn cỡ chữ.

## Phạm vi tùy chỉnh

Các thông số phục vụ bảo trì trong core. Có thể đổi độ dài bằng `\setlength`, tỷ lệ bằng `\renewcommand`. Thông số được một thiết lập khác chụp ngay khi nạp gói (geometry, `\parskip`, một số kiểu danh sách) cần sửa tại core và dựng lại, hoặc áp dụng lại thiết lập tương ứng; không hứa mọi thay đổi sau `\usepackage` đều cập nhật tự động.

Giữ cục bộ các giá trị 0, hiệu chỉnh quang học theo ex/em, ngưỡng chống ngắt tính theo dòng, kích thước chữ, tọa độ minh họa mở chương và hình máy tính. Chúng là quy tắc chữ, phân trang hoặc dữ liệu hình vẽ; việc đổi chúng thuộc các bước thiết kế tương ứng.

## Xác nhận

Bộ thử 11 / 20 / 1 trang và mẫu chính 11 trang giữ nguyên từ B5. Văn bản, thứ tự từ và ngắt trang giữ nguyên. Có sai số làm tròn nhỏ khi chuyển biểu thức kích thước: tọa độ tối đa dưới 0,002 điểm PDF; hai trang stress khác 33 và 22 pixel ở 120 dpi. Các trang còn lại khớp ảnh hoàn toàn. Xem `validation/B6-2026-11-05/README.md` và dữ liệu đối chiếu để biết giới hạn cụ thể.


## Bổ sung C1

\cpSectionAfter=3mm và \cpSectionLabelGap=3mm tách vai trò khoảng sau tiêu đề và khe số–tên khỏi phần đệm chung. Khoảng trước tiếp tục là \cpSectionBefore=6mm.
