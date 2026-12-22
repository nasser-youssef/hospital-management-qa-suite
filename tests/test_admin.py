"""Administration: the support tools behind the admin dashboard."""
import pytest

from pages.admin_page import AdminPage


@pytest.mark.live
def test_admin_dashboard_shows_its_tools(logged_in_driver, base_url):
    page = AdminPage(logged_in_driver).load(base_url)
    tools = page.tools()
    assert len(tools) >= 4, f"only found {tools}"
