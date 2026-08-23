# استكمال ربط Kotlin بمحمل أصول Republic 2030

## البنية المقترحة

يجب أن يكون `AssetLoader` هو الطبقة الوحيدة التي تتعامل مباشرة مع `Context.assets`. تقرأ هذه الطبقة `assets/content350/content_manifest.json`، وتتحقق من المسار والبصمة، وتفتح الصور أو البيانات أو ملفات الصوت. لا ينبغي أن تضع الشاشات مسارات نصية متفرقة أو تنشئ `MediaPlayer` بنفسها.

| الطبقة | الملف | المسؤولية |
|---|---|---|
| Manifest model | `content/ContentManifest.kt` | نماذج الملف وفهرسة المسارات |
| Asset access | `content/AssetLoader.kt` | فتح الملفات والتحقق من SHA-256 والـfallback |
| Asset catalog | `content/ContentAssetCatalog.kt` | أسماء الغرف والأطالس والموسيقى |
| Data repository | `content/ContentRepository.kt` | تحويل JSON إلى نماذج typed للدول والأحداث |
| Runtime scope | `content/ContentRuntime.kt` | مشاركة المحمل والمستودع والموسيقى داخل Compose |
| Music | `audio/ContentMusicPlayer.kt` | تشغيل MP3 متكرر وتحرير MediaPlayer |
| Effects | `audio/ContentSoundEffects.kt` | SoundPool للمؤثرات القصيرة |
| UI image | `ui/content/ContentAssetImage.kt` | تحميل Bitmap خارج الخيط الرئيسي |
| Room binding | `ui/content/RoomContentScreen.kt` | ربط صورة الغرفة بموسيقاها |

## إدخال Runtime في نقطة الدخول

يجب إحاطة جذر Compose بـ `ContentRuntimeProvider` مرة واحدة فقط:

```kotlin
setContent {
    MaterialTheme {
        ContentRuntimeProvider(this@MainActivity) {
            Republic2030App()
        }
    }
}
```

بعد ذلك تحصل أي شاشة على الخدمات عبر:

```kotlin
val runtime = LocalContentRuntime.current
val country = runtime.repository.countryByIso3("EGY")
```

## تبديل الغرف

لا تستخدم الشاشة `painterResource` مع ملفات `assets`. استخدم `RoomContentScreen(room)`. عند اختيار غرفة جديدة، يقوم `LaunchedEffect(room)` بإيقاف المسار السابق وتشغيل موسيقى الغرفة الجديدة، بينما يحمّل `ContentAssetImage` الصورة خارج الخيط الرئيسي. أما الغرف التي لم تدخل بعد إلى `content350` فتستخدم `legacyDrawableName` كمسار احتياطي.

## تشغيل الموسيقى

ملفات MP3 هي النوع الفعلي للمقاطع المولدة. يحاول المشغل أولاً استخدام `AssetFileDescriptor`، ثم ينسخ الملف إلى `cacheDir` إذا كان Gradle قد ضغطه داخل APK. يجب استدعاء `release()` عند تدمير النشاط أو الـRuntime. لا تنشئ مشغلاً جديداً عند كل إعادة تركيب Compose.

في إعداد Android، يُفضّل منع ضغط الملفات الصوتية الكبيرة:

```kotlin
android {
    androidResources {
        noCompress += listOf("mp3", "wav", "png")
    }
}
```

هذا يقلل كلفة النسخ المؤقت ويجعل `openFd()` متاحاً، مع بقاء fallback ضرورياً للنسخ التي تُبنى بأدوات مختلفة.

## ربط البيانات بالمحركات

يقرأ `ContentRepository` كتالوج الدول والأحداث مرة واحدة باستخدام `lazy`. يستدعي مجدول المحاكاة `eventsFor(turn, stability, tags)`، ثم يحول `ScenarioChoice.effects` إلى تحديثات محرك اللعبة. يجب أن يبقى JSON مصدراً للمحتوى، بينما تبقى الحسابات والقواعد داخل محركات Kotlin حتى يمكن اختبارها دون واجهة.

## قواعد الذاكرة

لا تحمّل كل صور 4096×2304 دفعة واحدة. يجب عرض صورة الغرفة الحالية فقط، وتحرير Bitmap عند مغادرة الشاشة. بيانات JSON يمكن تخزينها في الذاكرة لأنها صغيرة نسبياً، أما الصور والموسيقى فتُقرأ عند الحاجة. ينبغي مراقبة `OutOfMemoryError` على الأجهزة ذات الذاكرة المنخفضة وإجبار الصور على sampling مناسب قبل الإنتاج.

## الاختبارات المطلوبة

يجب تنفيذ اختبار manifest يتأكد من وجود كل مسار وبصمته، واختبار مستودع يتأكد من وجود 193 سيناريو على الأقل و240 حدثاً، واختبار موسيقى يتأكد من قابلية قراءة جميع MP3 ومدتها. كما يجب اختبار fallback عند حذف ملف اختياري، واختبار تبديل الغرفة عدة مرات دون تسريب `MediaPlayer`، واختبار حفظ إعداد الكتم ومستوى الصوت.

يوجد فحص محتوى قابل للتشغيل في `tools/validate_content_pack.py`. أما ترجمة Kotlin النهائية فتتطلب إعادة إنشاء غلاف Gradle الكامل الذي كان مفقوداً من المصدر بعد الاسترداد؛ لا ينبغي اعتبار APK المعاد تعبئته بديلاً عن build مصدر قابل لإعادة الإنتاج.

## حالة النسخة الحالية

تمت كتابة طبقة الربط في الملفات الجديدة تحت `app/src/main/java/com/republic2030/game/content`, `audio`, و`ui/content`. حزمة `assets/content350` موجودة داخل APK الموقع، لكن APK الموقع سابقاً بُني من الكود المترجم الموجود قبل استعادة هذه الملفات. لذلك يجب تنفيذ build مصدر كامل بعد استعادة Gradle وتسجيل أن الشاشات الجديدة فعالة، بدلاً من الاكتفاء بإعادة تعبئة ZIP.
