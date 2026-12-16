# المرحلة ٢: الصوت

المرحلة دي بتاخد `script.md` وتطلع منه صوت نضيف جاهز للمونتاج، وكمان بتقدر تطلع نص من أي صوت موجود.

## الأدوات

**Kokoro** — Apache-2.0 — https://github.com/hexgrad/kokoro
تحويل النص لتعليق صوتي بجودة عالية، بيشتغل محليًا.

**Piper** — GPL-3.0 — https://github.com/OHF-Voice/piper1-gpl
تحويل النص لصوت سريع جدًا وخفيف، مناسب للأجهزة الضعيفة. (المستودع القديم `rhasspy/piper` بترخيص MIT اتعمل أرشيف، والجديد هو اللي بنمشي عليه.)

**Coqui TTS** — MPL-2.0 — https://github.com/coqui-ai/TTS
مجموعة أصوات ولغات واسعة. ترخيصه MPL-2.0، يعني مفتوح ومجاني مع شروط مختلفة عن MIT.

**DeepFilterNet** — MIT أو Apache-2.0 — https://github.com/Rikorose/DeepFilterNet
تنقية الصوت وإزالة ضوضاء الخلفية من التسجيلات.

**Demucs** — MIT — https://github.com/facebookresearch/demucs
فصل الغنا أو الموسيقى عن الكلام. المستودع متوقف عن التطوير (archived) بس الترخيص MIT والشغل عليه شغال.

**Whisper** — MIT — https://github.com/openai/whisper
تفريغ أي صوت لنص، وبيطلع ملفات ترجمة `.srt` جاهزة.

**faster-whisper** — MIT — https://github.com/SYSTRAN/faster-whisper
نفس فكرة Whisper بس أسرع وأخف، وبيستخدم في السكريبتات.

**WhisperX** — BSD-2-Clause — https://github.com/m-bain/whisperX
تفريغ بتوقيت لكل كلمة، وده اللي بيخلي الترجمة المحروقة مظبوطة. بنستخدمه من غير تحديد المتكلمين (diarization). لو حبيت تحديد المتكلمين بعدين، محتاج توكن Hugging Face مجاني، والترخيص بتاعه BSD-2-Clause.

## الكود

| الملف | بيعمل إيه |
|---|---|
| `code/tts_piper.py` | ياخد ملف نصي ويطلع wav لكل فقرة بـPiper |
| `code/transcribe_srt.py` | يفرّغ الصوت ويطلع srt بـfaster-whisper |
| `code/clean_audio.py` | تسوية الصوت بـFFmpeg وتنقية اختيارية بـDeepFilterNet |

أمثلة:

```bash
python code/tts_piper.py --text script.md --model /path/to/voice.onnx --outdir voice/parts
python code/transcribe_srt.py --audio voice/voice_clean.wav --language ar --out subs/ar.srt
python code/clean_audio.py --audio voice/voice_raw.wav --out voice/voice_clean.wav
```

## إزاي بتشتغل مع باقي المراحل

- `script.md` -> Kokoro أو Piper أو Coqui -> `voice/voice_raw.wav`
- `voice_raw.wav` -> DeepFilterNet -> `voice/voice_clean.wav`
- `voice_clean.wav` -> Whisper أو WhisperX -> `subs/ar.srt`
- الملفات دي بتدخل `Video_Automation/` للمونتاج

## القالب

افتح `workflow-audio.md`.
