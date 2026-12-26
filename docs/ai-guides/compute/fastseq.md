# `fastseq` (prefix `Seq` · `compute={seq}`)

Cấp số, dãy số tổng quát, tổng riêng và toán tài chính. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Progression` | `kind!`, `first-term`, `diff`, `ratio`, `n`, `terms` | `term-n`, `sum-n`, `is-ap`, `is-gp`, `common`, `fraction` | Có | `\SeqSolveProgression{id=o1, kind=ap, first-term=1, diff=2, n=5}` |
| `Formula` | `expr`, `init`, `n`, `op` | `terms`, `diffs`, `limit`, `converges`, `closed-form` | Có | `\SeqSolveFormula{id=o1, expr=2*n+1, n=5}` |
| `Sum` | `expr!`, `lo`, `hi`, `target` | `total`, `partials`, `found-index` | Có | `\SeqSolveSum{id=o1, expr=n, lo=1, hi=5}` |
| `Finance` | `kind!`, `principal`, `rate`, `periods`, `payment` | `future-value`, `present-value`, `interest`, `payment`, `schedule` | Có | `\SeqSolveFinance{id=o1, kind=compound, principal=1000, rate=1/10, periods=3}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\SeqSolveProgression{id=q1, kind=ap, first-term=1, diff=2, n=5}
$u_5=\SeqPrint{from=q1.term-n}$, $S_5=\SeqPrint{from=q1.sum-n}$.
\SeqDrawProgression{id=q1}
```

## Lưu ý
- Dùng `count=` để giới hạn số hạng; tránh số quá lớn làm chậm biên dịch.
- Kiểm tra tên `Fields` trên bảng tự sinh khi cần lấy tổng hoặc giới hạn.
