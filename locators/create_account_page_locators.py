from selenium.webdriver.common.by import By


TITLE = {
    'locator': [By.XPATH, '//h1[contains(@class, "styles_title")]'],
    'name': 'Заголовок Регистрация'
}
BTN_SIGNIN = {
    'locator': [By.XPATH, '//a[text()="Войти"]'],
    'name': 'Кнопка Войти'
}
INPUT_FIRST_NAME = {
    'locator': [By.XPATH, '//input[@name="first_name"]'],
    'name': 'Поле ввода имени'
}
INPUT_LAST_NAME = {
    'locator': [By.XPATH, '//input[@name="last_name"]'],
    'name': 'Поле ввода фамилии'
}
INPUT_USER_NAME = {
    'locator': [By.XPATH, '//input[@name="username"]'],
    'name': 'Поле ввода имени пользователя'
}
INPUT_EMAIL = {
    'locator': [By.XPATH, '//input[@name="email"]'],
    'name': 'Поле ввода email'
}
INPUT_PASSWORD = {
    'locator': [By.XPATH, '//input[@name="password"]'],
    'name': 'Поле ввода пароля'
}
BTN_CREATE = {
    'locator': [By.XPATH, '//button[text()="Создать аккаунт"]'],
    'name': 'Кнопка Создать аккаунт'
}
