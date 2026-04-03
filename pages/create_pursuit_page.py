from playwright.sync_api import expect
class CreatePursuitPage:

    def __init__(self, page):
        self.page = page

    def navigateToCreate(self):
        self.page.wait_for_timeout(5000)
        self.page.locator("button[aria-label='Expand menu']").click()
        sidebar = self.page.locator("aside")
        expect(sidebar.get_by_text("Create Pursuit", exact=True)).to_be_visible()
        sidebar.get_by_text("Create Pursuit", exact=True).click()
        expect(self.page.get_by_text("Pursuit Details")).to_be_visible()

    def validateErrors(self):
        self.page.locator("button[class='ant-btn css-468pzu ant-btn-default ant-btn-color-default ant-btn-variant-outlined sc-jXbUNf gCwJNL']").click()
        self.page.wait_for_timeout(5000)
        validations = [("Client", "Client name is required"),
                       ("Pursuit Name", "Pursuit name is required"),
                       ("Proposal Type", "Proposal type is required"),
                       ("Type of Project", "Project type is required"),
                       ("Country", "Country is required"),
                       ("Industry", "Industry is required"),
                       ("Sector", "Sector is required")]
        
        for label, error in validations:
            expect(self.page.get_by_label(label)).to_be_visible
            expect(self.page.get_by_text(error)).to_be_visible
