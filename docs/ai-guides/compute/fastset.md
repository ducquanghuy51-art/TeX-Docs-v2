# `fastset` (prefix `Set` · `compute={set}`)

Tập hợp hữu hạn, tập con của R, biểu đồ Venn, logic mệnh đề và bìa Karnaugh. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Finite` | `sets!`, `universe-set`, `op` | `elements`, `size`, `is-empty`, `is-subset`, `pairs`, `power-count` | Có | `\SetSolveFinite{id=o1, sets={A={1,2}, B={2,3}}, op=union}` |
| `RealSet` | `expr!`, `param`, `op` | `normalized`, `kind`, `lower`, `upper`, `is-empty`, `is-bounded`, `contains` | Có | `\SetSolveRealSet{id=o1, expr={[0, 2]}}` |
| `Venn` | `sets!`, `universe` | `universe`, `union`, `neither`, `regions` | Có | `\SetSolveVenn{id=o1, sets={A:10, B:8, A&B:3}, universe=20}` |
| `Logic` | `expr!`, `vars`, `op` | `result`, `is-tautology`, `is-contradiction`, `is-equiv`, `truth-values` | — | `\SetSolveLogic{id=o1, expr=p & q, vars={p, q}}` |
| `Karnaugh` | `minterms!`, `vars` | `simplified`, `implicants`, `literal-count` | Có | `\SetSolveKarnaugh{id=o1, minterms={0, 1, 2}, vars={a, b}}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\SetSolveVenn{id=v1, sets={A:10, B:8, A&B:3}, universe=20}
\SetDrawVenn{id=v1}
```

## Lưu ý
- Khoảng/nửa khoảng có `,`, `[`, `)` bắt buộc bọc `{...}`.
- Dùng `Set` / `Interval` để biểu diễn phép hợp, giao, hiệu rồi vẽ trực tiếp.
