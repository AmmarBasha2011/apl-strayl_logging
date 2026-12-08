"""مولّد تلقائياً — مكتبة strayl_logging لـ APL.

مكتبة strayl_logging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strayl_logging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRAYL_LOGGING_FUNCS = {
    "ستريل_تسجيل_كلينت_ستريل_لوجير": "strayl_logging.client.StraylLogger",
    "ستريل_تسجيل_كلينت_ستريل_لوجير_خطأ": "strayl_logging.client.StraylLogger.error",
    "ستريل_تسجيل_كلينت_ستريل_لوجير_ديبوج": "strayl_logging.client.StraylLogger.debug",
    "ستريل_تسجيل_كلينت_ستريل_لوجير_سجل": "strayl_logging.client.StraylLogger.log",
    "ستريل_تسجيل_كلينت_ستريل_لوجير_معلومات": "strayl_logging.client.StraylLogger.info",
    "ستريل_تسجيل_كلينت_ستريل_لوجير_وارن": "strayl_logging.client.StraylLogger.warn",
}

STRAYL_LOGGING_CONSTS = {
    "ستريل_تسجيل_كلينت_ستريل_لوجير_افتراضي_يندبوينت": "strayl_logging.client.StraylLogger.DEFAULT_ENDPOINT",
}

IMPORT_MODULES = ['strayl_logging', 'strayl_logging.client']
IMPORT_CHECK = r"(?<![\w.])(?:strayl_logging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRAYL_LOGGING_HELP = [
    "# strayl_logging - مكتبة strayl_logging للغة APL",
]

_STRAYL_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strayl_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRAYL_LOGGING_CONSTS:
        return STRAYL_LOGGING_CONSTS[word]
    if word in STRAYL_LOGGING_FUNCS:
        return STRAYL_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRAYL_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRAYL_LOGGING_TOKEN.sub(_strayl_logging_replace, text)
