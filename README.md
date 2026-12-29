Last updated: 2026-12-28

# مكتبة focusstacker للغة APL

مكتبة focusstacker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `focusstacker`.

## التثبيت

```
عمار مكتبة تحميل focusstacker
```

أو من داخل مشروعك:

```apl
استورد focusstacker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `focusstacker`، فلازم تكون متسطبة:

```
pip install focusstacker
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 70، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_ستاك_ستاك_يماجيس` | `focusstacker.stack.stack_images` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_استثناء` | `focusstacker.common.exceptions.FocusStackerException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_اليجنمينت_استثناء` | `focusstacker.common.exceptions.FocusStackerAlignmentException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ديريكتوري_استثناء` | `focusstacker.common.exceptions.FocusStackerDirectoryException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ستاكينج_استثناء` | `focusstacker.common.exceptions.FocusStackerStackingException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_فاليداتيون_استثناء` | `focusstacker.common.exceptions.FocusStackerValidationException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_كونفيجوراتيون_استثناء` | `focusstacker.common.exceptions.FocusStackerConfigurationException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ملف_استثناء` | `focusstacker.common.exceptions.FocusStackerFileException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ميموري_استثناء` | `focusstacker.common.exceptions.FocusStackerMemoryException` | دالة |
| `مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_يماج_بروسيسينج_استثناء` | `focusstacker.common.exceptions.FocusStackerImageProcessingException` | دالة |
| `مكتبة_كومون_ينومس_اليجنير_تشويك` | `focusstacker.common.enums.AlignerChoice` | دالة |
| `مكتبة_كومون_ينومس_بليندير_تشويك` | `focusstacker.common.enums.BlenderChoice` | دالة |
| `مكتبة_ينتيرنال_إعداد_أساس_اليجنير_إعداد` | `focusstacker.internal.config.base.AlignerConfig` | دالة |
| `مكتبة_ينتيرنال_إعداد_أساس_بليندير_إعداد` | `focusstacker.internal.config.base.BlenderConfig` | دالة |
| `مكتبة_ينتيرنال_إعداد_أساس_فوكوس_ستاكينج_إعداد` | `focusstacker.internal.config.base.FocusStackingConfig` | دالة |
| `مكتبة_ينتيرنال_إعداد_اليجنير_SIFT_إعداد` | `focusstacker.internal.config.aligner.SIFTConfig` | دالة |
| `مكتبة_ينتيرنال_إعداد_بليندير_لابلاسيان_بيراميد_أقصى_شاربنيس_إعداد` | `focusstacker.internal.config.blender.LaplacianPyramidMaxSharpnessConfig` | دالة |
| `مكتبة_ينتيرنال_إعداد_بليندير_لابلاسيان_بيراميد_بالانسيد_إعداد` | `focusstacker.internal.config.blender.LaplacianPyramidBalancedConfig` | دالة |
| `مكتبة_ينتيرنال_موديلس_اليجن_أساس_اليجنير` | `focusstacker.internal.models.align.base.Aligner` | دالة |
| `مكتبة_ينتيرنال_موديلس_اليجن_أساس_اليجنير_اليجن` | `focusstacker.internal.models.align.base.Aligner.align` | دالة |
| `مكتبة_ينتيرنال_موديلس_اليجن_سيفت_سيفت_اليجنير` | `focusstacker.internal.models.align.sift.SiftAligner` | دالة |
| `مكتبة_ينتيرنال_موديلس_اليجن_سيفت_سيفت_اليجنير_اليجن` | `focusstacker.internal.models.align.sift.SiftAligner.align` | دالة |
| `مكتبة_ينتيرنال_موديلس_ديكوراتورس_اليجنير` | `focusstacker.internal.models.decorators.Aligner` | دالة |
| `مكتبة_ينتيرنال_موديلس_ديكوراتورس_اليجنير_إعداد_مزخرف` | `focusstacker.internal.models.decorators.AlignerConfigDecorator` | دالة |
| `مكتبة_ينتيرنال_موديلس_ديكوراتورس_بليندير` | `focusstacker.internal.models.decorators.Blender` | دالة |
| `مكتبة_ينتيرنال_موديلس_ديكوراتورس_بليندير_إعداد_مزخرف` | `focusstacker.internal.models.decorators.BlenderConfigDecorator` | دالة |
| `مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_اليجنير` | `focusstacker.internal.models.registry.register_aligner` | دالة |
| `مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_اليجنير_إعداد` | `focusstacker.internal.models.registry.register_aligner_config` | دالة |
| `مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_بليندير` | `focusstacker.internal.models.registry.register_blender` | دالة |
| `مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_بليندير_إعداد` | `focusstacker.internal.models.registry.register_blender_config` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_أساس_بليندير` | `focusstacker.internal.models.stack.base.Blender` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_أساس_بليندير_بليند` | `focusstacker.internal.models.stack.base.Blender.blend` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_أقصى_شاربنيس_لابلاسيان_بيراميد_أقصى_شاربنيس_بليندير` | `focusstacker.internal.models.stack.laplacian_pyramid_max_sharpness.LaplacianPyramidMaxSharpnessBlender` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_أقصى_شاربنيس_لابلاسيان_بيراميد_أقصى_شاربنيس_بليندير_بليند` | `focusstacker.internal.models.stack.laplacian_pyramid_max_sharpness.LaplacianPyramidMaxSharpnessBlender.blend` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_بالانسيد_لابلاسيان_بيراميد_بالانسيد_بليندير` | `focusstacker.internal.models.stack.laplacian_pyramid_balanced.LaplacianPyramidBalancedBlender` | دالة |
| `مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_بالانسيد_لابلاسيان_بيراميد_بالانسيد_بليندير_بليند` | `focusstacker.internal.models.stack.laplacian_pyramid_balanced.LaplacianPyramidBalancedBlender.blend` | دالة |
| `مكتبة_ينتيرنال_موديلس_فاكتوري_فوكوس_ستاكينج_إعداد_فاكتوري` | `focusstacker.internal.models.factory.FocusStackingConfigFactory` | دالة |
| `مكتبة_ينتيرنال_موديلس_فاكتوري_فوكوس_ستاكينج_إعداد_فاكتوري_إنشاء` | `focusstacker.internal.models.factory.FocusStackingConfigFactory.create` | دالة |
| `مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون` | `focusstacker.internal.models.validation.FocusStackerInputValidation` | دالة |
| `مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون_فاليدات_ديستيناتيون_يكستينسيون` | `focusstacker.internal.models.validation.FocusStackerInputValidation.validate_destination_extension` | دالة |
| `مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون_فاليدات_يماج_يكستينسيونس` | `focusstacker.internal.models.validation.FocusStackerInputValidation.validate_image_extensions` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_تشيك_ريساورسيس_قبل_بروسيسينج` | `focusstacker.internal.util.resource_monitor.check_resources_before_processing` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور` | `focusstacker.internal.util.resource_monitor.ResourceMonitor` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_تشيك_ديسك_سباك` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.check_disk_space` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_تشيك_ميموري_افيلابيليتي` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.check_memory_availability` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ديسك_وساج` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.get_disk_usage` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ميموري_معلومات` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.get_memory_info` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ميموري_وساج` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.get_memory_usage` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_سجل_ريساورك_ستاتوس` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.log_resource_status` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_فاليدات_تيمب_ديريكتوري` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.validate_temp_directory` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_فورك_جارباج_كوليكتيون` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.force_garbage_collection` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_يستيمات_ديسك_وساج` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.estimate_disk_usage` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_يستيمات_يماج_ميموري_وساج` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.estimate_image_memory_usage` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس` | `focusstacker.internal.util.image.ImageUtils` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_إنشاء_سيفت_ديتيكتور` | `focusstacker.internal.util.image.ImageUtils.create_sift_detector` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_إنشاء_فلان_ماتشير` | `focusstacker.internal.util.image.ImageUtils.create_flann_matcher` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بجر_إلى_رجب` | `focusstacker.internal.util.image.ImageUtils.bgr_to_rgb` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بيراميد_دون` | `focusstacker.internal.util.image.ImageUtils.pyramid_down` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بيراميد_وب` | `focusstacker.internal.util.image.ImageUtils.pyramid_up` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_جاوسيان_بلور` | `focusstacker.internal.util.image.ImageUtils.gaussian_blur` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_جد_هوموجرافي` | `focusstacker.internal.util.image.ImageUtils.find_homography` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_حمّل_يماج` | `focusstacker.internal.util.image.ImageUtils.load_image` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_رجب_إلى_بجر` | `focusstacker.internal.util.image.ImageUtils.rgb_to_bgr` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_رجب_إلى_جريسكال` | `focusstacker.internal.util.image.ImageUtils.rgb_to_grayscale` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_ريسيز_يماج` | `focusstacker.internal.util.image.ImageUtils.resize_image` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_ساف_يماج` | `focusstacker.internal.util.image.ImageUtils.save_image` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_سوبيل_صفّي` | `focusstacker.internal.util.image.ImageUtils.sobel_filter` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_صفّي_2_د` | `focusstacker.internal.util.image.ImageUtils.filter_2d` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_لابلاسيان_صفّي` | `focusstacker.internal.util.image.ImageUtils.laplacian_filter` | دالة |
| `مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_وارب_بيرسبيكتيف` | `focusstacker.internal.util.image.ImageUtils.warp_perspective` | دالة |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_DISK_كريتيكال_ثريشولد` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.DISK_CRITICAL_THRESHOLD` | ثابت |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_DISK_وارنينج_ثريشولد` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.DISK_WARNING_THRESHOLD` | ثابت |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_MIN_FREE_DISK_GB` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.MIN_FREE_DISK_GB` | ثابت |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_ميموري_كريتيكال_ثريشولد` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.MEMORY_CRITICAL_THRESHOLD` | ثابت |
| `مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_ميموري_وارنينج_ثريشولد` | `focusstacker.internal.util.resource_monitor.ResourceMonitor.MEMORY_WARNING_THRESHOLD` | ثابت |
