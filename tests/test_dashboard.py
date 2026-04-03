from pages.login_page import LoginePage
from pages.dashboard_page import DashboardPage
from utils.config import USERNAME, PASSWORD

def test_dashboard_validation(page):
    login = LoginePage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()

    dashboard = DashboardPage(page)
    dashboard.validate_categories_count()
    dashboard.validate_pursuit_table()
    dashboard.validate_profile(USERNAME)
    dashboard.applications_gridButton_check()
    dashboard.notifications_icon_check()
    dashboard.validate_left_panel()
