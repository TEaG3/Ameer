# تقرير جرد المرحلة الأولى — TEaG3/Ameer

**تاريخ الفحص:** 2026-12-19  
**الفرع المفحوص:** `release`  
**Commit المفحوص:** `b27d091830b069495e3f10465c2c45086f8e171e`  
**Tree:** `b27d091830b069495e3f10465c2c45086f8e171e`  
**نوع العمل:** قراءة فقط؛ لا تعديل على سورس المنتج ولا تشغيل بناء.

## 1. ملخص المستودع

- المستودع عام، والفرع الافتراضي هو `release`.
- المستودع Fork من `ItsJokerZz/nexHEN`.
- وصف المشروع يعرّفه كـHomebrew Enabler لـPS4 وPS5.
- جرد Git tree أعاد 258 مدخلاً ولم يكن مقتطعاً.
- الملفات الجذرية الأساسية: `README.md`, `CHANGELOG.md`, `LICENSE`, `REUSE.toml`, `docs/`, `source/`, `tools/`, و`.github/workflows/build.yml`.

## 2. البنية الفعلية

### المشترك
- `source/common/`: مكتبة مشتركة، رؤوس النظام، إعدادات، hooks، IPC، payload management، process/system helpers.
- `source/daemon/`: daemon مشترك مع تكييفات بناء حسب المنصة.
- `source/shellui/`: واجهة Toolbox وShellUI ومكوناتها المشتركة.
- `source/bootstrapper/`: bootstrapper وملفات الأصول والصور.
- `tools/`: بناء الاعتمادات، تنسيق الكود، تجهيز الأيقونات وضغط الملفات.

### PS4
- `source/PS4/bootstrapper/`: ملفات bootstrapper الخاصة بالمنصة.
- `source/PS4/common/`: تعديلات ShellUI الخاصة بـPS4.
- PS4 له SDK/Toolchain مستقل ومخرجاته في `output/PS4`.

### PS5
- لا توجد شجرة مصدر مستقلة باسم `source/PS5/` في هذا الفرع.
- يتم اختيار SDK/Toolchain PS5 من ملفات Makefile المشتركة عند `PLATFORM=PS5`.
- PS5 له مخرجات وأصول منفصلة في `output/PS5`، واعتماد kstuff-ng يمر من مسار منفصل عن PS4.
- هذا لا يعني أن PS5 يفتقر إلى دعم؛ بل إن التصميم يستخدم سورس مشتركاً وتفرعات بناء وقتية.

## 3. واجهة الويب الموجودة حالياً

يوجد الملف `source/daemon/assets/index.html`، لكن فحص محتواه يبين أنه صفحة **PKG queue** مرتبطة بخدمة daemon على الجهاز لرفع/إدارة حزم PKG. ليست بوابة TEaG3 العامة لاختيار الجهاز وFirmware أو كتالوج توافق وتنزيلات.

لم يظهر في شجرة `release` موقع ويب مستقل أو واجهة بوابة Firmware. لذلك يجب إنشاء بوابة المتصفح كطبقة مستقلة، مع عدم استبدال صفحة PKG queue أو الخلط بينها وبينها.

## 4. البناء وCI

- `source/build_project.sh` يختار PS4 أو PS5 أو كليهما، ثم يبني وحدات common وshellui وdaemon وbootstrapper وفق المنصة.
- PS4 يستخدم Orbis toolchain، وPS5 يستخدم Prospero toolchain.
- `.github/workflows/build.yml` يعرّف مصفوفة وظيفتين منفصلتين: PS4 وPS5، مع artifacts منفصلة.
- استعلام GitHub Actions عن runs على فرع `release` أعاد `total_count=0` وقت الفحص. لذلك لا يوجد في هذا التدقيق سجل CI حديث يمكن الاستناد إليه لإثبات نجاح البناء.
- لم أشغّل بناءً محلياً أو على CI؛ نجاح البناء ما زال غير مثبت ضمن هذا التقرير.

