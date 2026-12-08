"""مولّد تلقائياً — مكتبة ecocost لـ APL.

مكتبة ecocost للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecocost، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECOCOST_FUNCS = {
    "يكوكوست_ديسبلي_فورمات_جرامس": "ecocost.display.format_grams",
    "يكوكوست_ديسبلي_فورمات_مل": "ecocost.display.format_ml",
    "يكوكوست_ديسبلي_فورمات_وه": "ecocost.display.format_wh",
    "يكوكوست_ستشيما_بروفيدير": "ecocost.schema.Provider",
    "يكوكوست_ستشيما_بروفينانك": "ecocost.schema.Provenance",
    "يكوكوست_ستشيما_بروفينانك_هل_ستال": "ecocost.schema.Provenance.is_stale",
    "يكوكوست_ستشيما_بروكسي": "ecocost.schema.Proxy",
    "يكوكوست_ستشيما_تروست_تير": "ecocost.schema.TrustTier",
    "يكوكوست_ستشيما_تير": "ecocost.schema.Tier",
    "يكوكوست_ستشيما_ريجيون": "ecocost.schema.Region",
    "يكوكوست_ستشيما_سيج_راوند": "ecocost.schema.sig_round",
    "يكوكوست_ستشيما_عامل": "ecocost.schema.Factor",
    "يكوكوست_ستشيما_عامل_اس_مدى": "ecocost.schema.Factor.as_range",
    "يكوكوست_ستشيما_فيريفيكاتيون": "ecocost.schema.Verification",
    "يكوكوست_ستشيما_ليفيسيكل_ستاتوس": "ecocost.schema.LifecycleStatus",
    "يكوكوست_ستشيما_مدى": "ecocost.schema.Range",
    "يكوكوست_ستشيما_مدى_إلى_قاموس": "ecocost.schema.Range.to_dict",
    "يكوكوست_ستشيما_موديل": "ecocost.schema.Model",
    "يكوكوست_ستشيما_هاردوار": "ecocost.schema.Hardware",
    "يكوكوست_ستشيما_ينيرجي_ساورك": "ecocost.schema.EnergySource",
    "يكوكوست_كالك_اس_بروكسي": "ecocost.calc.as_proxy",
    "يكوكوست_كالك_يستيمات": "ecocost.calc.Estimate",
    "يكوكوست_كالك_يستيمات_2": "ecocost.calc.estimate",
    "يكوكوست_كالك_يستيمات_إلى_قاموس": "ecocost.calc.Estimate.to_dict",
    "يكوكوست_لودير_كنوليدج_أساس": "ecocost.loader.KnowledgeBase",
    "يكوكوست_لودير_كنوليدج_أساس_بروفيدير_فور_هوست": "ecocost.loader.KnowledgeBase.provider_for_host",
    "يكوكوست_لودير_كنوليدج_أساس_حمّل": "ecocost.loader.KnowledgeBase.load",
    "يكوكوست_لودير_كنوليدج_أساس_ريسولف_بروفيدير": "ecocost.loader.KnowledgeBase.resolve_provider",
    "يكوكوست_لودير_كنوليدج_أساس_ريسولف_بروكسي": "ecocost.loader.KnowledgeBase.resolve_proxy",
    "يكوكوست_لودير_كنوليدج_أساس_ريسولف_ريجيون": "ecocost.loader.KnowledgeBase.resolve_region",
    "يكوكوست_لودير_كنوليدج_أساس_ريسولف_موديل": "ecocost.loader.KnowledgeBase.resolve_model",
    "يكوكوست_نتيجة_باوندس": "ecocost.result.Bounds",
    "يكوكوست_نتيجة_بروفينانك": "ecocost.result.Provenance",
    "يكوكوست_نتيجة_بروكسي_معلومات": "ecocost.result.ProxyInfo",
    "يكوكوست_نتيجة_بيانات_سينتير_واتير": "ecocost.result.DataCenterWater",
    "يكوكوست_نتيجة_توكينس": "ecocost.result.Tokens",
    "يكوكوست_نتيجة_جريد": "ecocost.result.Grid",
    "يكوكوست_نتيجة_ريكورد_بروفينانك": "ecocost.result.RecordProvenance",
    "يكوكوست_نتيجة_ريكويستيد": "ecocost.result.Requested",
    "يكوكوست_نتيجة_كاربون": "ecocost.result.Carbon",
    "يكوكوست_نتيجة_كوانتيتي": "ecocost.result.Quantity",
    "يكوكوست_نتيجة_كومبوت": "ecocost.result.Compute",
    "يكوكوست_نتيجة_كونفيدينك": "ecocost.result.Confidence",
    "يكوكوست_نتيجة_واتير": "ecocost.result.Water",
    "يكوكوست_نتيجة_يستيمات_نتيجة": "ecocost.result.EstimateResult",
    "يكوكوست_نتيجة_ينيرجي": "ecocost.result.Energy",
    "يكوكوست_يرورس_ونكنون_بروفيدير_خطأ": "ecocost.errors.UnknownProviderError",
    "يكوكوست_يرورس_ونكنون_ريجيون_خطأ": "ecocost.errors.UnknownRegionError",
    "يكوكوست_يرورس_ونكنون_موديل_خطأ": "ecocost.errors.UnknownModelError",
    "يكوكوست_يستيمات": "ecocost.estimate",
}

ECOCOST_CONSTS = {
    "يكوكوست_MAX_توكينس": "ecocost.MAX_TOKENS",
    "يكوكوست_ستشيما_H100_TDP_W": "ecocost.schema.H100_TDP_W",
    "يكوكوست_ستشيما_ثوانٍ_PER_YEAR": "ecocost.schema.SECONDS_PER_YEAR",
    "يكوكوست_كالك_H100_TDP_W": "ecocost.calc.H100_TDP_W",
    "يكوكوست_كالك_HIGH_كونفيدينك_RATIO": "ecocost.calc.HIGH_CONFIDENCE_RATIO",
    "يكوكوست_كالك_ريفيرينك_هاردوار_ID": "ecocost.calc.REFERENCE_HARDWARE_ID",
    "يكوكوست_كالك_مخزّن_INPUT_COST": "ecocost.calc.CACHED_INPUT_COST",
    "يكوكوست_كالك_ميثود_فيرسيون": "ecocost.calc.METHOD_VERSION",
    "يكوكوست_كالك_ميديوم_كونفيدينك_RATIO": "ecocost.calc.MEDIUM_CONFIDENCE_RATIO",
    "يكوكوست_يرورس_REPO_URL": "ecocost.errors.REPO_URL",
}

IMPORT_MODULES = ['ecocost', 'ecocost.calc', 'ecocost.display', 'ecocost.errors', 'ecocost.loader', 'ecocost.result', 'ecocost.schema']
IMPORT_CHECK = r"(?<![\w.])(?:ecocost)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECOCOST_HELP = [
    "# ecocost - مكتبة ecocost للغة APL",
]

_ECOCOST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecocost_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECOCOST_CONSTS:
        return ECOCOST_CONSTS[word]
    if word in ECOCOST_FUNCS:
        return ECOCOST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECOCOST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECOCOST_TOKEN.sub(_ecocost_replace, text)
