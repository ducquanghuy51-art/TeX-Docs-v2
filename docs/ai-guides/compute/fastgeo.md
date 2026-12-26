# `fastgeo` (prefix `Geo` · `compute={geo}`)

Hình học phẳng và không gian (điểm, đường, tròn, tam giác, đa giác, conic, biến hình, khối). Đọc quy luật chung tại [tex-compute-core.md](../tex-compute-core.md).

<!-- AUTO:BEGIN -->
## Bảng đối tượng & khóa (sinh từ `package.toml`)

| Object | Input (`!` bắt buộc) | Fields (`Get`/`Val`/`Print`) | Draw | Ví dụ `Solve` 1 dòng |
| :--- | :--- | :--- | :---: | :--- |
| `Point` | `coords!`, `refs` | `x`, `y`, `distance`, `midpoint`, `barycentric` | Có | `\GeoSolvePoint{id=o1, coords={(1, 2)}}` |
| `Line` | `points`, `eq` | `a`, `b`, `c`, `slope`, `length`, `angle` | Có | `\GeoSolveLine{id=o1, points={(0,0), (3,4)}}` |
| `Circle` | `center`, `radius`, `points` | `center`, `radius`, `area`, `circumference`, `power` | Có | `\GeoSolveCircle{id=o1, center={(0, 0)}, radius=5}` |
| `Triangle` | `points!` | `area`, `perimeter`, `sides`, `angles`, `circumcenter`, `incenter`, `orthocenter`, `centroid` | Có | `\GeoSolveTriangle{id=o1, points={(0,0), (3,0), (0,4)}}` |
| `Polygon` | `points!` | `area`, `signed-area`, `perimeter`, `is-convex` | Có | `\GeoSolvePolygon{id=o1, points={(0,0), (2,0), (2,2), (0,2)}}` |
| `Conic` | `center`, `geo-params` | `eccentricity`, `foci`, `area`, `arc-length` | Có | `\GeoSolveConic{id=o1, center={(0, 0)}, geo-params={3, 2}}` |
| `Transform` | `target-obj!`, `geo-params`, `center` | `image`, `matrix` | Có | `\GeoSolveTransform{id=o1, target-obj={(1, 2)}, geo-params={2, 3}}` |
| `Solid` | `center-3d`, `radius` | `volume`, `surface-area` | Có | `\GeoSolveSolid{id=o1, center-3d={0, 0, 0}, radius=3}` |
<!-- AUTO:END -->

## Ví dụ nhanh
```latex
\GeoSolveTriangle{id=t1, points={(0,0), (3,0), (0,4)}}
Diện tích: $\GeoPrint{from=t1.area}$, chu vi: $\GeoPrint{from=t1.perimeter}$.
\GeoDrawTriangle{id=t1}
```

## Lưu ý
- Tọa độ điểm/cạnh/góc truyền trong `{...}` khi có dấu phẩy.
- Luôn `Solve` trước khi gọi `Draw` hoặc `Print`.
