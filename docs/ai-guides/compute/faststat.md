# `faststat` (prefix `Stat` · `compute={stat}`)

Thống kê mô tả, dữ liệu ghép nhóm, bảng chéo, hồi quy và biến ngẫu nhiên. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Dataset` | `data!`, `weights`, `op` | `n`, `mean`, `median`, `modes`, `variance`, `sd`, `cv`, `quartiles`, `outliers` | Có | `\StatSolveDataset{id=o1, data={1, 2, 3, 4, 5}}` |
| `Grouped` | `bins!`, `freqs!` | `n`, `midpoints`, `widths`, `mean`, `median`, `modal-class`, `variance`, `sd` | Có | `\StatSolveGrouped{id=o1, bins={[0,10), [10,20)}, freqs={5, 8}}` |
| `Contingency` | `x-vals`, `y-vals`, `counts` | `total`, `row-totals`, `col-totals`, `mean-x`, `mean-y`, `sd-x`, `sd-y`, `corr`, `slope`, `intercept` | Có | `\StatSolveContingency{id=o1, x-vals={1, 2, 3}, y-vals={2, 4, 5}}` |
| `RV` | `kind!`, `x-vals`, `y-vals`, `n`, `prob` | `mean`, `variance`, `sd`, `cdf`, `query-prob` | Có | `\StatSolveRV{id=o1, kind=binomial, n=5, prob=0.5}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\StatSolveDataset{id=st1, data={1, 2, 3, 4, 5}}
Trung bình: $\StatPrint{from=st1.mean}$, phương sai: $\StatPrint{from=st1.variance}$.
\StatDrawDataset{id=st1}
```

## Lưu ý
- Dữ liệu số liệt kê theo dấu `,` bắt buộc bọc `{...}`.
- Dùng `decimals=2` khi muốn làm tròn số liệu thống kê.
