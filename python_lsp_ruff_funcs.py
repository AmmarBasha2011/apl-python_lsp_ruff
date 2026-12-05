"""مولّد تلقائياً — مكتبة python_lsp_ruff لـ APL.

مكتبة pylsp_ruff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylsp_ruff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_LSP_RUFF_FUNCS = {
    "بيلسب_روف_بلوجين_إنشاء_دياجنوستيك": "pylsp_ruff.plugin.create_diagnostic",
    "بيلسب_روف_بلوجين_إنشاء_ديسابل_كود_اكتيون": "pylsp_ruff.plugin.create_disable_code_action",
    "بيلسب_روف_بلوجين_إنشاء_فيكس_كل_كود_اكتيون": "pylsp_ruff.plugin.create_fix_all_code_action",
    "بيلسب_روف_بلوجين_إنشاء_فيكس_كود_اكتيون": "pylsp_ruff.plugin.create_fix_code_action",
    "بيلسب_روف_بلوجين_إنشاء_نص_يديتس": "pylsp_ruff.plugin.create_text_edits",
    "بيلسب_روف_بلوجين_إنشاء_ورجانيز_يمبورتس_كود_اكتيون": "pylsp_ruff.plugin.create_organize_imports_code_action",
    "بيلسب_روف_بلوجين_بويلد_تشيك_ارجومينتس": "pylsp_ruff.plugin.build_check_arguments",
    "بيلسب_روف_بلوجين_بويلد_فورمات_ارجومينتس": "pylsp_ruff.plugin.build_format_arguments",
    "بيلسب_روف_بلوجين_بيلسب_سيتينجس": "pylsp_ruff.plugin.pylsp_settings",
    "بيلسب_روف_بلوجين_بيلسب_فورمات_دوكومينت": "pylsp_ruff.plugin.pylsp_format_document",
    "بيلسب_روف_بلوجين_بيلسب_كود_اكتيونس": "pylsp_ruff.plugin.pylsp_code_actions",
    "بيلسب_روف_بلوجين_بيلسب_لينت": "pylsp_ruff.plugin.pylsp_lint",
    "بيلسب_روف_بلوجين_حمّل_سيتينجس": "pylsp_ruff.plugin.load_settings",
    "بيلسب_روف_بلوجين_سوبكوماند": "pylsp_ruff.plugin.Subcommand",
    "بيلسب_روف_بلوجين_سوبكوماند_بويلد_ارجس": "pylsp_ruff.plugin.Subcommand.build_args",
    "بيلسب_روف_بلوجين_شغّل_روف": "pylsp_ruff.plugin.run_ruff",
    "بيلسب_روف_بلوجين_شغّل_روف_تشيك": "pylsp_ruff.plugin.run_ruff_check",
    "بيلسب_روف_بلوجين_شغّل_روف_فورمات": "pylsp_ruff.plugin.run_ruff_format",
    "بيلسب_روف_بلوجين_شغّل_روف_فيكس": "pylsp_ruff.plugin.run_ruff_fix",
    "بيلسب_روف_روف_تشيك": "pylsp_ruff.ruff.Check",
    "بيلسب_روف_روف_فيكس": "pylsp_ruff.ruff.Fix",
    "بيلسب_روف_روف_لوكاتيون": "pylsp_ruff.ruff.Location",
    "بيلسب_روف_روف_يديت": "pylsp_ruff.ruff.Edit",
    "بيلسب_روف_سيتينجس_إلى_كاميل_كاس": "pylsp_ruff.settings.to_camel_case",
    "بيلسب_روف_سيتينجس_إلى_كاميل_كاس_ستروكتور": "pylsp_ruff.settings.to_camel_case_structure",
    "بيلسب_روف_سيتينجس_إلى_كاميل_كاس_ونستروكتور": "pylsp_ruff.settings.to_camel_case_unstructure",
    "بيلسب_روف_سيتينجس_بلوجين_سيتينجس": "pylsp_ruff.settings.PluginSettings",
    "بيلسب_روف_سيتينجس_جلب_كونفيرتير": "pylsp_ruff.settings.get_converter",
}

PYTHON_LSP_RUFF_CONSTS = {
    "بيلسب_روف_بلوجين_PIPE": "pylsp_ruff.plugin.PIPE",
    "بيلسب_روف_بلوجين_إنشاء_NO_نافذة": "pylsp_ruff.plugin.CREATE_NO_WINDOW",
    "بيلسب_روف_بلوجين_دياجنوستيك_ساورك": "pylsp_ruff.plugin.DIAGNOSTIC_SOURCE",
    "بيلسب_روف_بلوجين_سوبكوماند_CHECK": "pylsp_ruff.plugin.Subcommand.CHECK",
    "بيلسب_روف_بلوجين_سوبكوماند_فورمات": "pylsp_ruff.plugin.Subcommand.FORMAT",
}

IMPORT_MODULES = ['pylsp_ruff', 'pylsp_ruff.plugin', 'pylsp_ruff.ruff', 'pylsp_ruff.settings']
IMPORT_CHECK = r"(?<![\w.])(?:pylsp_ruff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_LSP_RUFF_HELP = [
    "# python_lsp_ruff - مكتبة pylsp_ruff للغة APL",
]

_PYTHON_LSP_RUFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_lsp_ruff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_LSP_RUFF_CONSTS:
        return PYTHON_LSP_RUFF_CONSTS[word]
    if word in PYTHON_LSP_RUFF_FUNCS:
        return PYTHON_LSP_RUFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_LSP_RUFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_LSP_RUFF_TOKEN.sub(_python_lsp_ruff_replace, text)
