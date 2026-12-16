#!/usr/bin/env python3
"""يحوّل كل فقرة في ملف نصي لملف wav باستخدام Piper.

مثال:
    python tts_piper.py --text script.md --model /models/ar_JO-kareem-medium.onnx --outdir voice/parts

محتاج piper متسطّب في الـPATH (pip install piper-tts) وملف موديل .onnx منزّل عندك.
الفقرة = أي كتلة نص مفصولة بسطر فاضي. ملفات المخرجات مرقّمة بالترتيب.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys


def paragraphs(text):
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text)]
    return [b for b in blocks if b]


def main():
    p = argparse.ArgumentParser(description="نص -> wav لكل فقرة بـPiper")
    p.add_argument("--text", required=True, help="ملف النص")
    p.add_argument("--model", required=True, help="مسار موديل .onnx")
    p.add_argument("--outdir", default="voice/parts", help="مجلد المخرجات")
    p.add_argument("--piper", default="piper", help="مسار أمر piper")
    args = p.parse_args()

    if shutil.which(args.piper) is None:
        sys.exit("مش لاقي الأمر %s. سطّب piper: pip install piper-tts" % args.piper)
    if not os.path.isfile(args.model):
        sys.exit("ملف الموديل مش موجود: %s" % args.model)

    with open(args.text, encoding="utf-8") as f:
        text = f.read()
    parts = paragraphs(text)
    if not parts:
        sys.exit("ملف النص فاضي.")

    os.makedirs(args.outdir, exist_ok=True)
    for i, part in enumerate(parts, start=1):
        out = os.path.join(args.outdir, "part%03d.wav" % i)
        cmd = [args.piper, "--model", args.model, "--output_file", out]
        result = subprocess.run(cmd, input=part.encode("utf-8"), capture_output=True)
        if result.returncode != 0:
            print(result.stderr.decode("utf-8", "replace")[-400:])
            sys.exit("فشل توليد الفقرة %d" % i)
        print("%s (%d حرف)" % (out, len(part)))
    print("خلصت %d فقرة." % len(parts))


if __name__ == "__main__":
    main()
