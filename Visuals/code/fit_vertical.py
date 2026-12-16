#!/usr/bin/env python3
"""يظبط كل صور مجلد على مقاس فيديو واحد من غير ما يمدّد الصورة.

مثال:
    python fit_vertical.py --indir visuals/raw --outdir visuals --size 1080x1920
"""
import argparse
import os
import shutil
import subprocess
import sys

EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main():
    p = argparse.ArgumentParser(description="توحيد مقاس الصور")
    p.add_argument("--indir", required=True)
    p.add_argument("--outdir", required=True)
    p.add_argument("--size", default="1080x1920", help="العرضxالطول")
    p.add_argument("--bg", default="black", help="لون الحواف")
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg في الـPATH.")
    w, _, h = args.size.partition("x")
    if not (w.isdigit() and h.isdigit()):
        sys.exit("المقاس لازم يكون بالشكل 1080x1920")

    names = sorted(n for n in os.listdir(args.indir) if os.path.splitext(n)[1].lower() in EXTS)
    if not names:
        sys.exit("مفيش صور في %s" % args.indir)
    os.makedirs(args.outdir, exist_ok=True)

    vf = "scale=%s:%s:force_original_aspect_ratio=decrease,pad=%s:%s:(ow-iw)/2:(oh-ih)/2:color=%s" % (
        w, h, w, h, args.bg)
    for name in names:
        src = os.path.join(args.indir, name)
        dst = os.path.join(args.outdir, os.path.splitext(name)[0] + ".png")
        r = subprocess.run(["ffmpeg", "-y", "-i", src, "-vf", vf, dst], capture_output=True)
        if r.returncode != 0:
            print(r.stderr.decode("utf-8", "replace")[-400:])
            sys.exit("فشل على %s" % name)
        print(dst)
    print("خلصت %d صورة." % len(names))


if __name__ == "__main__":
    main()
