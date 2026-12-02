# Локаторы сценария входа — IlCarro

Сайт: https://icarro-v1.netlify.app/search?page=0&size=10

| Шаг | Элемент | Стратегия | Значение локатора |
|---|---|---|---|
| 1 | Ссылка «Log in» в шапке | CSS_SELECTOR | `a[href='/login']` |
| 2 | Поле Email | CSS_SELECTOR | `input[name='username']` |
| 2 | Поле Email (альтернатива) | NAME | `username` |
| 3 | Поле Password | CSS_SELECTOR | `input[name='password']` |
| 3 | Поле Password (альтернатива) | NAME | `password` |
| 4 | Кнопка «Y’alla!» | XPATH | `//button[normalize-space()='Y’alla!']` |
| 5 | Заголовок окна «You are logged in success» | TAG_NAME | `h3` |
| 6 | Кнопка «OK» в окне успеха | XPATH | `//button[normalize-space()='OK' or normalize-space()='Ok']` |
| 7 | Кнопка выхода «Sign out» / «Log out» | XPATH | `//*[self::a or self::button][normalize-space()='Sign out' or normalize-space()='Log out' or normalize-space()='Logout']` |

Сценарий: главная страница → «Log in» → ввести email → ввести пароль → «Y’alla!» → окно «You are logged in success» → «OK» → в шапке видна кнопка выхода.
