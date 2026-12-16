#!/usr/bin/env python3
"""يجمع صورة وصوت لكل مشهد في مقطع، وبعدين يدمج المقاطع في فيديو واحد.

مثال:
    python image_audio_to_video.py --images visuals --audio voice/parts --out out/final.mp4 --size 1080x1920

بيرتّب صور المجلد الأول وملفات wav التاني، وبيجوزهم بالترتيب: أول صورة مع أول ملف صوت.
لو عددهم مختلف بيوقف ويقولك، عشان متطلعش فيديو غلط من غير ما تلاحظ.
"""
import argparse
import os
import shutil
import subprocess
import sys

IMG = {".png", ".jpg", ".jpeg", ".webp"}
AUD = {".wav", ".mp3", ".m4a", ".flac"}


def files(folder, exts):
    return sorted(os.path.join(folder, n) for n in os.listdir(folder)
                  if os.path.splitext(n)[1].lower() in exts)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        print(r.stderr.decode("utf-8", "replace")[-600:])
        sys.exit("فشل: %s" % " ".join(cmd[:3]))


def main():
    p = argparse.ArgumentParser(description="صور + صوت -> فيديو")
    p.add_argument("--images", required=True)
    p.add_argument("--audio", required=True)
    p.add_argument("--out", default="out/final.mp4")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--fps", default="30")
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg في الـPATH.")
    imgs = files(args.images, IMG)
    auds = files(args.audio, AUD)
    if not imgs or not auds:
        sys.exit("لازم صور في %s وصوت في %s" % (args.images, args.audio))
    if len(imgs) != len(auds):
        sys.exit("عدد الصور (%d) مش زي عدد ملفات الصوت (%d). ظبطهم الأول."
                 % (len(imgs), len(auds)))

    outdir = os.path.dirname(args.out) or "."
    shots = os.path.join(outdir, "shots")
    os.makedirs(shots, exist_ok=True)

    w, _, h = args.size.partition("x")
    vf = "scale=%s:%s:force_original_aspect_ratio=decrease,pad=%s:%s:(ow-iw)/2:(oh-ih)/2,format=yuv420p" % (
        w, h, w, h)

    listfile = os.path.join(shots, "list.txt")
    with open(listfile, "w", encoding="utf-8") as lf:
        for i, (img, aud) in enumerate(zip(imgs, auds), start=1):
            shot = os.path.join(shots, "shot%03d.mp4" % i)
            run(["ffmpeg", "-y", "-loop", "1", "-i", img, "-i", aud,
                 "-vf", vf, "-r", args.fps, "-c:v", "libx264", "-tune", "stillimage",
                 "-c:a", "aac", "-b:a", "192k", "-shortest", shot])
            lf.write("file '%s'\n" % os.path.basename(shot))
            print("مشهد %d: %s + %s" % (i, os.path.basename(img), os.path.basename(aud)))

    os.makedirs(outdir, exist_ok=True)
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile, "-c", "copy", args.out])
    print("الفيديو النهائي: %s" % args.out)


if __name__ == "__main__":
    main()
