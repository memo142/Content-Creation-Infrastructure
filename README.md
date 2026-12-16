# البنية التحتية الدائمة لصناعة المحتوى

المستودع ده بيجمع الأدوات المجانية والمفتوحة المصدر اللي بنستخدمها في دورة صناعة الفيديو كاملة: من الفكرة، للسكريبت، للتعليق الصوتي، للصور، للمونتاج، للفيديو النهائي. كل أداة هنا متحقق منها: المستودع موجود على GitHub فعلًا، والترخيص مكتوب من صفحة المستودع نفسها.

الهدف إنك متحتاجش تدفع اشتراك شهري ولا تفتح خمس برامج. كل مرحلة ليها مجلد فيه شرح الأداة، قالب تشغيل جاهز، وكود بسيط بيشتغل من غير تعديل كبير.

## الخريطة

| المرحلة | المجلد | اللي بيحصل فيه |
|---|---|---|
| ١. الفكرة والبحث والسكريبت | `Scripts/` | توليد أفكار، ترتيب البحث، كتابة سكريبت الفيديو |
| ٢. الصوت | `Audio/` | تحويل النص لتعليق صوتي، تنقية الصوت، تفريغ الكلام لنص |
| ٣. الصور والمرئيات | `Visuals/` | توليد صور، إزالة خلفية، تجهيز الصور بمقاس الفيديو |
| ٤. المونتاج والإنتاج | `Video_Automation/` | تجميع الفيديو برمجيًا، الترجمة، إنتاج الملف النهائي |

## خط الإنتاج

```
فكرة  ->  script.md  ->  تعليق صوتي.wav  ->  تنقية الصوت  ->  صور/مشاهد  ->  مونتاج  ->  final.mp4
         (Scripts)        (Audio)             (Audio)          (Visuals)      (Video_Automation)
```

الملفات الوسيطة بتخلي كل مرحلة تشتغل لوحدها، ولو عايز تعيد مرحلة واحدة متحتاجش تعيد اللي بعدها من الأول. الشكل المقترح لمشروع واحد:

```
project-name/
  script.md              السكريبت النهائي
  voice/voice_raw.wav    التعليق الصوتي الخام
  voice/voice_clean.wav  الصوت بعد التنقية
  voice/parts/           الصوت مقسّم فقرة لكل مشهد
  visuals/img001.png     الصور أو المشاهد بالترتيب
  subs/ar.srt            الترجمة أو التفريغ
  out/final.mp4          الفيديو النهائي
```

## الأدوات: المجموعة الأساسية

كلهم مجانيين ومفتوحين المصدر. الترخيص مكتوب باسمه الحقيقي زي ما هو على صفحة كل مستودع.

| الأداة | الوظيفة | الترخيص | المستودع |
|---|---|---|---|
| Ollama | تشغيل نماذج لغوية محليًا: أفكار، بحث، صياغة سكريبت | MIT | https://github.com/ollama/ollama |
| OpenAI Whisper | تفريغ الكلام لنص وملفات ترجمة | MIT | https://github.com/openai/whisper |
| faster-whisper | نفس وظيفة Whisper بس أسرع وأخف على الجهاز | MIT | https://github.com/SYSTRAN/faster-whisper |
| WhisperX | تفريغ بتوقيت لكل كلمة، أساسي بدون تحديد المتكلمين | BSD-2-Clause | https://github.com/m-bain/whisperX |
| Kokoro | تحويل النص لتعليق صوتي | Apache-2.0 | https://github.com/hexgrad/kokoro |
| Piper | تحويل النص لصوت محلي وسريع | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Coqui TTS | تحويل النص لصوت، بديل فيه أصوات كتير | MPL-2.0 | https://github.com/coqui-ai/TTS |
| DeepFilterNet | تنقية الصوت وإزالة الضوضاء | MIT أو Apache-2.0 (dual) | https://github.com/Rikorose/DeepFilterNet |
| Demucs | فصل الصوت عن الموسيقى أو الخلفية | MIT | https://github.com/facebookresearch/demucs |
| rembg | إزالة خلفية الصور | MIT | https://github.com/danielgatis/rembg |
| ComfyUI | توليد صور بنظام العقد (nodes) | GPL-3.0 | https://github.com/comfyanonymous/ComfyUI |
| InvokeAI | توليد صور بواجهة أسهل للمبتدئ | Apache-2.0 | https://github.com/invoke-ai/InvokeAI |
| Stable Diffusion WebUI | توليد صور بواجهة الويب المعروفة | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| FFmpeg | محرك الصوت والفيديو الأساسي: قص، دمج، ضغط، ترجمة | LGPL-2.1+ وأجزاء اختيارية GPL | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج برمجي ببايثون فوق FFmpeg | MIT | https://github.com/Zulko/moviepy |
| auto-editor | قص فترات السكوت تلقائيًا | The Unlicense | https://github.com/WyattBlue/auto-editor |
| Argos Translate | ترجمة بدون إنترنت | MIT | https://github.com/argosopentech/argos-translate |
| LibreTranslate | ترجمة كخدمة محلية | AGPL-3.0 | https://github.com/LibreTranslate/LibreTranslate |
| OpenCV | معالجة صور وفيديو برمجيًا | Apache-2.0 | https://github.com/opencv/opencv |

