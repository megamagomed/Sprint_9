import random
import string

from faker import Faker


def generate_random_string(length: int) -> str:
    
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string


def generate_random_credentials():
    
    fake = Faker()
    first_name = fake.first_name()
    last_name = fake.last_name()
    username = generate_random_string(20)
    email = fake.email()
    password = generate_random_string(20)
    return first_name, last_name, username, email, password


def generate_recipe_ingredients() -> dict:
    
    result = {}
    ingredients = ["сосиски", "брокколи свежая", "хлеб", "сельдерей", "черешня"]
    ingredients_quantity = random.randint(1, len(ingredients))
    for _ in range(ingredients_quantity):
        result[random.choice(ingredients)] = str(random.randint(1, 500))
    return result



