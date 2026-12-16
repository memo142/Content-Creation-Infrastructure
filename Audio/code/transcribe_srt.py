#!/usr/bin/env python3
"""يفرّغ ملف صوت لنص ويطلع ملف srt بتوقيتات، باستخدام faster-whisper.

مثال:
    python transcribe_srt.py --audio voice/voice_clean.wav --language ar --out subs/ar.srt

محتاج: pip install faster-whisper
أول تشغيل بينزّل الموديل من الإنترنت. بعد كده بيشتغل محلي.
"""
import argparse
import os
import sys


def fmt(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)


def main():
    p = argparse.ArgumentParser(description="صوت -> srt")
    p.add_argument("--audio", required=True, help="ملف الصوت")
    p.add_argument("--out", default="subs/out.srt", help="ملف srt")
    p.add_argument("--language", default=None, help="كود اللغة مثل ar أو en (اختياري)")
    p.add_argument("--model", default="small", help="حجم الموديل: tiny/base/small/medium/large-v3")
    p.add_argument("--device", default="cpu", help="cpu أو cuda")
    p.add_argument("--compute-type", default="int8", help="int8 على المعالج، float16 على كارت الشاشة")
    args = p.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("محتاج faster-whisper: pip install faster-whisper")
    if not os.path.isfile(args.audio):
        sys.exit("ملف الصوت مش موجود: %s" % args.audio)

    model = WhisperModel(args.model, device=args.device, compute_type=args.compute_type)
    segments, info = model.transcribe(args.audio, language=args.language, vad_filter=True)
    print("اللغة المتوقعة: %s (ثقة %.2f)" % (info.language, info.language_probability))

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    count = 0
    with open(args.out, "w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, start=1):
            text = seg.text.strip()
            if not text:
                continue
            f.write("%d\n%s --> %s\n%s\n\n" % (i, fmt(seg.start), fmt(seg.end), text))
            count += 1
    print("اتحفظ %d سطر في %s" % (count, args.out))


if __name__ == "__main__":
    main()
