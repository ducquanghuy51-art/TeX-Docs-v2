# `fastlinalg` (prefix `LP` · `compute={linalg}`)

Đại số tuyến tính và quy hoạch tuyến tính chính xác. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `System` | `eq!`, `vars`, `param` | `status`, `rank`, `rank-augmented`, `det`, `solution`, `cramer-dets`, `inverse`, `free-vars`, `general-solution`, `det-polys`, `generic-status`, `cases` | Có | `\LPSolveSystem{id=o1}` |
| `Matrix` | `entries`, `op`, `left`, `right`, `scalar`, `power` | `rows`, `cols`, `entries`, `rank`, `det`, `trace` | — | `\LPSolveMatrix{id=o1}` |
| `Region` | `ineq!`, `vars`, `points` | `status`, `vertex-count`, `vertices`, `vertex-names`, `vertex-in`, `area`, `lattice`, `points-inside` | Có | `\LPSolveRegion{id=o1}` |
| `Objective` | `expr!`, `vars`, `region!`, `goal`, `domain` | `coeffs`, `max-status`, `max-value`, `max-point`, `max-unique`, `min-status`, `min-value`, `min-point`, `min-unique`, `vertex-values` | Có | `\LPSolveObjective{id=o1}` |
| `Reaction` | `reaction!` | `status`, `reactants`, `products`, `species`, `coefficients` | — | `\LPSolveReaction{id=o1}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\LPSolveSystem{id=s1, eq={2x+y=5, x-y=1}, vars={x, y}}
Nghiệm: $\LPPrint{from=s1.solution}$.
\LPDrawSystem{id=s1}
```

## Lưu ý
- Hệ phương trình có dấu `,` và `=` bắt buộc bọc `{...}`.
- Với ma trận dùng `method=gauss|cramer|inverse` khi cần ép thuật toán.
