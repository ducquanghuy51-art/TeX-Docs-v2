# `fastgraph` (prefix `Graph` · `compute={graph}`)

Đồ thị, đường đi ngắn nhất, cây khung và đồ thị lưới. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Graph` | `vertices`, `edges`, `directed`, `op` | `num-v`, `num-e`, `degrees`, `components`, `is-connected`, `order` | Có | `\GraphSolveGraph{id=o1, vertices={A, B, C}, edges={A-B:2, B-C:3}}` |
| `Path` | `graph!`, `source`, `target-node`, `op` | `distance`, `path`, `max-flow`, `matching-size` | Có | `\GraphSolvePath{id=o1, graph={A-B:2, B-C:3}, source=A, target-node=C}` |
| `Tree` | `graph`, `prufer`, `op` | `weight`, `edges`, `has-euler`, `has-hamilton`, `cycle`, `chromatic`, `colors` | Có | `\GraphSolveTree{id=o1, graph={A-B:2, B-C:3}}` |
| `Lattice` | `points`, `n`, `op` | `hull`, `area`, `interior`, `boundary`, `count` | Có | `\GraphSolveLattice{id=o1, points={(0,0), (2,0), (0,2)}}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\GraphSolveGraph{id=g1, vertices={A, B, C}, edges={A-B:2, B-C:3}}
Số đỉnh: $\GraphPrint{from=g1.num-v}$, số cạnh: $\GraphPrint{from=g1.num-e}$.
\GraphDrawGraph{id=g1}
```

## Lưu ý
- Danh sách đỉnh/cạnh có dấu phẩy bắt buộc bọc `{...}`.
- Xem bảng `Fields` để đọc đường đi ngắn nhất, bậc đỉnh hoặc cây khung.
