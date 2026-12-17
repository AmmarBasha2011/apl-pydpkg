"""مولّد تلقائياً — مكتبة pydpkg لـ APL.

مكتبة pydpkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydpkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDPKG_FUNCS = {
    "بيدبكج_دبكج_دبكج": "pydpkg.dpkg.Dpkg",
    "بيدبكج_دبكج_دبكج_جلب": "pydpkg.dpkg.Dpkg.get",
    "بيدبكج_دبكج_دبكج_جلب_الفاس": "pydpkg.dpkg.Dpkg.get_alphas",
    "بيدبكج_دبكج_دبكج_جلب_ديجيتس": "pydpkg.dpkg.Dpkg.get_digits",
    "بيدبكج_دبكج_دبكج_جلب_هيدير": "pydpkg.dpkg.Dpkg.get_header",
    "بيدبكج_دبكج_دبكج_جلب_وبستريم": "pydpkg.dpkg.Dpkg.get_upstream",
    "بيدبكج_دبكج_دبكج_جلب_يبوتش": "pydpkg.dpkg.Dpkg.get_epoch",
    "بيدبكج_دبكج_دبكج_دسترينجكمب": "pydpkg.dpkg.Dpkg.dstringcmp",
    "بيدبكج_دبكج_دبكج_دسترينجكمب_مفتاح": "pydpkg.dpkg.Dpkg.dstringcmp_key",
    "بيدبكج_دبكج_دبكج_قسّم_فول_فيرسيون": "pydpkg.dpkg.Dpkg.split_full_version",
    "بيدبكج_دبكج_دبكج_كومبار_ريفيسيون_سترينجس": "pydpkg.dpkg.Dpkg.compare_revision_strings",
    "بيدبكج_دبكج_دبكج_كومبار_فيرسيون_ويث": "pydpkg.dpkg.Dpkg.compare_version_with",
    "بيدبكج_دبكج_دبكج_كومبار_فيرسيونس": "pydpkg.dpkg.Dpkg.compare_versions",
    "بيدبكج_دبكج_دبكج_كومبار_فيرسيونس_مفتاح": "pydpkg.dpkg.Dpkg.compare_versions_key",
    "بيدبكج_دبكج_دبكج_ليستيفي": "pydpkg.dpkg.Dpkg.listify",
    "بيدبكج_دبكج_ملف_معلومات": "pydpkg.dpkg.FileInfo",
    "بيدبكج_دبكج_ينسبيكت_مين": "pydpkg.dpkg_inspect.main",
    "بيدبكج_دبكج_ينسبيكت_يندينت": "pydpkg.dpkg_inspect.indent",
    "بيدبكج_دسك_دسك": "pydpkg.dsc.Dsc",
    "بيدبكج_دسك_دسك_جلب": "pydpkg.dsc.Dsc.get",
    "بيدبكج_دسك_دسك_فاليدات": "pydpkg.dsc.Dsc.validate",
    "بيدبكج_يكسيبتيونس_دبكج_خطأ": "pydpkg.exceptions.DpkgError",
    "بيدبكج_يكسيبتيونس_دبكج_فيرسيون_خطأ": "pydpkg.exceptions.DpkgVersionError",
    "بيدبكج_يكسيبتيونس_دبكج_ميسينج_ريكويريد_هيدير_خطأ": "pydpkg.exceptions.DpkgMissingRequiredHeaderError",
    "بيدبكج_يكسيبتيونس_دبكج_ميسينج_كونترول_جزيب_ملف": "pydpkg.exceptions.DpkgMissingControlGzipFile",
    "بيدبكج_يكسيبتيونس_دبكج_ميسينج_كونترول_ملف": "pydpkg.exceptions.DpkgMissingControlFile",
    "بيدبكج_يكسيبتيونس_دسك_باد_تشيكسومس_خطأ": "pydpkg.exceptions.DscBadChecksumsError",
    "بيدبكج_يكسيبتيونس_دسك_باد_سيجناتور_خطأ": "pydpkg.exceptions.DscBadSignatureError",
    "بيدبكج_يكسيبتيونس_دسك_خطأ": "pydpkg.exceptions.DscError",
    "بيدبكج_يكسيبتيونس_دسك_ميسينج_ملف_خطأ": "pydpkg.exceptions.DscMissingFileError",
}

PYDPKG_CONSTS = {
    "بيدبكج_دبكج_TYPE_تشيكينج": "pydpkg.dpkg.TYPE_CHECKING",
    "بيدبكج_دبكج_ينسبيكت_بريتي": "pydpkg.dpkg_inspect.PRETTY",
    "بيدبكج_دسك_TYPE_تشيكينج": "pydpkg.dsc.TYPE_CHECKING",
}

IMPORT_MODULES = ['pydpkg', 'pydpkg.dpkg', 'pydpkg.dpkg_inspect', 'pydpkg.dsc', 'pydpkg.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:pydpkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDPKG_HELP = [
    "# pydpkg - مكتبة pydpkg للغة APL",
]

_PYDPKG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydpkg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDPKG_CONSTS:
        return PYDPKG_CONSTS[word]
    if word in PYDPKG_FUNCS:
        return PYDPKG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDPKG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDPKG_TOKEN.sub(_pydpkg_replace, text)
