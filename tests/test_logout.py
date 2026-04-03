from pages.login_page import LoginePage
from playwright.sync_api import expect
from utils.config import USERNAME, PASSWORD

def test_login(page):
    login = LoginePage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()
    page.click(".user-profile-container")
    page.wait_for_timeout(3000)
    page.click("a[href*='logout']")
    page.wait_for_timeout(3000)
    expect(page.get_by_text("Login to continue")).to_be_visible()