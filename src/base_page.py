import allure
from playwright.sync_api import Page, Locator, expect
from config import Config


class BasePage:

    def __init__(self, page: Page, base_url: str, wait_timeout: int = Config.BASIC_LOCATOR_WAIT_TIMEOUT):
        self.page: Page = page
        self.default_timeout = wait_timeout
        self.base_url = base_url


    @allure.step("Open URL: {url}")
    def open(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")


    @allure.step("Get locator by selector: {selector}")
    def locator(self, selector: str) -> Locator:
        loc = self.page.locator(selector)
        loc.wait_for(timeout=self.default_timeout, state="attached")
        return loc


    @allure.step("Click element: {selector}")
    def click(self, selector: str):
        self.locator(selector).click()


    @allure.step("Fill {selector} with text: {text}")
    def fill(self, selector: str, text: str) -> None:
        self.locator(selector).fill(text)


    @allure.step("Verify element count for {selector} equals {expected}")
    def should_have_count(self, selector: str, expected: int) -> None:
        locator = self.page.locator(selector)
        expect(locator).to_have_count(expected)


    @allure.step("Verify current URL equals {url}")
    def should_have_url(self, url: str):
        expect(self.page).to_have_url(url)


    @allure.step("Verify element {selector} is present on the page")
    def element_is_attached(self, selector: str):
        try:
            el = self.locator(selector)
            expect(el).to_be_attached(timeout=self.default_timeout)
        except AssertionError:
            raise AssertionError(f"No element {selector} on the page")
        

    @allure.step("Verify element {selector} contains text {text}")
    def element_contains_text(self, selector: str, text: str):
        try:
            el = self.locator(selector)
            expect(el).to_contain_text(text)
        except AssertionError:
            raise AssertionError(f"Element {selector} does't contains {text}")