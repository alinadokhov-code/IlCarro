# IlCarro — автотесты (Selenium + pytest, Page Object Model)

Позитивный тест входа на сайт [IlCarro](https://icarro-v1.netlify.app/search?page=0&size=10).

## Структура
```
pages/base_page.py   — BasePage: общие методы (open, click, type, find)
pages/login_page.py  — LoginPage: локаторы и шаги входа
tests/test_login.py  — позитивный тест: после входа видна кнопка Sign out
conftest.py          — фикстуры driver и credentials
LOCATORS.md          — список локаторов сценария входа
```

## Запуск в PyCharm
1. `git clone` репозитория и открыть папку в PyCharm.
2. Создать виртуальное окружение и выполнить `pip install -r requirements.txt`.
3. Скопировать `.env.example` в `.env` и вписать email и пароль своего аккаунта IlCarro
   (файл `.env` не попадает в Git).
4. Запустить `pytest` или нажать ▶ рядом с `test_login_positive`.
