"""Bed management: the admission board."""
import pytest

from pages.bed_management_page import BedManagementPage


@pytest.mark.live
def test_bed_board_shows_admission_columns(logged_in_driver, base_url):
    page = BedManagementPage(logged_in_driver).load(base_url)
    columns = page.board_columns()
    assert "To Admit" in columns
    assert "Admitted" in columns


@pytest.mark.live
def test_bed_board_has_a_patient_lookup(logged_in_driver, base_url):
    page = BedManagementPage(logged_in_driver).load(base_url)
    assert page.has_patient_lookup()
