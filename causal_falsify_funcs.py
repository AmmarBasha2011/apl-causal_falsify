"""مولّد تلقائياً — مكتبة causal_falsify لـ APL.

مكتبة causal_falsify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية causal_falsify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAUSAL_FALSIFY_FUNCS = {
    "كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست": "causal_falsify.algorithms.transport.TransportabilityTest",
    "كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست_تيست": "causal_falsify.algorithms.transport.TransportabilityTest.test",
    "كاوسال_فالسيفي_الجوريثمس_ترانسبورت_ترانسبورتابيليتي_تيست_سوبسامبل_بيانات": "causal_falsify.algorithms.transport.TransportabilityTest.subsample_data",
    "كاوسال_فالسيفي_الجوريثمس_مجرد_مجرد_فالسيفيكاتيون_الجوريثم": "causal_falsify.algorithms.abstract.AbstractFalsificationAlgorithm",
    "كاوسال_فالسيفي_الجوريثمس_مجرد_مجرد_فالسيفيكاتيون_الجوريثم_تيست": "causal_falsify.algorithms.abstract.AbstractFalsificationAlgorithm.test",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT": "causal_falsify.algorithms.mint.MINT",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT_تيست": "causal_falsify.algorithms.mint.MINT.test",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT_جلب_دياجنوستيكس": "causal_falsify.algorithms.mint.MINT.get_diagnostics",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT_جلب_فيتور_ريبريسينتاتيون": "causal_falsify.algorithms.mint.MINT.get_feature_representation",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT_شغّل_بوتسترابيد_ينديبيندينك_تيست": "causal_falsify.algorithms.mint.MINT.run_bootstrapped_independence_test",
    "كاوسال_فالسيفي_الجوريثمس_مينت_MINT_شغّل_ينديبيندينك_تيست": "causal_falsify.algorithms.mint.MINT.run_independence_test",
    "كاوسال_فالسيفي_الجوريثمس_هجيك_HGIC": "causal_falsify.algorithms.hgic.HGIC",
    "كاوسال_فالسيفي_الجوريثمس_هجيك_HGIC_تيست": "causal_falsify.algorithms.hgic.HGIC.test",
    "كاوسال_فالسيفي_وتيلس_سيمولات_بيانات_إنشاء_كثير_حدود_ريبريسينتاتيون": "causal_falsify.utils.simulate_data.create_polynomial_representation",
    "كاوسال_فالسيفي_وتيلس_سيمولات_بيانات_سيمولات_بيانات": "causal_falsify.utils.simulate_data.simulate_data",
    "كاوسال_فالسيفي_وتيلس_كوند_ينديب_فيشيرز": "causal_falsify.utils.cond_indep.fisherz",
    "كاوسال_فالسيفي_وتيلس_كوند_ينديب_كسيت_ربف": "causal_falsify.utils.cond_indep.kcit_rbf",
    "كاوسال_فالسيفي_وتيلس_مينت_إنشاء_كثير_حدود_ريبريسينتاتيون": "causal_falsify.utils.mint.create_polynomial_representation",
    "كاوسال_فالسيفي_وتيلس_مينت_بوتسترابيد_بيرموتاتيون_ينديبيندينك_تيست": "causal_falsify.utils.mint.bootstrapped_permutation_independence_test",
    "كاوسال_فالسيفي_وتيلس_مينت_بيرموتاتيون_ينديبيندينك_تيست": "causal_falsify.utils.mint.permutation_independence_test",
    "كاوسال_فالسيفي_وتيلس_مينت_ريسامبل_ونتيل_يناوغ_فريد": "causal_falsify.utils.mint.resample_until_enough_unique",
    "كاوسال_فالسيفي_وتيلس_مينت_فاليدات_ماتريكس": "causal_falsify.utils.mint.validate_matrix",
    "كاوسال_فالسيفي_وتيلس_مينت_فيت_لوجيستيك_ريجريسيون": "causal_falsify.utils.mint.fit_logistic_regression",
    "كاوسال_فالسيفي_وتيلس_مينت_فيت_لينير_ريجريسيون": "causal_falsify.utils.mint.fit_linear_regression",
    "كاوسال_فالسيفي_وتيلس_مينت_فيت_موديل_جاكس": "causal_falsify.utils.mint.fit_model_jax",
    "كاوسال_فالسيفي_وتيلس_مينت_كروس_فال_مس": "causal_falsify.utils.mint.cross_val_mse",
    "كاوسال_فالسيفي_وتيلس_مينت_كومبوت_وفدياج_بلوك_فروبنورم": "causal_falsify.utils.mint.compute_offdiag_block_frobnorm",
}

CAUSAL_FALSIFY_CONSTS = {
}

IMPORT_MODULES = ['causal_falsify', 'causal_falsify.algorithms.abstract', 'causal_falsify.algorithms.hgic', 'causal_falsify.algorithms.mint', 'causal_falsify.algorithms.transport', 'causal_falsify.utils.cond_indep', 'causal_falsify.utils.mint', 'causal_falsify.utils.simulate_data']
IMPORT_CHECK = r"(?<![\w.])(?:causal_falsify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAUSAL_FALSIFY_HELP = [
    "# causal_falsify - مكتبة causal_falsify للغة APL",
]

_CAUSAL_FALSIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _causal_falsify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAUSAL_FALSIFY_CONSTS:
        return CAUSAL_FALSIFY_CONSTS[word]
    if word in CAUSAL_FALSIFY_FUNCS:
        return CAUSAL_FALSIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAUSAL_FALSIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAUSAL_FALSIFY_TOKEN.sub(_causal_falsify_replace, text)
