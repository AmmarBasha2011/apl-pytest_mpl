"""مولّد تلقائياً — مكتبة pytest_mpl لـ APL.

مكتبة pytest_mpl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_mpl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MPL_FUNCS = {
    "بيتيست_مبل_بلوجين_أغلق_مبل_فيجور": "pytest_mpl.plugin.close_mpl_figure",
    "بيتيست_مبل_بلوجين_باثيفي": "pytest_mpl.plugin.pathify",
    "بيتيست_مبل_بلوجين_بيتيست_ادوبتيون": "pytest_mpl.plugin.pytest_addoption",
    "بيتيست_مبل_بلوجين_بيتيست_ريبورت_هيدير": "pytest_mpl.plugin.pytest_report_header",
    "بيتيست_مبل_بلوجين_بيتيست_كونفيجور": "pytest_mpl.plugin.pytest_configure",
    "بيتيست_مبل_بلوجين_جلب_كومبار": "pytest_mpl.plugin.get_compare",
    "بيتيست_مبل_بلوجين_جينيرات_تيست_اسم": "pytest_mpl.plugin.generate_test_name",
    "بيتيست_مبل_بلوجين_سويتش_باكيند": "pytest_mpl.plugin.switch_backend",
    "بيتيست_مبل_بلوجين_فيجور_كلوسير": "pytest_mpl.plugin.FigureCloser",
    "بيتيست_مبل_بلوجين_فيجور_كلوسير_بيتيست_رونتيست_استدعاء": "pytest_mpl.plugin.FigureCloser.pytest_runtest_call",
    "بيتيست_مبل_بلوجين_كسديست_بلوجين": "pytest_mpl.plugin.XdistPlugin",
    "بيتيست_مبل_بلوجين_كسديست_بلوجين_بيتيست_كونفيجور_نود": "pytest_mpl.plugin.XdistPlugin.pytest_configure_node",
    "بيتيست_مبل_بلوجين_مسار_هل_نوت_لاشيء": "pytest_mpl.plugin.path_is_not_none",
    "بيتيست_مبل_بلوجين_وراب_فيجور_ينتيرسيبتور": "pytest_mpl.plugin.wrap_figure_interceptor",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون": "pytest_mpl.plugin.ImageComparison",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_باسيلين_ديريكتوري_سبيسيفيد": "pytest_mpl.plugin.ImageComparison.baseline_directory_specified",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_بيتيست_رونتيست_استدعاء": "pytest_mpl.plugin.ImageComparison.pytest_runtest_call",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_بيتيست_سيسيونستارت": "pytest_mpl.plugin.ImageComparison.pytest_sessionstart",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_بيتيست_سيسيونفينيش": "pytest_mpl.plugin.ImageComparison.pytest_sessionfinish",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جلب_باسيلين_ديريكتوري": "pytest_mpl.plugin.ImageComparison.get_baseline_directory",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جلب_لوجير": "pytest_mpl.plugin.ImageComparison.get_logger",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جينيرات_باسيلين_يماج": "pytest_mpl.plugin.ImageComparison.generate_baseline_image",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جينيرات_سوماري_جسون": "pytest_mpl.plugin.ImageComparison.generate_summary_json",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جينيرات_فيلينام": "pytest_mpl.plugin.ImageComparison.generate_filename",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جينيرات_هاش_ليبراري_جسون": "pytest_mpl.plugin.ImageComparison.generate_hash_library_json",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_جينيرات_يماج_هاش": "pytest_mpl.plugin.ImageComparison.generate_image_hash",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_حمّل_هاش_ليبراري": "pytest_mpl.plugin.ImageComparison.load_hash_library",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_ساف_فيجور": "pytest_mpl.plugin.ImageComparison.save_figure",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_كومبار_يماج_إلى_باسيلين": "pytest_mpl.plugin.ImageComparison.compare_image_to_baseline",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_كومبار_يماج_إلى_هاش_ليبراري": "pytest_mpl.plugin.ImageComparison.compare_image_to_hash_library",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_ماك_تيست_ريسولتس_دير": "pytest_mpl.plugin.ImageComparison.make_test_results_dir",
    "بيتيست_مبل_بلوجين_يماج_كومباريسون_وبتين_باسيلين_يماج": "pytest_mpl.plugin.ImageComparison.obtain_baseline_image",
    "بيتيست_مبل_سوماري_هتمل_جينيرات_سوماري_باسيك_هتمل": "pytest_mpl.summary.html.generate_summary_basic_html",
    "بيتيست_مبل_سوماري_هتمل_جينيرات_سوماري_هتمل": "pytest_mpl.summary.html.generate_summary_html",
    "بيتيست_مبل_سوماري_هتمل_ريسولتس": "pytest_mpl.summary.html.Results",
    "بيتيست_مبل_سوماري_هتمل_ريسولتس_إحصاءات": "pytest_mpl.summary.html.Results.statistics",
    "بيتيست_مبل_سوماري_هتمل_ريسولتس_هاش_كومباريسون": "pytest_mpl.summary.html.Results.hash_comparison",
    "بيتيست_مبل_سوماري_هتمل_ريسولتس_يماج_كومباريسون": "pytest_mpl.summary.html.Results.image_comparison",
    "بيتيست_مبل_سوماري_هتمل_ستاتوس_كلاس": "pytest_mpl.summary.html.status_class",
    "بيتيست_مبل_سوماري_هتمل_نتيجة": "pytest_mpl.summary.html.Result",
    "بيتيست_مبل_سوماري_هتمل_نتيجة_رمس_نص": "pytest_mpl.summary.html.Result.rms_str",
    "بيتيست_مبل_سوماري_هتمل_نتيجة_ينديكسيس": "pytest_mpl.summary.html.Result.indexes",
    "بيتيست_مبل_سوماري_هتمل_هاش_ستاتوس_مسج": "pytest_mpl.summary.html.hash_status_msg",
    "بيتيست_مبل_سوماري_هتمل_يماج_ستاتوس_مسج": "pytest_mpl.summary.html.image_status_msg",
}

PYTEST_MPL_CONSTS = {
    "بيتيست_مبل_بلوجين_SHAPE_ميسماتش_ERROR": "pytest_mpl.plugin.SHAPE_MISMATCH_ERROR",
    "بيتيست_مبل_بلوجين_افتراضي_STYLE": "pytest_mpl.plugin.DEFAULT_STYLE",
    "بيتيست_مبل_بلوجين_افتراضي_باكيند": "pytest_mpl.plugin.DEFAULT_BACKEND",
    "بيتيست_مبل_بلوجين_افتراضي_توليرانك": "pytest_mpl.plugin.DEFAULT_TOLERANCE",
    "بيتيست_مبل_بلوجين_بيتيست_LT_7": "pytest_mpl.plugin.PYTEST_LT_7",
}

IMPORT_MODULES = ['pytest_mpl', 'pytest_mpl.plugin', 'pytest_mpl.summary.html']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_mpl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MPL_HELP = [
    "# pytest_mpl - مكتبة pytest_mpl للغة APL",
]

_PYTEST_MPL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_mpl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MPL_CONSTS:
        return PYTEST_MPL_CONSTS[word]
    if word in PYTEST_MPL_FUNCS:
        return PYTEST_MPL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MPL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MPL_TOKEN.sub(_pytest_mpl_replace, text)
