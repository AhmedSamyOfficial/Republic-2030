# دليل اختبار الصوت في Republic 2030

## الهدف

يجب اختبار الصوت على أربع طبقات متتابعة: سلامة الملفات داخل حزمة `assets/content350`، صحة منطق Kotlin، دورة حياة Android، ثم الاختبار اليدوي على جهاز حقيقي. نجاح طبقة واحدة لا يثبت نجاح الطبقات الأخرى؛ فقد تكون الملفات موجودة لكن لا يمكن لـ`MediaPlayer` فتحها، أو يعمل التشغيل ثم يستمر بعد مغادرة الشاشة، أو تعمل الموسيقى وتفشل المؤثرات بسبب الكتم أو فقدان مورد `raw`.

## 1. اختبار بنية الحزمة قبل تشغيل التطبيق

يُشغّل الفحص الموجود في:

```bash
python3 tools/validate_content_pack.py
```

يجب أن تظهر نتيجة `PASS`، وأن تتضمن على الأقل 193 سيناريو دولة، و240 حدثاً، و11 مقطوعة MP3. كما يجب أن يتطابق SHA-256 لكل ملف مع القيمة المسجلة في:

```text
app/src/main/assets/content350/content_manifest.json
```

للتحقق من نوع الملفات الصوتية فعلياً:

```bash
for f in app/src/main/assets/content350/audio/music/*.mp3; do
  ffprobe -v error -show_entries format=format_name,duration \
    -of default=noprint_wrappers=1 "$f"
done
```

المتوقع هو `format_name=mp3` ومدة لا تقل تقريباً عن 150 ثانية لكل مقطع. لا تعتمد على الامتداد وحده؛ كانت هناك حالة سابقة لملفات MP3 تحمل امتداد WAV، ولذلك يجب أن يكون الفحص قائماً على محتوى الملف.

## 2. اختبار AssetLoader

يختبر هذا المستوى أن المسار يُحل من خلال manifest، وأن الملف المفقود لا يؤدي إلى crash غير مفهوم، وأن البصمة تمنع استخدام ملف تالف.

سيناريوهات النجاح الأساسية هي:

| السيناريو | الإجراء | النتيجة المتوقعة |
|---|---|---|
| manifest موجود | إنشاء `AssetLoader(context)` وقراءة `manifest` | تظهر `packId` و`version` وتكون قائمة الملفات غير فارغة |
| صورة موجودة | استدعاء `decodeBitmap("art/hires/strategic_world_map_2030.png")` | ترجع Bitmap غير فارغة |
| بيانات موجودة | استدعاء `readText("data/event_deck.json")` | يرجع JSON صالحاً |
| ملف غير معلن | استدعاء `resolve("missing/file.mp3")` | استثناء واضح، وليس مساراً عشوائياً |
| بصمة غير صحيحة | تغيير نسخة اختبارية من ملف ثم استدعاء `verify` | فشل صريح برسالة checksum mismatch |
| ضغط APK | محاولة فتح MP3 عبر `openFd` | إذا فشل، ينتقل المشغل إلى نسخ الملف في `cacheDir` |

يجب ألا تُستدعى `readBytes` للصور الكبيرة داخل Compose بصورة متكررة؛ تحميل الصور يكون عبر stream و`BitmapFactory`، بينما تستخدم `readBytes` للـJSON والتحقق أو للملفات الصغيرة.

## 3. اختبار ContentMusicPlayer

### حالات التشغيل الأساسية

أنشئ شاشة اختبار داخل build التطويري تحتوي على زر لكل قيمة من `RoomAsset`. عند الضغط على الزر يجب تنفيذ:

```kotlin
runtime.music.play(RoomAsset.WAR_COMMAND)
```

ويجب التحقق من التالي:

1. يبدأ مقطع غرفة العمليات مرة واحدة.
2. لا يُنشأ `MediaPlayer` جديد إذا ضغط المستخدم الزر نفسه والمقطع يعمل بالفعل.
3. عند الانتقال إلى `RoomAsset.PARLIAMENT` يتوقف المقطع السابق ويبدأ مقطع البرلمان.
4. يظل المقطع في loop عند انتهاء المدة.
5. لا يتغير مستوى الصوت إلى قيمة خارج المجال `0f..1f`.
6. عند `setMuted(true)` يتوقف الصوت مؤقتاً، وعند `setMuted(false)` يستأنف المقطع الحالي.
7. عند `release()` يتحرر `MediaPlayer` ولا يحاول التطبيق تشغيله بعد ذلك.

