# IlCarro — автотесты (Selenium + pytest, Page Object Model)

Позитивный тест входа на сайт [IlCarro](https://icarro-v1.netlify.app/search?page=0&size=10).

## Структура
```
pages/login_page.py  — LoginPage: локаторы и шаги входа (по образцу QA89_Phonebook)
tests/test_login.py  — позитивный тест: окно успеха и кнопка Log out
conftest.py          — фикстуры driver (сразу открывает сайт) и credentials
LOCATORS.md          — список локаторов сценария входа
```

## Запуск в PyCharm
1. `git clone` репозитория и открыть папку в PyCharm.
2. Создать виртуальное окружение и выполнить `pip install -r requirements.txt`.
3. Скопировать `.env.example` в `.env` и вписать email и пароль своего аккаунта IlCarro
   (файл `.env` не попадает в Git).
4. Запустить `pytest` или нажать ▶ рядом с `test_login_success`.
