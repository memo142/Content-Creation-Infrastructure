# المرحلة ٤: المونتاج والإنتاج

المرحلة دي بتاخد الصوت والصور وتطلع الفيديو النهائي، وبتضيف الترجمة لو محتاج.

## الأدوات

**FFmpeg** — LGPL-2.1+ وأجزاء اختيارية GPL — https://github.com/FFmpeg/FFmpeg
المحرك الأساسي. بيحوّل، بيقص، بيضغط، بيضيف ترجمة، وبيجمع صور وصوت في فيديو.

**MoviePy** — MIT — https://github.com/Zulko/moviepy
مونتاج برمجي ببايثون فوق FFmpeg. بيستخدم لما تحتاج منطق: تكرار مشهد، إضافة نصوص في أوقات معينة، تجميع حسب قايمة.

**auto-editor** — The Unlicense — https://github.com/WyattBlue/auto-editor
قص فترات السكوت تلقائيًا. ترخيصه The Unlicense، يعني ملكية عامة.

**WhisperX** — BSD-2-Clause — https://github.com/m-bain/whisperX
تفريغ بتوقيت لكل كلمة، وده اللي بيخلي حرق الترجمة مظبوط. بنستخدمه من غير تحديد المتكلمين. تحديد المتكلمين اختياري ومحتاج توكن Hugging Face مجاني بيتحفظ بره المستودع.

**Argos Translate** — MIT — https://github.com/argosopentech/argos-translate
ترجمة بدون إنترنت.

**LibreTranslate** — AGPL-3.0 — https://github.com/LibreTranslate/LibreTranslate
خدمة ترجمة محلية بواجهة API.

## الكود

| الملف | بيعمل إيه |
|---|---|
| `code/image_audio_to_video.py` | لكل مشهد: صورة + ملف صوت -> مقطع، وبعدين يدمجهم في فيديو واحد |
| `code/add_subtitles.py` | يضيف الترجمة محروقة أو كمسار منفصل |

أمثلة:

```bash
python code/image_audio_to_video.py --images visuals --audio voice/parts --out out/final.mp4 --size 1080x1920 --fps 30
python code/add_subtitles.py --video out/final.mp4 --srt subs/ar.srt --out out/final_subbed.mp4
```

## إزاي بتشتغل مع باقي المراحل

- `visuals/*.png` + `voice/parts/*.wav` -> `code/image_audio_to_video.py` -> `out/final.mp4`
- `subs/ar.srt` -> `code/add_subtitles.py` يحرقها أو يضيفها كمسار منفصل
- الترجمة للغات تانية -> Argos Translate أو LibreTranslate قبل الإضافة

## القالب

افتح `workflow-video.md`.
