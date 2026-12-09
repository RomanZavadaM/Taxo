@echo off
setlocal
cd /d "%~dp0"

echo ==============================================
echo   Taxo 10.29-r5 - START
echo ==============================================
echo.

if not exist "requirements.txt" goto :package_incomplete
if not exist "taxo_app.py" goto :package_incomplete
if not exist "main.py" goto :package_incomplete
if not exist "src\taxo\application_context.py" goto :package_incomplete
if not exist "src\taxo\feature_layers.py" goto :package_incomplete
if not exist "src\taxo\waybill_date_navigation.py" goto :package_incomplete
if not exist "src\taxo\workspace.py" goto :package_incomplete
if not exist "src\taxo\database_runtime.py" goto :package_incomplete
if not exist "src\taxo\output_files.py" goto :package_incomplete
if not exist "src\taxo\order_pdf_workflow.py" goto :package_incomplete
if not exist "src\taxo\order_document_formats.py" goto :package_incomplete
if not exist "src\taxo\order_layout.py" goto :package_incomplete
if not exist "src\taxo\order_pdf_sections.py" goto :package_incomplete
if not exist "src\taxo\order_edit_actions.py" goto :package_incomplete
if not exist "src\taxo\pdf_engine.py" goto :package_incomplete
if not exist "src\taxo\vehicle_documents.py" goto :package_incomplete
if not exist "src\taxo\vehicle_documents_ui.py" goto :package_incomplete
if not exist "src\taxo\vehicle_documents_report_ui.py" goto :package_incomplete
if not exist "src\taxo\vehicle_document_report_filename.py" goto :package_incomplete
if not exist "src\taxo\vehicle_registry_ui.py" goto :package_incomplete
if not exist "src\taxo\vehicle_form_ui.py" goto :package_incomplete
if not exist "src\taxo\table_sorting.py" goto :package_incomplete
if not exist "src\taxo\personnel_p5_filename.py" goto :package_incomplete
if not exist "src\taxo\employee_registry_ui.py" goto :package_incomplete
if not exist "src\taxo\driver_registry_ui.py" goto :package_incomplete
if not exist "src\taxo\driver_form_ui.py" goto :package_incomplete
if not exist "src\taxo\vehicle_maintenance.py" goto :package_incomplete
if not exist "src\taxo\vehicle_maintenance_ui.py" goto :package_incomplete
if not exist "src\taxo\stoir_documents.py" goto :package_incomplete
if not exist "src\taxo\v1026_r8_stoir_documents.py" goto :package_incomplete
if not exist "src\taxo\v1026_r9_stoir_request_documents.py" goto :package_incomplete
if not exist "src\taxo\stoir_documents_ui.py" goto :package_incomplete
if not exist "src\taxo\stoir_request_documents.py" goto :package_incomplete
if not exist "src\taxo\waybill_odometer.py" goto :package_incomplete
if not exist "src\taxo\waybill_datetime.py" goto :package_incomplete
if not exist "src\taxo\attestation_period.py" goto :package_incomplete
if not exist "src\taxo\route_schedule.py" goto :package_incomplete
if not exist "src\taxo\duration_values.py" goto :package_incomplete
if not exist "src\taxo\worklog_segments.py" goto :package_incomplete
if not exist "src\taxo\datetime_intervals.py" goto :package_incomplete
if not exist "src\taxo\calendar_values.py" goto :package_incomplete
if not exist "src\taxo\monthly_shift_values.py" goto :package_incomplete
if not exist "src\taxo\personnel_values.py" goto :package_incomplete
if not exist "src\taxo\clock_durations.py" goto :package_incomplete
if not exist "src\taxo\report_export_values.py" goto :package_incomplete
if not exist "src\taxo\localization.py" goto :package_incomplete
if not exist "src\taxo\localization_catalogs.py" goto :package_incomplete
if not exist "src\taxo\localization_feature.py" goto :package_incomplete
if not exist "src\taxo\operations_orders_ui.py" goto :package_incomplete
if not exist "src\taxo\operations_settings_ui.py" goto :package_incomplete
if not exist "src\taxo\order_register_ui.py" goto :package_incomplete
if not exist "src\taxo\order_editor_persistence.py" goto :package_incomplete
if not exist "src\taxo\order_editor_assignments_ui.py" goto :package_incomplete
if not exist "src\taxo\order_type_catalog_ui.py" goto :package_incomplete
if not exist "src\taxo\safety_instructions_ui.py" goto :package_incomplete
if not exist "src\taxo\briefing_planner.py" goto :package_incomplete
if not exist "src\taxo\briefing_quarter_view.py" goto :package_incomplete
if not exist "src\taxo\briefing_prepared_output.py" goto :package_incomplete
if not exist "src\taxo\briefing_program_sources.py" goto :package_incomplete
if not exist "src\taxo\briefing_planning_ui.py" goto :package_incomplete
if not exist "src\taxo\briefing_event_ui.py" goto :package_incomplete
if not exist "src\taxo\safety_instruction_document_service.py" goto :package_incomplete
if not exist "src\taxo\paper_documents.py" goto :package_incomplete
if not exist "src\taxo\paper_documents_ui.py" goto :package_incomplete
if not exist "src\taxo\document_catalog.py" goto :package_incomplete
if not exist "src\taxo\document_catalog_ui.py" goto :package_incomplete
if not exist "src\taxo\document_copy_filename.py" goto :package_incomplete
if not exist "src\taxo\driver_internship_ui.py" goto :package_incomplete
if not exist "src\taxo\driver_internship_document_service.py" goto :package_incomplete
if not exist "src\taxo\safety_templates.py" goto :package_incomplete
if not exist "src\taxo\company_template_store.py" goto :package_incomplete
if not exist "src\taxo\company_template_editor_service.py" goto :package_incomplete
if not exist "src\taxo\company_template_draft.py" goto :package_incomplete
if not exist "src\taxo\company_template_facts.py" goto :package_incomplete
if not exist "src\taxo\company_template_fact_choices.py" goto :package_incomplete
if not exist "src\taxo\company_template_fact_defaults.py" goto :package_incomplete
if not exist "src\taxo\company_template_fact_codec.py" goto :package_incomplete
if not exist "src\taxo\company_template_fact_widgets.py" goto :package_incomplete
if not exist "src\taxo\company_template_draft_form_ui.py" goto :package_incomplete
if not exist "src\taxo\company_template_draft_preview_ui.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_codec.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_store.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_docx.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_registry.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_revision.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_pdf.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_pdf_images.py" goto :package_incomplete
if not exist "src\taxo\document_vault_store.py" goto :package_incomplete
if not exist "src\taxo\document_vault_paper_scans.py" goto :package_incomplete
if not exist "src\taxo\document_vault_paper_scans_ui.py" goto :package_incomplete
if not exist "src\taxo\document_vault_ui.py" goto :package_incomplete
if not exist "src\taxo\prepared_document_list_ui.py" goto :package_incomplete
if not exist "src\taxo\company_template_editor_ui.py" goto :package_incomplete
if not exist "src\taxo\company_template_list_ui.py" goto :package_incomplete
if not exist "src\taxo\template_library_ui.py" goto :package_incomplete
if not exist "src\taxo\entity_choices.py" goto :package_incomplete
if not exist "src\taxo\v10710_features.py" goto :package_incomplete
if not exist "src\taxo\v1081_features.py" goto :package_incomplete
if not exist "src\taxo\v1082_features.py" goto :package_incomplete
if not exist "src\taxo\v1083_features.py" goto :package_incomplete
if not exist "src\taxo\v1084_features.py" goto :package_incomplete
if not exist "src\taxo\v1085_features.py" goto :package_incomplete
if not exist "src\taxo\v1096_personnel_balance.py" goto :package_incomplete
if not exist "src\taxo\v1097_stoir_odometer.py" goto :package_incomplete
if not exist "src\taxo\v1098_orders_immutability.py" goto :package_incomplete
if not exist "src\taxo\v1099_schema_compatibility.py" goto :package_incomplete
if not exist "src\taxo\correspondence_registry.py" goto :package_incomplete
if not exist "src\taxo\correspondence_service.py" goto :package_incomplete
if not exist "src\taxo\correspondence_attachments.py" goto :package_incomplete
if not exist "src\taxo\correspondence_ui.py" goto :package_incomplete
if not exist "src\taxo\correspondence_cases.py" goto :package_incomplete
if not exist "src\taxo\correspondence_feature.py" goto :package_incomplete
if not exist "assets\attestation_visual_template.pdf" goto :package_incomplete