### اختبار التشغيل من asset غير مضغوط

عندما يكون الملف غير مضغوط، يستخدم المشغل:

```kotlin
val descriptor = assets.openFd(path)
mediaPlayer.setDataSource(
    descriptor.fileDescriptor,
    descriptor.startOffset,
    descriptor.length,
)
```

يجب فحص Logcat بحثاً عن أخطاء `setDataSource` أو `prepare`. إعداد Gradle يفضّل أن يحتوي على:

```kotlin
android {
    androidResources {
        noCompress += listOf("mp3", "wav", "png")
    }
}
```

### اختبار fallback عند ضغط الملف

لإثبات أن fallback يعمل، ابنِ نسخة اختبارية تسمح بضغط MP3 أو انسخ مقطعاً إلى asset مضغوط. يجب أن يفشل `openFd` داخلياً، ثم ينسخ `ContentMusicPlayer` الملف إلى:

```text
context.cacheDir/content350_<filename>
```

ثم يبدأ التشغيل من المسار المحلي. لا تعتبر وجود الملف في `cacheDir` نجاحاً وحده؛ النجاح هو سماع التشغيل وعدم حدوث `IllegalArgumentException` أو `IOException`.

### اختبار التبديل السريع

نفّذ التتابع التالي بسرعة:

```kotlin
player.play(RoomAsset.WAR_COMMAND)
player.play(RoomAsset.PARLIAMENT)
player.play(RoomAsset.TECHNOLOGY)
player.play(RoomAsset.WAR_COMMAND)
```

يجب ألا يبقى أكثر من مشغل واحد فعالاً، وألا يظهر صوتان متداخلان. راقب Logcat وMemory Profiler، ثم كرر التبديل 50 مرة. لا ينبغي أن يرتفع عدد كائنات `MediaPlayer` مع كل دورة.

## 4. اختبار ContentSoundEffects

المؤثرات القصيرة تستخدم موارد `res/raw` و`SoundPool`، وليست مقاطع `content350` الطويلة. في النسخة الحالية ترتبط الأسماء:

| AudioCue | المورد |
|---|---|
| `TAP` | `operation_success` |
| `CONFIRM` | `operation_success` |
| `SUCCESS` | `operation_success` |
| `WARNING` | `operation_alert` |
| `CRISIS` | `operation_alert` |

الاختبار اليدوي يجب أن يتأكد من أن كل زر لا يخلق `SoundPool` جديداً. اضغط زر القرار 30 مرة، ثم تحقق من عدم وجود تقطع شديد أو زيادة استهلاك الذاكرة. اختبر أيضاً `setMuted(true)`؛ يجب ألا يصدر أي مؤثر، ثم `setMuted(false)` ويجب أن يعود التشغيل.

يجب إضافة listener للتحميل في نسخة الإنتاج إذا كانت المؤثرات أكبر أو أكثر عدداً. أما الموارد الصغيرة الحالية فيمكن تحميلها في الإنشاء، مع إبقاء `release()` إلزامياً.

## 5. اختبار دورة حياة Android

اختبر الحالات التالية على جهاز حقيقي أو محاكي:

| الحالة | الخطوات | معيار النجاح |
|---|---|---|
| دوران الشاشة | تشغيل موسيقى ثم تدوير الجهاز | لا يوجد تداخل بين مشغلين ولا فقد غير متوقع للإعداد |
| الانتقال بين الشاشات | غرفة حرب ثم برلمان ثم اقتصاد | يوقف كل انتقال المقطع السابق ويشغل الجديد |
| الخلفية | تشغيل الموسيقى ثم الضغط Home لمدة 20 ثانية | السلوك مطابق لقرار التطبيق؛ لا يستمر سراً إذا لم يُطلب ذلك |
| عودة التطبيق | العودة بعد الخلفية | يعود الصوت وفق حالة الكتم ودورة الحياة |
| مكالمة أو صوت آخر | تشغيل صوت نظام أو فيديو قصير | لا يحدث تضخيم أو تداخل دائم |
| إغلاق الشاشة | قفل الجهاز ثم فتحه | لا crash ولا بقاء لمورد محجوز |
| خروج قسري | إعادة إنشاء Activity | لا توجد مراجع قديمة إلى Activity أو Context غير لازم |

