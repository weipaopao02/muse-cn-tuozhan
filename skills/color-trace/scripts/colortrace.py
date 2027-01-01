#!/usr/bin/env python3
"""本地追色：把参考图的色调/影调迁移到原图。

原理借鉴 colortrace-android (Apache-2.0) 的经典统计路径，本实现为原创代码：
- reinhard: LAB 空间均值/方差迁移 (Reinhard et al. 2001)
- hist: RGB 三通道直方图匹配 (CDF 映射，影调保真近似)
- preset: 从参考图拟合统计量存 JSON，下次直接套用（对应 .colortrace.json 思路）

用法:
  colortrace.py match <原图> <参考图> <输出> [--method reinhard|hist] [--strength 0-1]
  colortrace.py fit <参考图> <预设.json>
  colortrace.py apply <原图> <预设.json> <输出> [--strength 0-1]
依赖: Pillow, numpy（本机已装）。纯本地，不联网。
"""
import argparse, json, sys
import numpy as np
from PIL import Image

# sRGB <-> XYZ <-> LAB (D65)
M_RGB2XYZ = np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
M_XYZ2RGB = np.linalg.inv(M_RGB2XYZ)
WHITE = np.array([0.95047, 1.0, 1.08883])

def rgb_to_lab(rgb):
    x = rgb / 255.0
    x = np.where(x <= 0.04045, x/12.92, ((x+0.055)/1.055)**2.4)
    xyz = x @ M_RGB2XYZ.T / WHITE
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787*xyz + 16/116)
    return np.stack([116*f[...,1]-16, 500*(f[...,0]-f[...,1]), 200*(f[...,1]-f[...,2])], -1)

def lab_to_rgb(lab):
    fy = (lab[...,0]+16)/116
    f = np.stack([fy + lab[...,1]/500, fy, fy - lab[...,2]/200], -1)
    xyz = np.where(f**3 > 0.008856, f**3, (f-16/116)/7.787) * WHITE
    x = xyz @ M_XYZ2RGB.T
    x = np.where(x <= 0.0031308, 12.92*x, 1.055*np.clip(x,0,None)**(1/2.4)-0.055)
    return np.clip(x*255, 0, 255)

def load(path):
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float64)

def save(arr, path):
    Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).save(path)

def fit_stats(ref):
    lab = rgb_to_lab(ref)
    return {"method": "reinhard-lab",
            "lab_mean": lab.reshape(-1,3).mean(0).tolist(),
            "lab_std": lab.reshape(-1,3).std(0).tolist()}

def apply_reinhard(src, stats, strength):
    lab = rgb_to_lab(src)
    flat = lab.reshape(-1,3)
    mean, std = flat.mean(0), flat.std(0) + 1e-6
    out = (lab - mean) / std * np.array(stats["lab_std"]) + np.array(stats["lab_mean"])
    out_lab = lab*(1-strength) + out*strength
    return lab_to_rgb(out_lab)

def hist_match(src, ref, strength):
    out = np.empty_like(src)
    for c in range(3):
        s, r = src[...,c].astype(np.uint8), ref[...,c].astype(np.uint8)
        s_cdf = np.cumsum(np.bincount(s.ravel(), minlength=256)); s_cdf = s_cdf/s_cdf[-1]
        r_cdf = np.cumsum(np.bincount(r.ravel(), minlength=256)); r_cdf = r_cdf/r_cdf[-1]
        lut = np.interp(s_cdf, r_cdf, np.arange(256))
        out[...,c] = lut[s]
    return src*(1-strength) + out*strength

def main():
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("match"); m.add_argument("src"); m.add_argument("ref"); m.add_argument("out")
    m.add_argument("--method", choices=["reinhard","hist"], default="reinhard")
    m.add_argument("--strength", type=float, default=0.85)
    f = sub.add_parser("fit"); f.add_argument("ref"); f.add_argument("preset")
    a = sub.add_parser("apply"); a.add_argument("src"); a.add_argument("preset"); a.add_argument("out")
    a.add_argument("--strength", type=float, default=0.85)
    args = p.parse_args()
    if args.cmd == "fit":
        json.dump(fit_stats(load(args.ref)), open(args.preset,"w"), indent=2)
        print(f"preset saved: {args.preset}")
    elif args.cmd == "apply":
        stats = json.load(open(args.preset))
        save(apply_reinhard(load(args.src), stats, args.strength), args.out)
        print(f"done: {args.out}")
    else:
        src, ref = load(args.src), load(args.ref)
        out = hist_match(src, ref, args.strength) if args.method=="hist" \
            else apply_reinhard(src, fit_stats(ref), args.strength)
        save(out, args.out); print(f"done: {args.out} ({args.method}, strength={args.strength})")

if __name__ == "__main__":
    main()