## 5. الاعتمادات التي ظهرت في ملفات البناء

| المكوّن | استخدامه الظاهر في البناء | ملاحظة التثبيت |
|---|---|---|
| ps-payload-dev SDK | toolchain المنصة | PS4 وPS5 منفصلان |
| lib-ptrace | common | مصدر خارجي |
| NineS | common | مصدر خارجي |
| elfldr | تحميل ELF | مصدر خارجي |
| ps4-kstuff | مسار PS4 | يجلب عبر prerequisites |
| kstuff-ng | مسار PS5 | Workflow ينزّل أحدث release باسم kstuff.elf |
| nlohmann/json | common | إصدار/بصمة محددان |
| TinyXML-2 | common | commit محدد |
| XZ Embedded | bootstrap/compression | commit محدد |
| MinHook | hooks | commit محدد مع patch محلي |
| tiny-AES-c | crypto | commit محدد |

**ملاحظة إعادة الإنتاج:** بعض الاعتمادات مثبتة على commits وبصمات، بينما مسارات أخرى تعتمد على أحدث HEAD/release. يجب توحيد سياسة pinning وتسجيل SHA قبل اعتبار البناء قابلاً لإعادة الإنتاج، خصوصاً اعتماد kstuff-ng في CI.

## 6. التراخيص

- الترخيص المعلن للمشروع GPL-3.0-or-later.
- `REUSE.toml` يحدد ملفات منسوبة إلى John Törnblom ومكونات etaHEN/LightningMods، كما يحدد ملف patch بترخيص BSD-2-Clause.
- لا يجوز حذف إشعارات النسب أو افتراض أن ترخيص المشروع يغطي تلقائياً كل اعتماد خارجي. يلزم تدقيق تراخيص الاعتمادات وإصداراتها قبل إعادة التوزيع.

## 7. ما ثبت وما لم يثبت

### ثبت من الملفات
- وجود سورس nexHEN مشترك مع تكييفات PS4/PS5.
- وجود Toolchain ومخرجات منفصلة لكل منصة.
- وجود Toolbox أصلية داخل النظام.
- وجود صفحة PKG queue داخل daemon، وليست بوابة Firmware.
- وجود Workflow بناء منفصل للمنصتين.

### لم يثبت
- نجاح بناء PS4 أو PS5 على commit المفحوص.
- نجاح تفعيل على جهاز فعلي.
- توافق كل Firmware ضمن نطاق README.
- وجود مدخل متصفح واحد صالح لجميع الإصدارات.
- دعم kstuff-ng أو أي HEN لجميع إصدارات PS5.

## 8. قرارات ما قبل المرحلة الثانية

1. إبقاء سورس nexHEN كما هو وعدم استبداله.
2. إنشاء بوابة المتصفح ضمن طبقة مستقلة خارج وحدات HEN الحالية.
3. إبقاء PS4 وPS5 منفصلين في بيانات التوافق والحزم والمخرجات.
4. اعتبار دعم README ادعاءً من المشروع يحتاج إلى تحقق مستقل لكل Firmware، وليس مصفوفة اختبار مكتملة.
5. عدم عرض خيار تنزيل/تشغيل على أنه مدعوم ما لم يرتبط بدليل محدد ومصدر إصدار وبصمة.
6. المرحلة التالية هي مصفوفة توافق بحثية/توثيقية لكل منصة وإصدار، دون تضمين تعليمات تشغيل استغلال أو تجاوزات أمنية.

## 9. المصادر داخل المستودع

- `README.md`
- `docs/building.md`
- `source/build_project.sh`
- `source/common/Makefile`
- `source/daemon/Makefile`
- `source/shellui/Makefile`
- `source/bootstrapper/Makefile`
- `tools/deps.mk`
- `tools/prerequisites.sh`
- `.github/workflows/build.yml`
- `REUSE.toml`
- `source/daemon/assets/index.html`
