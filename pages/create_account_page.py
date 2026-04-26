import allure
from urls import SIGNIN_PAGE_URL
from pages.base_page import BasePage
from locators.create_account_page_locators import *


class CreateAccountPage(BasePage):


    @allure.step('Переходим на страницу авторизации')
    def go_to_signin(self):
        self.click(BTN_SIGNIN)
        self.url_to_be(SIGNIN_PAGE_URL)

    @allure.step('Создаем аккаунт')
    def create_account(self, first_name: str, last_name: str, username: str, email: str, password: str):
        self.find_element(INPUT_FIRST_NAME).send_keys(first_name)
        self.find_element(INPUT_LAST_NAME).send_keys(last_name)
        self.find_element(INPUT_USER_NAME).send_keys(username)
        self.find_element(INPUT_EMAIL).send_keys(email)
        self.find_element(INPUT_PASSWORD).send_keys(password)
        self.click(BTN_CREATE)