استخدم `context.applicationContext` داخل الخدمات طويلة العمر، ولا تحتفظ بمرجع مباشر إلى Activity.

## 6. اختبار الذاكرة والأداء

تُقاس الذاكرة أثناء التبديل بين الغرف عالية الدقة لأن Bitmap بحجم 4096×2304 قد يستهلك عشرات الميجابايت عند فك ضغطه. يجب عرض Bitmap واحد أو عدد محدود، وتحريره عند مغادرة الشاشة. استخدم Android Studio Memory Profiler أو `adb shell dumpsys meminfo com.republic2030.game` بعد تكرار التبديل.

معايير القبول المقترحة هي ألا يحدث `OutOfMemoryError` بعد 30 دورة تبديل، وألا يستمر نمو الذاكرة بلا استقرار، وألا يتجمد الخيط الرئيسي أثناء تحميل صورة أو JSON. لا تستدعِ `decodeBitmap` في `onClick` على Main Thread؛ `ContentAssetImage` يستخدم `Dispatchers.IO` لهذا السبب.

## 7. اختبار Compose والتفاعل

يجب أن تكون `ContentRuntimeProvider` موجودة مرة واحدة حول جذر اللعبة. إذا استُدعيت الشاشة خارجها، فالفشل الصحيح هو رسالة واضحة من `LocalContentRuntime` أثناء التطوير. لا تُنشئ `ContentRuntime` داخل كل بطاقة أو داخل كل recomposition.

عند إعادة تركيب الشاشة، يجب أن يبقى `ContentMusicPlayer` واحداً عبر `remember`، وأن يكون تشغيل الموسيقى مربوطاً بـ`LaunchedEffect(room)` لا بجسم Composable مباشرة. يجب أن تكون صورة fallback متاحة للغرف القديمة عند غياب الأصل الجديد.

## 8. اختبار اللغة وإمكانية الوصول

غيّر لغة الجهاز أو إعداد اللغة داخل اللعبة أثناء وجود صوت يعمل. يجب ألا يعيد ذلك إنشاء مشغلات متعددة. اختبر أسماء الغرف العربية الطويلة على الأزرار، وفعّل TalkBack أو قارئ الشاشة؛ يجب أن تحتوي الصور على `contentDescription`، ويجب أن تُعلن أزرار الغرف باسم الغرفة لا بمسار الملف.

## 9. اختبار قبول نهائي قبل إصدار APK

لا يُسلّم الإصدار قبل إكمال التسلسل التالي:

```bash
python3 tools/validate_content_pack.py
./gradlew testDebugUnitTest
./gradlew assembleDebug
/tmp/android-build-tools/android-15/apksigner verify --verbose app/build/outputs/apk/debug/app-debug.apk
/tmp/android-build-tools/android-15/zipalign -c -v 4 app/build/outputs/apk/debug/app-debug.apk
unzip -t app/build/outputs/apk/debug/app-debug.apk
```

ثم افحص APK:

```bash
unzip -l app/build/outputs/apk/debug/app-debug.apk | grep -E \
  'assets/content350/(art|audio|data|content_manifest)'
```

يجب أن يكون كل مسار في `content_manifest.json` موجوداً داخل APK، وأن تكون ملفات الصوت MP3 صحيحة، وأن تمر التوقيعات والمحاذاة وسلامة الأرشيف. أخيراً نفّذ الاختبار اليدوي على غرفة الحرب والبرلمان والاقتصاد والأزمات، ثم سجّل الإصدار وحجم الملف وSHA-256 في تقرير البناء.

## حدود النسخة الحالية

الـAPK المعاد تعبئته بحجم 350MB يحتوي الحزمة داخل `assets/content350`، لكن اختبار الربط التفاعلي الكامل يتطلب بناء المصدر بعد استعادة غلاف Gradle ودمج ملفات Kotlin الجديدة. لذلك يجب التمييز في تقرير الإصدار بين: **وجود المحتوى داخل APK**، و**تشغيله من خلال AssetLoader**، و**ظهوره فعلياً في كل شاشة**. هذه ثلاث مراحل تحقق مختلفة.
