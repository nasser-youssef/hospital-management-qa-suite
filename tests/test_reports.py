"""Reports: definitions and their run controls."""
import pytest

from pages.reports_page import ReportsPage


@pytest.mark.live
def test_reports_module_lists_runnable_reports(logged_in_driver, base_url):
    page = ReportsPage(logged_in_driver).load(base_url)
    assert page.run_button_count() >= 1
    assert page.has_text("Visit Report", timeout=20)


@pytest.mark.live
def test_report_output_formats_include_csv_and_pdf(logged_in_driver, base_url):
    page = ReportsPage(logged_in_driver).load(base_url)
    formats = page.format_options()
    assert "CSV" in formats
    assert "PDF" in formats
