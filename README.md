# مكتبة pillow_heif للغة APL

صور HEIF. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pillow_heif`.

## التثبيت

```
عمار مكتبة تحميل pillow_heif
```

أو من داخل مشروعك:

```apl
استورد pillow_heif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pillow_heif`، فلازم تكون متسطبة:

```
pip install pillow-heif
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 49، الثوابت: 91).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلو_هايف_اس_بلوجين_ريجيستير_هيف_وبينير` | `pillow_heif.as_plugin.register_heif_opener` | دالة |
| `بيلو_هايف_اس_بلوجين_هيف_يماج_ملف` | `pillow_heif.as_plugin.HeifImageFile` | دالة |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس` | `pillow_heif.constants.HeifTransferCharacteristics` | دالة |
| `بيلو_هايف_كونستانتس_هيف_تشانيل` | `pillow_heif.constants.HeifChannel` | دالة |
| `بيلو_هايف_كونستانتس_هيف_تشروما` | `pillow_heif.constants.HeifChroma` | دالة |
| `بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع` | `pillow_heif.constants.HeifDepthRepresentationType` | دالة |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس` | `pillow_heif.constants.HeifColorPrimaries` | دالة |
| `بيلو_هايف_كونستانتس_هيف_كولورسباك` | `pillow_heif.constants.HeifColorspace` | دالة |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات` | `pillow_heif.constants.HeifCompressionFormat` | دالة |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس` | `pillow_heif.constants.HeifMatrixCoefficients` | دالة |
| `بيلو_هايف_ميسك_جلب_ملف_ميميتيب` | `pillow_heif.misc.get_file_mimetype` | دالة |
| `بيلو_هايف_ميسك_حمّل_ليبهيف_بلوجين` | `pillow_heif.misc.load_libheif_plugin` | دالة |
| `بيلو_هايف_ميسك_ساف_كولورسباك_تشروما` | `pillow_heif.misc.save_colorspace_chroma` | دالة |
| `بيلو_هايف_ميسك_ضبط_ورينتاتيون` | `pillow_heif.misc.set_orientation` | دالة |
| `بيلو_هايف_ميسك_كتكس_ينكود` | `pillow_heif.misc.CtxEncode` | دالة |
| `بيلو_هايف_ميسك_كتكس_ينكود_أضف_يماج` | `pillow_heif.misc.CtxEncode.add_image` | دالة |
| `بيلو_هايف_ميسك_كتكس_ينكود_أضف_يماج_يكبكر` | `pillow_heif.misc.CtxEncode.add_image_ycbcr` | دالة |
| `بيلو_هايف_ميسك_كتكس_ينكود_ساف` | `pillow_heif.misc.CtxEncode.save` | دالة |
| `بيلو_هايف_ميسك_ملف_ساورك` | `pillow_heif.misc.FileSource` | دالة |
| `بيلو_هايف_ميسك_ملف_ساورك_اقرأ_رأس` | `pillow_heif.misc.FileSource.read_head` | دالة |
| `بيلو_هايف_ميسك_ملف_ساورك_اقرأ_عند` | `pillow_heif.misc.FileSource.read_at` | دالة |
| `بيلو_هايف_ميسك_ميم_C_يماج` | `pillow_heif.misc.MimCImage` | دالة |
| `بيلو_هايف_ميسك_ميم_C_يماج_اقرأ_ملف` | `pillow_heif.misc.MimCImage.read_file` | دالة |
| `بيلو_هايف_ميسك_ميم_C_يماج_جلب_ثومبنيل` | `pillow_heif.misc.MimCImage.get_thumbnail` | دالة |
| `بيلو_هايف_هيف_أساس_يماج` | `pillow_heif.heif.BaseImage` | دالة |
| `بيلو_هايف_هيف_أساس_يماج_إلى_بيلو` | `pillow_heif.heif.BaseImage.to_pillow` | دالة |
| `بيلو_هايف_هيف_أساس_يماج_حمّل` | `pillow_heif.heif.BaseImage.load` | دالة |
| `بيلو_هايف_هيف_افتح_هيف` | `pillow_heif.heif.open_heif` | دالة |
| `بيلو_هايف_هيف_اقرأ_هيف` | `pillow_heif.heif.read_heif` | دالة |
| `بيلو_هايف_هيف_فروم_بايتات` | `pillow_heif.heif.from_bytes` | دالة |
| `بيلو_هايف_هيف_فروم_بيلو` | `pillow_heif.heif.from_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_اوكس_يماج` | `pillow_heif.heif.HeifAuxImage` | دالة |
| `بيلو_هايف_هيف_هيف_ثومبنيل` | `pillow_heif.heif.HeifThumbnail` | دالة |
| `بيلو_هايف_هيف_هيف_ثومبنيل_إلى_بيلو` | `pillow_heif.heif.HeifThumbnail.to_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_ديبث_يماج` | `pillow_heif.heif.HeifDepthImage` | دالة |
| `بيلو_هايف_هيف_هيف_ديبث_يماج_إلى_بيلو` | `pillow_heif.heif.HeifDepthImage.to_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_ملف` | `pillow_heif.heif.HeifFile` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_أضف_فروم_بيلو` | `pillow_heif.heif.HeifFile.add_from_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_أضف_فروم_هيف` | `pillow_heif.heif.HeifFile.add_from_heif` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_أضف_فرومبيتيس` | `pillow_heif.heif.HeifFile.add_frombytes` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_إلى_بيلو` | `pillow_heif.heif.HeifFile.to_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_جلب_اوكس_يماج` | `pillow_heif.heif.HeifFile.get_aux_image` | دالة |
| `بيلو_هايف_هيف_هيف_ملف_ساف` | `pillow_heif.heif.HeifFile.save` | دالة |
| `بيلو_هايف_هيف_هيف_يماج` | `pillow_heif.heif.HeifImage` | دالة |
| `بيلو_هايف_هيف_هيف_يماج_إلى_بيلو` | `pillow_heif.heif.HeifImage.to_pillow` | دالة |
| `بيلو_هايف_هيف_هيف_يماج_جلب_اوكس_يماج` | `pillow_heif.heif.HeifImage.get_aux_image` | دالة |
| `بيلو_هايف_هيف_هيف_يماج_جلب_ثومبنيل` | `pillow_heif.heif.HeifImage.get_thumbnail` | دالة |
| `بيلو_هايف_هيف_يس_سوبورتيد` | `pillow_heif.heif.is_supported` | دالة |
| `بيلو_هايف_هيف_ينكود` | `pillow_heif.heif.encode` | دالة |
| `بيلو_هايف_خيارات_AUX_يماجيس` | `pillow_heif.options.AUX_IMAGES` | ثابت |
| `بيلو_هايف_خيارات_DEPTH_يماجيس` | `pillow_heif.options.DEPTH_IMAGES` | ثابت |
| `بيلو_هايف_خيارات_GRID_TILE_SIZE` | `pillow_heif.options.GRID_TILE_SIZE` | ثابت |
| `بيلو_هايف_خيارات_SAVE_HDR_TO_12_BIT` | `pillow_heif.options.SAVE_HDR_TO_12_BIT` | ثابت |
| `بيلو_هايف_خيارات_SAVE_NCLX_بروفيل` | `pillow_heif.options.SAVE_NCLX_PROFILE` | ثابت |
| `بيلو_هايف_خيارات_ثومبنيلس` | `pillow_heif.options.THUMBNAILS` | ثابت |
| `بيلو_هايف_خيارات_ديسابل_سيكوريتي_ليميتس` | `pillow_heif.options.DISABLE_SECURITY_LIMITS` | ثابت |
| `بيلو_هايف_خيارات_ديكود_ثريدس` | `pillow_heif.options.DECODE_THREADS` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_IEC_61966_2_1` | `pillow_heif.constants.HeifTransferCharacteristics.IEC_61966_2_1` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_IEC_61966_2_4` | `pillow_heif.constants.HeifTransferCharacteristics.IEC_61966_2_4` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_1361` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_1361` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2020_2_10BIT` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2020_2_10BIT` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2020_2_12BIT` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2020_2_12BIT` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2100_0_HLG` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2100_0_HLG` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2100_0_PQ` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2100_0_PQ` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_470_6_سيستيم_B_G` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_470_6_SYSTEM_B_G` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_470_6_سيستيم_M` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_470_6_SYSTEM_M` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_601_6` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_601_6` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_709_5` | `pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_709_5` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_SMPTE_240M` | `pillow_heif.constants.HeifTransferCharacteristics.SMPTE_240M` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_SMPTE_ST_428_1` | `pillow_heif.constants.HeifTransferCharacteristics.SMPTE_ST_428_1` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لوجاريثميك_100` | `pillow_heif.constants.HeifTransferCharacteristics.LOGARITHMIC_100` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لوجاريثميك_100_سقرت10` | `pillow_heif.constants.HeifTransferCharacteristics.LOGARITHMIC_100_SQRT10` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لينير` | `pillow_heif.constants.HeifTransferCharacteristics.LINEAR` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ونسبيسيفيد` | `pillow_heif.constants.HeifTransferCharacteristics.UNSPECIFIED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_ALPHA` | `pillow_heif.constants.HeifChannel.CHANNEL_ALPHA` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_B` | `pillow_heif.constants.HeifChannel.CHANNEL_B` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_CB` | `pillow_heif.constants.HeifChannel.CHANNEL_CB` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_CR` | `pillow_heif.constants.HeifChannel.CHANNEL_CR` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_G` | `pillow_heif.constants.HeifChannel.CHANNEL_G` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_R` | `pillow_heif.constants.HeifChannel.CHANNEL_R` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_Y` | `pillow_heif.constants.HeifChannel.CHANNEL_Y` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_ينتيرليفيد` | `pillow_heif.constants.HeifChannel.CHANNEL_INTERLEAVED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_420` | `pillow_heif.constants.HeifChroma.CHROMA_420` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_422` | `pillow_heif.constants.HeifChroma.CHROMA_422` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_444` | `pillow_heif.constants.HeifChroma.CHROMA_444` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_مونوتشروم` | `pillow_heif.constants.HeifChroma.MONOCHROME` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ونديفينيد` | `pillow_heif.constants.HeifChroma.UNDEFINED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_RGB` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RGB` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_RGBA` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RGBA` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجب_BE` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBB_BE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجب_LE` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBB_LE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجبا_BE` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBBAA_BE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجبا_LE` | `pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBBAA_LE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_NON_ونيفورم_ديسباريتي` | `pillow_heif.constants.HeifDepthRepresentationType.NON_UNIFORM_DISPARITY` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_Z` | `pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_Z` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_ديسباريتي` | `pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_DISPARITY` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_ينفيرس_Z` | `pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_INVERSE_Z` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_EBU_TECH_3213_E` | `pillow_heif.constants.HeifColorPrimaries.EBU_TECH_3213_E` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_2020_2_AND_2100_0` | `pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_2020_2_AND_2100_0` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_470_6_سيستيم_B_G` | `pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_470_6_SYSTEM_B_G` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_470_6_سيستيم_M` | `pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_470_6_SYSTEM_M` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_601_6` | `pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_601_6` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_709_5` | `pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_709_5` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_240M` | `pillow_heif.constants.HeifColorPrimaries.SMPTE_240M` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_EG_432_1` | `pillow_heif.constants.HeifColorPrimaries.SMPTE_EG_432_1` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_RP_431_2` | `pillow_heif.constants.HeifColorPrimaries.SMPTE_RP_431_2` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_ST_428_1` | `pillow_heif.constants.HeifColorPrimaries.SMPTE_ST_428_1` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_جينيريك_FILM` | `pillow_heif.constants.HeifColorPrimaries.GENERIC_FILM` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ونسبيسيفيد` | `pillow_heif.constants.HeifColorPrimaries.UNSPECIFIED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولورسباك_RGB` | `pillow_heif.constants.HeifColorspace.RGB` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولورسباك_YCBCR` | `pillow_heif.constants.HeifColorspace.YCBCR` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولورسباك_مونوتشروم` | `pillow_heif.constants.HeifColorspace.MONOCHROME` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كولورسباك_ونديفينيد` | `pillow_heif.constants.HeifColorspace.UNDEFINED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_AV1` | `pillow_heif.constants.HeifCompressionFormat.AV1` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_AVC` | `pillow_heif.constants.HeifCompressionFormat.AVC` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_EVC` | `pillow_heif.constants.HeifCompressionFormat.EVC` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_HEVC` | `pillow_heif.constants.HeifCompressionFormat.HEVC` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_JPEG` | `pillow_heif.constants.HeifCompressionFormat.JPEG` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_MASK` | `pillow_heif.constants.HeifCompressionFormat.MASK` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_VVC` | `pillow_heif.constants.HeifCompressionFormat.VVC` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_جبيج20` | `pillow_heif.constants.HeifCompressionFormat.JPEG2000` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_ونديفينيد` | `pillow_heif.constants.HeifCompressionFormat.UNDEFINED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_ونكومبريسيد` | `pillow_heif.constants.HeifCompressionFormat.UNCOMPRESSED` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ICTCP` | `pillow_heif.constants.HeifMatrixCoefficients.ICTCP` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_2020_2_NON_كونستانت_لومينانك` | `pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_2020_2_NON_CONSTANT_LUMINANCE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_2020_2_كونستانت_لومينانك` | `pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_2020_2_CONSTANT_LUMINANCE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_470_6_سيستيم_B_G` | `pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_470_6_SYSTEM_B_G` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_601_6` | `pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_601_6` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_709_5` | `pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_709_5` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_RGB_GBR` | `pillow_heif.constants.HeifMatrixCoefficients.RGB_GBR` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_SMPTE_240M` | `pillow_heif.constants.HeifMatrixCoefficients.SMPTE_240M` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_SMPTE_ST_2085` | `pillow_heif.constants.HeifMatrixCoefficients.SMPTE_ST_2085` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_US_FCC_T47` | `pillow_heif.constants.HeifMatrixCoefficients.US_FCC_T47` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_YCGCO` | `pillow_heif.constants.HeifMatrixCoefficients.YCGCO` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_تشروماتيسيتي_ديريفيد_NON_كونستانت_لومينانك` | `pillow_heif.constants.HeifMatrixCoefficients.CHROMATICITY_DERIVED_NON_CONSTANT_LUMINANCE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_تشروماتيسيتي_ديريفيد_كونستانت_لومينانك` | `pillow_heif.constants.HeifMatrixCoefficients.CHROMATICITY_DERIVED_CONSTANT_LUMINANCE` | ثابت |
| `بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ونسبيسيفيد` | `pillow_heif.constants.HeifMatrixCoefficients.UNSPECIFIED` | ثابت |
| `بيلو_هايف_ميسك_MAX_ITEMS_ERROR` | `pillow_heif.misc.MAX_ITEMS_ERROR` | ثابت |
| `بيلو_هايف_ميسك_ملف_ساورك_HEAD_SIZE` | `pillow_heif.misc.FileSource.HEAD_SIZE` | ثابت |
| `بيلو_هايف_هيف_SEEK_SET` | `pillow_heif.heif.SEEK_SET` | ثابت |
