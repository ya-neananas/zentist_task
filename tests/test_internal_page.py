import allure
import pytest
from src.credentials import VALID_USERNAME, VALID_PASSWORD


@allure.title('Internal page test')
@pytest.mark.positive
def test_internal_page(login_page, internal_page):
    login_page.open()
    login_page.submit_login_form(username=VALID_USERNAME, password=VALID_PASSWORD)

    internal_page.should_be_opened()
    internal_page.should_have_title()
    internal_page.should_have_content()
    internal_page.should_have_logout_button()
    internal_page.logout()

    login_page.should_be_opened()
