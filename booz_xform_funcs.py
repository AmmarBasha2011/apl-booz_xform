"""مولّد تلقائياً — مكتبة booz_xform لـ APL.

مكتبة booz_xform للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية booz_xform، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOOZ_XFORM_FUNCS = {
    "بوز_كسفورم_بلوتس_سورفبلوت": "booz_xform.plots.surfplot",
    "بوز_كسفورم_بلوتس_سيمبلوت": "booz_xform.plots.symplot",
    "بوز_كسفورم_بلوتس_موديبلوت": "booz_xform.plots.modeplot",
    "بوز_كسفورم_بلوتس_هاندل_ب_ينبوت": "booz_xform.plots.handle_b_input",
    "بوز_كسفورم_بلوتس_ويريبلوت": "booz_xform.plots.wireplot",
}

BOOZ_XFORM_CONSTS = {
}

IMPORT_MODULES = ['booz_xform', 'booz_xform.plots']
IMPORT_CHECK = r"(?<![\w.])(?:booz_xform)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOOZ_XFORM_HELP = [
    "# booz_xform - مكتبة booz_xform للغة APL",
]

_BOOZ_XFORM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _booz_xform_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOOZ_XFORM_CONSTS:
        return BOOZ_XFORM_CONSTS[word]
    if word in BOOZ_XFORM_FUNCS:
        return BOOZ_XFORM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOOZ_XFORM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOOZ_XFORM_TOKEN.sub(_booz_xform_replace, text)
