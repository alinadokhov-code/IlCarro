from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    BASE_URL = "https://icarro-v1.netlify.app/search?page=0&size=10"

    # Локаторы (см. LOCATORS.md)
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    YALLA_BUTTON = (By.XPATH, "//button[normalize-space()='Y’alla!']")
    SUCCESS_TITLE = (By.TAG_NAME, "h3")
    OK_BUTTON = (By.XPATH, "//button[normalize-space()='OK' or normalize-space()='Ok']")
    SIGN_OUT_BUTTON = (
        By.XPATH,
        "//*[self::a or self::button]"
        "[normalize-space()='Sign out' or normalize-space()='Log out' or normalize-space()='Logout']",
    )

    def open_home(self):
        self.open(self.BASE_URL)
        return self

    def click_login_link(self):
        self.click(self.LOGIN_LINK)
        return self

    def enter_email(self, email: str):
        self.type(self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password: str):
        self.type(self.PASSWORD_INPUT, password)
        return self

    def click_yalla(self):
        self.click(self.YALLA_BUTTON)
        return self

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_TITLE)

    def close_success_dialog(self):
        self.click(self.OK_BUTTON)
        return self

    def login(self, email: str, password: str):
        """Полный сценарий входа: Login -> email -> password -> Y'alla! -> OK."""
        self.click_login_link()
        self.enter_email(email)
        self.enter_password(password)
        self.click_yalla()
        self.close_success_dialog()
        return self

    def is_sign_out_displayed(self) -> bool:
        return self.is_displayed(self.SIGN_OUT_BUTTON)
