Last updated: 2026-12-05

# مكتبة python_lsp_ruff للغة APL

مكتبة pylsp_ruff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylsp_ruff`.

## التثبيت

```
عمار مكتبة تحميل python_lsp_ruff
```

أو من داخل مشروعك:

```apl
استورد pylsp_ruff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylsp_ruff`، فلازم تكون متسطبة:

```
pip install python-lsp-ruff
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 28، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلسب_روف_بلوجين_إنشاء_دياجنوستيك` | `pylsp_ruff.plugin.create_diagnostic` | دالة |
| `بيلسب_روف_بلوجين_إنشاء_ديسابل_كود_اكتيون` | `pylsp_ruff.plugin.create_disable_code_action` | دالة |
| `بيلسب_روف_بلوجين_إنشاء_فيكس_كل_كود_اكتيون` | `pylsp_ruff.plugin.create_fix_all_code_action` | دالة |
| `بيلسب_روف_بلوجين_إنشاء_فيكس_كود_اكتيون` | `pylsp_ruff.plugin.create_fix_code_action` | دالة |
| `بيلسب_روف_بلوجين_إنشاء_نص_يديتس` | `pylsp_ruff.plugin.create_text_edits` | دالة |
| `بيلسب_روف_بلوجين_إنشاء_ورجانيز_يمبورتس_كود_اكتيون` | `pylsp_ruff.plugin.create_organize_imports_code_action` | دالة |
| `بيلسب_روف_بلوجين_بويلد_تشيك_ارجومينتس` | `pylsp_ruff.plugin.build_check_arguments` | دالة |
| `بيلسب_روف_بلوجين_بويلد_فورمات_ارجومينتس` | `pylsp_ruff.plugin.build_format_arguments` | دالة |
| `بيلسب_روف_بلوجين_بيلسب_سيتينجس` | `pylsp_ruff.plugin.pylsp_settings` | دالة |
| `بيلسب_روف_بلوجين_بيلسب_فورمات_دوكومينت` | `pylsp_ruff.plugin.pylsp_format_document` | دالة |
| `بيلسب_روف_بلوجين_بيلسب_كود_اكتيونس` | `pylsp_ruff.plugin.pylsp_code_actions` | دالة |
| `بيلسب_روف_بلوجين_بيلسب_لينت` | `pylsp_ruff.plugin.pylsp_lint` | دالة |
| `بيلسب_روف_بلوجين_حمّل_سيتينجس` | `pylsp_ruff.plugin.load_settings` | دالة |
| `بيلسب_روف_بلوجين_سوبكوماند` | `pylsp_ruff.plugin.Subcommand` | دالة |
| `بيلسب_روف_بلوجين_سوبكوماند_بويلد_ارجس` | `pylsp_ruff.plugin.Subcommand.build_args` | دالة |
| `بيلسب_روف_بلوجين_شغّل_روف` | `pylsp_ruff.plugin.run_ruff` | دالة |
| `بيلسب_روف_بلوجين_شغّل_روف_تشيك` | `pylsp_ruff.plugin.run_ruff_check` | دالة |
| `بيلسب_روف_بلوجين_شغّل_روف_فورمات` | `pylsp_ruff.plugin.run_ruff_format` | دالة |
| `بيلسب_روف_بلوجين_شغّل_روف_فيكس` | `pylsp_ruff.plugin.run_ruff_fix` | دالة |
| `بيلسب_روف_روف_تشيك` | `pylsp_ruff.ruff.Check` | دالة |
| `بيلسب_روف_روف_فيكس` | `pylsp_ruff.ruff.Fix` | دالة |
| `بيلسب_روف_روف_لوكاتيون` | `pylsp_ruff.ruff.Location` | دالة |
| `بيلسب_روف_روف_يديت` | `pylsp_ruff.ruff.Edit` | دالة |
| `بيلسب_روف_سيتينجس_إلى_كاميل_كاس` | `pylsp_ruff.settings.to_camel_case` | دالة |
| `بيلسب_روف_سيتينجس_إلى_كاميل_كاس_ستروكتور` | `pylsp_ruff.settings.to_camel_case_structure` | دالة |
| `بيلسب_روف_سيتينجس_إلى_كاميل_كاس_ونستروكتور` | `pylsp_ruff.settings.to_camel_case_unstructure` | دالة |
| `بيلسب_روف_سيتينجس_بلوجين_سيتينجس` | `pylsp_ruff.settings.PluginSettings` | دالة |
| `بيلسب_روف_سيتينجس_جلب_كونفيرتير` | `pylsp_ruff.settings.get_converter` | دالة |
| `بيلسب_روف_بلوجين_PIPE` | `pylsp_ruff.plugin.PIPE` | ثابت |
| `بيلسب_روف_بلوجين_إنشاء_NO_نافذة` | `pylsp_ruff.plugin.CREATE_NO_WINDOW` | ثابت |
| `بيلسب_روف_بلوجين_دياجنوستيك_ساورك` | `pylsp_ruff.plugin.DIAGNOSTIC_SOURCE` | ثابت |
| `بيلسب_روف_بلوجين_سوبكوماند_CHECK` | `pylsp_ruff.plugin.Subcommand.CHECK` | ثابت |
| `بيلسب_روف_بلوجين_سوبكوماند_فورمات` | `pylsp_ruff.plugin.Subcommand.FORMAT` | ثابت |
