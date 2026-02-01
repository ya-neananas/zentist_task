import allure
import pytest
from src.credentials import VALID_USERNAME, VALID_PASSWORD


@allure.title('Login page test')
@pytest.mark.negative
@pytest.mark.parametrize("username, password, expected_alert_text",
                         [
                             pytest.param(VALID_USERNAME, "", "password is invalid", id="invalid password"),
                             pytest.param(VALID_USERNAME, " ", "password is invalid", id="invalid password"),
                             pytest.param(VALID_USERNAME, "@#$%^?", "password is invalid", id="invalid password"),
                             pytest.param("", VALID_PASSWORD, "username is invalid", id="invalid username"),
                             pytest.param(" ", VALID_PASSWORD, "username is invalid", id="invalid username"),
                             pytest.param("@#$%^?", VALID_PASSWORD, "username is invalid", id="invalid username")
                         ]
                         )
def test_login_page(main_page, login_page, username, password, expected_alert_text):
    main_page.open()
    main_page.navigate_to_login_page()

    login_page.submit_login_form(username=username, password=password)
    login_page.should_have_alert_on_invalid_credentials(text=expected_alert_text)
