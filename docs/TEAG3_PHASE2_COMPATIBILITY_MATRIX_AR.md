# مصفوفة توافق TEaG3/Ameer — تحديث Kraken/Inkjet

**تاريخ مراجعة المصادر:** 2026-12-22  
**الغرض:** سجل أدلة للبوابة؛ لا يمثل شهادة توافق أو حزمة تفعيل صادرة عن Ameer.

## 1. منهجية التقييم

تُقيّم كل طبقة بصورة مستقلة: مدخل المتصفح، userland، kernel، HEN، دعم الحزم، ثم اختبار Ameer على جهاز فعلي. وجود دليل لطبقة لا يثبت بقية الطبقات.

- **Upstream-claimed:** نطاق معلن من المشروع الأصلي، ولم يختبره Ameer.
- **Alpha / Experimental:** مسار عام تجريبي مع مخاطر أو وظائف غير مكتملة.
- **Research-only:** بحث أو إثبات جزئي لا يساوي إصداراً عاماً جاهزاً.
- **Untested:** لا يوجد دليل كافٍ.
- **Unsupported-by-current-evidence:** لا ينبغي عرضه كمسار متاح.

## 2. PS4

| Firmware | الدليل | حالة Ameer |
|---|---|---|
| 4.74–14.04 | README nexHEN يعلن هذا النطاق، مع ضرورة وجود مدخل exploit مناسب لكل إصدار | Upstream-claimed؛ لم يثبت اختبار كل إصدار داخل Ameer |
| أعلى من 14.04 | خارج النطاق المعلن في README المفحوص | Unsupported-by-current-evidence |

## 3. PS5

| Firmware | الدليل المنشور | التقييم |
|---|---|---|
| 7.00–13.60 | Relapse يعلن النطاق حتى 13.60؛ AniketosHEN يعلن دعماً رسمياً 4.03–13.60 | Upstream-claimed؛ دمج Ameer غير مختبر |
| 14.00 | Kraken/Inkjet يعلن مدخل User's Guide وسلسلة عامة تجريبية. README الحالي يذكر اختباراً على جهاز Retail 14.00 لـHEN وkstuff-ng no-TF P3 واختبار Fake-SELF مخصص | Alpha / Experimental؛ ليس إصدار Ameer ولا ضماناً عاماً لتوافق الألعاب |
| 14.10 | Kraken/Inkjet يعلن المسار. README يذكر تحققاً مستقلاً سابقاً من تثبيت FPKG patch على 14.10، لكنه يصرح أن إطلاق Fake-SELF/P3 على 14.10 لم يُختبر بعد | Alpha / Experimental؛ أدلة جزئية لا تثبت اكتمال دعم الحزم |
| 14.01–14.02 | لا يوجد ضمن المصادر المراجعة مسار عام موثق لهذه الإصدارات تحديداً | Untested |
| 14.20–14.42 | مدخل WebKit الذي تعتمد عليه سلسلة Kraken موصوف بأنه مصحح ابتداءً من 14.20؛ لا يوجد دليل عام مستقل على سلسلة متكاملة ضمن المصادر المراجعة | Unsupported-by-current-evidence |

## 4. ما الذي تغير في Kraken/Inkjet؟

المستودع الأصلي: https://github.com/MotoSquid/PS5-Kraken-Jailbreak

