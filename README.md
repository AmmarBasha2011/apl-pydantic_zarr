# مكتبة pydantic_zarr للغة APL

مكتبة pydantic_zarr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_zarr`.

## التثبيت

```
عمار مكتبة تحميل pydantic_zarr
```

أو من داخل مشروعك:

```apl
استورد pydantic_zarr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_zarr`، فلازم تكون متسطبة:

```
pip install pydantic-zarr
```

## الكلمات اللي بتضيفها

**170 عنصراً عربياً** (الدوال: 164، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_زار_ف_2_إلى_زار` | `pydantic_zarr.v2.to_zarr` | دالة |
| `بيدانتيك_زار_ف_2_إلى_فلات` | `pydantic_zarr.v2.to_flat` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك` | `pydantic_zarr.v2.ArraySpec` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_إلى_زار` | `pydantic_zarr.v2.ArraySpec.to_zarr` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_تشيك_نديم` | `pydantic_zarr.v2.ArraySpec.check_ndim` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_فاليدات_فيلتيرس` | `pydantic_zarr.v2.ArraySpec.validate_filters` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_فروم_اري` | `pydantic_zarr.v2.ArraySpec.from_array` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_فروم_زار` | `pydantic_zarr.v2.ArraySpec.from_zarr` | دالة |
| `بيدانتيك_زار_ف_2_اري_سبيك_ليك` | `pydantic_zarr.v2.ArraySpec.like` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_اتريبوتيس` | `pydantic_zarr.v2.auto_attributes` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_تشونكس` | `pydantic_zarr.v2.auto_chunks` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_ديمينسيون_سيباراتور` | `pydantic_zarr.v2.auto_dimension_separator` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_فيل_قيمة` | `pydantic_zarr.v2.auto_fill_value` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_فيلتيرس` | `pydantic_zarr.v2.auto_filters` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_كومبريسير` | `pydantic_zarr.v2.auto_compresser` | دالة |
| `بيدانتيك_زار_ف_2_اوتو_وردير` | `pydantic_zarr.v2.auto_order` | دالة |
| `بيدانتيك_زار_ف_2_بارس_ديمينسيون_سيباراتور` | `pydantic_zarr.v2.parse_dimension_separator` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك` | `pydantic_zarr.v2.GroupSpec` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك_إلى_زار` | `pydantic_zarr.v2.GroupSpec.to_zarr` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك_إلى_فلات` | `pydantic_zarr.v2.GroupSpec.to_flat` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك_فروم_زار` | `pydantic_zarr.v2.GroupSpec.from_zarr` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك_فروم_فلات` | `pydantic_zarr.v2.GroupSpec.from_flat` | دالة |
| `بيدانتيك_زار_ف_2_جمّع_سبيك_ليك` | `pydantic_zarr.v2.GroupSpec.like` | دالة |
| `بيدانتيك_زار_ف_2_ديكتيفي_كوديك` | `pydantic_zarr.v2.dictify_codec` | دالة |
| `بيدانتيك_زار_ف_2_فروم_زار` | `pydantic_zarr.v2.from_zarr` | دالة |
| `بيدانتيك_زار_ف_2_فروم_فلات` | `pydantic_zarr.v2.from_flat` | دالة |
| `بيدانتيك_زار_ف_2_فروم_فلات_جمّع` | `pydantic_zarr.v2.from_flat_group` | دالة |
| `بيدانتيك_زار_ف_2_نود_سبيك` | `pydantic_zarr.v2.NodeSpec` | دالة |
| `بيدانتيك_زار_ف_3_V_2_مقطع_مفتاح_ينكودينج_إعداد` | `pydantic_zarr.v3.V2ChunkKeyEncodingConfig` | دالة |
| `بيدانتيك_زار_ف_3_أي_ناميد_إعداد` | `pydantic_zarr.v3.AnyNamedConfig` | دالة |
| `بيدانتيك_زار_ف_3_إلى_زار` | `pydantic_zarr.v3.to_zarr` | دالة |
| `بيدانتيك_زار_ف_3_إلى_فلات` | `pydantic_zarr.v3.to_flat` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك` | `pydantic_zarr.v3.ArraySpec` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_إلى_زار` | `pydantic_zarr.v3.ArraySpec.to_zarr` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_فاليدات_ديمينسيون_ناميس` | `pydantic_zarr.v3.ArraySpec.validate_dimension_names` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_فروم_اري` | `pydantic_zarr.v3.ArraySpec.from_array` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_فروم_زار` | `pydantic_zarr.v3.ArraySpec.from_zarr` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_ليك` | `pydantic_zarr.v3.ArraySpec.like` | دالة |
| `بيدانتيك_زار_ف_3_اري_سبيك_موديل_فرّغ` | `pydantic_zarr.v3.ArraySpec.model_dump` | دالة |
| `بيدانتيك_زار_ف_3_افتراضي_مقطع_مفتاح_ينكودينج_إعداد` | `pydantic_zarr.v3.DefaultChunkKeyEncodingConfig` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_اتريبوتيس` | `pydantic_zarr.v3.auto_attributes` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_ديمينسيون_ناميس` | `pydantic_zarr.v3.auto_dimension_names` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_ستوراج_ترانسفورميرس` | `pydantic_zarr.v3.auto_storage_transformers` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_فيل_قيمة` | `pydantic_zarr.v3.auto_fill_value` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_كوديكس` | `pydantic_zarr.v3.auto_codecs` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_مقطع_جريد` | `pydantic_zarr.v3.auto_chunk_grid` | دالة |
| `بيدانتيك_زار_ف_3_اوتو_مقطع_مفتاح_ينكودينج` | `pydantic_zarr.v3.auto_chunk_key_encoding` | دالة |
| `بيدانتيك_زار_ف_3_بارس_دتيب_ف_3` | `pydantic_zarr.v3.parse_dtype_v3` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك` | `pydantic_zarr.v3.GroupSpec` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك_إلى_زار` | `pydantic_zarr.v3.GroupSpec.to_zarr` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك_إلى_فلات` | `pydantic_zarr.v3.GroupSpec.to_flat` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك_فروم_زار` | `pydantic_zarr.v3.GroupSpec.from_zarr` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك_فروم_فلات` | `pydantic_zarr.v3.GroupSpec.from_flat` | دالة |
| `بيدانتيك_زار_ف_3_جمّع_سبيك_ليك` | `pydantic_zarr.v3.GroupSpec.like` | دالة |
| `بيدانتيك_زار_ف_3_ريجولار_تشونكينج_إعداد` | `pydantic_zarr.v3.RegularChunkingConfig` | دالة |
| `بيدانتيك_زار_ف_3_فروم_زار` | `pydantic_zarr.v3.from_zarr` | دالة |
| `بيدانتيك_زار_ف_3_فروم_فلات` | `pydantic_zarr.v3.from_flat` | دالة |
| `بيدانتيك_زار_ف_3_فروم_فلات_جمّع` | `pydantic_zarr.v3.from_flat_group` | دالة |
| `بيدانتيك_زار_ف_3_ناميد_إعداد` | `pydantic_zarr.v3.NamedConfig` | دالة |
| `بيدانتيك_زار_ف_3_نود_سبيك` | `pydantic_zarr.v3.NodeSpec` | دالة |
| `بيدانتيك_زار_كور_بارس_دتيب_ف_2` | `pydantic_zarr.core.parse_dtype_v2` | دالة |
| `بيدانتيك_زار_كور_توبليفي_جسون` | `pydantic_zarr.core.tuplify_json` | دالة |
| `بيدانتيك_زار_كور_صارم_أساس` | `pydantic_zarr.core.StrictBase` | دالة |
| `بيدانتيك_زار_كور_موديل_ليك` | `pydantic_zarr.core.model_like` | دالة |
| `بيدانتيك_زار_كور_ميب_نود` | `pydantic_zarr.core.maybe_node` | دالة |
| `بيدانتيك_زار_كور_ينسور_مفتاح_نو_مسار` | `pydantic_zarr.core.ensure_key_no_path` | دالة |
| `بيدانتيك_زار_كور_ينسور_مولتيبل` | `pydantic_zarr.core.ensure_multiple` | دالة |
| `بيدانتيك_زار_كور_ينسور_ميمبير_اسم` | `pydantic_zarr.core.ensure_member_name` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_أساس_جمّع_سبيك` | `pydantic_zarr.experimental.v2.BaseGroupSpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_أساس_جمّع_سبيك_ويث_اتريبوتيس` | `pydantic_zarr.experimental.v2.BaseGroupSpec.with_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_إلى_زار` | `pydantic_zarr.experimental.v2.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_إلى_فلات` | `pydantic_zarr.experimental.v2.to_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك` | `pydantic_zarr.experimental.v2.ArraySpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_إلى_زار` | `pydantic_zarr.experimental.v2.ArraySpec.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_تشيك_نديم` | `pydantic_zarr.experimental.v2.ArraySpec.check_ndim` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فاليدات_فيلتيرس` | `pydantic_zarr.experimental.v2.ArraySpec.validate_filters` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فروم_اري` | `pydantic_zarr.experimental.v2.ArraySpec.from_array` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_فروم_زار` | `pydantic_zarr.experimental.v2.ArraySpec.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ليك` | `pydantic_zarr.experimental.v2.ArraySpec.like` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_اتريبوتيس` | `pydantic_zarr.experimental.v2.ArraySpec.with_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_تشونكس` | `pydantic_zarr.experimental.v2.ArraySpec.with_chunks` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_دتيب` | `pydantic_zarr.experimental.v2.ArraySpec.with_dtype` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_ديمينسيون_سيباراتور` | `pydantic_zarr.experimental.v2.ArraySpec.with_dimension_separator` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_شاب` | `pydantic_zarr.experimental.v2.ArraySpec.with_shape` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_فيل_قيمة` | `pydantic_zarr.experimental.v2.ArraySpec.with_fill_value` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_فيلتيرس` | `pydantic_zarr.experimental.v2.ArraySpec.with_filters` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_كومبريسور` | `pydantic_zarr.experimental.v2.ArraySpec.with_compressor` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اري_سبيك_ويث_وردير` | `pydantic_zarr.experimental.v2.ArraySpec.with_order` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_اتريبوتيس` | `pydantic_zarr.experimental.v2.auto_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_تشونكس` | `pydantic_zarr.experimental.v2.auto_chunks` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_ديمينسيون_سيباراتور` | `pydantic_zarr.experimental.v2.auto_dimension_separator` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_فيل_قيمة` | `pydantic_zarr.experimental.v2.auto_fill_value` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_فيلتيرس` | `pydantic_zarr.experimental.v2.auto_filters` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_كومبريسير` | `pydantic_zarr.experimental.v2.auto_compresser` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_اوتو_وردير` | `pydantic_zarr.experimental.v2.auto_order` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_بارس_ديمينسيون_سيباراتور` | `pydantic_zarr.experimental.v2.parse_dimension_separator` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك` | `pydantic_zarr.experimental.v2.GroupSpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_إلى_زار` | `pydantic_zarr.experimental.v2.GroupSpec.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_إلى_فلات` | `pydantic_zarr.experimental.v2.GroupSpec.to_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فاليدات_ميمبيرس` | `pydantic_zarr.experimental.v2.GroupSpec.validate_members` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فروم_زار` | `pydantic_zarr.experimental.v2.GroupSpec.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_فروم_فلات` | `pydantic_zarr.experimental.v2.GroupSpec.from_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_ليك` | `pydantic_zarr.experimental.v2.GroupSpec.like` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_جمّع_سبيك_ويث_ميمبيرس` | `pydantic_zarr.experimental.v2.GroupSpec.with_members` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_ديكتيفي_كوديك` | `pydantic_zarr.experimental.v2.dictify_codec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_صارم_أساس` | `pydantic_zarr.experimental.v2.StrictBase` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_زار` | `pydantic_zarr.experimental.v2.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_فلات` | `pydantic_zarr.experimental.v2.from_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_فروم_فلات_جمّع` | `pydantic_zarr.experimental.v2.from_flat_group` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_أساس_جمّع_سبيك` | `pydantic_zarr.experimental.v3.BaseGroupSpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_أساس_جمّع_سبيك_ويث_اتريبوتيس` | `pydantic_zarr.experimental.v3.BaseGroupSpec.with_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_أي_ناميد_إعداد` | `pydantic_zarr.experimental.v3.AnyNamedConfig` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_إلى_زار` | `pydantic_zarr.experimental.v3.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_إلى_فلات` | `pydantic_zarr.experimental.v3.to_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك` | `pydantic_zarr.experimental.v3.ArraySpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_إلى_زار` | `pydantic_zarr.experimental.v3.ArraySpec.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فاليدات_ديمينسيون_ناميس` | `pydantic_zarr.experimental.v3.ArraySpec.validate_dimension_names` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فروم_اري` | `pydantic_zarr.experimental.v3.ArraySpec.from_array` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_فروم_زار` | `pydantic_zarr.experimental.v3.ArraySpec.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ليك` | `pydantic_zarr.experimental.v3.ArraySpec.like` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_موديل_فرّغ` | `pydantic_zarr.experimental.v3.ArraySpec.model_dump` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_اتريبوتيس` | `pydantic_zarr.experimental.v3.ArraySpec.with_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_بيانات_نوع` | `pydantic_zarr.experimental.v3.ArraySpec.with_data_type` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_ديمينسيون_ناميس` | `pydantic_zarr.experimental.v3.ArraySpec.with_dimension_names` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_ستوراج_ترانسفورميرس` | `pydantic_zarr.experimental.v3.ArraySpec.with_storage_transformers` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_شاب` | `pydantic_zarr.experimental.v3.ArraySpec.with_shape` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_فيل_قيمة` | `pydantic_zarr.experimental.v3.ArraySpec.with_fill_value` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_كوديكس` | `pydantic_zarr.experimental.v3.ArraySpec.with_codecs` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_مقطع_جريد` | `pydantic_zarr.experimental.v3.ArraySpec.with_chunk_grid` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اري_سبيك_ويث_مقطع_مفتاح_ينكودينج` | `pydantic_zarr.experimental.v3.ArraySpec.with_chunk_key_encoding` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_افتراضي_مقطع_مفتاح_ينكودينج_إعداد` | `pydantic_zarr.experimental.v3.DefaultChunkKeyEncodingConfig` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_الويد_يكسترا_فيلد` | `pydantic_zarr.experimental.v3.AllowedExtraField` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_اتريبوتيس` | `pydantic_zarr.experimental.v3.auto_attributes` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_ديمينسيون_ناميس` | `pydantic_zarr.experimental.v3.auto_dimension_names` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_ستوراج_ترانسفورميرس` | `pydantic_zarr.experimental.v3.auto_storage_transformers` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_فيل_قيمة` | `pydantic_zarr.experimental.v3.auto_fill_value` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_كوديكس` | `pydantic_zarr.experimental.v3.auto_codecs` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_مقطع_جريد` | `pydantic_zarr.experimental.v3.auto_chunk_grid` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_اوتو_مقطع_مفتاح_ينكودينج` | `pydantic_zarr.experimental.v3.auto_chunk_key_encoding` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_بارس_دتيب_ف_3` | `pydantic_zarr.experimental.v3.parse_dtype_v3` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك` | `pydantic_zarr.experimental.v3.GroupSpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_إلى_زار` | `pydantic_zarr.experimental.v3.GroupSpec.to_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_إلى_فلات` | `pydantic_zarr.experimental.v3.GroupSpec.to_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فاليدات_ميمبيرس` | `pydantic_zarr.experimental.v3.GroupSpec.validate_members` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فروم_زار` | `pydantic_zarr.experimental.v3.GroupSpec.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_فروم_فلات` | `pydantic_zarr.experimental.v3.GroupSpec.from_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_ليك` | `pydantic_zarr.experimental.v3.GroupSpec.like` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_جمّع_سبيك_ويث_ميمبيرس` | `pydantic_zarr.experimental.v3.GroupSpec.with_members` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_ريجولار_تشونكينج_إعداد` | `pydantic_zarr.experimental.v3.RegularChunkingConfig` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_صارم_أساس` | `pydantic_zarr.experimental.v3.StrictBase` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_زار` | `pydantic_zarr.experimental.v3.from_zarr` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_فلات` | `pydantic_zarr.experimental.v3.from_flat` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_فروم_فلات_جمّع` | `pydantic_zarr.experimental.v3.from_flat_group` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_ناميد_إعداد` | `pydantic_zarr.experimental.v3.NamedConfig` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_نود_سبيك` | `pydantic_zarr.experimental.v3.NodeSpec` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_نود_سبيك_فاليدات_يكسترا_فيلدس` | `pydantic_zarr.experimental.v3.NodeSpec.validate_extra_fields` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_بارس_دتيب_ف_2` | `pydantic_zarr.experimental.core.parse_dtype_v2` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_توبليفي_جسون` | `pydantic_zarr.experimental.core.tuplify_json` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_جسون_يق` | `pydantic_zarr.experimental.core.json_eq` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_موديل_ليك` | `pydantic_zarr.experimental.core.model_like` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_ميب_نود` | `pydantic_zarr.experimental.core.maybe_node` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_مفتاح_نو_مسار` | `pydantic_zarr.experimental.core.ensure_key_no_path` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_مولتيبل` | `pydantic_zarr.experimental.core.ensure_multiple` | دالة |
| `بيدانتيك_زار_يكسبيريمينتال_كور_ينسور_ميمبير_اسم` | `pydantic_zarr.experimental.core.ensure_member_name` | دالة |
| `بيدانتيك_زار_ف_2_TYPE_تشيكينج` | `pydantic_zarr.v2.TYPE_CHECKING` | ثابت |
| `بيدانتيك_زار_ف_3_TYPE_تشيكينج` | `pydantic_zarr.v3.TYPE_CHECKING` | ثابت |
| `بيدانتيك_زار_كور_TYPE_تشيكينج` | `pydantic_zarr.core.TYPE_CHECKING` | ثابت |
| `بيدانتيك_زار_يكسبيريمينتال_ف_2_TYPE_تشيكينج` | `pydantic_zarr.experimental.v2.TYPE_CHECKING` | ثابت |
| `بيدانتيك_زار_يكسبيريمينتال_ف_3_TYPE_تشيكينج` | `pydantic_zarr.experimental.v3.TYPE_CHECKING` | ثابت |
| `بيدانتيك_زار_يكسبيريمينتال_كور_TYPE_تشيكينج` | `pydantic_zarr.experimental.core.TYPE_CHECKING` | ثابت |
