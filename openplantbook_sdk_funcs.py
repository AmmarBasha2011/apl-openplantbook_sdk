"""مولّد تلقائياً — مكتبة openplantbook_sdk لـ APL.

مكتبة openplantbook_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openplantbook_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENPLANTBOOK_SDK_FUNCS = {
    "وبينبلانتبوك_سدك_سدك_افتح_بلانت_بوك_ابي": "openplantbook_sdk.sdk.OpenPlantBookApi",
    "وبينبلانتبوك_سدك_سدك_افتح_بلانت_بوك_ابي_اسينك_بلانت_بيانات_وبلود": "openplantbook_sdk.sdk.OpenPlantBookApi.async_plant_data_upload",
    "وبينبلانتبوك_سدك_سدك_افتح_بلانت_بوك_ابي_اسينك_بلانت_ديتيل_جلب": "openplantbook_sdk.sdk.OpenPlantBookApi.async_plant_detail_get",
    "وبينبلانتبوك_سدك_سدك_افتح_بلانت_بوك_ابي_اسينك_بلانت_سيرتش": "openplantbook_sdk.sdk.OpenPlantBookApi.async_plant_search",
    "وبينبلانتبوك_سدك_سدك_افتح_بلانت_بوك_ابي_اسينك_بلانت_ينستانك_ريجيستير": "openplantbook_sdk.sdk.OpenPlantBookApi.async_plant_instance_register",
    "وبينبلانتبوك_سدك_سدك_فاليداتيون_خطأ": "openplantbook_sdk.sdk.ValidationError",
    "وبينبلانتبوك_سدك_سدك_معدل_حد_خطأ": "openplantbook_sdk.sdk.RateLimitError",
    "وبينبلانتبوك_سدك_سدك_ميسينج_كلينت_يد_ور_سيكريت": "openplantbook_sdk.sdk.MissingClientIdOrSecret",
}

OPENPLANTBOOK_SDK_CONSTS = {
    "وبينبلانتبوك_سدك_سدك_بلانتبوك_باسيورل": "openplantbook_sdk.sdk.PLANTBOOK_BASEURL",
}

IMPORT_MODULES = ['openplantbook_sdk', 'openplantbook_sdk.sdk']
IMPORT_CHECK = r"(?<![\w.])(?:openplantbook_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENPLANTBOOK_SDK_HELP = [
    "# openplantbook_sdk - مكتبة openplantbook_sdk للغة APL",
]

_OPENPLANTBOOK_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openplantbook_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENPLANTBOOK_SDK_CONSTS:
        return OPENPLANTBOOK_SDK_CONSTS[word]
    if word in OPENPLANTBOOK_SDK_FUNCS:
        return OPENPLANTBOOK_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENPLANTBOOK_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENPLANTBOOK_SDK_TOKEN.sub(_openplantbook_sdk_replace, text)
