import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver

load_dotenv()


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(0)
    yield driver
    driver.quit()


@pytest.fixture
def credentials():
    email = os.getenv("ILCARRO_EMAIL")
    password = os.getenv("ILCARRO_PASSWORD")
    if not email or not password:
        pytest.skip("Задайте ILCARRO_EMAIL и ILCARRO_PASSWORD в файле .env")
    return email, password
