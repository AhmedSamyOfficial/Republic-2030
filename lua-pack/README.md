# Republic 2030 — Lua/Luau gameplay pack

هذه الحزمة تحتوي طبقة منطق قابلة لإعادة الاستخدام للقرارات والدورات والأحداث. صيغت الملفات بأسلوب Lua محافظ ومتوافق مع Lua 5.3+ ومعظم بيئات Luau، ولا تعتمد على API خاص بـRoblox.

| المسار | الوظيفة |
|---|---|
| `scripts/game.lua` | حالة الدولة، القرارات، الشرعية، الاستقرار، الأمن الغذائي والخزانة |
| `scripts/scenario_runtime.lua` | تشغيل الأحداث واختيار القرارات وتطبيق التأثيرات |
| `content/content350/data/` | كتالوج الدول والأحداث المشترك |

## الاستخدام

```lua
local Game = require("scripts.game")
local ScenarioRuntime = require("scripts.scenario_runtime")

local game = Game.new("EGY")
local ok, err = game:applyDecision("protect_food_reserve")
assert(ok, err)
game:advanceTurn()
print(game:summary().legitimacy)
```

## ربط C++

ينبغي أن يستضيف محرك C++ Lua أو Luau عبر واجهة محدودة: `getState`, `applyDecision`, `advanceTurn`, و`emitEvent`. لا يُسمح للسكربت بالوصول المباشر إلى الملفات أو الشبكة أو أوامر النظام. يستخدم C++ نفس JSON الموجود في Android لضمان عدم اختلاف بيانات الدول بين النسختين.

هذه الحزمة لا تدّعي أنها port رسومي كامل للعبة Android. إنشاء نسخة Windows كاملة يحتاج طبقة عرض وصوت وإدخال أصلية فوق هذه النواة، ثم بناء مستقل لكل معمارية.
