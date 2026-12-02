"""مولّد تلقائياً — مكتبة pillow_heif لـ APL.

صور HEIF.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pillow_heif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PILLOW_HEIF_FUNCS = {
    "بيلو_هايف_اس_بلوجين_ريجيستير_هيف_وبينير": "pillow_heif.as_plugin.register_heif_opener",
    "بيلو_هايف_اس_بلوجين_هيف_يماج_ملف": "pillow_heif.as_plugin.HeifImageFile",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس": "pillow_heif.constants.HeifTransferCharacteristics",
    "بيلو_هايف_كونستانتس_هيف_تشانيل": "pillow_heif.constants.HeifChannel",
    "بيلو_هايف_كونستانتس_هيف_تشروما": "pillow_heif.constants.HeifChroma",
    "بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع": "pillow_heif.constants.HeifDepthRepresentationType",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس": "pillow_heif.constants.HeifColorPrimaries",
    "بيلو_هايف_كونستانتس_هيف_كولورسباك": "pillow_heif.constants.HeifColorspace",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات": "pillow_heif.constants.HeifCompressionFormat",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس": "pillow_heif.constants.HeifMatrixCoefficients",
    "بيلو_هايف_ميسك_جلب_ملف_ميميتيب": "pillow_heif.misc.get_file_mimetype",
    "بيلو_هايف_ميسك_حمّل_ليبهيف_بلوجين": "pillow_heif.misc.load_libheif_plugin",
    "بيلو_هايف_ميسك_ساف_كولورسباك_تشروما": "pillow_heif.misc.save_colorspace_chroma",
    "بيلو_هايف_ميسك_ضبط_ورينتاتيون": "pillow_heif.misc.set_orientation",
    "بيلو_هايف_ميسك_كتكس_ينكود": "pillow_heif.misc.CtxEncode",
    "بيلو_هايف_ميسك_كتكس_ينكود_أضف_يماج": "pillow_heif.misc.CtxEncode.add_image",
    "بيلو_هايف_ميسك_كتكس_ينكود_أضف_يماج_يكبكر": "pillow_heif.misc.CtxEncode.add_image_ycbcr",
    "بيلو_هايف_ميسك_كتكس_ينكود_ساف": "pillow_heif.misc.CtxEncode.save",
    "بيلو_هايف_ميسك_ملف_ساورك": "pillow_heif.misc.FileSource",
    "بيلو_هايف_ميسك_ملف_ساورك_اقرأ_رأس": "pillow_heif.misc.FileSource.read_head",
    "بيلو_هايف_ميسك_ملف_ساورك_اقرأ_عند": "pillow_heif.misc.FileSource.read_at",
    "بيلو_هايف_ميسك_ميم_C_يماج": "pillow_heif.misc.MimCImage",
    "بيلو_هايف_ميسك_ميم_C_يماج_اقرأ_ملف": "pillow_heif.misc.MimCImage.read_file",
    "بيلو_هايف_ميسك_ميم_C_يماج_جلب_ثومبنيل": "pillow_heif.misc.MimCImage.get_thumbnail",
    "بيلو_هايف_هيف_أساس_يماج": "pillow_heif.heif.BaseImage",
    "بيلو_هايف_هيف_أساس_يماج_إلى_بيلو": "pillow_heif.heif.BaseImage.to_pillow",
    "بيلو_هايف_هيف_أساس_يماج_حمّل": "pillow_heif.heif.BaseImage.load",
    "بيلو_هايف_هيف_افتح_هيف": "pillow_heif.heif.open_heif",
    "بيلو_هايف_هيف_اقرأ_هيف": "pillow_heif.heif.read_heif",
    "بيلو_هايف_هيف_فروم_بايتات": "pillow_heif.heif.from_bytes",
    "بيلو_هايف_هيف_فروم_بيلو": "pillow_heif.heif.from_pillow",
    "بيلو_هايف_هيف_هيف_اوكس_يماج": "pillow_heif.heif.HeifAuxImage",
    "بيلو_هايف_هيف_هيف_ثومبنيل": "pillow_heif.heif.HeifThumbnail",
    "بيلو_هايف_هيف_هيف_ثومبنيل_إلى_بيلو": "pillow_heif.heif.HeifThumbnail.to_pillow",
    "بيلو_هايف_هيف_هيف_ديبث_يماج": "pillow_heif.heif.HeifDepthImage",
    "بيلو_هايف_هيف_هيف_ديبث_يماج_إلى_بيلو": "pillow_heif.heif.HeifDepthImage.to_pillow",
    "بيلو_هايف_هيف_هيف_ملف": "pillow_heif.heif.HeifFile",
    "بيلو_هايف_هيف_هيف_ملف_أضف_فروم_بيلو": "pillow_heif.heif.HeifFile.add_from_pillow",
    "بيلو_هايف_هيف_هيف_ملف_أضف_فروم_هيف": "pillow_heif.heif.HeifFile.add_from_heif",
    "بيلو_هايف_هيف_هيف_ملف_أضف_فرومبيتيس": "pillow_heif.heif.HeifFile.add_frombytes",
    "بيلو_هايف_هيف_هيف_ملف_إلى_بيلو": "pillow_heif.heif.HeifFile.to_pillow",
    "بيلو_هايف_هيف_هيف_ملف_جلب_اوكس_يماج": "pillow_heif.heif.HeifFile.get_aux_image",
    "بيلو_هايف_هيف_هيف_ملف_ساف": "pillow_heif.heif.HeifFile.save",
    "بيلو_هايف_هيف_هيف_يماج": "pillow_heif.heif.HeifImage",
    "بيلو_هايف_هيف_هيف_يماج_إلى_بيلو": "pillow_heif.heif.HeifImage.to_pillow",
    "بيلو_هايف_هيف_هيف_يماج_جلب_اوكس_يماج": "pillow_heif.heif.HeifImage.get_aux_image",
    "بيلو_هايف_هيف_هيف_يماج_جلب_ثومبنيل": "pillow_heif.heif.HeifImage.get_thumbnail",
    "بيلو_هايف_هيف_يس_سوبورتيد": "pillow_heif.heif.is_supported",
    "بيلو_هايف_هيف_ينكود": "pillow_heif.heif.encode",
}

PILLOW_HEIF_CONSTS = {
    "بيلو_هايف_خيارات_AUX_يماجيس": "pillow_heif.options.AUX_IMAGES",
    "بيلو_هايف_خيارات_DEPTH_يماجيس": "pillow_heif.options.DEPTH_IMAGES",
    "بيلو_هايف_خيارات_GRID_TILE_SIZE": "pillow_heif.options.GRID_TILE_SIZE",
    "بيلو_هايف_خيارات_SAVE_HDR_TO_12_BIT": "pillow_heif.options.SAVE_HDR_TO_12_BIT",
    "بيلو_هايف_خيارات_SAVE_NCLX_بروفيل": "pillow_heif.options.SAVE_NCLX_PROFILE",
    "بيلو_هايف_خيارات_ثومبنيلس": "pillow_heif.options.THUMBNAILS",
    "بيلو_هايف_خيارات_ديسابل_سيكوريتي_ليميتس": "pillow_heif.options.DISABLE_SECURITY_LIMITS",
    "بيلو_هايف_خيارات_ديكود_ثريدس": "pillow_heif.options.DECODE_THREADS",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_IEC_61966_2_1": "pillow_heif.constants.HeifTransferCharacteristics.IEC_61966_2_1",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_IEC_61966_2_4": "pillow_heif.constants.HeifTransferCharacteristics.IEC_61966_2_4",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_1361": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_1361",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2020_2_10BIT": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2020_2_10BIT",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2020_2_12BIT": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2020_2_12BIT",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2100_0_HLG": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2100_0_HLG",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_2100_0_PQ": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_2100_0_PQ",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_470_6_سيستيم_B_G": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_470_6_SYSTEM_B_G",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_470_6_سيستيم_M": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_470_6_SYSTEM_M",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_601_6": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_601_6",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ITU_R_BT_709_5": "pillow_heif.constants.HeifTransferCharacteristics.ITU_R_BT_709_5",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_SMPTE_240M": "pillow_heif.constants.HeifTransferCharacteristics.SMPTE_240M",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_SMPTE_ST_428_1": "pillow_heif.constants.HeifTransferCharacteristics.SMPTE_ST_428_1",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لوجاريثميك_100": "pillow_heif.constants.HeifTransferCharacteristics.LOGARITHMIC_100",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لوجاريثميك_100_سقرت10": "pillow_heif.constants.HeifTransferCharacteristics.LOGARITHMIC_100_SQRT10",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_لينير": "pillow_heif.constants.HeifTransferCharacteristics.LINEAR",
    "بيلو_هايف_كونستانتس_هيف_ترانسفير_تشاراكتيريستيكس_ونسبيسيفيد": "pillow_heif.constants.HeifTransferCharacteristics.UNSPECIFIED",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_ALPHA": "pillow_heif.constants.HeifChannel.CHANNEL_ALPHA",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_B": "pillow_heif.constants.HeifChannel.CHANNEL_B",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_CB": "pillow_heif.constants.HeifChannel.CHANNEL_CB",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_CR": "pillow_heif.constants.HeifChannel.CHANNEL_CR",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_G": "pillow_heif.constants.HeifChannel.CHANNEL_G",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_R": "pillow_heif.constants.HeifChannel.CHANNEL_R",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_Y": "pillow_heif.constants.HeifChannel.CHANNEL_Y",
    "بيلو_هايف_كونستانتس_هيف_تشانيل_تشانيل_ينتيرليفيد": "pillow_heif.constants.HeifChannel.CHANNEL_INTERLEAVED",
    "بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_420": "pillow_heif.constants.HeifChroma.CHROMA_420",
    "بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_422": "pillow_heif.constants.HeifChroma.CHROMA_422",
    "بيلو_هايف_كونستانتس_هيف_تشروما_تشروما_444": "pillow_heif.constants.HeifChroma.CHROMA_444",
    "بيلو_هايف_كونستانتس_هيف_تشروما_مونوتشروم": "pillow_heif.constants.HeifChroma.MONOCHROME",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ونديفينيد": "pillow_heif.constants.HeifChroma.UNDEFINED",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_RGB": "pillow_heif.constants.HeifChroma.INTERLEAVED_RGB",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_RGBA": "pillow_heif.constants.HeifChroma.INTERLEAVED_RGBA",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجب_BE": "pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBB_BE",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجب_LE": "pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBB_LE",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجبا_BE": "pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBBAA_BE",
    "بيلو_هايف_كونستانتس_هيف_تشروما_ينتيرليفيد_رجبا_LE": "pillow_heif.constants.HeifChroma.INTERLEAVED_RRGGBBAA_LE",
    "بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_NON_ونيفورم_ديسباريتي": "pillow_heif.constants.HeifDepthRepresentationType.NON_UNIFORM_DISPARITY",
    "بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_Z": "pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_Z",
    "بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_ديسباريتي": "pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_DISPARITY",
    "بيلو_هايف_كونستانتس_هيف_ديبث_ريبريسينتاتيون_نوع_ونيفورم_ينفيرس_Z": "pillow_heif.constants.HeifDepthRepresentationType.UNIFORM_INVERSE_Z",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_EBU_TECH_3213_E": "pillow_heif.constants.HeifColorPrimaries.EBU_TECH_3213_E",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_2020_2_AND_2100_0": "pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_2020_2_AND_2100_0",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_470_6_سيستيم_B_G": "pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_470_6_SYSTEM_B_G",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_470_6_سيستيم_M": "pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_470_6_SYSTEM_M",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_601_6": "pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_601_6",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ITU_R_BT_709_5": "pillow_heif.constants.HeifColorPrimaries.ITU_R_BT_709_5",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_240M": "pillow_heif.constants.HeifColorPrimaries.SMPTE_240M",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_EG_432_1": "pillow_heif.constants.HeifColorPrimaries.SMPTE_EG_432_1",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_RP_431_2": "pillow_heif.constants.HeifColorPrimaries.SMPTE_RP_431_2",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_SMPTE_ST_428_1": "pillow_heif.constants.HeifColorPrimaries.SMPTE_ST_428_1",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_جينيريك_FILM": "pillow_heif.constants.HeifColorPrimaries.GENERIC_FILM",
    "بيلو_هايف_كونستانتس_هيف_كولور_بريماريس_ونسبيسيفيد": "pillow_heif.constants.HeifColorPrimaries.UNSPECIFIED",
    "بيلو_هايف_كونستانتس_هيف_كولورسباك_RGB": "pillow_heif.constants.HeifColorspace.RGB",
    "بيلو_هايف_كونستانتس_هيف_كولورسباك_YCBCR": "pillow_heif.constants.HeifColorspace.YCBCR",
    "بيلو_هايف_كونستانتس_هيف_كولورسباك_مونوتشروم": "pillow_heif.constants.HeifColorspace.MONOCHROME",
    "بيلو_هايف_كونستانتس_هيف_كولورسباك_ونديفينيد": "pillow_heif.constants.HeifColorspace.UNDEFINED",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_AV1": "pillow_heif.constants.HeifCompressionFormat.AV1",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_AVC": "pillow_heif.constants.HeifCompressionFormat.AVC",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_EVC": "pillow_heif.constants.HeifCompressionFormat.EVC",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_HEVC": "pillow_heif.constants.HeifCompressionFormat.HEVC",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_JPEG": "pillow_heif.constants.HeifCompressionFormat.JPEG",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_MASK": "pillow_heif.constants.HeifCompressionFormat.MASK",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_VVC": "pillow_heif.constants.HeifCompressionFormat.VVC",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_جبيج20": "pillow_heif.constants.HeifCompressionFormat.JPEG2000",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_ونديفينيد": "pillow_heif.constants.HeifCompressionFormat.UNDEFINED",
    "بيلو_هايف_كونستانتس_هيف_كومبريسيون_فورمات_ونكومبريسيد": "pillow_heif.constants.HeifCompressionFormat.UNCOMPRESSED",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ICTCP": "pillow_heif.constants.HeifMatrixCoefficients.ICTCP",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_2020_2_NON_كونستانت_لومينانك": "pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_2020_2_NON_CONSTANT_LUMINANCE",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_2020_2_كونستانت_لومينانك": "pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_2020_2_CONSTANT_LUMINANCE",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_470_6_سيستيم_B_G": "pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_470_6_SYSTEM_B_G",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_601_6": "pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_601_6",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ITU_R_BT_709_5": "pillow_heif.constants.HeifMatrixCoefficients.ITU_R_BT_709_5",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_RGB_GBR": "pillow_heif.constants.HeifMatrixCoefficients.RGB_GBR",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_SMPTE_240M": "pillow_heif.constants.HeifMatrixCoefficients.SMPTE_240M",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_SMPTE_ST_2085": "pillow_heif.constants.HeifMatrixCoefficients.SMPTE_ST_2085",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_US_FCC_T47": "pillow_heif.constants.HeifMatrixCoefficients.US_FCC_T47",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_YCGCO": "pillow_heif.constants.HeifMatrixCoefficients.YCGCO",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_تشروماتيسيتي_ديريفيد_NON_كونستانت_لومينانك": "pillow_heif.constants.HeifMatrixCoefficients.CHROMATICITY_DERIVED_NON_CONSTANT_LUMINANCE",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_تشروماتيسيتي_ديريفيد_كونستانت_لومينانك": "pillow_heif.constants.HeifMatrixCoefficients.CHROMATICITY_DERIVED_CONSTANT_LUMINANCE",
    "بيلو_هايف_كونستانتس_هيف_ماتريكس_كويفيسينتس_ونسبيسيفيد": "pillow_heif.constants.HeifMatrixCoefficients.UNSPECIFIED",
    "بيلو_هايف_ميسك_MAX_ITEMS_ERROR": "pillow_heif.misc.MAX_ITEMS_ERROR",
    "بيلو_هايف_ميسك_ملف_ساورك_HEAD_SIZE": "pillow_heif.misc.FileSource.HEAD_SIZE",
    "بيلو_هايف_هيف_SEEK_SET": "pillow_heif.heif.SEEK_SET",
}

IMPORT_MODULES = ['pillow_heif', 'pillow_heif.as_plugin', 'pillow_heif.constants', 'pillow_heif.heif', 'pillow_heif.misc', 'pillow_heif.options']
IMPORT_CHECK = r"(?<![\w.])(?:pillow_heif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PILLOW_HEIF_HELP = [
    "# pillow_heif - صور HEIF",
]

_PILLOW_HEIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pillow_heif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PILLOW_HEIF_CONSTS:
        return PILLOW_HEIF_CONSTS[word]
    if word in PILLOW_HEIF_FUNCS:
        return PILLOW_HEIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PILLOW_HEIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PILLOW_HEIF_TOKEN.sub(_pillow_heif_replace, text)
