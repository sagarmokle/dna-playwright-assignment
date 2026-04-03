from utils.config import BASE_URL
from playwright.sync_api import expect

class LoginePage:
    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(BASE_URL)

    def login(self, username, password):
        self.page.click("button[type='button']")
        self.page.locator("#signInFormUsername:visible").fill(username)
        self.page.locator("#signInFormPassword:visible").fill(password)
        self.page.click("input[type='Submit']:visible")
        self.page.wait_for_timeout(15000)
        cookie_close = self.page.locator(".onetrust-close-btn-handler:visible")
        if cookie_close.is_visible():
            cookie_close.click()



    def is_logged_in(self):
        expect(self.page.get_by_text("Demand Pursuits")).to_be_visible()