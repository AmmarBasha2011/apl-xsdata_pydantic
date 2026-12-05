"""مولّد تلقائياً — مكتبة xsdata_pydantic لـ APL.

مكتبة xsdata_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xsdata_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XSDATA_PYDANTIC_FUNCS = {
    "كسداتا_بيدانتيك_بيندينجس_بيكود_سيرياليزير": "xsdata_pydantic.bindings.PycodeSerializer",
    "كسداتا_بيدانتيك_بيندينجس_تري_بارسير": "xsdata_pydantic.bindings.TreeParser",
    "كسداتا_بيدانتيك_بيندينجس_جسون_بارسير": "xsdata_pydantic.bindings.JsonParser",
    "كسداتا_بيدانتيك_بيندينجس_جسون_سيرياليزير": "xsdata_pydantic.bindings.JsonSerializer",
    "كسداتا_بيدانتيك_بيندينجس_قاموس_ديكودير": "xsdata_pydantic.bindings.DictDecoder",
    "كسداتا_بيدانتيك_بيندينجس_قاموس_ينكودير": "xsdata_pydantic.bindings.DictEncoder",
    "كسداتا_بيدانتيك_بيندينجس_كسمل_بارسير": "xsdata_pydantic.bindings.XmlParser",
    "كسداتا_بيدانتيك_بيندينجس_كسمل_سيرياليزير": "xsdata_pydantic.bindings.XmlSerializer",
    "كسداتا_بيدانتيك_بيندينجس_كسمل_كونتيكست": "xsdata_pydantic.bindings.XmlContext",
    "كسداتا_بيدانتيك_بيندينجس_وسير_كسمل_بارسير": "xsdata_pydantic.bindings.UserXmlParser",
    "كسداتا_بيدانتيك_فيلدس_فيلد": "xsdata_pydantic.fields.field",
    "كسداتا_بيدانتيك_فيلدس_فيلد_معلومات": "xsdata_pydantic.fields.FieldInfo",
    "كسداتا_بيدانتيك_كومبات_أي_يليمينت": "xsdata_pydantic.compat.AnyElement",
    "كسداتا_بيدانتيك_كومبات_إعداد": "xsdata_pydantic.compat.Config",
    "كسداتا_بيدانتيك_كومبات_بيدانتيك": "xsdata_pydantic.compat.Pydantic",
    "كسداتا_بيدانتيك_كومبات_بيدانتيك_جلب_فيلدس": "xsdata_pydantic.compat.Pydantic.get_fields",
    "كسداتا_بيدانتيك_كومبات_بيدانتيك_هل_موديل": "xsdata_pydantic.compat.Pydantic.is_model",
    "كسداتا_بيدانتيك_كومبات_ديريفيد_يليمينت": "xsdata_pydantic.compat.DerivedElement",
    "كسداتا_بيدانتيك_كومبات_ضبط_فاليداتور": "xsdata_pydantic.compat.set_validator",
    "كسداتا_بيدانتيك_كومبات_فيلد_معلومات": "xsdata_pydantic.compat.FieldInfo",
}

XSDATA_PYDANTIC_CONSTS = {
}

IMPORT_MODULES = ['xsdata_pydantic', 'xsdata_pydantic.bindings', 'xsdata_pydantic.compat', 'xsdata_pydantic.fields']
IMPORT_CHECK = r"(?<![\w.])(?:xsdata_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XSDATA_PYDANTIC_HELP = [
    "# xsdata_pydantic - مكتبة xsdata_pydantic للغة APL",
]

_XSDATA_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xsdata_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XSDATA_PYDANTIC_CONSTS:
        return XSDATA_PYDANTIC_CONSTS[word]
    if word in XSDATA_PYDANTIC_FUNCS:
        return XSDATA_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XSDATA_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XSDATA_PYDANTIC_TOKEN.sub(_xsdata_pydantic_replace, text)
