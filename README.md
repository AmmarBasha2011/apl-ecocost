# مكتبة ecocost للغة APL

مكتبة ecocost للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecocost`.

## التثبيت

```
عمار مكتبة تحميل ecocost
```

أو من داخل مشروعك:

```apl
استورد ecocost
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ecocost`، فلازم تكون متسطبة:

```
pip install ecocost
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 50، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكوكوست_ديسبلي_فورمات_جرامس` | `ecocost.display.format_grams` | دالة |
| `يكوكوست_ديسبلي_فورمات_مل` | `ecocost.display.format_ml` | دالة |
| `يكوكوست_ديسبلي_فورمات_وه` | `ecocost.display.format_wh` | دالة |
| `يكوكوست_ستشيما_بروفيدير` | `ecocost.schema.Provider` | دالة |
| `يكوكوست_ستشيما_بروفينانك` | `ecocost.schema.Provenance` | دالة |
| `يكوكوست_ستشيما_بروفينانك_هل_ستال` | `ecocost.schema.Provenance.is_stale` | دالة |
| `يكوكوست_ستشيما_بروكسي` | `ecocost.schema.Proxy` | دالة |
| `يكوكوست_ستشيما_تروست_تير` | `ecocost.schema.TrustTier` | دالة |
| `يكوكوست_ستشيما_تير` | `ecocost.schema.Tier` | دالة |
| `يكوكوست_ستشيما_ريجيون` | `ecocost.schema.Region` | دالة |
| `يكوكوست_ستشيما_سيج_راوند` | `ecocost.schema.sig_round` | دالة |
| `يكوكوست_ستشيما_عامل` | `ecocost.schema.Factor` | دالة |
| `يكوكوست_ستشيما_عامل_اس_مدى` | `ecocost.schema.Factor.as_range` | دالة |
| `يكوكوست_ستشيما_فيريفيكاتيون` | `ecocost.schema.Verification` | دالة |
| `يكوكوست_ستشيما_ليفيسيكل_ستاتوس` | `ecocost.schema.LifecycleStatus` | دالة |
| `يكوكوست_ستشيما_مدى` | `ecocost.schema.Range` | دالة |
| `يكوكوست_ستشيما_مدى_إلى_قاموس` | `ecocost.schema.Range.to_dict` | دالة |
| `يكوكوست_ستشيما_موديل` | `ecocost.schema.Model` | دالة |
| `يكوكوست_ستشيما_هاردوار` | `ecocost.schema.Hardware` | دالة |
| `يكوكوست_ستشيما_ينيرجي_ساورك` | `ecocost.schema.EnergySource` | دالة |
| `يكوكوست_كالك_اس_بروكسي` | `ecocost.calc.as_proxy` | دالة |
| `يكوكوست_كالك_يستيمات` | `ecocost.calc.Estimate` | دالة |
| `يكوكوست_كالك_يستيمات_2` | `ecocost.calc.estimate` | دالة |
| `يكوكوست_كالك_يستيمات_إلى_قاموس` | `ecocost.calc.Estimate.to_dict` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس` | `ecocost.loader.KnowledgeBase` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_بروفيدير_فور_هوست` | `ecocost.loader.KnowledgeBase.provider_for_host` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_حمّل` | `ecocost.loader.KnowledgeBase.load` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_ريسولف_بروفيدير` | `ecocost.loader.KnowledgeBase.resolve_provider` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_ريسولف_بروكسي` | `ecocost.loader.KnowledgeBase.resolve_proxy` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_ريسولف_ريجيون` | `ecocost.loader.KnowledgeBase.resolve_region` | دالة |
| `يكوكوست_لودير_كنوليدج_أساس_ريسولف_موديل` | `ecocost.loader.KnowledgeBase.resolve_model` | دالة |
| `يكوكوست_نتيجة_باوندس` | `ecocost.result.Bounds` | دالة |
| `يكوكوست_نتيجة_بروفينانك` | `ecocost.result.Provenance` | دالة |
| `يكوكوست_نتيجة_بروكسي_معلومات` | `ecocost.result.ProxyInfo` | دالة |
| `يكوكوست_نتيجة_بيانات_سينتير_واتير` | `ecocost.result.DataCenterWater` | دالة |
| `يكوكوست_نتيجة_توكينس` | `ecocost.result.Tokens` | دالة |
| `يكوكوست_نتيجة_جريد` | `ecocost.result.Grid` | دالة |
| `يكوكوست_نتيجة_ريكورد_بروفينانك` | `ecocost.result.RecordProvenance` | دالة |
| `يكوكوست_نتيجة_ريكويستيد` | `ecocost.result.Requested` | دالة |
| `يكوكوست_نتيجة_كاربون` | `ecocost.result.Carbon` | دالة |
| `يكوكوست_نتيجة_كوانتيتي` | `ecocost.result.Quantity` | دالة |
| `يكوكوست_نتيجة_كومبوت` | `ecocost.result.Compute` | دالة |
| `يكوكوست_نتيجة_كونفيدينك` | `ecocost.result.Confidence` | دالة |
| `يكوكوست_نتيجة_واتير` | `ecocost.result.Water` | دالة |
| `يكوكوست_نتيجة_يستيمات_نتيجة` | `ecocost.result.EstimateResult` | دالة |
| `يكوكوست_نتيجة_ينيرجي` | `ecocost.result.Energy` | دالة |
| `يكوكوست_يرورس_ونكنون_بروفيدير_خطأ` | `ecocost.errors.UnknownProviderError` | دالة |
| `يكوكوست_يرورس_ونكنون_ريجيون_خطأ` | `ecocost.errors.UnknownRegionError` | دالة |
| `يكوكوست_يرورس_ونكنون_موديل_خطأ` | `ecocost.errors.UnknownModelError` | دالة |
| `يكوكوست_يستيمات` | `ecocost.estimate` | دالة |
| `يكوكوست_MAX_توكينس` | `ecocost.MAX_TOKENS` | ثابت |
| `يكوكوست_ستشيما_H100_TDP_W` | `ecocost.schema.H100_TDP_W` | ثابت |
| `يكوكوست_ستشيما_ثوانٍ_PER_YEAR` | `ecocost.schema.SECONDS_PER_YEAR` | ثابت |
| `يكوكوست_كالك_H100_TDP_W` | `ecocost.calc.H100_TDP_W` | ثابت |
| `يكوكوست_كالك_HIGH_كونفيدينك_RATIO` | `ecocost.calc.HIGH_CONFIDENCE_RATIO` | ثابت |
| `يكوكوست_كالك_ريفيرينك_هاردوار_ID` | `ecocost.calc.REFERENCE_HARDWARE_ID` | ثابت |
| `يكوكوست_كالك_مخزّن_INPUT_COST` | `ecocost.calc.CACHED_INPUT_COST` | ثابت |
| `يكوكوست_كالك_ميثود_فيرسيون` | `ecocost.calc.METHOD_VERSION` | ثابت |
| `يكوكوست_كالك_ميديوم_كونفيدينك_RATIO` | `ecocost.calc.MEDIUM_CONFIDENCE_RATIO` | ثابت |
| `يكوكوست_يرورس_REPO_URL` | `ecocost.errors.REPO_URL` | ثابت |
