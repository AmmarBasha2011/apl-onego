Last updated: 2026-12-08

# مكتبة onego للغة APL

مكتبة onego للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onego`.

## التثبيت

```
عمار مكتبة تحميل onego
```

أو من داخل مشروعك:

```apl
استورد onego
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onego`، فلازم تكون متسطبة:

```
pip install onego
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 51، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيجو_فيليس_اربط` | `onego.files.join` | دالة |
| `ونيجو_فيليس_اقرأ` | `onego.files.read` | دالة |
| `ونيجو_فيليس_اقرأ_CSV` | `onego.files.readCSV` | دالة |
| `ونيجو_فيليس_اقرأ_JSON` | `onego.files.readJSON` | دالة |
| `ونيجو_فيليس_اقرأ_بيكل` | `onego.files.readPickle` | دالة |
| `ونيجو_فيليس_اكتب` | `onego.files.write` | دالة |
| `ونيجو_فيليس_اكتب_CSV` | `onego.files.writeCSV` | دالة |
| `ونيجو_فيليس_اكتب_JSON` | `onego.files.writeJSON` | دالة |
| `ونيجو_فيليس_اكتب_بيكل` | `onego.files.writePickle` | دالة |
| `ونيجو_فيليس_ماكيديرس` | `onego.files.makedirs` | دالة |
| `ونيجو_كيلابل_ثريد_كيلابل_ثريد` | `onego.killable_thread.KillableThread` | دالة |
| `ونيجو_كيلابل_ثريد_كيلابل_ثريد_جلب_يد` | `onego.killable_thread.KillableThread.get_id` | دالة |
| `ونيجو_كيلابل_ثريد_كيلابل_ثريد_كيل` | `onego.killable_thread.KillableThread.kill` | دالة |
| `ونيجو_لوجير_احذف_كولورس_فروم_نص` | `onego.logger.remove_colors_from_str` | دالة |
| `ونيجو_لوجير_بريماري` | `onego.logger.primary` | دالة |
| `ونيجو_لوجير_بريماري_بروفيل` | `onego.logger.primary_profile` | دالة |
| `ونيجو_لوجير_خطأ` | `onego.logger.error` | دالة |
| `ونيجو_لوجير_دانجير` | `onego.logger.danger` | دالة |
| `ونيجو_لوجير_دانجير_بروفيل` | `onego.logger.danger_profile` | دالة |
| `ونيجو_لوجير_ساف_تودي_سجل` | `onego.logger.save_today_log` | دالة |
| `ونيجو_لوجير_سجل` | `onego.logger.log` | دالة |
| `ونيجو_لوجير_سوكسيس` | `onego.logger.success` | دالة |
| `ونيجو_لوجير_سوكسيس_بروفيل` | `onego.logger.success_profile` | دالة |
| `ونيجو_لوجير_كولورس` | `onego.logger.colors` | دالة |
| `ونيجو_لوجير_لوجير` | `onego.logger.Logger` | دالة |
| `ونيجو_لوجير_لوجير_بريماري` | `onego.logger.Logger.primary` | دالة |
| `ونيجو_لوجير_لوجير_خطأ` | `onego.logger.Logger.error` | دالة |
| `ونيجو_لوجير_لوجير_دانجير` | `onego.logger.Logger.danger` | دالة |
| `ونيجو_لوجير_لوجير_ساف_تودي_سجل` | `onego.logger.Logger.save_today_log` | دالة |
| `ونيجو_لوجير_لوجير_سجل` | `onego.logger.Logger.log` | دالة |
| `ونيجو_لوجير_لوجير_سوكسيس` | `onego.logger.Logger.success` | دالة |
| `ونيجو_لوجير_لوجير_معلومات` | `onego.logger.Logger.info` | دالة |
| `ونيجو_لوجير_لوجير_وارنينج` | `onego.logger.Logger.warning` | دالة |
| `ونيجو_لوجير_معلومات` | `onego.logger.info` | دالة |
| `ونيجو_لوجير_معلومات_بروفيل` | `onego.logger.info_profile` | دالة |
| `ونيجو_لوجير_وارنينج` | `onego.logger.warning` | دالة |
| `ونيجو_لوجير_وارنينج_بروفيل` | `onego.logger.warning_profile` | دالة |
| `ونيجو_وتيلس_إنشاء_ثريد_جراوبس` | `onego.utils.create_thread_groups` | دالة |
| `ونيجو_وتيلس_اربط_ثريد_جراوبس` | `onego.utils.join_thread_groups` | دالة |
| `ونيجو_وتيلس_اناليز_فورم` | `onego.utils.analyze_form` | دالة |
| `ونيجو_وتيلس_انتظار_علم` | `onego.utils.WaitFlag` | دالة |
| `ونيجو_وتيلس_انتظار_علم_إيقاف` | `onego.utils.WaitFlag.stop` | دالة |
| `ونيجو_وتيلس_انتظار_علم_انتظار` | `onego.utils.WaitFlag.wait` | دالة |
| `ونيجو_وتيلس_انتظار_علم_ريسيت` | `onego.utils.WaitFlag.reset` | دالة |
| `ونيجو_وتيلس_بارس` | `onego.utils.parse` | دالة |
| `ونيجو_وتيلس_بدء_ثريد_جراوبس` | `onego.utils.start_thread_groups` | دالة |
| `ونيجو_وتيلس_عشوائي_نوم` | `onego.utils.random_sleep` | دالة |
| `ونيجو_وتيلس_كالكولات_وقت` | `onego.utils.calculate_time` | دالة |
| `ونيجو_وتيلس_ماك_ثريدس` | `onego.utils.make_threads` | دالة |
| `ونيجو_وتيلس_نص_يحتوي_أي` | `onego.utils.str_contains_any` | دالة |
| `ونيجو_ونيجو` | `onego.onego` | دالة |
| `ونيجو_لوجير_كولورس_AQUA` | `onego.logger.colors.AQUA` | ثابت |
| `ونيجو_لوجير_كولورس_BLACK` | `onego.logger.colors.BLACK` | ثابت |
| `ونيجو_لوجير_كولورس_BLACK_BG` | `onego.logger.colors.BLACK_BG` | ثابت |
| `ونيجو_لوجير_كولورس_BLUE` | `onego.logger.colors.BLUE` | ثابت |
| `ونيجو_لوجير_كولورس_BLUE_BG` | `onego.logger.colors.BLUE_BG` | ثابت |
| `ونيجو_لوجير_كولورس_BOLD` | `onego.logger.colors.BOLD` | ثابت |
| `ونيجو_لوجير_كولورس_CYAN_BG` | `onego.logger.colors.CYAN_BG` | ثابت |
| `ونيجو_لوجير_كولورس_GREEN` | `onego.logger.colors.GREEN` | ثابت |
| `ونيجو_لوجير_كولورس_GREEN_BG` | `onego.logger.colors.GREEN_BG` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_AQUA` | `onego.logger.colors.LIGHT_AQUA` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_BLUE` | `onego.logger.colors.LIGHT_BLUE` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_GREEN` | `onego.logger.colors.LIGHT_GREEN` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_RED` | `onego.logger.colors.LIGHT_RED` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_WHITE` | `onego.logger.colors.LIGHT_WHITE` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_بوربل` | `onego.logger.colors.LIGHT_PURPLE` | ثابت |
| `ونيجو_لوجير_كولورس_LIGHT_يلو` | `onego.logger.colors.LIGHT_YELLOW` | ثابت |
| `ونيجو_لوجير_كولورس_RED` | `onego.logger.colors.RED` | ثابت |
| `ونيجو_لوجير_كولورس_RED_BG` | `onego.logger.colors.RED_BG` | ثابت |
| `ونيجو_لوجير_كولورس_RESET` | `onego.logger.colors.RESET` | ثابت |
| `ونيجو_لوجير_كولورس_WHITE` | `onego.logger.colors.WHITE` | ثابت |
| `ونيجو_لوجير_كولورس_WHITE_BG` | `onego.logger.colors.WHITE_BG` | ثابت |
| `ونيجو_لوجير_كولورس_بوربل` | `onego.logger.colors.PURPLE` | ثابت |
| `ونيجو_لوجير_كولورس_بوربل_BG` | `onego.logger.colors.PURPLE_BG` | ثابت |
| `ونيجو_لوجير_كولورس_ونديرلين` | `onego.logger.colors.UNDERLINE` | ثابت |
| `ونيجو_لوجير_كولورس_يتاليك` | `onego.logger.colors.ITALIC` | ثابت |
| `ونيجو_لوجير_كولورس_يلو` | `onego.logger.colors.YELLOW` | ثابت |
| `ونيجو_لوجير_كولورس_يلو_BG` | `onego.logger.colors.YELLOW_BG` | ثابت |
