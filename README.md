# Republic 2030

لعبة استراتيجية جيوسياسية ومحاكاة لإدارة دولة بعد تحول سياسي في عام 2030. هذا المستودع يحفظ المصادر النهائية لكل منصة في مسارات منفصلة، بينما تحفظ الملفات التنفيذية الكبيرة داخل إصدارات GitHub مستقلة.

## الإصدارات النهائية 26.0.0

| المنصة | الإصدار | التحميل |
|---|---|---|
| Android | 26.0.0 | [صفحة إصدار Android](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/android-v26.0.0) |
| Windows x86 | 26.0.0 | [صفحة إصدار Windows x86](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/windows-x86-v26.0.0) |
| Windows x64 | 26.0.0 | [صفحة إصدار Windows x64](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/windows-x64-v26.0.0) |
| Windows ARM64 | 26.0.0 | [صفحة إصدار Windows ARM64](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/windows-arm64-v26.0.0) |
| NVDA | 26.0.0 | [صفحة إصدار NVDA](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/nvda-v26.0.0) |
| Jieshuo Plus / Lua | 26.0.0 | [صفحة إصدار Lua](https://github.com/almustasharahmedsamy/Republic-2030/releases/tag/lua-v26.0.0) |

## هيكل المصدر

يوجد مصدر Android داخل `android/source`، ومصدر Windows C++ داخل `windows/cpp`، مع مجلد مستقل لكل معمارية. توجد إضافة NVDA ومصدر Python داخل `nvda`، بينما توجد طبقة Lua/Luau داخل `lua`. ملفات البناء الكبيرة والنسخ النهائية تُرفق في GitHub Releases حتى يبقى تاريخ Git قابلاً للتنزيل والعمل.

## ملاحظات التثبيت

يستخدم Windows المثبت المناسب لمعمارية الجهاز. يحتاج إصدار NVDA إلى NVDA مثبتاً على Windows، بينما يعمل إصدار Jieshuo Plus كحزمة Lua/Luau مخصصة للقارئ وفق طريقة تثبيت الإضافات المدعومة في إصدار القارئ المستخدم. يجب فحص بصمة SHA-256 قبل التوزيع.

## المطور والرخصة

المطور: **أحمد سامي**. الاستخدام غير التجاري مسموح وفق `LICENSE-REPUBLIC-2030.md`. أي استخدام تجاري أو إعادة بيع أو إعادة ترخيص يحتاج موافقة وترخيصاً تجارياً مكتوباً من المطور.
