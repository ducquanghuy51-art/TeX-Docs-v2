"""Cau truc dong cua cac trang doi chieu Giai doan 3 (KHONG chua chu cua sach).

Moi khoi: ("P", so_dong, thut?)  doan van
          ("L", [so dong tung muc])  danh sach o vuong
          ("H2",) / ("H3",) / ("H4",)  tieu de 1 dong
          ("SEC", so_dong)  tieu de muc kem essential idea (CMP-24)
          ("AT", y)  vat the cua giai doan khac (hop, hinh, tieu de mo): dong ke tiep
                     duoc neo tai baseline y do tren trang goc, KHONG duoc kiem.
"""
# ten: (trang PDF cua sach day du, so trang, cac khoi)
PAGES = {
    "vii": (7, 7, [("AT", 295),
                   ("P", 3, False), ("P", 3, True), ("L", [1, 2, 3]),
                   ("P", 2, False), ("P", 3, True), ("P", 4, True), ("P", 1, True),
                   ("L", [2, 2, 6, 5, 4, 3, 5])]),
    "viii": (8, 8, [("AT", 195),
                    ("L", [2, 2, 2]), ("H2",), ("P", 5, False), ("P", 3, True), ("P", 4, True),
                    ("H2",), ("H3",), ("P", 3, False), ("H3",), ("P", 3, False),
                    ("H2",), ("P", 7, False), ("P", 2, True), ("P", 8, True), ("P", 2, True)]),
    "p7": (16, 7, [("AT", 200),
                   ("P", 7, True), ("P", 2, True), ("P", 5, True), ("P", 4, True), ("P", 2, True),
                   ("AT", 1293), ("H2",), ("P", 6, False), ("P", 6, True),
                   ("H2",), ("H3",), ("P", 2, False)]),
    "p9": (18, 9, [("AT", 200),
                   ("P", 2, False), ("P", 3, True), ("P", 5, True),
                   ("AT", 866), ("P", 4, False), ("H3",), ("P", 5, False), ("P", 4, True),
                   ("P", 5, True), ("P", 8, True), ("P", 4, True)]),
}

# Trang KHONG tham gia khop hang so: kiem doc lap (tieu de muc, H4, H4 -> danh sach)
VALIDATION = {
    "ch1-open": (10, 1, [("AT", 670), ("SEC", 3), ("H2",), ("P", 4, False)]),
    "p11": (20, 11, [("AT", 1200), ("P", 3, False), ("H4",), ("L", [2])]),
    "p16": (25, 16, [("AT", 444), ("P", 1, False), ("P", 2, True), ("H4",), ("P", 6, False)]),
    "p117": (126, 117, [("AT", 202), ("H4",), ("P", 5, False)]),
    # bon trang so them o dot phu 23 trang. Vung co hinh hoac chu thich le nam
    # ngang hang chu thi ham do khong tach duoc dong: de ngoai (neo AT bo qua)
    "p4": (13, 4, [("AT", 652), ("H3",), ("P", 5, False), ("H2",), ("P", 3, False),
                   ("AT", 1391), ("P", 5, False), ("P", 6, True), ("P", 6, True)]),
    "p8": (17, 8, [("AT", 200), ("P", 2, False), ("L", [1, 1, 1, 1]), ("P", 8, False),
                   ("P", 2, True), ("AT", 1229), ("H3",), ("P", 1, False),
                   ("AT", 1729), ("H2",), ("P", 3, False)]),
    "p10": (19, 10, [("AT", 389), ("P", 4, False), ("AT", 673), ("P", 2, False),
                     ("L", [3, 1, 1]), ("P", 2, False), ("AT", 1384), ("P", 3, False),
                     ("P", 6, True), ("P", 4, True)]),
    "p112": (121, 112, [("AT", 1304), ("H2",), ("P", 4, False), ("P", 4, True)]),
}

HEADS = ("H2", "H3", "H4")


def expand(blocks):
    """Tra ve danh sach dong: (khoang cong them, loai dong, thut_px, neo).

    khoang = None voi dong neo; nguoc lai la danh sach ten hang so cong vao leading.
    """
    out, prev, anchor = [], None, None
    for b in blocks:
        kind = b[0]
        if kind == "AT":
            anchor, prev = b[1], None
            continue
        if kind == "P":
            rows = [("text", 37 if (b[2] and i == 0) else 0) for i in range(b[1])]
        elif kind == "L":
            rows = []
            for n in b[1]:
                rows += [("item", 0)] + [("cont", 37)] * (n - 1)
        elif kind == "SEC":
            rows = [("SEC", 4)] + [("SECSUB", 0)] * (b[1] - 1)
        else:
            rows = [(kind, 0)]
        for t, ind in rows:
            if anchor is not None:
                gap = None
            else:
                gap = []
                if t == "item":
                    gap.append("list_item")          # truoc danh sach va giua cac muc
                if prev in ("item", "cont") and t not in ("item", "cont"):
                    gap.append("list_after")
                if t in HEADS:
                    gap.append("pre_" + t.lower())
                if prev in HEADS:
                    gap.append("post_head")
            out.append((gap, t, ind, anchor))
            anchor, prev = None, t
    return out
