import allure

from urls import RECIPES_PAGE_URL
from pages.authorisation_page import AuthorisationPage
from pages.recipe_page import RecipePage
from locators.create_account_page_locators import BTN_SIGNIN
from locators.recipes_page_locators import BTN_SIGNOUT


class TestSignIn:

    @allure.title('Авторизация существующего пользователя')
    def test_signin_existing_user(self, new_user, main_page):
        username, password = new_user

        with allure.step("Перейти со стартовой страницы на форму авторизации"):
            main_page.click(BTN_SIGNIN)

        with allure.step("Заполнить форму авторизации и отправить ее"):
            authorization_page = AuthorisationPage(main_page.driver)
            authorization_page.sign_in_account(username, password)

        with allure.step("Проверить переход на страницу рецептов и отображение кнопки выхода"):
            recipe_page = RecipePage(main_page.driver)
            recipe_page.url_to_be(RECIPES_PAGE_URL)
            assert recipe_page.find_element(BTN_SIGNOUT).text == 'Выход'
