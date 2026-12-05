"""مولّد تلقائياً — مكتبة treetable لـ APL.

مكتبة treetable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية treetable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREETABLE_FUNCS = {
    "تريتابل_نص_اربط": "treetable.text.join",
    "تريتابل_نص_اليجن": "treetable.text.align",
    "تريتابل_نص_جلب_شورت_ناميس": "treetable.text.get_short_names",
    "تريتابل_نص_كولوريز": "treetable.text.colorize",
    "تريتابل_نص_نص_ويدث": "treetable.text.text_width",
    "تريتابل_نص_وراب": "treetable.text.wrap",
    "تريتابل_نص_وراب_اليجن": "treetable.text.wrap_align",
}

TREETABLE_CONSTS = {
}

IMPORT_MODULES = ['treetable', 'treetable.table', 'treetable.text']
IMPORT_CHECK = r"(?<![\w.])(?:treetable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREETABLE_HELP = [
    "# treetable - مكتبة treetable للغة APL",
]

_TREETABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treetable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREETABLE_CONSTS:
        return TREETABLE_CONSTS[word]
    if word in TREETABLE_FUNCS:
        return TREETABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREETABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREETABLE_TOKEN.sub(_treetable_replace, text)
