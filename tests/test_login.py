from pages.login_page import LoginPage


def test_login_positive(credentials, driver):
    email, password = credentials
    login_page = LoginPage(driver).open_home()

    login_page.login(email, password)

    assert login_page.is_sign_out_displayed(), "После входа кнопка Sign out не отображается"
