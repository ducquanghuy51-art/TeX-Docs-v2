# `fasttrig` (prefix `Trig` · `compute={trig}`)

Góc, phương trình, đồng nhất thức, hàm sóng và giải tam giác lượng giác. Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Angle` | `angle!`, `unit`, `op` | `rad`, `deg`, `sin`, `cos`, `tan`, `cot`, `quadrant` | Có | `\TrigSolveAngle{id=o1, angle=pi/3, unit=rad}` |
| `Equation` | `eq!`, `range-spec`, `param`, `op` | `status`, `roots`, `count`, `general` | — | `\TrigSolveEquation{id=o1, eq={sin(x) = 1/2}}` |
| `Transform` | `expr!`, `op` | `result`, `is-valid` | — | `\TrigSolveTransform{id=o1, expr=sin(x)^2 + cos(x)^2, op=simplify}` |
| `Wave` | `expr!`, `range-spec` | `amplitude`, `period`, `phase`, `min-val`, `max-val` | Có | `\TrigSolveWave{id=o1, expr=2*sin(x)}` |
| `Triangle` | `sides`, `angles` | `a`, `b`, `c`, `angle-a`, `angle-b`, `angle-c`, `area`, `circumradius`, `inradius` | Có | `\TrigSolveTriangle{id=o1, sides={3, 4, 5}}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\TrigSolveWave{id=tr1, expr={2*sin(x)}}
Biên độ: $\TrigPrint{from=tr1.amplitude}$, chu kỳ: $\TrigPrint{from=tr1.period}$.
\TrigDrawWave{id=tr1}
```

## Lưu ý
- Góc lượng giác có thể dùng độ hoặc radian tùy khóa của từng đối tượng.
- Kiểm tra cột `Fields` phía trên để lấy đúng tên giá trị cần in.
