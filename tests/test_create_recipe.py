import random

import allure

from helpers import generate_recipe_ingredients, generate_random_string
from locators.recipes_page_locators import *
from pages.recipe_page import RecipePage


class TestRecipe:

    @allure.title('Создание нового рецепта')
    def test_create_recipe(self, authorization_page, new_user):
        ingredients = generate_recipe_ingredients()
        username, password = new_user

        with allure.step("Авторизоваться и открыть форму создания рецепта"):
            authorization_page.sign_in_account(username, password)
            recipe_page = RecipePage(authorization_page.driver)
            recipe_page.click(CREATE_RECIPE_TAB)

        with allure.step("Заполнить форму создания рецепта"):
            recipe_page.fill_in_recipe_form(
                recipe_name=(name := generate_random_string(5)),
                ingredients=ingredients,
                cooking_time=random.randint(0, 300),
                description=generate_random_string(100)
            )

        with allure.step("Сохранить рецепт и проверить отображение его названия"):
            recipe_page.click(SAVE_RECIPE_BTN)
            recipe_page.check_recipe_created(name)
