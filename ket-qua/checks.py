"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Luật nhóm NHOM79 (nháp v0 — chỉnh trước GĐ1):
  R_DAY   → E2  đáy lơ lửng / ngập đất
  R_SIZE  → E3  kích thước ngoài dải
  R_PTS   → E6  thưa điểm (< 5 điểm bên trong)
  R_CLASS → E4  Car quá dài / Truck quá nhỏ
  R_OVERLAP → E7  hộp chồng lấp hộp khác cùng frame
  R_HEADING → E1  hướng đầu nghi ngờ (yaw gần 0 / π trong khi xe đứng ngang)
"""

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
    "Car":        ((3.8, 5.3),  (1.7, 2.1), (1.4, 2.1)),
    "Truck":      ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus":        ((10.0, 18.5),(2.5, 3.1), (3.0, 3.5)),
    "Cyclist":    ((1.6, 3.5),  (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9),  (0.3, 0.9), (0.9, 1.95)),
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


# ---------------------------------------------------------------------------
# Luật từ starter (giữ nguyên)
# ---------------------------------------------------------------------------

def rule_day(box, ctx):
    """E2 · Đáy lơ lửng hoặc ngập đất > 0,30 m (R-N79-02)."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    """E3 · Kích thước ngoài dải chuẩn ±15% (R-N79-03)."""
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                         for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    """E6 · Thưa điểm (< 5 điểm bên trong) — cần kiểm bằng camera (R-N79-05)."""
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---------------------------------------------------------------------------
# Luật bổ sung NHOM79
# ---------------------------------------------------------------------------

def rule_class(box, ctx):
    """E4 · Sai lớp Car / Truck (R-N79-04).

    - Car có l > 6,5 m → ghi E4 (có thể phải đổi thành Truck/Bus).
    - Truck có l < 3,0 m và h < 1,5 m → ghi E4 (có thể là Car).
    """
    cls, l, h = box["cls"], box["l"], box["h"]
    if cls == "Car" and l > 5.5:
        return ["E4"]
    if cls == "Truck" and l < 3.0 and h < 1.5:
        return ["E4"]
    return []


def rule_overlap(box, ctx):
    """E7 · Hộp chồng lấp hộp khác (tâm cách nhau < nửa tổng cạnh ngắn) (R-N79-07).

    Dùng khoảng cách tâm 2D so với min(w_a, w_b) làm ngưỡng nhanh.
    Chỉ gắn cờ hộp có ID nhỏ hơn để tránh báo cặp hai lần.
    """
    for other in ctx.boxes:
        if other["id"] >= box["id"]:
            continue
        dist = math.hypot(other["x"] - box["x"], other["y"] - box["y"])
        threshold = (min(box["w"], other["w"]) + min(box["l"], other["l"])) / 4
        if dist < threshold:
            return ["E7"]
    return []


def rule_heading(box, ctx):
    """E1 · Hướng đầu nghi ngờ (R-N79-01).

    Khi xe nằm ngang (|x| > |y|) mà yaw gần 0 hoặc π (đầu chỉ về y), cờ E1.
    Heuristic: chỉ gắn cờ khi điểm đủ (≥ 10) và l > w × 1,3 để xe rõ hướng.
    Người kiểm phải đối chiếu camera — script không thể phán quyết.
    """
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    if box["l"] <= box["w"] * 1.3:
        return []
    if len(ctx.points_in_box(box)) < 10:
        return []
    # Yaw ≈ ±π/2 nghĩa là đầu xe chỉ về x (ngang). Nếu |x| >> |y| (xe nằm ngang
    # theo trục x) thì yaw gần 0 / π mới là nghi ngờ.
    yaw_mod = box["yaw"] % math.pi          # thu về [0, π)
    yaw_from_x = min(yaw_mod, math.pi - yaw_mod)   # khoảng cách từ 0 hoặc π
    # xe đang di chuyển theo trục y (xa gần xe ego): yaw ~= π/2 là bình thường
    # Chỉ gắn cờ khi yaw lệch ít hơn 20° so với trục x (0 hoặc π) —
    # tức là đầu xe chỉ sang ngang dù xe đang ở phía trước/sau.
    lateral = abs(box["x"]) > abs(box["y"]) * 1.5
    if lateral and yaw_from_x < math.radians(20):
        return ["E1"]
    return []


# ---------------------------------------------------------------------------
# Hạ tầng (giữ nguyên từ starter)
# ---------------------------------------------------------------------------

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
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho "
                             "báo cáo: dùng scripts/script_eval.py")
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
