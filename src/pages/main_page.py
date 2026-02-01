import allure
from config import Config
from src.base_page import BasePage


class MainPageLocators:
    TITLE = "h1[class='heading']"
    FORK_ME_LINK = "img[alt*='Fork me on GitHub']"
    LINKS = "div[id='content'] ul li"
    FORM_AUTHENTICATION_LINK = "a[href*='/login']"


class MainPage:

    def __init__(self, base_page: BasePage):
        self.base_page = base_page


    def open(self):
        self.base_page.open(url=self.base_page.base_url)

    @allure.step("Verify that the main page title is displayed")
    def should_have_title(self):
        self.base_page.element_is_attached(selector=MainPageLocators.TITLE)

    @allure.step("Verify that the GitHub fork link is displayed on the main page")
    def should_have_fork_me_link(self):
        self.base_page.element_is_attached(selector=MainPageLocators.FORK_ME_LINK)

    @allure.step("Verify number of links on the main page")
    def should_have_links_count(self, expected_value):
        self.base_page.should_have_count(selector=MainPageLocators.LINKS, expected=expected_value)

    @allure.step("Navigate from main page to login page")
    def navigate_to_login_page(self):
        self.base_page.click(selector=MainPageLocators.FORM_AUTHENTICATION_LINK)