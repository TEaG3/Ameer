# حالة دعم متصفح PS5 في TEaG3/Ameer

**تاريخ المراجعة:** 2026-12-22  
**النطاق:** PS5 فقط. هذه مذكرة توافق علنية، وليست تعليمات استغلال أو شهادة تشغيل على جهاز.

## الخلاصة التنفيذية

وجود صفحة تُفتح داخل User's Guide لا يعني أن كسر الحماية يعمل من المتصفح وحده. يجب الفصل بين:

1. **مدخل المتصفح / WebView:** نقطة دخول تعمل ضمن بيئة المتصفح.
2. **مكوّنات مساعدة:** خدمات أو مكونات أخرى قد يتطلبها المشروع upstream.
3. **صلاحيات النظام وHEN:** مراحل منفصلة لا يثبتها مجرد تحميل صفحة ويب.
4. **تكامل Ameer:** لا يسجل على أنه مكتمل إلا بعد اختبار مستقل موثق على جهاز مناسب.

## الحالة حسب الأدلة العامة

| Firmware | دليل المتصفح العام | طبيعة التسليم | تقييم Ameer |
|---|---|---|---|
| 7.00–13.60 | Relapse / AniketosHEN upstream يعلنان مسارات ضمن هذا النطاق | يختلف حسب المشروع؛ لم يتم تدقيق استقلالية التشغيل لكل إصدار في Ameer | معلن من upstream، غير مختبر في Ameer |
| 14.00 | Kraken / Inkjet يصف واجهة إطلاق من User's Guide | يحتاج المشروع إلى companion host على الشبكة المحلية؛ ليس صفحة مستقلة تعمل وحدها | Alpha/Beta؛ غير مدمج وغير مختبر في Ameer |
| 14.10 | Kraken / Inkjet يدرجه ضمن نطاقه التجريبي | يحتاج companion host محلياً وفق README | Alpha/Beta؛ لا تعميم لنتائج 14.00 |
| 14.20 | تقارير userland / Remote Lua Loader لا تثبت سلسلة متصفح إلى HEN | لا يوجد في الأدلة المراجعة مسار متصفح عام مكتمل مثبت | Research-only |
| 14.22–14.42 | ادعاءات أو أبحاث جزئية لا تثبت سلسلة عامة قابلة لإعادة الإنتاج | غير مثبت | Private claim / research only |
| أعلى من 14.42 | لا يوجد سجل أدلة كافٍ في هذه المراجعة | غير معروف | Unknown |

## تحديث الحالة العامة لمساري 14.00 و14.10

تُظهر مراجعة README والمشكلات العامة للمشاريع الأصلية في 22 ديسمبر 2026 أن Kraken/Inkjet يصف مساراً عاماً مبنياً على مدخل User's Guide/WebView مع مكوّن مضيف محلي، ويعلن تشغيل Debug Settings وHEN على 14.00 و14.10. لذلك صُنّف المساران هنا **عامّين لكن تجريبيين (Alpha/Beta)**، وليسَا دعماً مستقراً أو تكاملاً من Ameer.

- مشروع Galberik يصف نفسه بأنه WebKit userland فقط، ويذكر أن ذلك وحده ليس jailbreak كاملاً؛ نطاقه المعلن 13.60 و14.00 و14.10، مع 14.20 وما بعده غير مدعوم في هذا المسار.
- Kraken يضيف مكونات أخرى فوق مدخل المتصفح، لكنه يحتاج companion host محلياً؛ استضافة صفحة الويب وحدها على GitHub Pages لا تكفي.
- توجد تقارير عامة عن محاولات تفشل بصورة متقطعة، كما يحذر المشروع من حالات Safe Mode قد تنتهي بإعادة تثبيت النظام وفقد بيانات المستخدم.
- ادعاء اختبار حزمة مخصصة واحدة على 14.00 لا يثبت توافق الألعاب أو حزم FPKG عموماً. أما 14.10 فلا يُعامل كأنه يملك نتائج تشغيل مطابقة لـ14.00.
- لا يوجد تكامل أو اختبار على جهاز فعلي من Ameer؛ تبقى حقول testedByAmeer=false وactivationAvailable=false.

المصادر الأصلية: [Kraken/Inkjet](https://github.com/MotoSquid/PS5-Kraken-Jailbreak) · [Galberik Userland](https://github.com/Andrew-dll/galberik-userland) · [Kraken issues](https://github.com/MotoSquid/PS5-Kraken-Jailbreak/issues)

## ملاحظات على Kraken / Inkjet

المصدر: https://github.com/MotoSquid/PS5-Kraken-Jailbreak

- يصف المشروع نفسه بأنه Early Alpha / Beta.
- يذكر PS5 14.00 و14.10، مع تحذير من حالات استعادة النظام وفقد بيانات المستخدم.
- واجهة Inkjet تعمل من User's Guide، لكن README يصف وجود companion host على الشبكة المحلية؛ لذلك لا يصح وصفه بأنه «كسر حماية من المتصفح وحده» أو «استضافة GitHub Pages مستقلة».
- يذكر المشروع أن منفذ HEN المستخدم في 14.x معدل محلياً، ولا ينبغي الخلط بين ذلك وبين نطاق AniketosHEN الرسمي.
- تقارير المشروع عن اختبارات ضيقة لا تثبت توافق الألعاب العام أو جميع أنواع الحزم.
- لم يدمج Ameer هذا المسار ولم يختبره على جهاز فعلي.

## ملاحظة عن WebKit userland

المصدر: https://github.com/Andrew-dll/galberik-userland

وجود بحث WebKit userland أو مدخل متصفح لا يثبت وحده الوصول إلى Kernel أو تشغيل HEN. وتوضح صفحة المشروع نطاقاً بحثياً منفصلاً عن سلسلة jailbreak مكتملة؛ كما تشير إلى أن 14.20 وما بعده غير مدعوم في مساره المنشور.

## بوابة Ameer: ما يجب أن تعرضه

- Firmware PS5 يدوياً، مع عدم تخمين الإصدار.
- حالة مدخل المتصفح منفصلة عن حالة Kernel/HEN.
- بيان صريح إن كان المسار يحتاج مكوّناً مساعداً محلياً.
- عدم إظهار «جاهز للتفعيل» لأي مسار تجريبي أو غير مختبر.
- لا تنزيلات تنفيذية من مصادر غير مدققة، ولا وعود بتوافق غير مثبت.
- يبقى `activationAvailableInAmeer=false` و`testedByAmeer=false` إلى أن يوجد دليل اختبار فعلي مستقل.

## مصادر المراجعة

- Kraken / Inkjet: https://github.com/MotoSquid/PS5-Kraken-Jailbreak
- Galberik userland: https://github.com/Andrew-dll/galberik-userland
- Relapse: https://github.com/ntfargo/Relapse-Exploit
- AniketosHEN: https://github.com/xS3Cx/AniketosHEN
- PS5 Dev Wiki vulnerabilities: https://psdevwiki.com/ps5/Vulnerabilities

هذه المذكرة لا تتضمن تعليمات تشغيل أو شيفرات استغلال. نجاح GitHub Actions أو نشر صفحة الويب لا يثبت نجاح أي استغلال على جهاز PS5.
