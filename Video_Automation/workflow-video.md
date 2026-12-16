# قالب تشغيل: من الصور والصوت للفيديو النهائي

## الهدف
`out/final.mp4` بمقاس الفيديو، والصوت متزامن مع الصور، والترجمة مضبوطة.

## المدخلات
- `visuals/img001.png` لحد آخر مشهد.
- `voice/voice_clean.wav`.
- `subs/ar.srt` لو فيه ترجمة.

## الخطوات

### ١. اعرف مدة الصوت
```bash
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1 voice/voice_clean.wav
```

### ٢. فيديو بسيط من صورة وصوت
```bash
ffmpeg -loop 1 -i visuals/img001.png -i voice/voice_clean.wav -c:v libx264 -tune stillimage -c:a aac -shortest out/shot001.mp4
```

### ٣. مشاهد متتابعة
كرر الخطوة لكل مشهد، وخلي مدة كل مشهد مساوية لمدة الفقرة بتاعته من الصوت.

### ٤. دمج المشاهد
اكتب أسماء مقاطع الفيديو في ملف `out/list.txt` سطر لكل ملف، وبعدها:
```bash
ffmpeg -f concat -safe 0 -i out/list.txt -c copy out/final.mp4
```

### ٥. الترجمة
حرق الترجمة جوه الفيديو:
```bash
ffmpeg -i out/final.mp4 -vf "subtitles=subs/ar.srt" -c:a copy out/final_subbed.mp4
```

أو ضيّفها كمسار منفصل يقدر المتفرج يشغّله أو يطفيه.

### ٦. مراجعة
اتفرج على الفيديو كامل قبل النشر. راجع الصوت في أول ٣ ثواني وآخر ٣ ثواني، وسلامة الترجمة.

## المخرجات
`out/final.mp4`

## تشيك ليست
- [ ] الصوت متزامن مع الصور.
- [ ] مفيش مشهد أطول أو أقصر من كلامه.
- [ ] الترجمة ظاهرة وبتتقري.
- [ ] المقاس والـfps مناسبين للمنصة اللي هتنشر عليها.

## أسئلة
- على أنهي منصة النشر الأساسية؟ المقاس وطريقة الترجمة بيتغيروا حسب المنصة.
