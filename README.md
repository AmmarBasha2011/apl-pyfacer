Last updated: 2026-12-08

# مكتبة pyfacer للغة APL

مكتبة facer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `facer`.

## التثبيت

```
عمار مكتبة تحميل pyfacer
```

أو من داخل مشروعك:

```apl
استورد facer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `facer`، فلازم تكون متسطبة:

```
pip install pyfacer
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 131، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاسير_ترانسفورم_تانه_وارب_ترانسفورم` | `facer.transform.tanh_warp_transform` | دالة |
| `فاسير_ترانسفورم_جلب_سيميلاريتي_ترانسفورم_ماتريكس` | `facer.transform.get_similarity_transform_matrix` | دالة |
| `فاسير_ترانسفورم_جلب_فاك_اليجن_ماتريكس` | `facer.transform.get_face_align_matrix` | دالة |
| `فاسير_ترانسفورم_جلب_فاك_اليجن_ماتريكس_سيليبم` | `facer.transform.get_face_align_matrix_celebm` | دالة |
| `فاسير_ترانسفورم_جلب_كروب_اند_ريسيز_ماتريكس` | `facer.transform.get_crop_and_resize_matrix` | دالة |
| `فاسير_ترانسفورم_جلب_كواد` | `facer.transform.get_quad` | دالة |
| `فاسير_ترانسفورم_روت_90` | `facer.transform.rot90` | دالة |
| `فاسير_ترانسفورم_ماك_تانه_وارب_جريد` | `facer.transform.make_tanh_warp_grid` | دالة |
| `فاسير_ترانسفورم_ماك_ينفيرتيد_تانه_وارب_جريد` | `facer.transform.make_inverted_tanh_warp_grid` | دالة |
| `فاسير_ترانسفورم_ينفيرتيد_تانه_وارب_ترانسفورم` | `facer.transform.inverted_tanh_warp_transform` | دالة |
| `فاسير_دراو_دراو_بتشو` | `facer.draw.draw_bchw` | دالة |
| `فاسير_دراو_دراو_لاندماركس` | `facer.draw.draw_landmarks` | دالة |
| `فاسير_شو_شو_بتشو` | `facer.show.show_bchw` | دالة |
| `فاسير_شو_شو_بهو` | `facer.show.show_bhw` | دالة |
| `فاسير_شو_شو_هوك` | `facer.show.show_hwc` | دالة |
| `فاسير_شو_ضبط_فيجسيز` | `facer.show.set_figsize` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_FAC_ترانسفورمير` | `facer.farl.classification.FACTransformer` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_FAC_ترانسفورمير_فوروارد` | `facer.farl.classification.FACTransformer.forward` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_VIT_كلاسيفيكاتيون_رأس_V_0` | `facer.farl.classification.VITClassificationHeadV0` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_VIT_كلاسيفيكاتيون_رأس_V_0_فوروارد` | `facer.farl.classification.VITClassificationHeadV0.forward` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_أضف_ميثود` | `facer.farl.classification.add_method` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_جلب_كليب_ينكود_فونك` | `facer.farl.classification.get_clip_encode_func` | دالة |
| `فاسير_فارل_كلاسيفيكاتيون_فارل_كلاسيفيكاتيون` | `facer.farl.classification.farl_classification` | دالة |
| `فاسير_فارل_موديل_اتينتيون_بول_2_د` | `facer.farl.model.AttentionPool2d` | دالة |
| `فاسير_فارل_موديل_اتينتيون_بول_2_د_فوروارد` | `facer.farl.model.AttentionPool2d.forward` | دالة |
| `فاسير_فارل_موديل_بوتلينيك` | `facer.farl.model.Bottleneck` | دالة |
| `فاسير_فارل_موديل_بوتلينيك_فوروارد` | `facer.farl.model.Bottleneck.forward` | دالة |
| `فاسير_فارل_موديل_ترانسفورمير` | `facer.farl.model.Transformer` | دالة |
| `فاسير_فارل_موديل_ترانسفورمير_فوروارد` | `facer.farl.model.Transformer.forward` | دالة |
| `فاسير_فارل_موديل_حمّل_فارل` | `facer.farl.model.load_farl` | دالة |
| `فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك` | `facer.farl.model.ResidualAttentionBlock` | دالة |
| `فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_أضف_أسقط_مسار` | `facer.farl.model.ResidualAttentionBlock.add_drop_path` | دالة |
| `فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_اتينتيون` | `facer.farl.model.ResidualAttentionBlock.attention` | دالة |
| `فاسير_فارل_موديل_ريسيدوال_اتينتيون_بلوك_فوروارد` | `facer.farl.model.ResidualAttentionBlock.forward` | دالة |
| `فاسير_فارل_موديل_فيسوال_ترانسفورمير` | `facer.farl.model.VisualTransformer` | دالة |
| `فاسير_فارل_موديل_فيسوال_ترانسفورمير_فوروارد` | `facer.farl.model.VisualTransformer.forward` | دالة |
| `فاسير_فارل_موديل_فيسوال_ترانسفورمير_فوروارد_ميم` | `facer.farl.model.VisualTransformer.forward_mim` | دالة |
| `فاسير_فارل_موديل_كويك_GELU` | `facer.farl.model.QuickGELU` | دالة |
| `فاسير_فارل_موديل_كويك_GELU_فوروارد` | `facer.farl.model.QuickGELU.forward` | دالة |
| `فاسير_فارل_موديل_لير_نورم` | `facer.farl.model.LayerNorm` | دالة |
| `فاسير_فارل_موديل_لير_نورم_فوروارد` | `facer.farl.model.LayerNorm.forward` | دالة |
| `فاسير_فارل_موديل_موديفيد_ريس_نيت` | `facer.farl.model.ModifiedResNet` | دالة |
| `فاسير_فارل_موديل_موديفيد_ريس_نيت_فوروارد` | `facer.farl.model.ModifiedResNet.forward` | دالة |
| `فاسير_فاك_اتر` | `facer.face_attr` | دالة |
| `فاسير_فاك_اتريبوت_أساس_فاك_اتريبوت` | `facer.face_attribute.base.FaceAttribute` | دالة |
| `فاسير_فاك_اتريبوت_فارل_جلب_ستد_بوينتس_كسري` | `facer.face_attribute.farl.get_std_points_xray` | دالة |
| `فاسير_فاك_اتريبوت_فارل_حمّل_فاك_اتر` | `facer.face_attribute.farl.load_face_attr` | دالة |
| `فاسير_فاك_اتريبوت_فارل_فا_RL_فاك_اتريبوت` | `facer.face_attribute.farl.FaRLFaceAttribute` | دالة |
| `فاسير_فاك_اتريبوت_فارل_فا_RL_فاك_اتريبوت_فوروارد` | `facer.face_attribute.farl.FaRLFaceAttribute.forward` | دالة |
| `فاسير_فاك_اليجنمينت_أساس_فاك_اليجنمينت` | `facer.face_alignment.base.FaceAlignment` | دالة |
| `فاسير_فاك_اليجنمينت_فارل_حمّل_فاك_اليجنمينت_موديل` | `facer.face_alignment.farl.load_face_alignment_model` | دالة |
| `فاسير_فاك_اليجنمينت_فارل_فا_RL_فاك_اليجنمينت` | `facer.face_alignment.farl.FaRLFaceAlignment` | دالة |
| `فاسير_فاك_اليجنمينت_فارل_فا_RL_فاك_اليجنمينت_فوروارد` | `facer.face_alignment.farl.FaRLFaceAlignment.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس` | `facer.face_alignment.network.transformers.FaRLVisualFeatures` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_جلب_افتراضي_اوتبوت_ينديسيس` | `facer.face_alignment.network.transformers.FaRLVisualFeatures.get_default_output_indices` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_جلب_اوتبوت_تشانيل` | `facer.face_alignment.network.transformers.FaRLVisualFeatures.get_output_channel` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_ترانسفورميرس_فا_RL_فيسوال_فيتوريس_فوروارد` | `facer.face_alignment.network.transformers.FaRLVisualFeatures.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_دينورماليز_بوينتس` | `facer.face_alignment.network.geometry.denormalize_points` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_نورماليز_بوينتس` | `facer.face_alignment.network.geometry.normalize_points` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_جيوميتري_هيتماب_2_بوينتس` | `facer.face_alignment.network.geometry.heatmap2points` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_فاك_اليجنمينت_ترانسفورمير` | `facer.face_alignment.network.FaceAlignmentTransformer` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_فاك_اليجنمينت_ترانسفورمير_فوروارد` | `facer.face_alignment.network.FaceAlignmentTransformer.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_MLP` | `facer.face_alignment.network.common.MLP` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_MLP_فوروارد` | `facer.face_alignment.network.common.MLP.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_SE` | `facer.face_alignment.network.common.SE` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_SE_فوروارد` | `facer.face_alignment.network.common.SE.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_اكتيفاتيون` | `facer.face_alignment.network.common.Activation` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_اكتيفاتيون_فوروارد` | `facer.face_alignment.network.common.Activation.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_حمّل_تشيكبوينت` | `facer.face_alignment.network.common.load_checkpoint` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_ريسيدوال` | `facer.face_alignment.network.common.Residual` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_كومون_ريسيدوال_فوروارد` | `facer.face_alignment.network.common.Residual.forward` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_مسيج_MMSEG_U_بير_رأس` | `facer.face_alignment.network.mmseg.MMSEG_UPerHead` | دالة |
| `فاسير_فاك_اليجنمينت_نيتورك_مسيج_MMSEG_U_بير_رأس_فوروارد` | `facer.face_alignment.network.mmseg.MMSEG_UPerHead.forward` | دالة |
| `فاسير_فاك_اليجنير` | `facer.face_aligner` | دالة |
| `فاسير_فاك_بارسير` | `facer.face_parser` | دالة |
| `فاسير_فاك_بارسينج_أساس_فاك_بارسير` | `facer.face_parsing.base.FaceParser` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير` | `facer.face_parsing.farl.FaRLFaceParser` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_جلب_وارب_جريد` | `facer.face_parsing.farl.FaRLFaceParser.get_warp_grid` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_ديكود_يماج_إلى_كف_2` | `facer.face_parsing.farl.FaRLFaceParser.decode_image_to_cv2` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_فوروارد` | `facer.face_parsing.farl.FaRLFaceParser.forward` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_فوروارد_واربيد` | `facer.face_parsing.farl.FaRLFaceParser.forward_warped` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_لوجيتس_2_بريديكتيونس` | `facer.face_parsing.farl.FaRLFaceParser.logits2predictions` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_وارب_يماجيس` | `facer.face_parsing.farl.FaRLFaceParser.warp_images` | دالة |
| `فاسير_فاك_بارسينج_فارل_فا_RL_فاك_بارسير_ونيفي_يماج_دتيب` | `facer.face_parsing.farl.FaRLFaceParser.unify_image_dtype` | دالة |
| `فاسير_فاك_ديتيكتور` | `facer.face_detector` | دالة |
| `فاسير_فاك_ديتيكتيون_أساس_فاك_ديتيكتور` | `facer.face_detection.base.FaceDetector` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_FPN` | `facer.face_detection.retinaface.FPN` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_FPN_فوروارد` | `facer.face_detection.retinaface.FPN.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_SSH` | `facer.face_detection.retinaface.SSH` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_SSH_فوروارد` | `facer.face_detection.retinaface.SSH.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_احذف_بريفيكس` | `facer.face_detection.retinaface.remove_prefix` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_باتش_ديتيكت` | `facer.face_detection.retinaface.batch_detect` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بارس_ديت` | `facer.face_detection.retinaface.parse_det` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بريور_بوكس` | `facer.face_detection.retinaface.PriorBox` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بريور_بوكس_جينيرات_انتشورس` | `facer.face_detection.retinaface.PriorBox.generate_anchors` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بوست_بروسيس` | `facer.face_detection.retinaface.post_process` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بوكس_رأس` | `facer.face_detection.retinaface.BboxHead` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_بوكس_رأس_فوروارد` | `facer.face_detection.retinaface.BboxHead.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_تشيك_مفاتيح` | `facer.face_detection.retinaface.check_keys` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_حمّل_موديل` | `facer.face_detection.retinaface.load_model` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_حمّل_نيت` | `facer.face_detection.retinaface.load_net` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ديكود` | `facer.face_detection.retinaface.decode` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ديكود_لاندم` | `facer.face_detection.retinaface.decode_landm` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك` | `facer.face_detection.retinaface.RetinaFace` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_ديتيكتور` | `facer.face_detection.retinaface.RetinaFaceDetector` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_ديتيكتور_فوروارد` | `facer.face_detection.retinaface.RetinaFaceDetector.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_ريتينا_فاك_فوروارد` | `facer.face_detection.retinaface.RetinaFace.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كلاس_رأس` | `facer.face_detection.retinaface.ClassHead` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كلاس_رأس_فوروارد` | `facer.face_detection.retinaface.ClassHead.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن` | `facer.face_detection.retinaface.conv_bn` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن_1_X_1` | `facer.face_detection.retinaface.conv_bn1X1` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_بن_نو_ريلو` | `facer.face_detection.retinaface.conv_bn_no_relu` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_كونف_دو` | `facer.face_detection.retinaface.conv_dw` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_لاندمارك_رأس` | `facer.face_detection.retinaface.LandmarkHead` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_لاندمارك_رأس_فوروارد` | `facer.face_detection.retinaface.LandmarkHead.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_موبيل_نيت_V_1` | `facer.face_detection.retinaface.MobileNetV1` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_موبيل_نيت_V_1_فوروارد` | `facer.face_detection.retinaface.MobileNetV1.forward` | دالة |
| `فاسير_فاك_ديتيكتيون_ريتينافاك_نمس` | `facer.face_detection.retinaface.nms` | دالة |
| `فاسير_وتيل_بتشو_2_بهوك` | `facer.util.bchw2bhwc` | دالة |
| `فاسير_وتيل_بتشو_2_هوك` | `facer.util.bchw2hwc` | دالة |
| `فاسير_وتيل_بهوك_2_بتشو` | `facer.util.bhwc2bchw` | دالة |
| `فاسير_وتيل_بهوك_2_هوك` | `facer.util.bhwc2hwc` | دالة |
| `فاسير_وتيل_جلب_جيثوب_كومبونينتس` | `facer.util.get_github_components` | دالة |
| `فاسير_وتيل_دونلود_جيت` | `facer.util.download_jit` | دالة |
| `فاسير_وتيل_دونلود_فروم_جيثوب` | `facer.util.download_from_github` | دالة |
| `فاسير_وتيل_دونلود_ورل_إلى_ملف` | `facer.util.download_url_to_file` | دالة |
| `فاسير_وتيل_سيليكت_بيانات` | `facer.util.select_data` | دالة |
| `فاسير_وتيل_هل_جيثوب_ورل` | `facer.util.is_github_url` | دالة |
| `فاسير_وتيل_هوك_2_بتشو` | `facer.util.hwc2bchw` | دالة |
| `فاسير_يو_اقرأ_هوك` | `facer.io.read_hwc` | دالة |
| `فاسير_يو_اكتب_هوك` | `facer.io.write_hwc` | دالة |