rem Keep START.bat ASCII-only while verifying the Ukrainian DOCX template.
py -3.13 -c "from pathlib import Path; import sys; sys.exit(0 if Path('assets/\u0411\u043b\u0430\u043d\u043a \u043f\u0456\u0434\u0442\u0432\u0435\u0440\u0434\u0436\u0435\u043d\u043d\u044f.docx').is_file() else 1)" >nul 2>&1
if errorlevel 1 goto :package_incomplete

set "PYTHONPATH=%CD%\src\taxo;%PYTHONPATH%"
py -3.13 -c "import sys" >nul 2>&1
if errorlevel 1 goto :python_missing

if /I "%TAXO_START_PREFLIGHT_ONLY%"=="1" (
    echo START preflight OK.
    exit /b 0
)

py -3.13 -m pip install -r "requirements.txt"
if errorlevel 1 goto :install_failed

echo.
echo Starting Taxo 10.29-r5...
py -3.13 "taxo_app.py"
if errorlevel 1 goto :app_failed
exit /b 0

:package_incomplete
echo ERROR: Taxo START package is incomplete in this folder.
echo.
echo Extract the ZIP completely before running START.bat.
echo Required layout: main.py, taxo_app.py, src\taxo\..., assets\..., requirements.txt.
pause
exit /b 2

:python_missing
echo ERROR: Python 3.13 with the py launcher was not found.
echo Install Python 3.13 x64 with the Python launcher and run START.bat again.
pause
exit /b 3

:install_failed
echo.
echo ERROR: Python package installation failed.
pause
exit /b 1

:app_failed
echo.
echo ERROR: Taxo stopped with an error.
pause
exit /b 1