## أدوات مساعدة

| الأداة | الوظيفة | الترخيص | المستودع |
|---|---|---|---|
| Pillow | معالجة صور ببايثون | MIT-CMU | https://github.com/python-pillow/Pillow |
| ImageMagick | تغيير مقاسات وتحويل صيغ صور بأوامر سريعة | ImageMagick License | https://github.com/ImageMagick/ImageMagick |

## الكود الجاهز

كل مجلد فيه `code/` بسكريبتات قصيرة تشتغل من سطر الأوامر:

| الملف | بيعمل إيه |
|---|---|
| `Scripts/code/ollama_script.py` | يبعت طلب لنموذج Ollama محلي ويحفظ الرد في ملف |
| `Audio/code/tts_piper.py` | يحوّل كل فقرة لملف wav بـPiper |
| `Audio/code/transcribe_srt.py` | يفرّغ الصوت ويطلع ملف srt بتوقيتات |
| `Audio/code/clean_audio.py` | تسوية مستوى الصوت وتنقيته بـFFmpeg وDeepFilterNet |
| `Visuals/code/fit_vertical.py` | يظبط كل الصور على مقاس فيديو واحد |
| `Video_Automation/code/image_audio_to_video.py` | يجمع صورة وصوت لكل مشهد ويطلع فيديو واحد |
| `Video_Automation/code/add_subtitles.py` | يضيف الترجمة على الفيديو |

كل ملف فيه `--help` بيشرح المتغيرات. المتطلبات: بايثون ٣.١٠+، وFFmpeg في الـPATH، وباقي الأدوات على حسب السكريبت اللي بتستخدمه.

## قبل ما تبدأ

- بايثون 3.10 أو أحدث.
- FFmpeg متسطّب على الجهاز ومتاح في الـPATH.
- مساحة تخزين كافية: نماذج الصور والتوليد بتاخد جيجابايتات.
- كارت شاشة (GPU) مش إلزامي، بس بيفرق في توليد الصور. لو مفيش، ابدأ بالنماذج الأخف.

خطوات التنصيب التفصيلية لكل أداة في صفحة المستودع بتاعها.

## قاعدة الأسرار

مفيش أي مفتاح أو باسورد أو توكن في المستودع ده، ولا لازم يكون. أي إعداد محلي فيه سر يتحط في `.env`، و`.gitignore` بيتجاهله فمش هيرفع بالغلط. الأدوات اللي هنا بتشتغل محليًا من غير مفاتيح مدفوعة.

استثناء واحد: WhisperX لو استخدمت تحديد المتكلمين (diarization) بيحتاج توكن Hugging Face مجاني. ده اختياري، والتوكن بيتحفظ على جهازك في متغير بيئة أو `.env`، مش في المستودع.

## ملاحظة عن الأوامر

الأوامر في القوالب أمثلة عملية قصيرة. أي أداة بتتغير أوامرها مع الإصدارات، فراجع صفحة المستودع قبل أول تشغيل.

## أسئلة مفتوحة

1. الجهاز اللي الشغل هيتم عليه: ويندوز ولا لينكس ولا ماك؟ وفيه كارت شاشة؟ ده بيحدد أنهي أداة توليد صور نختارها كنموذج أساسي.
2. الصوت المطلوب: رجالي ولا نسائي، فصحى ولا عامية؟
3. على أنهي منصة النشر الأساسية؟ المقاس وطريقة الترجمة بيتغيروا حسب المنصة.
4. محتاج سكريبت جاهز لمرحلة معينة غير اللي موجودين في `code/`؟
