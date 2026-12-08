# مكتبة causal_falsify للغة APL

مكتبة causal_falsify للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `causal_falsify`.

## التثبيت

```
عمار مكتبة تحميل causal_falsify
```

أو من داخل مشروعك:

```apl
استورد causal_falsify
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `causal_falsify`، فلازم تكون متسطبة:

```
pip install causal-falsify
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست` | `causal_falsify.algorithms.transport.TransportabilityTest` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست_تيست` | `causal_falsify.algorithms.transport.TransportabilityTest.test` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست_سوبسامبل_بيانات` | `causal_falsify.algorithms.transport.TransportabilityTest.subsample_data` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مجرد_مجرد_فالسيفيكاتيون_الجوريثم` | `causal_falsify.algorithms.abstract.AbstractFalsificationAlgorithm` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مجرد_مجرد_فالسيفيكاتيون_الجوريثم_تيست` | `causal_falsify.algorithms.abstract.AbstractFalsificationAlgorithm.test` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT` | `causal_falsify.algorithms.mint.MINT` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT_تيست` | `causal_falsify.algorithms.mint.MINT.test` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT_جلب_دياجنوستيكس` | `causal_falsify.algorithms.mint.MINT.get_diagnostics` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT_جلب_فيتور_ريبريسينتاتيون` | `causal_falsify.algorithms.mint.MINT.get_feature_representation` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT_شغّل_بوتسترابيد_ينديبيندينك_تيست` | `causal_falsify.algorithms.mint.MINT.run_bootstrapped_independence_test` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_مينت_MINT_شغّل_ينديبيندينك_تيست` | `causal_falsify.algorithms.mint.MINT.run_independence_test` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_هجيك_HGIC` | `causal_falsify.algorithms.hgic.HGIC` | دالة |
| `كاوسال_فالسيفي_الجوريثمس_هجيك_HGIC_تيست` | `causal_falsify.algorithms.hgic.HGIC.test` | دالة |
| `كاوسال_فالسيفي_وتيلس_سيمولات_بيانات_إنشاء_كثير_حدود_ريبريسينتاتيون` | `causal_falsify.utils.simulate_data.create_polynomial_representation` | دالة |
| `كاوسال_فالسيفي_وتيلس_سيمولات_بيانات_سيمولات_بيانات` | `causal_falsify.utils.simulate_data.simulate_data` | دالة |
| `كاوسال_فالسيفي_وتيلس_كوند_ينديب_فيشيرز` | `causal_falsify.utils.cond_indep.fisherz` | دالة |
| `كاوسال_فالسيفي_وتيلس_كوند_ينديب_كسيت_ربف` | `causal_falsify.utils.cond_indep.kcit_rbf` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_إنشاء_كثير_حدود_ريبريسينتاتيون` | `causal_falsify.utils.mint.create_polynomial_representation` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_بوتسترابيد_بيرموتاتيون_ينديبيندينك_تيست` | `causal_falsify.utils.mint.bootstrapped_permutation_independence_test` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_بيرموتاتيون_ينديبيندينك_تيست` | `causal_falsify.utils.mint.permutation_independence_test` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_ريسامبل_ونتيل_يناوغ_فريد` | `causal_falsify.utils.mint.resample_until_enough_unique` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_فاليدات_ماتريكس` | `causal_falsify.utils.mint.validate_matrix` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_فيت_لوجيستيك_ريجريسيون` | `causal_falsify.utils.mint.fit_logistic_regression` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_فيت_لينير_ريجريسيون` | `causal_falsify.utils.mint.fit_linear_regression` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_فيت_موديل_جاكس` | `causal_falsify.utils.mint.fit_model_jax` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_كروس_فال_مس` | `causal_falsify.utils.mint.cross_val_mse` | دالة |
| `كاوسال_فالسيفي_وتيلس_مينت_كومبوت_وفدياج_بلوك_فروبنورم` | `causal_falsify.utils.mint.compute_offdiag_block_frobnorm` | دالة |
