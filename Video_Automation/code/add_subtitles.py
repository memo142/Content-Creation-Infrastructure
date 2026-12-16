#!/usr/bin/env python3
"""يضيف الترجمة على الفيديو: محروقة جوه الصورة أو كمسار منفصل.

مثال:
    python add_subtitles.py --video out/final.mp4 --srt subs/ar.srt --out out/final_subbed.mp4
    python add_subtitles.py --video out/final.mp4 --srt subs/ar.srt --out out/final_soft.mp4 --soft
"""
import argparse
import os
import shutil
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description="إضافة ترجمة للفيديو")
    p.add_argument("--video", required=True)
    p.add_argument("--srt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--soft", action="store_true", help="مسار منفصل بدل الحرق")
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg في الـPATH.")
    for path in (args.video, args.srt):
        if not os.path.isfile(path):
            sys.exit("مش موجود: %s" % path)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)

    if args.soft:
        cmd = ["ffmpeg", "-y", "-i", args.video, "-i", args.srt,
               "-c", "copy", "-c:s", "mov_text", args.out]
    else:
        # مسار الترجمة بيتكتب بالنسبة لمجلد الشغل، فبنستخدم الاسم المطلق بأمان
        sub = args.srt.replace("\\", "/").replace(":", "\\:")
        cmd = ["ffmpeg", "-y", "-i", args.video, "-vf", "subtitles=%s" % sub,
               "-c:a", "copy", args.out]

    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        print(r.stderr.decode("utf-8", "replace")[-800:])
        sys.exit("فشل إضافة الترجمة.")
    print("اتحفظ: %s" % args.out)


if __name__ == "__main__":
    main()
