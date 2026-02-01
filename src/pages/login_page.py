import allure
from config import Config
from src.base_page import BasePage


class LoginPageLocators:
    USERNAME_INPUT = "input#username"
    PASSWORD_INPUT = "input#password"
    INVALID_CREDENTIALS_ALERT = "div#flash"
    LOGIN_BUTTON = "button[type='submit']"

class LoginPage:

    PATH = "/login"

    def __init__(self, base_page: BasePage):
        self.base_page = base_page

    def open(self):
        self.base_page.open(url=f"{self.base_page.base_url}{self.PATH}")

    @allure.step("Submit login form")
    def submit_login_form(self, username, password):
        self.base_page.fill(selector=LoginPageLocators.USERNAME_INPUT, text=username)
        self.base_page.fill(selector=LoginPageLocators.PASSWORD_INPUT, text=password)
        self.base_page.click(selector=LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Verify invalid credentials alert is displayed")
    def should_have_alert_on_invalid_credentials(self, text):
        alert = LoginPageLocators.INVALID_CREDENTIALS_ALERT
        self.base_page.element_contains_text(selector=alert, text=text)

    @allure.step("Verify that the login page is opened")
    def should_be_opened(self):
        self.base_page.should_have_url(url=f"{self.base_page.base_url}{self.PATH}")
    