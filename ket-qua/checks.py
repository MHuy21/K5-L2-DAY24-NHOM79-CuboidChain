"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Luật nhóm NHOM79. Cờ là yêu cầu xem lại hộp, chưa phải lỗi đã xác nhận.
  Starter : R_DAY → E2 đáy · R_SIZE → E3 ngoài dải · R_PTS → E6 dưới 5 điểm
  Nhóm    : R_CLASS → E4 lớp trái kích thước · R_HEADING → E1 xe bên hông quay ngang
            R_TRUNG → E6 hộp trùng · R_TRUC → E1 lệch trục điểm
            R_NGUOC → E1 ngược dòng xe cùng làn · R_TRAN → E3 điểm tràn ngoài hộp
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

# Reuse the repo geometry helpers (this file lives in ket-qua/, next to scripts/).
sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from prelabel import bev_iou, yaw_diff  # noqa: E402

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
VEHICLES = {"Car", "Truck", "Bus"}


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


# --- NHOM79 rules ---

def above_road(box, ctx):
    """Height band of the object body: above the road points, below the box roof."""
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.3
    z = ctx.points[:, 2]
    return (z >= floor) & (z <= box["z"] + box["h"] / 2)


def body_points(box, ctx, margin):
    """Body points within the footprint grown by margin."""
    u, v = ctx.footprint(box)
    return (u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin) & above_road(box, ctx)


def rule_trung(box, ctx):
    """Duplicate box: BEV-IoU > 0.3 with another one. Flag only the weaker of the two."""
    mine = len(ctx.points_in_box(box))
    for other in ctx.neighbors(box, 10):
        if bev_iou(box, other) > 0.3:
            theirs = len(ctx.points_in_box(other))
            if mine < theirs or (mine == theirs and box["id"] > other["id"]):
                return ["E6"]
    return []


def rule_truc(box, ctx):
    """Vehicle heading off the long axis of its points by more than 30 degrees."""
    if box["cls"] not in VEHICLES:
        return []
    # Gather by a circle, not by the box footprint: a wrongly turned box would crop the evidence.
    reach = max(box["l"], box["w"]) / 2 + 0.3
    near = (np.hypot(ctx.points[:, 0] - box["x"], ctx.points[:, 1] - box["y"]) <= reach) & above_road(box, ctx)
    for other in ctx.neighbors(box, 12):
        if bev_iou(box, other) <= 0.3:
            u, v = ctx.footprint(other)
            near &= (u > other["l"] / 2) | (v > other["w"] / 2)
    xy = ctx.points[near][:, :2]
    if len(xy) < 30:
        return []
    xy = xy - xy.mean(axis=0)
    values, vectors = np.linalg.eigh(np.cov(xy.T))
    major = vectors[:, 1]
    low, high = np.percentile(xy @ major, (2, 98))
    # A cluster no longer than the box width may be a rear face seen alone: not evidence.
    if values[1] < 4 * values[0] or high - low <= max(1.2 * box["w"], 2.4):
        return []
    diff = (math.atan2(major[1], major[0]) - box["yaw"]) % math.pi
    return ["E1"] if min(diff, math.pi - diff) > math.radians(30) else []


def rule_nguoc(box, ctx):
    """Vehicle facing against the others queued in the same lane."""
    if box["cls"] not in VEHICLES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same = opposite = 0
    for other in ctx.neighbors(box, 15):
        side = abs(-s * (other["x"] - box["x"]) + c * (other["y"] - box["y"]))
        if other["cls"] in VEHICLES and side <= 1.5:
            turn = yaw_diff(box["yaw"], other["yaw"])
            same += turn < math.radians(30)
            opposite += turn > math.radians(150)
    return ["E1"] if opposite and not same else []


def rule_tran(box, ctx):
    """Vehicle points spilling just outside the box: too small or shifted."""
    if box["cls"] not in VEHICLES:
        return []
    inside = np.count_nonzero(body_points(box, ctx, 0.05))
    shell = np.count_nonzero(body_points(box, ctx, 0.4)) - inside
    return ["E3"] if shell >= 10 and shell > 0.1 * inside else []


def rule_class(box, ctx):
    """E4 · Class contradicts size (R-N79-04): Car as long or tall as a truck, Truck as small
    as a car, Pedestrian as long as a two-wheeler."""
    cls, length, height = box["cls"], box["l"], box["h"]
    if cls == "Car" and (length > 5.5 or height >= 2.4):
        return ["E4"]
    if cls == "Truck" and length < 3.0 and height < 1.5:
        return ["E4"]
    if cls == "Pedestrian" and length >= 1.4:
        return ["E4"]
    return []


def rule_heading(box, ctx):
    """E1 · Vehicle well to one side of the ego car that points sideways (R-N79-01).
    Needs 10 points and a clearly elongated box; the reviewer decides on the camera image."""
    if box["cls"] not in VEHICLES or box["l"] <= box["w"] * 1.3 or len(ctx.points_in_box(box)) < 10:
        return []
    from_x = box["yaw"] % math.pi
    lateral = abs(box["x"]) > abs(box["y"]) * 1.5
    return ["E1"] if lateral and min(from_x, math.pi - from_x) < math.radians(20) else []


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