- يصف المشروع نفسه بأنه **EARLY ALPHA / BETA**.
- يعلن Inkjet كواجهة إطلاق عبر User's Guide، لكن سلسلة التشغيل تعتمد على مضيف محلي وموارد خارج صفحة الويب؛ لذلك لا نصفه بأنه صفحة ويب مستقلة بالكامل.
- README الحالي يذكر تحسينات موثقة لـ14.00، وفشل المحاولة الأولى قد يحدث بسبب عامل احتمالي؛ لا يعني ذلك أن كل محاولة أو كل جهاز سينجح.
- README يذكر kstuff-ng no-TF P3 كتجريبي: تحقق على Retail 14.00 من Fake-SELF test package محدد، بينما 14.10 لديه تحقق أضيق من تثبيت patch في بناء سابق، ولم يثبت إطلاق Fake-SELF/P3 عليه.
- لا يجوز تعميم اختبار حزمة homebrew تجريبية واحدة إلى توافق عام مع ألعاب FPKG أو جميع التطبيقات.
- يحذر المشروع من بلاغات Safe Mode قد تتطلب إعادة تثبيت النظام وفقدان بيانات المستخدم. المخاطر المعلنة تجعل المسار غير مناسب لتقديمه كخيار مستقر.
- AniketosHEN الأصلي يعلن 4.03–13.60؛ منفذ 14.x المذكور في Kraken محلي التعديل ولا يصبح بذلك إصداراً رسمياً من AniketosHEN.
- ترخيص Kraken المعلن MIT؛ لكن أي استيراد فعلي يتطلب مراجعة كل ملف ومصدره وإشعاراته واعتمادياته، وليس الاكتفاء بترخيص المستودع الأعلى.

## 5. مصادر وتقنيات ذات صلة

- **Relapse:** https://github.com/ntfargo/Relapse-Exploit — نطاق معلن حتى 13.60.
- **Kraken/Inkjet:** https://github.com/MotoSquid/PS5-Kraken-Jailbreak — مسار تجريبي 14.00/14.10.
- **AniketosHEN:** https://github.com/xS3Cx/AniketosHEN — HEN/Toolbox مستقل، والنطاق الرسمي المعلن حتى 13.60.
- **kstuff-ng:** https://github.com/EchoStretch/kstuff-ng — مشروع منفصل؛ دعم 14.x الوارد في Kraken تجريبي ومحدد، ولا يثبت توافق كل الميزات.
- **PS5 Developer Wiki:** https://www.psdevwiki.com/ps5/Vulnerabilities — مرجع بحثي متغير، وليس شهادة اختبار Ameer.

## 6. سياسة عرض النتائج في بوابة Ameer

1. يطلب الموقع من المستخدم اختيار المنصة وإدخال Firmware يدوياً؛ لا يعتمد على User-Agent لتخمين إصدار النظام.
2. يعرض الحالة والدليل ودرجة الثقة وتاريخ المراجعة.
3. لا يظهر زر تفعيل أو تنزيل exploit/payload من Ameer؛ لا توجد حزمة Ameer معتمدة أو مختبرة.
4. لا تعرض حالات البحث أو Alpha على أنها دعم مستقر.
5. لا تعمم اختبار 14.00 على 14.10، ولا تعمم اختبار Fake-SELF واحد على جميع ألعاب FPKG.
6. لا تظهر أي توصية بتحديث النظام أو الرجوع عنه؛ يُحال المستخدم إلى وثائق Sony الرسمية عند الحاجة.
7. لا يُضاف أي ملف تنفيذي أو حمولة من مشروع خارجي إلى Ameer قبل تدقيق مستقل للترخيص والمصدر والبصمة والاعتماديات واختبارات السلامة.

## 7. حالة Ameer

- تم دمج وثائق التدقيق ومصفوفة التوافق وسجل JSON السابق في release.
- هذا التحديث يضيف واجهة معلومات ثابتة تقرأ سجل التوافق فقط.
- لم يتم استيراد exploit chain أو HEN أو ملفات ELF/payload من Kraken أو AniketosHEN.
- لم يثبت بناء PS5 خاص بـAmeer أو تشغيله على جهاز فعلي.
- لم يتم إعداد GitHub Pages أو تأكيد رابط نشر للموقع.
- أي عبارة «مدعوم في Ameer» تظل غير صحيحة حتى ينجح البناء والاختبار المستقلان.

## 8. مراجع مباشرة

- Ameer README: https://github.com/TEaG3/Ameer/blob/release/README.md
- Ameer build workflow: https://github.com/TEaG3/Ameer/blob/release/.github/workflows/build.yml
- Kraken README: https://github.com/MotoSquid/PS5-Kraken-Jailbreak
- Kraken known limitation: https://github.com/MotoSquid/PS5-Kraken-Jailbreak/issues/1
- Kraken issue tracker: https://github.com/MotoSquid/PS5-Kraken-Jailbreak/issues
- AniketosHEN README: https://github.com/xS3Cx/AniketosHEN
