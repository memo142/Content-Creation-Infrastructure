#!/usr/bin/env python3
"""تسوية مستوى الصوت بـFFmpeg وتنقية اختيارية بـDeepFilterNet.

مثال:
    python clean_audio.py --audio voice/voice_raw.wav --out voice/voice_clean.wav
    python clean_audio.py --audio voice/voice_raw.wav --out voice/voice_clean.wav --denoise
"""
import argparse
import os
import shutil
import subprocess
import sys


def run(cmd):
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode != 0:
        print(result.stderr.decode("utf-8", "replace")[-600:])
        sys.exit("فشل الأمر: %s" % " ".join(cmd[:2]))


def main():
    p = argparse.ArgumentParser(description="تنقية وتسوية الصوت")
    p.add_argument("--audio", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--denoise", action="store_true", help="شغّل DeepFilterNet قبل التسوية")
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg في الـPATH.")
    if not os.path.isfile(args.audio):
        sys.exit("ملف الصوت مش موجود: %s" % args.audio)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)

    source = args.audio
    if args.denoise:
        if shutil.which("deepFilter") is None:
            sys.exit("مش لاقي deepFilter. سطّب DeepFilterNet أو شيل --denoise.")
        denoised = os.path.join(os.path.dirname(args.out) or ".", "voice_denoised.wav")
        run(["deepFilter", args.audio, "-o", os.path.dirname(denoised) or "."])
        source = denoised
        print("التنقية خلصت: %s" % source)

    run(["ffmpeg", "-y", "-i", source, "-af", "loudnorm", args.out])
    print("اتحفظ: %s" % args.out)


if __name__ == "__main__":
    main()
