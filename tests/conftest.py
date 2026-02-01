import os
import pytest
from playwright.sync_api import sync_playwright

from config import Config
from src.base_page import BasePage
from src.pages.main_page import MainPage
from src.pages.login_page import LoginPage
from src.pages.internal_page import InternalPage


def pytest_addoption(parser):
    parser.addoption(
        "--base-url",
        action="store",
        help="Base URL for tests",
    )

@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--base-url") or Config.BASE_URL


@pytest.fixture(scope='session')
def browser():
    with sync_playwright() as p:
        broweser = p.chromium.launch(headless=False)
        yield broweser
        broweser.close()

@pytest.fixture
def base_page(browser, base_url):
    context = browser.new_context(viewport={"width": 1920, "height":1080})
    page = context.new_page()
    yield BasePage(page, base_url)
    context.close()

@pytest.fixture
def main_page(base_page):
    return MainPage(base_page)

@pytest.fixture
def login_page(base_page):
    return LoginPage(base_page)

@pytest.fixture
def internal_page(base_page):
    return InternalPage(base_page)