"""Dashboard: the module launch pad."""
import pytest

EXPECTED_MODULES = [
    "Registration", "Programs", "Clinical", "Bed Management",
    "Admin", "Reports", "Operation Theatre", "Orders",
]


@pytest.mark.live
def test_dashboard_lists_the_expected_modules(dashboard):
    names = dashboard.module_names()
    missing = [module for module in EXPECTED_MODULES if module not in names]
    assert not missing, f"missing modules: {missing}; found: {names}"


@pytest.mark.live
def test_every_module_tile_points_at_a_module_url(dashboard):
    hrefs = dashboard.module_hrefs()
    assert len(hrefs) >= 10
    for name, href in hrefs.items():
        assert href and href.startswith("http"), f"{name} has no destination"


@pytest.mark.live
def test_registration_module_opens_from_its_tile(dashboard):
    dashboard.open_module("Registration")
    dashboard.settle(5)
    assert "registration" in dashboard.driver.current_url
    assert dashboard.has_text("Create New", timeout=20)
