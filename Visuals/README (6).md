# المرحلة ٣: الصور والمرئيات

المرحلة دي بتحوّل قايمة الصور اللي في `script.md` لصور جاهزة بمقاس الفيديو.

## الأدوات

**ComfyUI** — GPL-3.0 — https://github.com/comfyanonymous/ComfyUI
توليد صور بنظام عقد: بتبني خط الإنتاج مرة واحدة، وبعدها بتعيد استخدامه. الأنسب لو عايز تسلسل ثابت لكل فيديو.

**InvokeAI** — Apache-2.0 — https://github.com/invoke-ai/InvokeAI
توليد صور بواجهة أسهل للمبتدئ، وفيه أدوات تحرير جوه الواجهة.

**Stable Diffusion WebUI** — AGPL-3.0 — https://github.com/AUTOMATIC1111/stable-diffusion-webui
الواجهة الأشهر وفيها إضافات كتير. ترخيصها AGPL، وده بيحط التزامات إضافية لو عدّلت فيها ووزّعتها كخدمة على الشبكة.

**rembg** — MIT — https://github.com/danielgatis/rembg
إزالة خلفية الصور، مفيدة لو هتحط الشخصية أو العنصر على خلفية مخصصة.

**OpenCV** — Apache-2.0 — https://github.com/opencv/opencv
قص وتغيير مقاس ومعالجة برمجية.

**Pillow** — MIT-CMU — https://github.com/python-pillow/Pillow
أبسط طريقة لتغيير مقاس الصور وتحويل الصيغ ببايثون.

**ImageMagick** — ImageMagick License — https://github.com/ImageMagick/ImageMagick
تحويل وتغيير مقاسات دفعة صور بأمر واحد من التيرمنال.

## الكود

`code/fit_vertical.py` بيظبط كل صور مجلد على مقاس فيديو واحد (افتراضي 1080x1920) من غير ما يمدّد الصورة:

```bash
python code/fit_vertical.py --indir visuals/raw --outdir visuals --size 1080x1920
```

## إزاي بتشتغل مع باقي المراحل

- `script.md` فيه `[صورة مقترحة: وصف]` -> ComfyUI أو InvokeAI -> `visuals/img001.png`
- `img001.png` -> rembg (لو محتاج خلفية شفافة) -> خلفية جديدة -> `visuals/img001.png`
- الصور النهائية -> `Video_Automation/` تتحول لمشاهد

خلي أسماء الصور مرقّمة بالترتيب (`img001.png`, `img002.png`)، عشان المونتاج يمشي عليها بالترتيب من غير ما تكتب كل ملف باسمه.

## القالب

افتح `workflow-visuals.md`.
