from copy import deepcopy
from pathlib import Path

import allure

from config import ASSETS_DIR
from urls import CREATE_RECIPE_PAGE_URL
from locators.recipes_page_locators import *
from pages.base_page import BasePage


class RecipePage(BasePage):
    @allure.step('Заполнить все поля формы создания рецепта')
    def fill_in_recipe_form(
        self,
        recipe_name: str,
        ingredients: dict,
        cooking_time: int,
        description: str,
        image_preview: Path = ASSETS_DIR / "sample.jpg"
    ):
        self.url_to_be(CREATE_RECIPE_PAGE_URL)
        self.send_keys(RECIPE_NAME, recipe_name)
        for ingredient_name, ingredient_mass in ingredients.items():
            self.send_keys(INGREDIENTS_INPUT, ingredient_name)
            ingredient_locator = deepcopy(INGREDIENT_IN_DROPDOWN)
            ingredient_locator['locator'][1] = ingredient_locator['locator'][1].format(ingredient=ingredient_name)
            self.is_visible(INGREDIENTS_LIST)
            self.click(ingredient_locator)
            self.send_keys(MASS_INPUT, ingredient_mass)
            self.click(ADD_INGREDIENT_BTN)
        self.send_keys(COOKING_TIME, str(cooking_time))
        self.send_keys(DESCRIPTION, description)
        self.send_keys(INPUT_FILE, str(image_preview))

    @allure.step('Проверить, что рецепт создан')
    def check_recipe_created(self, recipe_name: str):
        recipe_title = deepcopy(RECIPE_TITLE)
        recipe_title['locator'][1] = recipe_title['locator'][1].format(recipe_name=recipe_name)
        assert self.is_visible(recipe_title)
