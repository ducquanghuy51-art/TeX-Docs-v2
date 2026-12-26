# `fastfunc` (prefix `Calc` · `compute={func}`)

Hàm số, giải tích, đường cong và phương trình vi phân thường. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Function` | `expr!`, `range-spec`, `param` | `value`, `domain`, `symmetry`, `inverse`, `continuity`, `differentiability`, `roots`, `extrema`, `asymptotes`, `param-condition` | Có | `\CalcSolveFunction{id=o1, expr=x^2 - 2*x}` |
| `Calculus` | `func!`, `op`, `eval-at`, `lower-bound`, `upper-bound`, `order` | `result`, `expr`, `points`, `line`, `inflections` | Có | `\CalcSolveCalculus{id=o1, func=x^2, op=deriv, eval-at=1}` |
| `Curve` | `eq!`, `x-expr`, `y-expr`, `t-range` | `path`, `conic-type`, `intersections`, `line-relation`, `analysis` | Có | `\CalcSolveCurve{id=o1, eq={x^2 + y^2 = 1}}` |
| `ODE` | `eq!`, `init-point`, `lower-bound`, `upper-bound`, `step-size` | `points`, `final-value`, `status` | Có | `\CalcSolveODE{id=o1, eq={y' = y}, init-point={(0, 1)}, lower-bound=0, upper-bound=1, step-size=0.1}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\CalcSolveFunction{id=f1, expr={(x-1)^2-4}, range-spec={[-2,4]}}
Nghiệm: $\CalcPrint{from=f1.roots}$, cực trị: $\CalcPrint{from=f1.extrema}$.
\CalcDrawFunction{id=f1}
```

## Lưu ý
- Biểu thức có `=`, `'`, `,` phải bọc `{...}` (vd: `eq={y' = y}`, `range-spec={[-2,4]}`).
- Dùng `Calculus` với `op=deriv|integral|limit|tangent|taylor`.
