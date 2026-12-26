# Bo test am/duong (tests/neg)

Chay: `powershell -NoProfile -ExecutionPolicy Bypass -File tests\run-neg.ps1` (them `-Only 'neg_tf_bad,pos_tf_ok'` de chay mot phan).

Moi tep co dong dau `%EXPECT: <MA>` (hoac `NONE`) va tuy chon `%FLAGS: noerror`, `%LOG: <chuoi>`, `%PAGES: <n>`, `%TITLE: <chuoi>`.
Thong bao cua goi co dang `Package vnsolmanual Warning|Error: [MA] ...`; test dat khi log chua `[MA]`
(NONE: khong co thong bao [MA] nao va khong co loi `!`). Moi test bien dich 2 luot (doi chieu dap an can .aux).

| Tep | Ma | Noi dung |
|---|---|---|
| neg_tf_bad | TF-VALUE | Gia tri Dung/Sai `X` (strict: loi) |
| neg_tf_bad_nonstrict | TF-VALUE | cung loi, `strict=false`: chi canh bao, khong co `!` |
| neg_saq_long | SAQ-LEN | Dap so TLN 5 ky tu |
| neg_saq_empty | SAQ-EMPTY | Dap so TLN rong |
| neg_level_bad | LEVEL | `mucdo=VDc` |
| neg_tf_five | TF-ITEMS | 5 y trong smtfsolution |
| neg_tf_three | TF-COUNT | 3 y trong smtfsolution |
| neg_strategy_four | STRATEGY | The smstrategy thu 4 |
| neg_qnum_bad | QNUM | So cau khong phai so nguyen |
| neg_no_phan | NO-PHAN | smsolution thieu `phan` |
| neg_examreport_zero | EXAM-ZERO | smexamreport khong khai nb/th/vd/vdc |
| neg_bbt_mismatch | BBT-LIST | smbbt lech so phan tu |
| neg_ans_mismatch | ANS-MISMATCH | Ma tran lech hop chot (TN, D/S, TLN) |
| neg_ans_missing | ANS-MISSING | Thieu hop chot (`checkmissing=true`) |
| neg_ans_dup | ANS-DUP | Mot cau co hai hop chot khac nhau |
| neg_dup_code | EXAM-DUP | Hai smheader cung ma de |
| neg_bad_code | EXAM-CODE | Ma de co ky tu ngoai chu/so |
| neg_no_header | NO-HEADER | smquickkey truoc smheader |
| pos_tf_ok | NONE | Moi gia tri hop le, ma tran khop loi giai: khong canh bao |
| neg_text_key | TEXT-KEY | \smsettext voi khoa khong co |
| neg_immini_tall | IMMINI-TALL | smimmini cao hon mot trang |
| neg_bbt_asym | BBT-LIST | asym o dau mut / thieu gia tri cho moc asym |
| pos_api | NONE | geometry=, pdftitle=, resetpage, thumbinset, minfontsize, smsettext, smsetcolor (kiem tra tieu de PDF, so trang, log) |
| pos_user_hyperref | NONE | nguoi dung nap geometry/hyperref truoc: khong option clash |
| pos_compact_sizes | NONE | thu tu co chu tiny < scriptsize < footnotesize < small < normalsize (compact) |
| pos_explain | NONE | smexplainwide, smconc, smcasio khong co smscreen |
| pos_bbt | NONE | bang bien thien: bac ba, tiem can, y'=0 khong doi dau, 1/x^2 |

Con thieu (T2.5 buoc 3, lam o T5.5): URL co `%20`, `&`, `#`, `_` cho ma QR.
