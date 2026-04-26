from selenium.webdriver.common.by import By


CREATE_RECIPE_TAB = {
    'locator': [By.XPATH, '//a[text()="Создать рецепт"]'],
    'name': 'Вкладка "Создать рецепт"'
}

BTN_SIGNOUT = {
    'locator': [By.XPATH, '//a[text()="Выход"]'],
    'name': 'Кнопка "Выйти"'
}

RECIPE_NAME = {
    'locator': [By.XPATH, '//div[text()="Название рецепта"]/../input'],
    'name': 'Название рецепта'
}

INGREDIENTS_INPUT = {
    'locator': [By.XPATH, '//input[contains(@class, "ingredientsInput")]'],
    'name': 'Поле ввода ингредиентов'
}

INGREDIENTS_LIST = {
    'locator': [By.XPATH, '//div[contains(@class, "ingredientsInputs")]/div[contains(@class, "container")]'],
    'name': 'Список ингредиентов'
}

INGREDIENT_IN_DROPDOWN = {
    'locator': [By.XPATH, '//div[text()="{ingredient}"]'],
    'name': 'Поле ввода ингредиентов'
}

MASS_INPUT = {
    'locator': [By.XPATH, '//input[contains(@class, "ingredientsAmountValue")]'],
    'name': 'Поле ввода массы ингредиентов'
}

ADD_INGREDIENT_BTN = {
    'locator': [By.XPATH, '//div[text()="Добавить ингредиент"]'],
    'name': 'Кнопка добавить ингредиент'
}

COOKING_TIME = {
    'locator': [By.XPATH, '//div[text()="Время приготовления"]/../input'],
    'name': 'Время приготовления'
}

DESCRIPTION = {
    'locator': [By.XPATH, '//div[text()="Описание рецепта"]/../textarea'],
    'name': 'Описание рецепта'
}

INPUT_FILE = {
    'locator': [By.XPATH, '//input[@type="file"]'],
    'name': 'Поле добавления файла'
}

SAVE_RECIPE_BTN = {
    'locator': [By.XPATH, '//button[text()="Создать рецепт"]'],
    'name': 'Кнопка "Создать рецепт"'
}

RECIPE_TITLE = {
    'locator': [By.XPATH, '//h1[text()="{recipe_name}"]'],
    'name': 'Кнопка "Создать рецепт"'
}
