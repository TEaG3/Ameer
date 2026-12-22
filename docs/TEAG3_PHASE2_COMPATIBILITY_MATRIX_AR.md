# مصفوفة توافق TEaG3/Ameer — سجل متعدد الإصدارات

**تاريخ المراجعة:** 2026-12-22  
**النطاق:** سجل أدلة PS4 وPS5 للبوابة، وليس شهادة توافق أو إصدار تفعيل.

## منهجية التسجيل

تستقبل البوابة رقم Firmware يدوياً وتبحث عن سجل مطابق أو نطاق موثق. إذا لم يوجد سجل، تعرض «لا توجد بيانات موثوقة». هذا لا يعني استحالة وجود ثغرة؛ بل يعني أن Ameer لا يملك دليلاً موثقاً.

الحالات:
- `upstream-claimed`: دعم معلن من المشروع الأصلي، لم يختبره Ameer.
- `alpha-experimental`: إصدار تجريبي مع مخاطر وعدم استقرار.
- `research-only`: دليل بحثي جزئي لا يثبت Kernel/HEN.
- `private-claim-unverified`: ادعاء خاص أو عرض غير منشور، غير قابل لإعادة الاختبار العام.
- `untested` / `unknown`: لا توجد أدلة كافية.
- `unsupported-by-current-evidence`: لا يوجد دليل حالي يسمح بإعلان الدعم.

## PS5

| Firmware | أحدث دليل عام تمت مراجعته | حالة Ameer |
|---|---|---|
| 1.00–6.99 | لا يوجد في ملفات Ameer/المصادر المراجعة مسار موثق لهذا النطاق | غير مثبت |
| 7.00–13.60 | Relapse يعلن نطاقاً حتى 13.60؛ AniketosHEN يعلن 4.03–13.60 | دعم معلن من المصدر، غير مختبر داخل Ameer |
| 14.00 | Kraken/Inkjet منشور كمسار تجريبي عبر User's Guide، مع HEN معدل محلياً. تحذيرات Safe Mode وإعادة تثبيت النظام وفقد البيانات منشورة | Alpha / Experimental |
| 14.10 | Kraken/Inkjet يعلن دعمه، لكن الأدلة على ميزات HEN والحزم أضيق ولا تبرر تعميم نتائج 14.00 | Alpha / Experimental |
| 14.20 | تقارير عن userland/Remote Lua Loader؛ لا تثبت Kernel exploit أو HEN متكاملاً. مدخل WebKit في Kraken موصوف بأنه patched ابتداءً من 14.20 | Research-only |
| 14.22–14.23 | تقارير عن عروض/ادعاءات خاصة، دون سلسلة عامة قابلة لإعادة الإنتاج ضمن المصادر المراجعة | Private claim unverified |
| 14.40 | ادعاء مطور عن نجاح خاص، دون إصدار عام مستقل قابل للاختبار | Private claim unverified |
| 14.42 | آخر إصدار نظام PS5 أُعلن عنه في 15 ديسمبر 2026؛ توجد ادعاءات بأن مساراً خاصاً لا يزال متوافقاً، دون حزمة عامة موثقة | Private claim unverified |
| أعلى من 14.42 | لا توجد بيانات مراجعة | Unknown |

### Kraken / Inkjet

المستودع: https://github.com/MotoSquid/PS5-Kraken-Jailbreak

- يعلن 14.00 و14.10 فقط.
- يصف نفسه بأنه Early Alpha/Beta.
- يحتاج مسار User's Guide إلى صفحة مستضافة على الشبكة المحلية؛ ليس صفحة مستقلة تعمل بلا مكونات مساعدة.
- تحذر تقارير المشروع من حالات Safe Mode قد تتطلب إعادة تثبيت النظام مع فقدان بيانات المستخدم.
- لا يثبت نجاح HEN وجود دعم عام لجميع الألعاب أو FPKG.
- نسخة AniketosHEN المستخدمة على 14.x منفذ معدل محلياً؛ لا تساوي نطاق المشروع الأصلي الرسمي.
- لا يُعمم أي اختبار على Firmware آخر.

### Relapse وAniketosHEN

- Relapse: https://github.com/ntfargo/Relapse-Exploit — النطاق المعلن حتى 13.60.
- AniketosHEN: https://github.com/xS3Cx/AniketosHEN — النطاق الرسمي المعلن 4.03–13.60.
- لا تعني هذه الادعاءات أن Ameer دمج السلسلة أو اختبرها على جهاز.

## PS4

| Firmware | الدليل | حالة Ameer |
|---|---|---|
| أقل من 4.74 | خارج النطاق المعلن في README المفحوص | خارج نطاق Ameer المعلن؛ لا حكم على بقية المشاريع |
| 4.74–14.04 | README الخاص بـnexHEN يعلن هذا النطاق ويشترط مدخل exploit مناسباً | Upstream-claimed؛ لا يوجد اختبار لكل إصدار في Ameer |
| أعلى من 14.04 | خارج النطاق المعلن | Unsupported-by-current-evidence |

## طريقة التوسع إلى كل الإصدارات

1. إدخال رقم Firmware بدقة في البوابة.
2. البحث عن دليل مستقل لكل طبقة: مدخل المتصفح، userland، kernel، HEN، ميزات النظام.
3. تسجيل المصدر الأصلي وتاريخ المراجعة وحدود الاختبار.
4. إبقاء الإصدار Unknown أو Research-only حتى ظهور مصدر عام قابل للتحقق.
5. لا يُعلن Ameer support قبل بناء منفصل واختبار تكامل موثق واختبار جهاز مناسب.
6. لا يتم تنزيل أو تشغيل ملفات تنفيذية من مصادر غير مدققة، ولا تعرض الواجهة زر تفعيل غير مثبت.

## حالة تنفيذ البوابة

- صفحة RTL ثابتة في `portal/index.html`.
- سجل بيانات مستقل في `portal/data/compatibility.json`.
- البحث يتم بإدخال Firmware يدوياً، مع مطابقة النطاقات المسجلة.
- سيتم نشر `portal/` عبر GitHub Actions / GitHub Pages بعد تفعيل Pages في إعدادات المستودع إذا لم يكن مفعلاً.
- لا يوجد حالياً ادعاء بأن Ameer يفعّل كل الإصدارات؛ السجل يميز بين المعلن والتجريبي والخاص وغير المعروف.

## مصادر حديثة

- Kraken / Inkjet status: https://www.f0il.com/kraken-brings-a-public-homebrew-jailbreak-to-ps5-firmware-14-00-and-14-10-but-its-author-warns-of-forced-system-resets/
- Kraken upstream: https://github.com/MotoSquid/PS5-Kraken-Jailbreak
- Relapse: https://github.com/ntfargo/Relapse-Exploit
- AniketosHEN: https://github.com/xS3Cx/AniketosHEN
- 14.20 userland reporting: https://twistedvoxel.com/ps5-firmware-14-20-exploit-discovered-hours-after-rollout/
- 14.40 private claim reporting: https://www.gamesradar.com/games/ps5s-latest-firmware-has-been-jailbroken-its-claimed-in-what-hackers-are-calling-the-finale-for-cracking-the-system/
- 14.42 update and private claim context: https://www.gamesradar.com/hardware/new-ps5-update-drops-days-after-hackers-apparently-jailbroke-the-previous-firmware-amid-dwindling-motivation-to-keep-up-with-sonys-patches/
