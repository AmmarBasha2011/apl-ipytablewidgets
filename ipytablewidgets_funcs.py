"""مولّد تلقائياً — مكتبة ipytablewidgets لـ APL.

مكتبة ipytablewidgets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipytablewidgets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYTABLEWIDGETS_FUNCS = {
    "آي_بي_ويدجتس_بانداس_ادابتير_بانداس_ادابتير": "ipytablewidgets.pandas_adapter.PandasAdapter",
    "آي_بي_ويدجتس_بانداس_ادابتير_بانداس_ادابتير_إلى_اري": "ipytablewidgets.pandas_adapter.PandasAdapter.to_array",
    "آي_بي_ويدجتس_بانداس_ادابتير_بانداس_ادابتير_يكوالس": "ipytablewidgets.pandas_adapter.PandasAdapter.equals",
    "آي_بي_ويدجتس_بروجريسيفيس_ادابتير_بروجريسيفيس_ادابتير": "ipytablewidgets.progressivis_adapter.ProgressivisAdapter",
    "آي_بي_ويدجتس_بروجريسيفيس_ادابتير_بروجريسيفيس_ادابتير_إلى_اري": "ipytablewidgets.progressivis_adapter.ProgressivisAdapter.to_array",
    "آي_بي_ويدجتس_بروجريسيفيس_ادابتير_بروجريسيفيس_ادابتير_يكوالس": "ipytablewidgets.progressivis_adapter.ProgressivisAdapter.equals",
    "آي_بي_ويدجتس_تريتليتس_تابل_نوع": "ipytablewidgets.traitlets.TableType",
    "آي_بي_ويدجتس_تريتليتس_تابل_نوع_ضبط": "ipytablewidgets.traitlets.TableType.set",
    "آي_بي_ويدجتس_تريتليتس_تابل_نوع_فاليدات": "ipytablewidgets.traitlets.TableType.validate",
    "آي_بي_ويدجتس_جد_ستاتيك_اسيتس": "ipytablewidgets.find_static_assets",
    "آي_بي_ويدجتس_ساورك_ادابتير_ساورك_ادابتير": "ipytablewidgets.source_adapter.SourceAdapter",
    "آي_بي_ويدجتس_ساورك_ادابتير_ساورك_ادابتير_إلى_اري": "ipytablewidgets.source_adapter.SourceAdapter.to_array",
    "آي_بي_ويدجتس_ساورك_ادابتير_ساورك_ادابتير_تاوتش": "ipytablewidgets.source_adapter.SourceAdapter.touch",
    "آي_بي_ويدجتس_ساورك_ادابتير_ساورك_ادابتير_يكوالس": "ipytablewidgets.source_adapter.SourceAdapter.equals",
    "آي_بي_ويدجتس_سيرياليزيرس_اري_إلى_جسون": "ipytablewidgets.serializers.array_to_json",
    "آي_بي_ويدجتس_سيرياليزيرس_تابل_إلى_جسون": "ipytablewidgets.serializers.table_to_json",
    "آي_بي_ويدجتس_سيرياليزيرس_تابل_فروم_جسون": "ipytablewidgets.serializers.table_from_json",
    "آي_بي_ويدجتس_سيرياليزيرس_كول_إلى_جسون": "ipytablewidgets.serializers.col_to_json",
    "آي_بي_ويدجتس_كومبريسورس_LZ_4_كومبريسور": "ipytablewidgets.compressors.LZ4Compressor",
    "آي_بي_ويدجتس_كومبريسورس_LZ_4_كومبريسور_كومبريس": "ipytablewidgets.compressors.LZ4Compressor.compress",
    "آي_بي_ويدجتس_كومبريسورس_Z_ليب_كومبريسور": "ipytablewidgets.compressors.ZLibCompressor",
    "آي_بي_ويدجتس_كومبريسورس_Z_ليب_كومبريسور_كومبريس": "ipytablewidgets.compressors.ZLibCompressor.compress",
    "آي_بي_ويدجتس_كومبريسورس_أساس_كومبريسور": "ipytablewidgets.compressors.BaseCompressor",
    "آي_بي_ويدجتس_كومبريسورس_أساس_كومبريسور_كومبريس": "ipytablewidgets.compressors.BaseCompressor.compress",
    "آي_بي_ويدجتس_نومبي_ادابتير_نومبي_ادابتير": "ipytablewidgets.numpy_adapter.NumpyAdapter",
    "آي_بي_ويدجتس_نومبي_ادابتير_نومبي_ادابتير_إلى_اري": "ipytablewidgets.numpy_adapter.NumpyAdapter.to_array",
    "آي_بي_ويدجتس_نومبي_ادابتير_نومبي_ادابتير_يكوالس": "ipytablewidgets.numpy_adapter.NumpyAdapter.equals",
    "آي_بي_ويدجتس_ويدجيتس_تابل_ويدجيت": "ipytablewidgets.widgets.TableWidget",
    "آي_بي_ويدجتس_ويدجيتس_يتشو_تابل_ويدجيت": "ipytablewidgets.widgets.EchoTableWidget",
}

IPYTABLEWIDGETS_CONSTS = {
}

IMPORT_MODULES = ['ipytablewidgets', 'ipytablewidgets.compressors', 'ipytablewidgets.numpy_adapter', 'ipytablewidgets.pandas_adapter', 'ipytablewidgets.progressivis_adapter', 'ipytablewidgets.serializers', 'ipytablewidgets.source_adapter', 'ipytablewidgets.traitlets', 'ipytablewidgets.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:ipytablewidgets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYTABLEWIDGETS_HELP = [
    "# ipytablewidgets - مكتبة ipytablewidgets للغة APL",
]

_IPYTABLEWIDGETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipytablewidgets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYTABLEWIDGETS_CONSTS:
        return IPYTABLEWIDGETS_CONSTS[word]
    if word in IPYTABLEWIDGETS_FUNCS:
        return IPYTABLEWIDGETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYTABLEWIDGETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYTABLEWIDGETS_TOKEN.sub(_ipytablewidgets_replace, text)
