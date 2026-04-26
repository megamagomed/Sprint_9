from selenium.webdriver.common.by import By

BTN_CREATE_ACCOUNT = {
    'locator': [By.XPATH, '//a[text()="Создать аккаунт"]'],
    'name': 'Кнопка Создать аккаунт'
}
SIGNIN_TITLE = {
    'locator': [By.XPATH, '//h1[contains(@class, "styles_title")]'],
    'name': 'Заголовок Войти на сайт'
}
EMAIL_INPUT = {
    'locator': [By.XPATH, '//input[@name="email"]'],
    'name': 'Поле ввода email'
}
PASSWORD_INPUT = {
    'locator': [By.XPATH, '//input[@name="password"]'],
    'name': 'Поле ввода пароля'
}
SIGNIN_BUTTON = {
    'locator': [By.XPATH, '//button[text()="Войти"]'],
    'name': 'Кнопка Войти'
}