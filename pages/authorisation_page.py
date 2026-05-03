import allure

from urls import RECIPES_PAGE_URL
from pages.base_page import BasePage
from locators.authorisation_page_locators import *


class AuthorisationPage(BasePage):


    @allure.step('Заполнить поля')
    def sign_in_account(self, email: str, password: str):
        self.find_element(EMAIL_INPUT).send_keys(email)
        self.find_element(PASSWORD_INPUT).send_keys(password)
        self.click(SIGNIN_BUTTON)
        self.url_to_be(RECIPES_PAGE_URL)
