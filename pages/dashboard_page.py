from playwright.sync_api import expect
class DashboardPage:

    def __init__(self, page):
        self.page = page

    def validate_categories_count(self):
        categories = ["All", "New", "In Progress", "Cancelled", "Won", "Deferred"]
        for category in categories:
            expect (self.page.locator(".ant-card", has_text=category)).to_be_visible()
            card = self.page.locator(".ant-card", has_text=category)
            count_text = card.locator("span").nth(1).text_content()
            print(f"{category}:", count_text)

    def validate_pursuit_table(self):
        expect(self.page.get_by_text("List of all Pursuits")).to_be_visible()
        expect(self.page.locator("div[class='sc-jXbUNf jTAwTx pursuit-table-container pursuit-listing-table pursuit-table-container']")).to_be_visible()

    def validate_profile(self, username):
        cookie_close = self.page.locator(".onetrust-close-btn-handler:visible")
        if cookie_close.is_visible():
            cookie_close.click()

        profile_icon = self.page.locator(".user-profile-trigger-info")
        profile_icon.wait_for(state="visible")
        profile_icon.click()
        self.page.wait_for_timeout(5000)
        email = self.page.locator("p[class='user-profile-meta']").first
        actualEmail = email.text_content().strip()
        expectedEmail = f"{username}@deloitte.com"
        assert expectedEmail == actualEmail

    def applications_gridButton_check(self):
        self.page.locator("button[class='ant-dropdown-trigger icon-button']").nth(0).click()
        self.page.wait_for_timeout(1000)
        expect(self.page.get_by_text("Applications")).to_be_visible()

    def notifications_icon_check(self):
        self.page.locator("button[aria-label='Notifications']").click()
        self.page.wait_for_timeout(1000)
        expect(self.page.get_by_text("Notifications")).to_be_visible()

    def validate_left_panel(self):
        self.page.locator("button[aria-label='Expand menu']").click()
        sidebar = self.page.locator("aside")
        expect(sidebar.get_by_text("Collapse", exact=True)).to_be_visible()
        expect(sidebar.get_by_text("Demand Pursuits", exact=True)).to_be_visible()
        expect(sidebar.get_by_text("Create Pursuit", exact=True)).to_be_visible()
