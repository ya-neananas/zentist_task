import allure
from config import Config
from src.base_page import BasePage


class InternalPageLocators:
    TITLE = "div[id='content'] h2"
    CONTENT = "div#content"
    LOGOUT_BUTTON = "a[href*='/logout']"
    

class InternalPage:

    PATH = "/secure"

    def __init__(self, base_page: BasePage):
        self.base_page = base_page

    def open(self):
        self.base_page.open(url=f"{self.base_page.base_url}{self.PATH}")

    @allure.step('Log out from the secure page')
    def logout(self):
        self.base_page.click(selector=InternalPageLocators.LOGOUT_BUTTON)

    @allure.step("Verify that the secure page is opened")
    def should_be_opened(self):
        self.base_page.should_have_url(url=f"{self.base_page.base_url}{self.PATH}")

    @allure.step("Verify that secure page content is displayed")
    def should_have_content(self):
        self.base_page.element_is_attached(selector=InternalPageLocators.CONTENT)

    @allure.step("Verify that secure page title is displayed")
    def should_have_title(self):
        self.base_page.element_is_attached(selector=InternalPageLocators.TITLE)

    @allure.step("Verify that logout link is displayed on secure page")
    def should_have_logout_button(self):
        self.base_page.element_is_attached(selector=InternalPageLocators.LOGOUT_BUTTON)

    

    