"""مولّد تلقائياً — مكتبة pydantic_zarr لـ APL.

مكتبة pydantic_zarr — مكتبة pydantic_zarr للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_zarr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_ZARR_FUNCS = {
    "بيدانتيك_زار_ف_2_إلى_زار": "pydantic_zarr.v2.to_zarr",
    "بيدانتيك_زار_ف_2_إلى_فلات": "pydantic_zarr.v2.to_flat",
    "بيدانتيك_زار_ف_2_اري_سبيك": "pydantic_zarr.v2.ArraySpec",
    "بيدانتيك_زار_ف_2_اري_سبيك_إلى_زار": "pydantic_zarr.v2.ArraySpec.to_zarr",
    "بيدانتيك_زار_ف_2_اري_سبيك_تشيك_نديم": "pydantic_zarr.v2.ArraySpec.check_ndim",
    "بيدانتيك_زار_ف_2_اري_سبيك_فروم_اري": "pydantic_zarr.v2.ArraySpec.from_array",
    "بيدانتيك_زار_ف_2_اري_سبيك_فروم_زار": "pydantic_zarr.v2.ArraySpec.from_zarr",
    "بيدانتيك_زار_ف_2_اري_سبيك_ليك": "pydantic_zarr.v2.ArraySpec.like",
    "بيدانتيك_زار_ف_2_اوتو_اتريبوتيس": "pydantic_zarr.v2.auto_attributes",
    "بيدانتيك_زار_ف_2_اوتو_تشونكس": "pydantic_zarr.v2.auto_chunks",
    "بيدانتيك_زار_ف_2_اوتو_ديمينسيون_سيباراتور": "pydantic_zarr.v2.auto_dimension_separator",
    "بيدانتيك_زار_ف_2_اوتو_فيل_قيمة": "pydantic_zarr.v2.auto_fill_value",
    "بيدانتيك_زار_ف_2_اوتو_فيلتيرس": "pydantic_zarr.v2.auto_filters",
    "بيدانتيك_زار_ف_2_اوتو_كومبريسير": "pydantic_zarr.v2.auto_compresser",
    "بيدانتيك_زار_ف_2_اوتو_وردير": "pydantic_zarr.v2.auto_order",
    "بيدانتيك_زار_ف_2_بارس_ديمينسيون_سيباراتور": "pydantic_zarr.v2.parse_dimension_separator",
    "بيدانتيك_زار_ف_2_جمّع_سبيك": "pydantic_zarr.v2.GroupSpec",
    "بيدانتيك_زار_ف_2_جمّع_سبيك_إلى_زار": "pydantic_zarr.v2.GroupSpec.to_zarr",
    "بيدانتيك_زار_ف_2_جمّع_سبيك_إلى_فلات": "pydantic_zarr.v2.GroupSpec.to_flat",
    "بيدانتيك_زار_ف_2_جمّع_سبيك_فروم_زار": "pydantic_zarr.v2.GroupSpec.from_zarr",
    "بيدانتيك_زار_ف_2_جمّع_سبيك_فروم_فلات": "pydantic_zarr.v2.GroupSpec.from_flat",
    "بيدانتيك_زار_ف_2_جمّع_سبيك_ليك": "pydantic_zarr.v2.GroupSpec.like",
    "بيدانتيك_زار_ف_2_ديكتيفي_كوديك": "pydantic_zarr.v2.dictify_codec",
    "بيدانتيك_ف_2_سترينجيفي_دتيب": "pydantic_zarr.v2.stringify_dtype",
    "بيدانتيك_زار_ف_2_فروم_زار": "pydantic_zarr.v2.from_zarr",
    "بيدانتيك_زار_ف_2_فروم_فلات": "pydantic_zarr.v2.from_flat",
    "بيدانتيك_زار_ف_2_فروم_فلات_جمّع": "pydantic_zarr.v2.from_flat_group",
    "بيدانتيك_زار_ف_2_نود_سبيك": "pydantic_zarr.v2.NodeSpec",
    "بيدانتيك_زار_ف_3_إلى_زار": "pydantic_zarr.v3.to_zarr",
    "بيدانتيك_زار_ف_3_اري_سبيك": "pydantic_zarr.v3.ArraySpec",
    "بيدانتيك_زار_ف_3_اري_سبيك_إلى_زار": "pydantic_zarr.v3.ArraySpec.to_zarr",
    "بيدانتيك_زار_ف_3_اري_سبيك_فروم_اري": "pydantic_zarr.v3.ArraySpec.from_array",
    "بيدانتيك_زار_ف_3_اري_سبيك_فروم_زار": "pydantic_zarr.v3.ArraySpec.from_zarr",
    "بيدانتيك_ف_3_افتراضي_مقطع_مفتاح_ينكودينج": "pydantic_zarr.v3.DefaultChunkKeyEncoding",
    "بيدانتيك_زار_ف_3_افتراضي_مقطع_مفتاح_ينكودينج_إعداد": "pydantic_zarr.v3.DefaultChunkKeyEncodingConfig",
    "بيدانتيك_زار_ف_3_جمّع_سبيك": "pydantic_zarr.v3.GroupSpec",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_إلى_زار": "pydantic_zarr.v3.GroupSpec.to_zarr",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_فروم_زار": "pydantic_zarr.v3.GroupSpec.from_zarr",
    "بيدانتيك_ف_3_ريجولار_تشونكينج": "pydantic_zarr.v3.RegularChunking",
    "بيدانتيك_زار_ف_3_ريجولار_تشونكينج_إعداد": "pydantic_zarr.v3.RegularChunkingConfig",
    "بيدانتيك_زار_ف_3_فروم_زار": "pydantic_zarr.v3.from_zarr",
    "بيدانتيك_زار_ف_3_ناميد_إعداد": "pydantic_zarr.v3.NamedConfig",
    "بيدانتيك_زار_ف_3_نود_سبيك": "pydantic_zarr.v3.NodeSpec",
    "بيدانتيك_زار_كور_صارم_أساس": "pydantic_zarr.core.StrictBase",
    "بيدانتيك_زار_كور_موديل_ليك": "pydantic_zarr.core.model_like",
    "بيدانتيك_زار_كور_ينسور_مفتاح_نو_مسار": "pydantic_zarr.core.ensure_key_no_path",
    "بيدانتيك_زار_كور_ينسور_ميمبير_اسم": "pydantic_zarr.core.ensure_member_name",
}

PYDANTIC_ZARR_CONSTS = {
}

IMPORT_MODULES = ['pydantic_zarr', 'pydantic_zarr.core', 'pydantic_zarr.v2', 'pydantic_zarr.v3']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_zarr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_ZARR_HELP = [
    "# pydantic_zarr - مكتبة pydantic_zarr — مكتبة pydantic_zarr للغة APL للغة APL",
]

_PYDANTIC_ZARR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_zarr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_ZARR_CONSTS:
        return PYDANTIC_ZARR_CONSTS[word]
    if word in PYDANTIC_ZARR_FUNCS:
        return PYDANTIC_ZARR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_ZARR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_ZARR_TOKEN.sub(_pydantic_zarr_replace, text)
