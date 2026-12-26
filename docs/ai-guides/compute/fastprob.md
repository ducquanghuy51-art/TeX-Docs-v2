# `fastprob` (prefix `Prob` · `compute={prob}`)

Tổ hợp, xác suất và phân phối rời rạc. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Count` | `op!`, `n`, `k`, `parts` | `value` | — | `\ProbSolveCount{id=o1, op=comb, n=5, k=2}` |
| `Newton` | `expr!`, `var`, `find-power`, `find-max-coeff`, `order` | `n`, `term-count`, `other`, `coeffs`, `powers`, `powers2`, `found`, `found-index`, `found-coeff`, `max-coeff`, `max-coeff-index`, `max-coeff-power` | Có | `\ProbSolveNewton{id=o1}` |
| `Classical` | `favorable!`, `omega!`, `complement` | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | Có | `\ProbSolveClassical{id=o1}` |
| `Urn` | `items!`, `draw!`, `replace`, `ordered`, `event!` | `n-a`, `n-omega`, `prob`, `complement-count`, `complement-prob` | Có | `\ProbSolveUrn{id=o1}` |
| `IncExc` | `sets!`, `universe` | `universe`, `union`, `neither`, `prob-union`, `prob-neither`, `at-least`, `exactly`, `exactly-zero` | Có | `\ProbSolveIncExc{id=o1}` |
| `Events` | `count`, `names`, `event-probs!`, `independent`, `mutually-exclusive` | `names`, `regions`, `region-probs`, `is-independent`, `is-exclusive`, `p-union`, `p-neither`, `p-given`, `query-prob`, `query-regions` | Có | `\ProbSolveEvents{id=o1}` |
| `Tree` | `branches!`, `children`, `root-label` | `prob`, `complement`, `numerator`, `denominator`, `posterior`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs` | Có | `\ProbSolveTree{id=o1}` |
| `Table` | `counts`, `probs`, `rows`, `cols`, `row-labels`, `col-labels` | `nrows`, `ncols`, `total`, `independent`, `row-sums`, `col-sums`, `cells`, `branch-names`, `branch-probs` | — | `\ProbSolveTable{id=o1, counts={10, 20; 30, 40}, rows={R1, R2}, cols={C1, C2}, row-labels={Male, Female}, col-labels={Pass, Fail}}` |
| `Distribution` | `kind!`, `n`, `p`, `pop`, `success`, `draw`, `lambda`, `max-k`, `var` | `support`, `pmf`, `cdf`, `mass`, `tail`, `mean`, `variance`, `median`, `mode`, `pmf-at`, `cdf-at`, `sf-at` | Có | `\ProbSolveDistribution{id=o1}` |
| `RV` | `dist!`, `var` | `n`, `x`, `p`, `cdf`, `mean`, `mean-square`, `variance`, `sd`, `median`, `modes` | Có | `\ProbSolveRV{id=o1}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\ProbSolveUrn{id=u1, items={red:3, blue:5}, draw=2, event={red=2}}
Xác suất: $\ProbPrint{from=u1.probability}$.
\ProbDrawUrn{id=u1}
```

## Lưu ý
- Đặt `form=fraction|decimal|percent` khi in xác suất qua `Print`/`Setup`.
- Không dùng dấu phẩy bên ngoài `{...}` trong tham số cấu hình.
