"""مولّد تلقائياً — مكتبة adz لـ APL.

مكتبة adz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADZ_FUNCS = {
    "ادز_ابي_ADZ": "adz.api.ADZ",
    "ادز_ابي_ريسبونس": "adz.api.Response",
    "ادز_ابي_ريسبونس_إلى_قاموس": "adz.api.Response.to_dict",
    "ادز_كفج_CFG": "adz.cfg.CFG",
    "ادز_كفج_CFG_إلى_قاموس": "adz.cfg.CFG.to_dict",
    "ادز_كفج_CFG_كونفيجور": "adz.cfg.CFG.configure",
    "ادز_كفج_CFG_ملف_إلى_نص": "adz.cfg.CFG.file_to_string",
    "ادز_يتشو_يتشو": "adz.echo.Echo",
}

ADZ_CONSTS = {
}

IMPORT_MODULES = ['adz', 'adz.api', 'adz.cfg', 'adz.echo']
IMPORT_CHECK = r"(?<![\w.])(?:adz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADZ_HELP = [
    "# adz - مكتبة adz للغة APL",
]

_ADZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADZ_CONSTS:
        return ADZ_CONSTS[word]
    if word in ADZ_FUNCS:
        return ADZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADZ_TOKEN.sub(_adz_replace, text)
