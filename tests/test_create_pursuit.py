from pages.login_page import LoginePage
from utils.config import USERNAME, PASSWORD
from pages.create_pursuit_page import CreatePursuitPage

def test_create_pursuit(page):
    login = LoginePage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()

    create = CreatePursuitPage(page)
    create.navigateToCreate()
    create.validateErrors()