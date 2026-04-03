from pages.login_page import LoginePage
from utils.config import USERNAME, PASSWORD

def test_login(page):
    login = LoginePage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()
