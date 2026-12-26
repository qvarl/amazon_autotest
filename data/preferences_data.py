import random

LANGUAGES = [
    "español - ES",
    "中文 (简体) - ZH",
    "中文 (繁體) - ZH",
    "العربية - AR",
]

CURRENCIES = [
    "CLP",
    "EUR",
    "AED",
    "JPY",
]

def get_random_language() -> str:
    return random.choice(LANGUAGES)

def get_random_currency() -> str:
    return random.choice(CURRENCIES)
