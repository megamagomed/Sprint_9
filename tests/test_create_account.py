import allure

from urls import SIGNIN_PAGE_URL
from locators.authorisation_page_locators import BTN_CREATE_ACCOUNT
from locators.create_account_page_locators import TITLE
from helpers import generate_random_credentials
from pages.create_account_page import CreateAccountPage
from pages.authorisation_page import AuthorisationPage


class TestCreateAccount:

    @allure.title('Создание нового аккаунта')
    def test_create_new_account(self, main_page):
        first_name, last_name, username, email, password = generate_random_credentials()

        with allure.step("Перейти со стартовой страницы на форму регистрации"):
            main_page.click(BTN_CREATE_ACCOUNT)

        with allure.step("Заполнить форму регистрации и создать аккаунт"):
            create_account_page = CreateAccountPage(main_page.driver)
            create_account_page.create_account(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                password=password
            )

        with allure.step("Проверить переход на страницу авторизации и отображение формы входа"):
            authorization_page = AuthorisationPage(main_page.driver)
            authorization_page.url_to_be(SIGNIN_PAGE_URL)
            assert authorization_page.find_element(TITLE).text == 'Войти на сайт'
