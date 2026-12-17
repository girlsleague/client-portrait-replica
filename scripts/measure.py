#!/usr/bin/env python3
"""量化图片亮度/饱和/色调，供复刻拆解与验收比对。依赖 Pillow + numpy。

用法:
  python3 measure.py <图片>                  # 单图量化
  python3 measure.py --compare <目标图> <成图>  # 两图比对
"""
import sys

import numpy as np
from PIL import Image


def measure(path):
    im = np.array(Image.open(path).convert("RGB"), dtype=float)
    h, w, _ = im.shape
    lum = im.mean(axis=2)
    mx = im.max(axis=2)
    sat = (mx - im.min(axis=2)) / np.maximum(mx, 1)
    return {
        "size": f"{w}x{h}",
        "ratio": round(w / h, 3),
        "lum_median": round(float(np.median(lum))),
        "lum_mean": round(float(lum.mean())),
        "sat_mean": round(float(sat.mean()), 3),
        "rgb_mean": [round(float(x)) for x in im.reshape(-1, 3).mean(axis=0)],
        "left_lum": round(float(lum[:, : w // 2].mean())),
        "right_lum": round(float(lum[:, w // 2 :].mean())),
        "top_lum": round(float(lum[: h // 2].mean())),
        "bottom_lum": round(float(lum[h // 2 :].mean())),
    }


def show(name, m):
    print(
        f"{name}: {m['size']} 宽高比{m['ratio']} 亮度中位{m['lum_median']} "
        f"亮度均值{m['lum_mean']} 饱和{m['sat_mean']} RGB{m['rgb_mean']} "
        f"左{m['left_lum']}/右{m['right_lum']} 上{m['top_lum']}/下{m['bottom_lum']}"
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "--compare":
        show("目标图", measure(args[1]))
        show("成图  ", measure(args[2]))
    elif len(args) == 1:
        show(args[0], measure(args[0]))
    else:
        print(__doc__)
        sys.exit(1)
