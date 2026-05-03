import os

import pytest
from selenium import webdriver
from selenium.webdriver import ChromeOptions

from helpers import generate_random_credentials
from pages.create_account_page import CreateAccountPage
from pages.authorisation_page import AuthorisationPage
from pages.base_page import BasePage
from urls import MAIN_PAGE_URL, SIGNIN_PAGE_URL, SIGNUP_PAGE_URL


@pytest.fixture
def browser():
    options = ChromeOptions()
    options.set_capability('acceptInsecureCerts', True)

    selenoid_url = os.environ.get('SELENOID_URL')
    if selenoid_url:
        driver = webdriver.Remote(command_executor=selenoid_url, options=options)
    else:
        driver = webdriver.Chrome(options=options)

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def main_page(browser):
    page = BasePage(browser)
    page.open_page(MAIN_PAGE_URL)
    page.url_to_be(SIGNIN_PAGE_URL)
    return page


@pytest.fixture
def authorization_page(browser):
    page = AuthorisationPage(browser)
    page.open_page(SIGNIN_PAGE_URL)
    page.url_to_be(SIGNIN_PAGE_URL)
    return page


@pytest.fixture
def new_user(browser):
    first_name, last_name, username, email, password = generate_random_credentials()

    page = CreateAccountPage(browser)
    page.open_page(SIGNUP_PAGE_URL)
    page.create_account(
        first_name=first_name,
        last_name=last_name,
        username=username,
        email=email,
        password=password
    )
    page.url_to_be(SIGNIN_PAGE_URL)

    yield username, password
