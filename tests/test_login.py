from pages.login_page import LoginPage

VALID_EMAIL = "reservsergii@gmail.com"
VALID_PASSWORD = "59n*9uWT]-}Vt-G"

def test_login_success(web_driver):
    login_page = LoginPage(web_driver)
    login_page.go_to_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    assert login_page.is_logged() is True
    login_page.close_success_alert()
    assert login_page.there_is_logout() is True
    



