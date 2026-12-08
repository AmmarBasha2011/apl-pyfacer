"""مولّد تلقائياً — مكتبة pyfacer لـ APL.

مكتبة facer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية facer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFACER_FUNCS = {
    "فاسير_ترانسفورم_تانه_وارب_ترانسفورم": "facer.transform.tanh_warp_transform",
    "فاسير_ترانسفورم_جلب_سيميلاريتي_ترانسفورم_ماتريكس": "facer.transform.get_similarity_transform_matrix",
    "فاسير_ترانسفورم_جلب_فاك_اليجن_ماتريكس": "facer.transform.get_face_align_matrix",
    "فاسير_ترانسفورم_جلب_فاك_اليجن_ماتريكس_سيليبم": "facer.transform.get_face_align_matrix_celebm",
    "فاسير_ترانسفورم_جلب_كروب_اند_ريسيز_ماتريكس": "facer.transform.get_crop_and_resize_matrix",
    "فاسير_ترانسفورم_جلب_كواد": "facer.transform.get_quad",
    "فاسير_ترانسفورم_روت_90": "facer.transform.rot90",
    "فاسير_ترانسفورم_ماك_تانه_وارب_جريد": "facer.transform.make_tanh_warp_grid",
    "فاسير_ترانسفورم_ماك_ينفيرتيد_تانه_وارب_جريد": "facer.transform.make_inverted_tanh_warp_grid",
    "فاسير_ترانسفورم_ينفيرتيد_تانه_وارب_ترانسفورم": "facer.transform.inverted_tanh_warp_transform",
    "فاسير_دراو_دراو_بتشو": "facer.draw.draw_bchw",
    "فاسير_دراو_دراو_لاندماركس": "facer.draw.draw_landmarks",
    "فاسير_شو_شو_بتشو": "facer.show.show_bchw",
    "فاسير_شو_شو_بهو": "facer.show.show_bhw",
    "فاسير_شو_شو_هوك": "facer.show.show_hwc",
    "فاسير_شو_ضبط_فيجسيز": "facer.show.set_figsize",
    "فاسير_فارل_كلاسيفيكاتيون_FAC_ترانسفورمير": "facer.farl.classification.FACTransformer",
    "فاسير_فارل_كلاسيفيكاتيون_FAC_ترانسفورمير_فوروارد": "facer.farl.classification.FACTransformer.forward",
    "فاسير_فارل_كلاسيفيكاتيون_VIT_كلاسيفيكاتيون_رأس_V_0": "facer.farl.classification.VITClassificationHeadV0",
    "فاسير_فارل_كلاسيفيكاتيون_VIT_كلاسيفيكاتيون_رأس_V_0_فوروارد": "facer.farl.classification.VITClassificationHeadV0.forward",
    "فاسير_فارل_كلاسيفيكاتيون_أضف_ميثود": "facer.farl.classification.add_method",
    "فاسير_فارل_كلاسيفيكاتيون_جلب_كليب_ينكود_فونك": "facer.farl.classification.get_clip_encode_func",
    "فاسير_فارل_كلاسيفيكاتيون_فارل_كلاسيفيكاتيون": "facer.farl.classification.farl_classification",
    "فاسير_فارل_موديل_اتينتيون_بول_2_د": "facer.farl.model.AttentionPool2d",
    "فاسير_فارل_موديل_اتينتيون_بول_2_د_فوروارد": "facer.farl.model.AttentionPool2d.forward",
    "فاسير_فارل_موديل_بوتلينيك": "facer.farl.model.Bottleneck",
    "فاسير_فارل_موديل_بوتلينيك_فوروارد": "facer.farl.model.Bottleneck.forward",
    "فاسير_فارل_موديل_ترانسفورمير": "facer.farl.model.Transformer",
    "فاسير_فارل_موديل_ترانسفورمير_فوروارد": "facer.farl.model.Transformer.forward",
    "فاسير_فارل_موديل_حمّل_فارل": "facer.farl.model.load_farl",
    "فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك": "facer.farl.model.ResidualAttentionBlock",
    "فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_أضف_أسقط_مسار": "facer.farl.model.ResidualAttentionBlock.add_drop_path",
    "فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_اتينتيون": "facer.farl.model.ResidualAttentionBlock.attention",
    "فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_فوروارد": "facer.farl.model.ResidualAttentionBlock.forward",
    "فاسير_فارل_موديل_فيسوال_ترانسفورمير": "facer.farl.model.VisualTransformer",
    "فاسير_فارل_موديل_فيسوال_ترانسفورمير_فوروارد": "facer.farl.model.VisualTransformer.forward",
    "فاسير_فارل_موديل_فيسوال_ترانسفورمير_فوروارد_ميم": "facer.farl.model.VisualTransformer.forward_mim",
    "فاسير_فارل_موديل_كويك_GELU": "facer.farl.model.QuickGELU",
    "فاسير_فارل_موديل_كويك_GELU_فوروارد": "facer.farl.model.QuickGELU.forward",
    "فاسير_فارل_موديل_لير_نورم": "facer.farl.model.LayerNorm",
    "فاسير_فارل_موديل_لير_نورم_فوروارد": "facer.farl.model.LayerNorm.forward",
    "فاسير_فارل_موديل_موديفيد_ريس_نيت": "facer.farl.model.ModifiedResNet",
    "فاسير_فارل_موديل_موديفيد_ريس_نيت_فوروارد": "facer.farl.model.ModifiedResNet.forward",
    "فاسير_فاك_اتر": "facer.face_attr",
    "فاسير_فاك_اتريبوت_أساس_فاك_اتريبوت": "facer.face_attribute.base.FaceAttribute",
    "فاسير_فاك_اتريبوت_فارل_جلب_ستد_بوينتس_كسري": "facer.face_attribute.farl.get_std_points_xray",
    "فاسير_فاك_اتريبوت_فارل_حمّل_فاك_اتر": "facer.face_attribute.farl.load_face_attr",
    "فاسير_فاك_اتريبوت_فارل_فا_RL_فاك_اتريبوت": "facer.face_attribute.farl.FaRLFaceAttribute",
    "فاسير_فاك_اتريبوت_فارل_فا_RL_فاك_اتريبوت_فوروارد": "facer.face_attribute.farl.FaRLFaceAttribute.forward",
    "فاسير_فاك_اليجنمينت_أساس_فاك_اليجنمينت": "facer.face_alignment.base.FaceAlignment",
    "فاسير_فاك_اليجنمينت_فارل_حمّل_فاك_اليجنمينت_موديل": "facer.face_alignment.farl.load_face_alignment_model",
    "فاسير_فاك_اليجنمينت_فارل_فا_RL_فاك_اليجنمينت": "facer.face_alignment.farl.FaRLFaceAlignment",
    "فاسير_فاك_اليجنمينت_فارل_فا_RL_فاك_اليجنمينت_فوروارد": "facer.face_alignment.farl.FaRLFaceAlignment.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس": "facer.face_alignment.network.transformers.FaRLVisualFeatures",
    "فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_جلب_افتراضي_اوتبوت_ينديسيس": "facer.face_alignment.network.transformers.FaRLVisualFeatures.get_default_output_indices",
    "فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_جلب_اوتبوت_تشانيل": "facer.face_alignment.network.transformers.FaRLVisualFeatures.get_output_channel",
    "فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_فوروارد": "facer.face_alignment.network.transformers.FaRLVisualFeatures.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_دينورماليز_بوينتس": "facer.face_alignment.network.geometry.denormalize_points",
    "فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_نورماليز_بوينتس": "facer.face_alignment.network.geometry.normalize_points",
    "فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_هيتماب_2_بوينتس": "facer.face_alignment.network.geometry.heatmap2points",
    "فاسير_فاك_اليجنمينت_نيتورك_فاك_اليجنمينت_ترانسفورمير": "facer.face_alignment.network.FaceAlignmentTransformer",
    "فاسير_فاك_اليجنمينت_نيتورك_فاك_اليجنمينت_ترانسفورمير_فوروارد": "facer.face_alignment.network.FaceAlignmentTransformer.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_MLP": "facer.face_alignment.network.common.MLP",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_MLP_فوروارد": "facer.face_alignment.network.common.MLP.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_SE": "facer.face_alignment.network.common.SE",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_SE_فوروارد": "facer.face_alignment.network.common.SE.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_اكتيفاتيون": "facer.face_alignment.network.common.Activation",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_اكتيفاتيون_فوروارد": "facer.face_alignment.network.common.Activation.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_حمّل_تشيكبوينت": "facer.face_alignment.network.common.load_checkpoint",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_ريسيدوال": "facer.face_alignment.network.common.Residual",
    "فاسير_فاك_اليجنمينت_نيتورك_كومون_ريسيدوال_فوروارد": "facer.face_alignment.network.common.Residual.forward",
    "فاسير_فاك_اليجنمينت_نيتورك_مسيج_MMSEG_U_بير_رأس": "facer.face_alignment.network.mmseg.MMSEG_UPerHead",
    "فاسير_فاك_اليجنمينت_نيتورك_مسيج_MMSEG_U_بير_رأس_فوروارد": "facer.face_alignment.network.mmseg.MMSEG_UPerHead.forward",
    "فاسير_فاك_اليجنير": "facer.face_aligner",
    "فاسير_فاك_بارسير": "facer.face_parser",
    "فاسير_فاك_بارسينج_أساس_فاك_بارسير": "facer.face_parsing.base.FaceParser",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير": "facer.face_parsing.farl.FaRLFaceParser",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_جلب_وارب_جريد": "facer.face_parsing.farl.FaRLFaceParser.get_warp_grid",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_ديكود_يماج_إلى_كف_2": "facer.face_parsing.farl.FaRLFaceParser.decode_image_to_cv2",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_فوروارد": "facer.face_parsing.farl.FaRLFaceParser.forward",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_فوروارد_واربيد": "facer.face_parsing.farl.FaRLFaceParser.forward_warped",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_لوجيتس_2_بريديكتيونس": "facer.face_parsing.farl.FaRLFaceParser.logits2predictions",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_وارب_يماجيس": "facer.face_parsing.farl.FaRLFaceParser.warp_images",
    "فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_ونيفي_يماج_دتيب": "facer.face_parsing.farl.FaRLFaceParser.unify_image_dtype",
    "فاسير_فاك_ديتيكتور": "facer.face_detector",
    "فاسير_فاك_ديتيكتيون_أساس_فاك_ديتيكتور": "facer.face_detection.base.FaceDetector",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_FPN": "facer.face_detection.retinaface.FPN",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_FPN_فوروارد": "facer.face_detection.retinaface.FPN.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_SSH": "facer.face_detection.retinaface.SSH",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_SSH_فوروارد": "facer.face_detection.retinaface.SSH.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_احذف_بريفيكس": "facer.face_detection.retinaface.remove_prefix",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_باتش_ديتيكت": "facer.face_detection.retinaface.batch_detect",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بارس_ديت": "facer.face_detection.retinaface.parse_det",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بريور_بوكس": "facer.face_detection.retinaface.PriorBox",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بريور_بوكس_جينيرات_انتشورس": "facer.face_detection.retinaface.PriorBox.generate_anchors",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بوست_بروسيس": "facer.face_detection.retinaface.post_process",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بوكس_رأس": "facer.face_detection.retinaface.BboxHead",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_بوكس_رأس_فوروارد": "facer.face_detection.retinaface.BboxHead.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_تشيك_مفاتيح": "facer.face_detection.retinaface.check_keys",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_حمّل_موديل": "facer.face_detection.retinaface.load_model",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_حمّل_نيت": "facer.face_detection.retinaface.load_net",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ديكود": "facer.face_detection.retinaface.decode",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ديكود_لاندم": "facer.face_detection.retinaface.decode_landm",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك": "facer.face_detection.retinaface.RetinaFace",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_ديتيكتور": "facer.face_detection.retinaface.RetinaFaceDetector",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_ديتيكتور_فوروارد": "facer.face_detection.retinaface.RetinaFaceDetector.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_فوروارد": "facer.face_detection.retinaface.RetinaFace.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كلاس_رأس": "facer.face_detection.retinaface.ClassHead",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كلاس_رأس_فوروارد": "facer.face_detection.retinaface.ClassHead.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن": "facer.face_detection.retinaface.conv_bn",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن_1_X_1": "facer.face_detection.retinaface.conv_bn1X1",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن_نو_ريلو": "facer.face_detection.retinaface.conv_bn_no_relu",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_دو": "facer.face_detection.retinaface.conv_dw",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_لاندمارك_رأس": "facer.face_detection.retinaface.LandmarkHead",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_لاندمارك_رأس_فوروارد": "facer.face_detection.retinaface.LandmarkHead.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_موبيل_نيت_V_1": "facer.face_detection.retinaface.MobileNetV1",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_موبيل_نيت_V_1_فوروارد": "facer.face_detection.retinaface.MobileNetV1.forward",
    "فاسير_فاك_ديتيكتيون_ريتينافاك_نمس": "facer.face_detection.retinaface.nms",
    "فاسير_وتيل_بتشو_2_بهوك": "facer.util.bchw2bhwc",
    "فاسير_وتيل_بتشو_2_هوك": "facer.util.bchw2hwc",
    "فاسير_وتيل_بهوك_2_بتشو": "facer.util.bhwc2bchw",
    "فاسير_وتيل_بهوك_2_هوك": "facer.util.bhwc2hwc",
    "فاسير_وتيل_جلب_جيثوب_كومبونينتس": "facer.util.get_github_components",
    "فاسير_وتيل_دونلود_جيت": "facer.util.download_jit",
    "فاسير_وتيل_دونلود_فروم_جيثوب": "facer.util.download_from_github",
    "فاسير_وتيل_دونلود_ورل_إلى_ملف": "facer.util.download_url_to_file",
    "فاسير_وتيل_سيليكت_بيانات": "facer.util.select_data",
    "فاسير_وتيل_هل_جيثوب_ورل": "facer.util.is_github_url",
    "فاسير_وتيل_هوك_2_بتشو": "facer.util.hwc2bchw",
    "فاسير_يو_اقرأ_هوك": "facer.io.read_hwc",
    "فاسير_يو_اكتب_هوك": "facer.io.write_hwc",
}

PYFACER_CONSTS = {
}

IMPORT_MODULES = ['facer', 'facer.draw', 'facer.face_alignment.base', 'facer.face_alignment.farl', 'facer.face_alignment.network', 'facer.face_alignment.network.common', 'facer.face_alignment.network.geometry', 'facer.face_alignment.network.mmseg', 'facer.face_alignment.network.transformers', 'facer.face_attribute.base', 'facer.face_attribute.farl', 'facer.face_detection.base', 'facer.face_detection.retinaface', 'facer.face_parsing.base', 'facer.face_parsing.farl', 'facer.farl.classification', 'facer.farl.model', 'facer.io', 'facer.show', 'facer.transform', 'facer.util']
IMPORT_CHECK = r"(?<![\w.])(?:facer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFACER_HELP = [
    "# pyfacer - مكتبة facer للغة APL",
]

_PYFACER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfacer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFACER_CONSTS:
        return PYFACER_CONSTS[word]
    if word in PYFACER_FUNCS:
        return PYFACER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFACER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFACER_TOKEN.sub(_pyfacer_replace, text)
