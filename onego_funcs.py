"""مولّد تلقائياً — مكتبة onego لـ APL.

مكتبة onego للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onego، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONEGO_FUNCS = {
    "ونيجو_فيليس_اربط": "onego.files.join",
    "ونيجو_فيليس_اقرأ": "onego.files.read",
    "ونيجو_فيليس_اقرأ_CSV": "onego.files.readCSV",
    "ونيجو_فيليس_اقرأ_JSON": "onego.files.readJSON",
    "ونيجو_فيليس_اقرأ_بيكل": "onego.files.readPickle",
    "ونيجو_فيليس_اكتب": "onego.files.write",
    "ونيجو_فيليس_اكتب_CSV": "onego.files.writeCSV",
    "ونيجو_فيليس_اكتب_JSON": "onego.files.writeJSON",
    "ونيجو_فيليس_اكتب_بيكل": "onego.files.writePickle",
    "ونيجو_فيليس_ماكيديرس": "onego.files.makedirs",
    "ونيجو_كيلابل_ثريد_كيلابل_ثريد": "onego.killable_thread.KillableThread",
    "ونيجو_كيلابل_ثريد_كيلابل_ثريد_جلب_يد": "onego.killable_thread.KillableThread.get_id",
    "ونيجو_كيلابل_ثريد_كيلابل_ثريد_كيل": "onego.killable_thread.KillableThread.kill",
    "ونيجو_لوجير_احذف_كولورس_فروم_نص": "onego.logger.remove_colors_from_str",
    "ونيجو_لوجير_بريماري": "onego.logger.primary",
    "ونيجو_لوجير_بريماري_بروفيل": "onego.logger.primary_profile",
    "ونيجو_لوجير_خطأ": "onego.logger.error",
    "ونيجو_لوجير_دانجير": "onego.logger.danger",
    "ونيجو_لوجير_دانجير_بروفيل": "onego.logger.danger_profile",
    "ونيجو_لوجير_ساف_تودي_سجل": "onego.logger.save_today_log",
    "ونيجو_لوجير_سجل": "onego.logger.log",
    "ونيجو_لوجير_سوكسيس": "onego.logger.success",
    "ونيجو_لوجير_سوكسيس_بروفيل": "onego.logger.success_profile",
    "ونيجو_لوجير_كولورس": "onego.logger.colors",
    "ونيجو_لوجير_لوجير": "onego.logger.Logger",
    "ونيجو_لوجير_لوجير_بريماري": "onego.logger.Logger.primary",
    "ونيجو_لوجير_لوجير_خطأ": "onego.logger.Logger.error",
    "ونيجو_لوجير_لوجير_دانجير": "onego.logger.Logger.danger",
    "ونيجو_لوجير_لوجير_ساف_تودي_سجل": "onego.logger.Logger.save_today_log",
    "ونيجو_لوجير_لوجير_سجل": "onego.logger.Logger.log",
    "ونيجو_لوجير_لوجير_سوكسيس": "onego.logger.Logger.success",
    "ونيجو_لوجير_لوجير_معلومات": "onego.logger.Logger.info",
    "ونيجو_لوجير_لوجير_وارنينج": "onego.logger.Logger.warning",
    "ونيجو_لوجير_معلومات": "onego.logger.info",
    "ونيجو_لوجير_معلومات_بروفيل": "onego.logger.info_profile",
    "ونيجو_لوجير_وارنينج": "onego.logger.warning",
    "ونيجو_لوجير_وارنينج_بروفيل": "onego.logger.warning_profile",
    "ونيجو_وتيلس_إنشاء_ثريد_جراوبس": "onego.utils.create_thread_groups",
    "ونيجو_وتيلس_اربط_ثريد_جراوبس": "onego.utils.join_thread_groups",
    "ونيجو_وتيلس_اناليز_فورم": "onego.utils.analyze_form",
    "ونيجو_وتيلس_انتظار_علم": "onego.utils.WaitFlag",
    "ونيجو_وتيلس_انتظار_علم_إيقاف": "onego.utils.WaitFlag.stop",
    "ونيجو_وتيلس_انتظار_علم_انتظار": "onego.utils.WaitFlag.wait",
    "ونيجو_وتيلس_انتظار_علم_ريسيت": "onego.utils.WaitFlag.reset",
    "ونيجو_وتيلس_بارس": "onego.utils.parse",
    "ونيجو_وتيلس_بدء_ثريد_جراوبس": "onego.utils.start_thread_groups",
    "ونيجو_وتيلس_عشوائي_نوم": "onego.utils.random_sleep",
    "ونيجو_وتيلس_كالكولات_وقت": "onego.utils.calculate_time",
    "ونيجو_وتيلس_ماك_ثريدس": "onego.utils.make_threads",
    "ونيجو_وتيلس_نص_يحتوي_أي": "onego.utils.str_contains_any",
    "ونيجو_ونيجو": "onego.onego",
}

ONEGO_CONSTS = {
    "ونيجو_لوجير_كولورس_AQUA": "onego.logger.colors.AQUA",
    "ونيجو_لوجير_كولورس_BLACK": "onego.logger.colors.BLACK",
    "ونيجو_لوجير_كولورس_BLACK_BG": "onego.logger.colors.BLACK_BG",
    "ونيجو_لوجير_كولورس_BLUE": "onego.logger.colors.BLUE",
    "ونيجو_لوجير_كولورس_BLUE_BG": "onego.logger.colors.BLUE_BG",
    "ونيجو_لوجير_كولورس_BOLD": "onego.logger.colors.BOLD",
    "ونيجو_لوجير_كولورس_CYAN_BG": "onego.logger.colors.CYAN_BG",
    "ونيجو_لوجير_كولورس_GREEN": "onego.logger.colors.GREEN",
    "ونيجو_لوجير_كولورس_GREEN_BG": "onego.logger.colors.GREEN_BG",
    "ونيجو_لوجير_كولورس_LIGHT_AQUA": "onego.logger.colors.LIGHT_AQUA",
    "ونيجو_لوجير_كولورس_LIGHT_BLUE": "onego.logger.colors.LIGHT_BLUE",
    "ونيجو_لوجير_كولورس_LIGHT_GREEN": "onego.logger.colors.LIGHT_GREEN",
    "ونيجو_لوجير_كولورس_LIGHT_RED": "onego.logger.colors.LIGHT_RED",
    "ونيجو_لوجير_كولورس_LIGHT_WHITE": "onego.logger.colors.LIGHT_WHITE",
    "ونيجو_لوجير_كولورس_LIGHT_بوربل": "onego.logger.colors.LIGHT_PURPLE",
    "ونيجو_لوجير_كولورس_LIGHT_يلو": "onego.logger.colors.LIGHT_YELLOW",
    "ونيجو_لوجير_كولورس_RED": "onego.logger.colors.RED",
    "ونيجو_لوجير_كولورس_RED_BG": "onego.logger.colors.RED_BG",
    "ونيجو_لوجير_كولورس_RESET": "onego.logger.colors.RESET",
    "ونيجو_لوجير_كولورس_WHITE": "onego.logger.colors.WHITE",
    "ونيجو_لوجير_كولورس_WHITE_BG": "onego.logger.colors.WHITE_BG",
    "ونيجو_لوجير_كولورس_بوربل": "onego.logger.colors.PURPLE",
    "ونيجو_لوجير_كولورس_بوربل_BG": "onego.logger.colors.PURPLE_BG",
    "ونيجو_لوجير_كولورس_ونديرلين": "onego.logger.colors.UNDERLINE",
    "ونيجو_لوجير_كولورس_يتاليك": "onego.logger.colors.ITALIC",
    "ونيجو_لوجير_كولورس_يلو": "onego.logger.colors.YELLOW",
    "ونيجو_لوجير_كولورس_يلو_BG": "onego.logger.colors.YELLOW_BG",
}

IMPORT_MODULES = ['onego', 'onego.files', 'onego.killable_thread', 'onego.logger', 'onego.utils']
IMPORT_CHECK = r"(?<![\w.])(?:onego)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONEGO_HELP = [
    "# onego - مكتبة onego للغة APL",
]

_ONEGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onego_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONEGO_CONSTS:
        return ONEGO_CONSTS[word]
    if word in ONEGO_FUNCS:
        return ONEGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONEGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONEGO_TOKEN.sub(_onego_replace, text)
