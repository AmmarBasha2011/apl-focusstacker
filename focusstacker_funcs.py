"""مولّد تلقائياً — مكتبة focusstacker لـ APL.

مكتبة focusstacker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية focusstacker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOCUSSTACKER_FUNCS = {
    "مكتبة_ستاك_ستاك_يماجيس": "focusstacker.stack.stack_images",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_استثناء": "focusstacker.common.exceptions.FocusStackerException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_اليجنمينت_استثناء": "focusstacker.common.exceptions.FocusStackerAlignmentException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ديريكتوري_استثناء": "focusstacker.common.exceptions.FocusStackerDirectoryException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ستاكينج_استثناء": "focusstacker.common.exceptions.FocusStackerStackingException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_فاليداتيون_استثناء": "focusstacker.common.exceptions.FocusStackerValidationException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_كونفيجوراتيون_استثناء": "focusstacker.common.exceptions.FocusStackerConfigurationException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ملف_استثناء": "focusstacker.common.exceptions.FocusStackerFileException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_ميموري_استثناء": "focusstacker.common.exceptions.FocusStackerMemoryException",
    "مكتبة_كومون_يكسيبتيونس_فوكوس_ستاكير_يماج_بروسيسينج_استثناء": "focusstacker.common.exceptions.FocusStackerImageProcessingException",
    "مكتبة_كومون_ينومس_اليجنير_تشويك": "focusstacker.common.enums.AlignerChoice",
    "مكتبة_كومون_ينومس_بليندير_تشويك": "focusstacker.common.enums.BlenderChoice",
    "مكتبة_ينتيرنال_إعداد_أساس_اليجنير_إعداد": "focusstacker.internal.config.base.AlignerConfig",
    "مكتبة_ينتيرنال_إعداد_أساس_بليندير_إعداد": "focusstacker.internal.config.base.BlenderConfig",
    "مكتبة_ينتيرنال_إعداد_أساس_فوكوس_ستاكينج_إعداد": "focusstacker.internal.config.base.FocusStackingConfig",
    "مكتبة_ينتيرنال_إعداد_اليجنير_SIFT_إعداد": "focusstacker.internal.config.aligner.SIFTConfig",
    "مكتبة_ينتيرنال_إعداد_بليندير_لابلاسيان_بيراميد_أقصى_شاربنيس_إعداد": "focusstacker.internal.config.blender.LaplacianPyramidMaxSharpnessConfig",
    "مكتبة_ينتيرنال_إعداد_بليندير_لابلاسيان_بيراميد_بالانسيد_إعداد": "focusstacker.internal.config.blender.LaplacianPyramidBalancedConfig",
    "مكتبة_ينتيرنال_موديلس_اليجن_أساس_اليجنير": "focusstacker.internal.models.align.base.Aligner",
    "مكتبة_ينتيرنال_موديلس_اليجن_أساس_اليجنير_اليجن": "focusstacker.internal.models.align.base.Aligner.align",
    "مكتبة_ينتيرنال_موديلس_اليجن_سيفت_سيفت_اليجنير": "focusstacker.internal.models.align.sift.SiftAligner",
    "مكتبة_ينتيرنال_موديلس_اليجن_سيفت_سيفت_اليجنير_اليجن": "focusstacker.internal.models.align.sift.SiftAligner.align",
    "مكتبة_ينتيرنال_موديلس_ديكوراتورس_اليجنير": "focusstacker.internal.models.decorators.Aligner",
    "مكتبة_ينتيرنال_موديلس_ديكوراتورس_اليجنير_إعداد_مزخرف": "focusstacker.internal.models.decorators.AlignerConfigDecorator",
    "مكتبة_ينتيرنال_موديلس_ديكوراتورس_بليندير": "focusstacker.internal.models.decorators.Blender",
    "مكتبة_ينتيرنال_موديلس_ديكوراتورس_بليندير_إعداد_مزخرف": "focusstacker.internal.models.decorators.BlenderConfigDecorator",
    "مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_اليجنير": "focusstacker.internal.models.registry.register_aligner",
    "مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_اليجنير_إعداد": "focusstacker.internal.models.registry.register_aligner_config",
    "مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_بليندير": "focusstacker.internal.models.registry.register_blender",
    "مكتبة_ينتيرنال_موديلس_ريجيستري_ريجيستير_بليندير_إعداد": "focusstacker.internal.models.registry.register_blender_config",
    "مكتبة_ينتيرنال_موديلس_ستاك_أساس_بليندير": "focusstacker.internal.models.stack.base.Blender",
    "مكتبة_ينتيرنال_موديلس_ستاك_أساس_بليندير_بليند": "focusstacker.internal.models.stack.base.Blender.blend",
    "مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_أقصى_شاربنيس_لابلاسيان_بيراميد_أقصى_شاربنيس_بليندير": "focusstacker.internal.models.stack.laplacian_pyramid_max_sharpness.LaplacianPyramidMaxSharpnessBlender",
    "مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_أقصى_شاربنيس_لابلاسيان_بيراميد_أقصى_شاربنيس_بليندير_بليند": "focusstacker.internal.models.stack.laplacian_pyramid_max_sharpness.LaplacianPyramidMaxSharpnessBlender.blend",
    "مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_بالانسيد_لابلاسيان_بيراميد_بالانسيد_بليندير": "focusstacker.internal.models.stack.laplacian_pyramid_balanced.LaplacianPyramidBalancedBlender",
    "مكتبة_ينتيرنال_موديلس_ستاك_لابلاسيان_بيراميد_بالانسيد_لابلاسيان_بيراميد_بالانسيد_بليندير_بليند": "focusstacker.internal.models.stack.laplacian_pyramid_balanced.LaplacianPyramidBalancedBlender.blend",
    "مكتبة_ينتيرنال_موديلس_فاكتوري_فوكوس_ستاكينج_إعداد_فاكتوري": "focusstacker.internal.models.factory.FocusStackingConfigFactory",
    "مكتبة_ينتيرنال_موديلس_فاكتوري_فوكوس_ستاكينج_إعداد_فاكتوري_إنشاء": "focusstacker.internal.models.factory.FocusStackingConfigFactory.create",
    "مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون": "focusstacker.internal.models.validation.FocusStackerInputValidation",
    "مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون_فاليدات_ديستيناتيون_يكستينسيون": "focusstacker.internal.models.validation.FocusStackerInputValidation.validate_destination_extension",
    "مكتبة_ينتيرنال_موديلس_فاليداتيون_فوكوس_ستاكير_ينبوت_فاليداتيون_فاليدات_يماج_يكستينسيونس": "focusstacker.internal.models.validation.FocusStackerInputValidation.validate_image_extensions",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_تشيك_ريساورسيس_قبل_بروسيسينج": "focusstacker.internal.util.resource_monitor.check_resources_before_processing",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور": "focusstacker.internal.util.resource_monitor.ResourceMonitor",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_تشيك_ديسك_سباك": "focusstacker.internal.util.resource_monitor.ResourceMonitor.check_disk_space",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_تشيك_ميموري_افيلابيليتي": "focusstacker.internal.util.resource_monitor.ResourceMonitor.check_memory_availability",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ديسك_وساج": "focusstacker.internal.util.resource_monitor.ResourceMonitor.get_disk_usage",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ميموري_معلومات": "focusstacker.internal.util.resource_monitor.ResourceMonitor.get_memory_info",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_جلب_ميموري_وساج": "focusstacker.internal.util.resource_monitor.ResourceMonitor.get_memory_usage",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_سجل_ريساورك_ستاتوس": "focusstacker.internal.util.resource_monitor.ResourceMonitor.log_resource_status",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_فاليدات_تيمب_ديريكتوري": "focusstacker.internal.util.resource_monitor.ResourceMonitor.validate_temp_directory",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_فورك_جارباج_كوليكتيون": "focusstacker.internal.util.resource_monitor.ResourceMonitor.force_garbage_collection",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_يستيمات_ديسك_وساج": "focusstacker.internal.util.resource_monitor.ResourceMonitor.estimate_disk_usage",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_يستيمات_يماج_ميموري_وساج": "focusstacker.internal.util.resource_monitor.ResourceMonitor.estimate_image_memory_usage",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس": "focusstacker.internal.util.image.ImageUtils",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_إنشاء_سيفت_ديتيكتور": "focusstacker.internal.util.image.ImageUtils.create_sift_detector",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_إنشاء_فلان_ماتشير": "focusstacker.internal.util.image.ImageUtils.create_flann_matcher",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بجر_إلى_رجب": "focusstacker.internal.util.image.ImageUtils.bgr_to_rgb",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بيراميد_دون": "focusstacker.internal.util.image.ImageUtils.pyramid_down",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_بيراميد_وب": "focusstacker.internal.util.image.ImageUtils.pyramid_up",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_جاوسيان_بلور": "focusstacker.internal.util.image.ImageUtils.gaussian_blur",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_جد_هوموجرافي": "focusstacker.internal.util.image.ImageUtils.find_homography",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_حمّل_يماج": "focusstacker.internal.util.image.ImageUtils.load_image",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_رجب_إلى_بجر": "focusstacker.internal.util.image.ImageUtils.rgb_to_bgr",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_رجب_إلى_جريسكال": "focusstacker.internal.util.image.ImageUtils.rgb_to_grayscale",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_ريسيز_يماج": "focusstacker.internal.util.image.ImageUtils.resize_image",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_ساف_يماج": "focusstacker.internal.util.image.ImageUtils.save_image",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_سوبيل_صفّي": "focusstacker.internal.util.image.ImageUtils.sobel_filter",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_صفّي_2_د": "focusstacker.internal.util.image.ImageUtils.filter_2d",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_لابلاسيان_صفّي": "focusstacker.internal.util.image.ImageUtils.laplacian_filter",
    "مكتبة_ينتيرنال_وتيل_يماج_يماج_وتيلس_وارب_بيرسبيكتيف": "focusstacker.internal.util.image.ImageUtils.warp_perspective",
}

FOCUSSTACKER_CONSTS = {
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_DISK_كريتيكال_ثريشولد": "focusstacker.internal.util.resource_monitor.ResourceMonitor.DISK_CRITICAL_THRESHOLD",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_DISK_وارنينج_ثريشولد": "focusstacker.internal.util.resource_monitor.ResourceMonitor.DISK_WARNING_THRESHOLD",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_MIN_FREE_DISK_GB": "focusstacker.internal.util.resource_monitor.ResourceMonitor.MIN_FREE_DISK_GB",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_ميموري_كريتيكال_ثريشولد": "focusstacker.internal.util.resource_monitor.ResourceMonitor.MEMORY_CRITICAL_THRESHOLD",
    "مكتبة_ينتيرنال_وتيل_ريساورك_مونيتور_ريساورك_مونيتور_ميموري_وارنينج_ثريشولد": "focusstacker.internal.util.resource_monitor.ResourceMonitor.MEMORY_WARNING_THRESHOLD",
}

IMPORT_MODULES = ['focusstacker', 'focusstacker.common.enums', 'focusstacker.common.exceptions', 'focusstacker.internal.config.aligner', 'focusstacker.internal.config.base', 'focusstacker.internal.config.blender', 'focusstacker.internal.models.align.base', 'focusstacker.internal.models.align.sift', 'focusstacker.internal.models.decorators', 'focusstacker.internal.models.factory', 'focusstacker.internal.models.registry', 'focusstacker.internal.models.stack.base', 'focusstacker.internal.models.stack.laplacian_pyramid_balanced', 'focusstacker.internal.models.stack.laplacian_pyramid_max_sharpness', 'focusstacker.internal.models.validation', 'focusstacker.internal.util.image', 'focusstacker.internal.util.resource_monitor', 'focusstacker.stack']
IMPORT_CHECK = r"(?<![\w.])(?:focusstacker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOCUSSTACKER_HELP = [
    "# focusstacker - مكتبة focusstacker للغة APL",
]

_FOCUSSTACKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _focusstacker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOCUSSTACKER_CONSTS:
        return FOCUSSTACKER_CONSTS[word]
    if word in FOCUSSTACKER_FUNCS:
        return FOCUSSTACKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOCUSSTACKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOCUSSTACKER_TOKEN.sub(_focusstacker_replace, text)
