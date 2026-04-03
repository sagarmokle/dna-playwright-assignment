from playwright.sync_api import expect
class DemandPursuitPage:

    def __init__(self, page):
        self.page = page

    def updateStatus(self, cName):
        self.page.locator("button[class='ant-btn css-468pzu ant-btn-default ant-btn-color-default ant-btn-variant-outlined ant-btn-icon-only sc-fPXMVh jAveom pursuit-icon-button pursuit-search-button']").click()
        self.page.locator("input[placeholder='Search Client, Pursuit, JupiterID']").fill(cName)
        self.page.wait_for_timeout(5000)
        row = self.page.locator("tr.ant-table-row", has_text=f"{cName}")
        expect(row).to_be_visible()
        row.click()
        self.page.wait_for_timeout(5000)
        edit_btn = self.page.get_by_role("button", name="Edit team details")
        expect(edit_btn).to_be_visible()
        edit_btn.click()
        modal = self.page.locator(".ant-modal-content:visible")
        expect(modal.get_by_text("Change Pursuit Status")).to_be_visible
        modal.locator(".ant-select-selector:visible").click()
        self.page.get_by_text("Defer Pursuit", exact=True).click()