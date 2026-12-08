"""مولّد تلقائياً — مكتبة icelist_sdk لـ APL.

مكتبة icelist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icelist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICELIST_SDK_FUNCS = {
    "يسيليست_أنواع_باج_كونتينت": "icelist.types.PageContent",
    "يسيليست_أنواع_باج_معلومات": "icelist.types.PageInfo",
    "يسيليست_أنواع_ريسينت_تشانج": "icelist.types.RecentChange",
    "يسيليست_أنواع_سيرتش_نتيجة": "icelist.types.SearchResult",
    "يسيليست_أنواع_كاتيجوري_ميمبير": "icelist.types.CategoryMember",
    "يسيليست_كلينت_يك_قائمة_كلينت": "icelist.client.IceListClient",
    "يسيليست_كلينت_يك_قائمة_كلينت_أغلق": "icelist.client.IceListClient.close",
    "يسيليست_كلينت_يك_قائمة_كلينت_جلب_باج": "icelist.client.IceListClient.get_page",
    "يسيليست_كلينت_يك_قائمة_كلينت_جلب_باج_كونتينت": "icelist.client.IceListClient.get_page_content",
    "يسيليست_كلينت_يك_قائمة_كلينت_جلب_ريسينت_تشانجيس": "icelist.client.IceListClient.get_recent_changes",
    "يسيليست_كلينت_يك_قائمة_كلينت_جلب_كاتيجوري_ميمبيرس": "icelist.client.IceListClient.get_category_members",
    "يسيليست_كلينت_يك_قائمة_كلينت_سيرتش": "icelist.client.IceListClient.search",
    "يسيليست_يرورس_باج_نوت_فاوند_خطأ": "icelist.errors.PageNotFoundError",
    "يسيليست_يرورس_نيتورك_خطأ": "icelist.errors.NetworkError",
    "يسيليست_يرورس_يك_قائمة_API_خطأ": "icelist.errors.IceListAPIError",
    "يسيليست_يرورس_ينفاليد_باراميتير_خطأ": "icelist.errors.InvalidParameterError",
}

ICELIST_SDK_CONSTS = {
}

IMPORT_MODULES = ['icelist', 'icelist.client', 'icelist.errors', 'icelist.types']
IMPORT_CHECK = r"(?<![\w.])(?:icelist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICELIST_SDK_HELP = [
    "# icelist_sdk - مكتبة icelist للغة APL",
]

_ICELIST_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icelist_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICELIST_SDK_CONSTS:
        return ICELIST_SDK_CONSTS[word]
    if word in ICELIST_SDK_FUNCS:
        return ICELIST_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICELIST_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICELIST_SDK_TOKEN.sub(_icelist_sdk_replace, text)
