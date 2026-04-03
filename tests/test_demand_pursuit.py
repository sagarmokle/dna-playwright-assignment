from pages.login_page import LoginePage
from pages.demand_pursuit_page import DemandPursuitPage
from utils.config import USERNAME, PASSWORD, CNAME

def test_demand_pursuite(page):
    login = LoginePage(page)
    login.navigate()
    login.login(USERNAME, PASSWORD)
    login.is_logged_in()

    demand = DemandPursuitPage(page)
    demand.updateStatus(CNAME)