# Taxo v10.27-r3 — multilingual UI, installer and documentation

> Candidate localization release for Issue #769. Stable/Latest remains **v10.27-r1** until explicit owner acceptance.

## Application interface
Taxo now provides a display-localized interface in:
- Українська;
- English;
- Deutsch;
- Español;
- Français;
- 한국어;
- 日本語;
- 简体中文.

A visible language selector is added to the application menu. The selected locale is stored and applied after Taxo restart.

## Data safety
Ukrainian remains the canonical language of persisted business values. Localization does not migrate SQLite values, plan/fact data, workspace files or official Ukrainian output forms.

Persisted choices shown in translated Combobox widgets use display↔canonical mapping: translated text is shown to the user while the original canonical value is returned for persistence and business rules.

## Installer
Windows and Windows 7 installer language selection now supports the same eight project languages. Custom desktop-icon and launch captions use language-aware Inno Setup messages instead of hard-coded Ukrainian text.

## Documentation
Current user/admin/system documentation is available in all project languages. Seven non-UA language trees mirror the current documentation set with 14 files each (98 localized current-doc files in total), including Simplified Chinese.

Historical WORKLOG, old release notes and audits remain canonical history and are not retro-translated.

## Regression
The candidate adds guards for:
- 8 locale registry;
- core navigation translations;
- canonical persisted values;
- Combobox display↔canonical mapping;
- START localization modules;
- installer language declarations;
- complete multilingual documentation trees;
- UTF-8 CJK content;
- isolated Tk runtime localization smoke.

## Unchanged
- Stable/Latest marker;
- database schema;
- plan/fact business rules;
- user workspace format;
- document-storage ownership;
- TCC and registry business rules;
- official Ukrainian forms.

Manual owner acceptance is required before any Stable promotion.
