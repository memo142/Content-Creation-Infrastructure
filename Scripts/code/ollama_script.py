#!/usr/bin/env python3
"""يبعت نص الطلب لنموذج Ollama محلي وبيحفظ الرد في ملف markdown.

مثال:
    python ollama_script.py --prompt prompt.txt --out script.md --model llama3.2

محتاج Ollama شغال على جهازك (ollama serve) واسم موديل موجود في ollama list.
مفيش أي مفتاح مطلوب، كله محلي.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

DEFAULT_HOST = "http://localhost:11434"


def ask(model, prompt, host, timeout):
    url = host.rstrip("/") + "/api/generate"
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.load(resp)
    except urllib.error.URLError as exc:
        sys.exit(
            "مش قادر أوصل لـOllama على %s. اتأكد إنه شغال: ollama serve. التفاصيل: %s" % (host, exc)
        )
    except json.JSONDecodeError:
        sys.exit("رد غير متوقع من Ollama. جرب تاني أو غيّر الموديل.")
    return data.get("response", "")


def main():
    p = argparse.ArgumentParser(description="Ollama prompt -> ملف نصي")
    p.add_argument("--prompt", required=True, help="ملف فيه نص الطلب")
    p.add_argument("--out", required=True, help="ملف المخرجات")
    p.add_argument("--model", default="llama3.2", help="اسم الموديل عندك (ollama list)")
    p.add_argument("--host", default=DEFAULT_HOST, help="عنوان Ollama")
    p.add_argument("--timeout", type=int, default=600, help="مهلة الانتظار بالثواني")
    args = p.parse_args()

    with open(args.prompt, encoding="utf-8") as f:
        prompt = f.read().strip()
    if not prompt:
        sys.exit("ملف الطلب فاضي.")

    print("بستنى الرد من %s ..." % args.model)
    answer = ask(args.model, prompt, args.host, args.timeout)
    if not answer.strip():
        sys.exit("الرد فاضي. جرب موديل تاني أو اطلب أقصر.")

    with open(args.out, "w", encoding="utf-8") as f:
        f.write(answer.strip() + "\n")
    print("اتحفظ في %s (%d حرف)" % (args.out, len(answer)))


if __name__ == "__main__":
    main()
