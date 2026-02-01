import allure
import pytest


@allure.title('Main page test')
@pytest.mark.positive
def test_main_page(main_page):
    main_page.open()
    main_page.should_have_title()
    main_page.should_have_fork_me_link()
    main_page.should_have_links_count(44)
