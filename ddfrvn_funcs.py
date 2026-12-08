"""مولّد تلقائياً — مكتبة ddfrvn لـ APL.

مكتبة DDFR للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية DDFR، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DDFRVN_FUNCS = {
    "DDFR_جريدويغتس_جينيرات_سيمبل_ويغتس": "DDFR.gridweights.generate_simple_weights",
    "DDFR_دفر_تشيك_ميسينج_داتيس": "DDFR.ddfr.check_missing_dates",
    "DDFR_دفر_تشيك_ينبوت": "DDFR.ddfr.check_input",
    "DDFR_دفر_جلب_بيانات": "DDFR.ddfr.get_data",
    "DDFR_دفر_ديفين_اري": "DDFR.ddfr.define_area",
    "DDFR_دفر_فيكس_ميسينج_قيم": "DDFR.ddfr.fix_missing_values",
    "DDFR_دفر_كونفيرت_اوتبوت": "DDFR.ddfr.convert_output",
    "DDFR_دفر_ميرج_نيتكدف": "DDFR.ddfr.merge_netcdf",
    "DDFR_دفر_مين": "DDFR.ddfr.main",
}

DDFRVN_CONSTS = {
}

IMPORT_MODULES = ['DDFR', 'DDFR.ddfr', 'DDFR.gridweights']
IMPORT_CHECK = r"(?<![\w.])(?:DDFR)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DDFRVN_HELP = [
    "# ddfrvn - مكتبة DDFR للغة APL",
]

_DDFRVN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ddfrvn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DDFRVN_CONSTS:
        return DDFRVN_CONSTS[word]
    if word in DDFRVN_FUNCS:
        return DDFRVN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DDFRVN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DDFRVN_TOKEN.sub(_ddfrvn_replace, text)
