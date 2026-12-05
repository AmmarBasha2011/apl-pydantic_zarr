"""مولّد تلقائياً — مكتبة pydantic_zarr لـ APL.

مكتبة pydantic_zarr للغة APL.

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
    "بيدانتيك_زار_ف_2_اري_سبيك_فاليدات_فيلتيرس": "pydantic_zarr.v2.ArraySpec.validate_filters",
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
    "بيدانتيك_زار_ف_2_فروم_زار": "pydantic_zarr.v2.from_zarr",
    "بيدانتيك_زار_ف_2_فروم_فلات": "pydantic_zarr.v2.from_flat",
    "بيدانتيك_زار_ف_2_فروم_فلات_جمّع": "pydantic_zarr.v2.from_flat_group",
    "بيدانتيك_زار_ف_2_نود_سبيك": "pydantic_zarr.v2.NodeSpec",
    "بيدانتيك_زار_ف_3_V_2_مقطع_مفتاح_ينكودينج_إعداد": "pydantic_zarr.v3.V2ChunkKeyEncodingConfig",
    "بيدانتيك_زار_ف_3_أي_ناميد_إعداد": "pydantic_zarr.v3.AnyNamedConfig",
    "بيدانتيك_زار_ف_3_إلى_زار": "pydantic_zarr.v3.to_zarr",
    "بيدانتيك_زار_ف_3_إلى_فلات": "pydantic_zarr.v3.to_flat",
    "بيدانتيك_زار_ف_3_اري_سبيك": "pydantic_zarr.v3.ArraySpec",
    "بيدانتيك_زار_ف_3_اري_سبيك_إلى_زار": "pydantic_zarr.v3.ArraySpec.to_zarr",
    "بيدانتيك_زار_ف_3_اري_سبيك_فاليدات_ديمينسيون_ناميس": "pydantic_zarr.v3.ArraySpec.validate_dimension_names",
    "بيدانتيك_زار_ف_3_اري_سبيك_فروم_اري": "pydantic_zarr.v3.ArraySpec.from_array",
    "بيدانتيك_زار_ف_3_اري_سبيك_فروم_زار": "pydantic_zarr.v3.ArraySpec.from_zarr",
    "بيدانتيك_زار_ف_3_اري_سبيك_ليك": "pydantic_zarr.v3.ArraySpec.like",
    "بيدانتيك_زار_ف_3_اري_سبيك_موديل_فرّغ": "pydantic_zarr.v3.ArraySpec.model_dump",
    "بيدانتيك_زار_ف_3_افتراضي_مقطع_مفتاح_ينكودينج_إعداد": "pydantic_zarr.v3.DefaultChunkKeyEncodingConfig",
    "بيدانتيك_زار_ف_3_اوتو_اتريبوتيس": "pydantic_zarr.v3.auto_attributes",
    "بيدانتيك_زار_ف_3_اوتو_ديمينسيون_ناميس": "pydantic_zarr.v3.auto_dimension_names",
    "بيدانتيك_زار_ف_3_اوتو_ستوراج_ترانسفورميرس": "pydantic_zarr.v3.auto_storage_transformers",
    "بيدانتيك_زار_ف_3_اوتو_فيل_قيمة": "pydantic_zarr.v3.auto_fill_value",
    "بيدانتيك_زار_ف_3_اوتو_كوديكس": "pydantic_zarr.v3.auto_codecs",
    "بيدانتيك_زار_ف_3_اوتو_مقطع_جريد": "pydantic_zarr.v3.auto_chunk_grid",
    "بيدانتيك_زار_ف_3_اوتو_مقطع_مفتاح_ينكودينج": "pydantic_zarr.v3.auto_chunk_key_encoding",
    "بيدانتيك_زار_ف_3_بارس_دتيب_ف_3": "pydantic_zarr.v3.parse_dtype_v3",
    "بيدانتيك_زار_ف_3_جمّع_سبيك": "pydantic_zarr.v3.GroupSpec",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_إلى_زار": "pydantic_zarr.v3.GroupSpec.to_zarr",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_إلى_فلات": "pydantic_zarr.v3.GroupSpec.to_flat",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_فروم_زار": "pydantic_zarr.v3.GroupSpec.from_zarr",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_فروم_فلات": "pydantic_zarr.v3.GroupSpec.from_flat",
    "بيدانتيك_زار_ف_3_جمّع_سبيك_ليك": "pydantic_zarr.v3.GroupSpec.like",
    "بيدانتيك_زار_ف_3_ريجولار_تشونكينج_إعداد": "pydantic_zarr.v3.RegularChunkingConfig",
    "بيدانتيك_زار_ف_3_فروم_زار": "pydantic_zarr.v3.from_zarr",
    "بيدانتيك_زار_ف_3_فروم_فلات": "pydantic_zarr.v3.from_flat",
    "بيدانتيك_زار_ف_3_فروم_فلات_جمّع": "pydantic_zarr.v3.from_flat_group",
    "بيدانتيك_زار_ف_3_ناميد_إعداد": "pydantic_zarr.v3.NamedConfig",
    "بيدانتيك_زار_ف_3_نود_سبيك": "pydantic_zarr.v3.NodeSpec",
    "بيدانتيك_زار_كور_بارس_دتيب_ف_2": "pydantic_zarr.core.parse_dtype_v2",
    "بيدانتيك_زار_كور_توبليفي_جسون": "pydantic_zarr.core.tuplify_json",
    "بيدانتيك_زار_كور_صارم_أساس": "pydantic_zarr.core.StrictBase",
    "بيدانتيك_زار_كور_موديل_ليك": "pydantic_zarr.core.model_like",
    "بيدانتيك_زار_كور_ميب_نود": "pydantic_zarr.core.maybe_node",
    "بيدانتيك_زار_كور_ينسور_مفتاح_نو_مسار": "pydantic_zarr.core.ensure_key_no_path",
    "بيدانتيك_زار_كور_ينسور_مولتيبل": "pydantic_zarr.core.ensure_multiple",
    "بيدانتيك_زار_كور_ينسور_ميمبير_اسم": "pydantic_zarr.core.ensure_member_name",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_أساس_جمّع_سبيك": "pydantic_zarr.experimental.v2.BaseGroupSpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_أساس_جمّع_سبيك_ويث_اتريبوتيس": "pydantic_zarr.experimental.v2.BaseGroupSpec.with_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_إلى_زار": "pydantic_zarr.experimental.v2.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_إلى_فلات": "pydantic_zarr.experimental.v2.to_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك": "pydantic_zarr.experimental.v2.ArraySpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_إلى_زار": "pydantic_zarr.experimental.v2.ArraySpec.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_تشيك_نديم": "pydantic_zarr.experimental.v2.ArraySpec.check_ndim",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فاليدات_فيلتيرس": "pydantic_zarr.experimental.v2.ArraySpec.validate_filters",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فروم_اري": "pydantic_zarr.experimental.v2.ArraySpec.from_array",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فروم_زار": "pydantic_zarr.experimental.v2.ArraySpec.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ليك": "pydantic_zarr.experimental.v2.ArraySpec.like",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_اتريبوتيس": "pydantic_zarr.experimental.v2.ArraySpec.with_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_تشونكس": "pydantic_zarr.experimental.v2.ArraySpec.with_chunks",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_دتيب": "pydantic_zarr.experimental.v2.ArraySpec.with_dtype",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_ديمينسيون_سيباراتور": "pydantic_zarr.experimental.v2.ArraySpec.with_dimension_separator",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_شاب": "pydantic_zarr.experimental.v2.ArraySpec.with_shape",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_فيل_قيمة": "pydantic_zarr.experimental.v2.ArraySpec.with_fill_value",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_فيلتيرس": "pydantic_zarr.experimental.v2.ArraySpec.with_filters",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_كومبريسور": "pydantic_zarr.experimental.v2.ArraySpec.with_compressor",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_وردير": "pydantic_zarr.experimental.v2.ArraySpec.with_order",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_اتريبوتيس": "pydantic_zarr.experimental.v2.auto_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_تشونكس": "pydantic_zarr.experimental.v2.auto_chunks",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_ديمينسيون_سيباراتور": "pydantic_zarr.experimental.v2.auto_dimension_separator",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_فيل_قيمة": "pydantic_zarr.experimental.v2.auto_fill_value",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_فيلتيرس": "pydantic_zarr.experimental.v2.auto_filters",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_كومبريسير": "pydantic_zarr.experimental.v2.auto_compresser",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_وردير": "pydantic_zarr.experimental.v2.auto_order",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_بارس_ديمينسيون_سيباراتور": "pydantic_zarr.experimental.v2.parse_dimension_separator",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك": "pydantic_zarr.experimental.v2.GroupSpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_إلى_زار": "pydantic_zarr.experimental.v2.GroupSpec.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_إلى_فلات": "pydantic_zarr.experimental.v2.GroupSpec.to_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فاليدات_ميمبيرس": "pydantic_zarr.experimental.v2.GroupSpec.validate_members",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فروم_زار": "pydantic_zarr.experimental.v2.GroupSpec.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فروم_فلات": "pydantic_zarr.experimental.v2.GroupSpec.from_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_ليك": "pydantic_zarr.experimental.v2.GroupSpec.like",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_ويث_ميمبيرس": "pydantic_zarr.experimental.v2.GroupSpec.with_members",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_ديكتيفي_كوديك": "pydantic_zarr.experimental.v2.dictify_codec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_صارم_أساس": "pydantic_zarr.experimental.v2.StrictBase",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_زار": "pydantic_zarr.experimental.v2.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_فلات": "pydantic_zarr.experimental.v2.from_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_فلات_جمّع": "pydantic_zarr.experimental.v2.from_flat_group",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_أساس_جمّع_سبيك": "pydantic_zarr.experimental.v3.BaseGroupSpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_أساس_جمّع_سبيك_ويث_اتريبوتيس": "pydantic_zarr.experimental.v3.BaseGroupSpec.with_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_أي_ناميد_إعداد": "pydantic_zarr.experimental.v3.AnyNamedConfig",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_إلى_زار": "pydantic_zarr.experimental.v3.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_إلى_فلات": "pydantic_zarr.experimental.v3.to_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك": "pydantic_zarr.experimental.v3.ArraySpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_إلى_زار": "pydantic_zarr.experimental.v3.ArraySpec.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فاليدات_ديمينسيون_ناميس": "pydantic_zarr.experimental.v3.ArraySpec.validate_dimension_names",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فروم_اري": "pydantic_zarr.experimental.v3.ArraySpec.from_array",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فروم_زار": "pydantic_zarr.experimental.v3.ArraySpec.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ليك": "pydantic_zarr.experimental.v3.ArraySpec.like",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_موديل_فرّغ": "pydantic_zarr.experimental.v3.ArraySpec.model_dump",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_اتريبوتيس": "pydantic_zarr.experimental.v3.ArraySpec.with_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_بيانات_نوع": "pydantic_zarr.experimental.v3.ArraySpec.with_data_type",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_ديمينسيون_ناميس": "pydantic_zarr.experimental.v3.ArraySpec.with_dimension_names",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_ستوراج_ترانسفورميرس": "pydantic_zarr.experimental.v3.ArraySpec.with_storage_transformers",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_شاب": "pydantic_zarr.experimental.v3.ArraySpec.with_shape",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_فيل_قيمة": "pydantic_zarr.experimental.v3.ArraySpec.with_fill_value",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_كوديكس": "pydantic_zarr.experimental.v3.ArraySpec.with_codecs",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_مقطع_جريد": "pydantic_zarr.experimental.v3.ArraySpec.with_chunk_grid",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_مقطع_مفتاح_ينكودينج": "pydantic_zarr.experimental.v3.ArraySpec.with_chunk_key_encoding",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_افتراضي_مقطع_مفتاح_ينكودينج_إعداد": "pydantic_zarr.experimental.v3.DefaultChunkKeyEncodingConfig",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_الويد_يكسترا_فيلد": "pydantic_zarr.experimental.v3.AllowedExtraField",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_اتريبوتيس": "pydantic_zarr.experimental.v3.auto_attributes",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_ديمينسيون_ناميس": "pydantic_zarr.experimental.v3.auto_dimension_names",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_ستوراج_ترانسفورميرس": "pydantic_zarr.experimental.v3.auto_storage_transformers",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_فيل_قيمة": "pydantic_zarr.experimental.v3.auto_fill_value",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_كوديكس": "pydantic_zarr.experimental.v3.auto_codecs",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_مقطع_جريد": "pydantic_zarr.experimental.v3.auto_chunk_grid",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_مقطع_مفتاح_ينكودينج": "pydantic_zarr.experimental.v3.auto_chunk_key_encoding",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_بارس_دتيب_ف_3": "pydantic_zarr.experimental.v3.parse_dtype_v3",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك": "pydantic_zarr.experimental.v3.GroupSpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_إلى_زار": "pydantic_zarr.experimental.v3.GroupSpec.to_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_إلى_فلات": "pydantic_zarr.experimental.v3.GroupSpec.to_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فاليدات_ميمبيرس": "pydantic_zarr.experimental.v3.GroupSpec.validate_members",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فروم_زار": "pydantic_zarr.experimental.v3.GroupSpec.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فروم_فلات": "pydantic_zarr.experimental.v3.GroupSpec.from_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_ليك": "pydantic_zarr.experimental.v3.GroupSpec.like",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_ويث_ميمبيرس": "pydantic_zarr.experimental.v3.GroupSpec.with_members",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_ريجولار_تشونكينج_إعداد": "pydantic_zarr.experimental.v3.RegularChunkingConfig",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_صارم_أساس": "pydantic_zarr.experimental.v3.StrictBase",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_زار": "pydantic_zarr.experimental.v3.from_zarr",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_فلات": "pydantic_zarr.experimental.v3.from_flat",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_فلات_جمّع": "pydantic_zarr.experimental.v3.from_flat_group",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_ناميد_إعداد": "pydantic_zarr.experimental.v3.NamedConfig",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_نود_سبيك": "pydantic_zarr.experimental.v3.NodeSpec",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_نود_سبيك_فاليدات_يكسترا_فيلدس": "pydantic_zarr.experimental.v3.NodeSpec.validate_extra_fields",
    "بيدانتيك_زار_يكسبيريمينتال_كور_بارس_دتيب_ف_2": "pydantic_zarr.experimental.core.parse_dtype_v2",
    "بيدانتيك_زار_يكسبيريمينتال_كور_توبليفي_جسون": "pydantic_zarr.experimental.core.tuplify_json",
    "بيدانتيك_زار_يكسبيريمينتال_كور_جسون_يق": "pydantic_zarr.experimental.core.json_eq",
    "بيدانتيك_زار_يكسبيريمينتال_كور_موديل_ليك": "pydantic_zarr.experimental.core.model_like",
    "بيدانتيك_زار_يكسبيريمينتال_كور_ميب_نود": "pydantic_zarr.experimental.core.maybe_node",
    "بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_مفتاح_نو_مسار": "pydantic_zarr.experimental.core.ensure_key_no_path",
    "بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_مولتيبل": "pydantic_zarr.experimental.core.ensure_multiple",
    "بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_ميمبير_اسم": "pydantic_zarr.experimental.core.ensure_member_name",
}

PYDANTIC_ZARR_CONSTS = {
    "بيدانتيك_زار_ف_2_TYPE_تشيكينج": "pydantic_zarr.v2.TYPE_CHECKING",
    "بيدانتيك_زار_ف_3_TYPE_تشيكينج": "pydantic_zarr.v3.TYPE_CHECKING",
    "بيدانتيك_زار_كور_TYPE_تشيكينج": "pydantic_zarr.core.TYPE_CHECKING",
    "بيدانتيك_زار_يكسبيريمينتال_ف_2_TYPE_تشيكينج": "pydantic_zarr.experimental.v2.TYPE_CHECKING",
    "بيدانتيك_زار_يكسبيريمينتال_ف_3_TYPE_تشيكينج": "pydantic_zarr.experimental.v3.TYPE_CHECKING",
    "بيدانتيك_زار_يكسبيريمينتال_كور_TYPE_تشيكينج": "pydantic_zarr.experimental.core.TYPE_CHECKING",
}

IMPORT_MODULES = ['pydantic_zarr', 'pydantic_zarr.core', 'pydantic_zarr.experimental.core', 'pydantic_zarr.experimental.v2', 'pydantic_zarr.experimental.v3', 'pydantic_zarr.v2', 'pydantic_zarr.v3']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_zarr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_ZARR_HELP = [
    "# pydantic_zarr - مكتبة pydantic_zarr للغة APL",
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
