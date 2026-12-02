from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    YALLA_BTN = (By.XPATH, "//button[normalize-space()='Y’alla!']")
    SUCCESS_TITLE = (By.TAG_NAME, "h3")
    # «OK» в окне успеха — это ссылка <a>, а не <button>
    OK_BTN = (By.XPATH, "//*[self::a or self::button][normalize-space()='OK' or normalize-space()='Ok']")
    LOG_OUT_BTN = (By.XPATH, "//button[normalize-space()='Log out']")

    def __init__(self, driver):
        self.driver = driver

    def open_login_form(self):
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def submit_login(self):
        self.driver.find_element(*self.YALLA_BTN).click()

    def get_success_message(self):
        return self.driver.find_element(*self.SUCCESS_TITLE).text

    def close_success_dialog(self):
        self.driver.find_element(*self.OK_BTN).click()

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOG_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False
