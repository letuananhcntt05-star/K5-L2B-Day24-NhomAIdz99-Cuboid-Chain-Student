"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật thêm của NhomAIdz99 (gắn với guideline v0, R-AIDZ99-01…06) ----

VEHICLES = {"Car", "Truck", "Bus"}


def _ang_diff(a, b, period=2 * math.pi):
    """Góc lệch nhỏ nhất giữa a và b theo chu kỳ (rad, trong [0, period/2])."""
    d = (a - b) % period
    return min(d, period - d)


def rule_nguoc_dau(box, ctx):
    # R-AIDZ99-03 · E1: xe chỉ ngược đầu (>90°) so với đa số xe song song cùng dòng trong 12 m.
    # Chỉ xét hàng xe song song (trục lệch ≤ 20°) để không bắt xe ở đường ngang.
    if box["cls"] not in VEHICLES:
        return []
    same_axis = [o for o in ctx.neighbors(box, 12.0) if o["cls"] in VEHICLES
                 and _ang_diff(o["yaw"], box["yaw"], math.pi) <= math.radians(20)]
    if len(same_axis) < 2:
        return []
    opposite = sum(_ang_diff(o["yaw"], box["yaw"]) > math.pi / 2 for o in same_axis)
    return ["E1"] if opposite * 3 >= len(same_axis) * 2 else []


def rule_truc_cum(box, ctx):
    # R-AIDZ99-03 · E1 30–90°: cạnh dài của hộp lệch > 30° so với trục dài cụm điểm.
    # Chỉ tin trục cụm khi đủ điểm (≥ 40) và cụm thật sự dài (tỉ lệ trị riêng ≥ 3).
    if box["cls"] not in VEHICLES:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 40:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 3 * max(vals[0], 1e-6):
        return []
    axis = math.atan2(vecs[1, 1], vecs[0, 1])
    return ["E1"] if _ang_diff(axis, box["yaw"], math.pi) > math.radians(30) else []


def _bev_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    out = []
    for du, dv in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
        u, v = du * box["l"] / 2, dv * box["w"] / 2
        out.append((box["x"] + c * u - s * v, box["y"] + s * u + c * v))
    return out


def _clip(poly, a, b):
    """Sutherland–Hodgman: giữ phần của poly nằm bên trái cạnh a→b."""
    def side(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        sp, sq = side(p), side(q)
        if sp >= 0:
            out.append(p)
        if sp * sq < 0:
            t = sp / (sp - sq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def _area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1]
                   for p, q in zip(poly, poly[1:] + poly[:1]))) / 2 if len(poly) > 2 else 0.0


def bev_iou(a, b):
    inter = _bev_corners(a)
    cb = _bev_corners(b)
    for i in range(4):
        if not inter:
            return 0.0
        inter = _clip(inter, cb[i], cb[(i + 1) % 4])
    ia = _area(inter)
    union = a["l"] * a["w"] + b["l"] * b["w"] - ia
    return ia / union if union > 0 else 0.0


def rule_chong(box, ctx):
    # R-AIDZ99-06 · E6: hai hộp chồng nhau BEV-IoU > 0,3 → một trong hai là hộp ma/trùng.
    return ["E6"] if any(bev_iou(box, o) > 0.3 for o in ctx.neighbors(box, 8.0)) else []


def rule_ego(box, ctx):
    # R-AIDZ99-02 · E6: tâm hộp cách lidar < 2,5 m là hộp trùm chính xe thu dữ liệu.
    return ["E6"] if math.hypot(box["x"], box["y"]) < 2.5 else []


def rule_lop(box, ctx):
    # R-AIDZ99-05 · E4: ranh giới Car/Truck/Bus theo kích thước (bỏ vùng xám ghi chú tay).
    l, h = box["l"], box["h"]
    if box["cls"] == "Car" and (l > 5.6 or h > 2.4):
        return ["E4"]
    if box["cls"] == "Truck" and l <= 5.3 and h <= 2.1:
        return ["E4"]
    if box["cls"] == "Bus" and l < 9.0:
        return ["E4"]
    return []


def _occluded_fraction(box, others, n=4):
    """Phần thể tích hộp (lưới n³ điểm mẫu) mà tia từ lidar (gốc toạ độ) đi xuyên qua hộp khác."""
    g = (np.arange(n) + 0.5) / n - 0.5
    u, v, w = (a.ravel() for a in np.meshgrid(g * box["l"], g * box["w"], g * box["h"]))
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    target = np.stack([box["x"] + c * u - s * v, box["y"] + s * u + c * v, box["z"] + w], 1)
    hidden = np.zeros(len(target), bool)
    for o in others:
        co, so = math.cos(o["yaw"]), math.sin(o["yaw"])
        # Toạ độ địa phương của hộp chắn; tia bắt đầu tại lidar (0, 0, 0).
        ox, oy = -o["x"], -o["y"]
        p0 = np.array([co * ox + so * oy, -so * ox + co * oy, -o["z"]])
        dx, dy = target[:, 0] - o["x"], target[:, 1] - o["y"]
        p1 = np.stack([co * dx + so * dy, -so * dx + co * dy, target[:, 2] - o["z"]], 1)
        d = p1 - p0
        half = np.array([o["l"], o["w"], o["h"]]) / 2
        with np.errstate(divide="ignore", invalid="ignore"):
            t1 = (-half - p0) / d
            t2 = (half - p0) / d
        lo = np.nanmax(np.where(d == 0, -np.inf, np.minimum(t1, t2)), 1)
        hi = np.nanmin(np.where(d == 0, np.inf, np.maximum(t1, t2)), 1)
        inside0 = np.all((np.abs(p0) <= half) | (d != 0), 1)
        hidden |= (lo <= hi) & (hi > 0) & (lo < 0.98) & inside0
    return float(hidden.mean())


def rule_che_khuat(box, ctx):
    # R-AIDZ99-01 · E8: cờ occluded không khớp phần thể tích bị hộp gần hơn che theo tia lidar.
    # ≥ 20% bị che mà occluded=0 → E8; < 15% (không có gì che) mà occluded=1 thì không bắt,
    # vì vật có thể bị cây/tường che, thứ không có hộp.
    dist = math.hypot(box["x"], box["y"])
    # Bỏ hộp trùm xe ego (rule_ego) khỏi vật chắn: nó "che" mọi thứ quanh lidar.
    nearer = [o for o in ctx.boxes if o["id"] != box["id"]
              and 2.5 <= math.hypot(o["x"], o["y"]) < dist]
    if box["occluded"] or not nearer:
        return []
    return ["E8"] if _occluded_fraction(box, nearer) >= 0.2 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
