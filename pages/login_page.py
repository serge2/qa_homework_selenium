from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    OK_LOGIN_TEXT = (By.XPATH, "//h3[normalize-space()='You are logged in success']")
    OK_BUTTON = (By.XPATH, "//a[normalize-space()='OK']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Log out']")

    def __init__(self, driver):
        self.driver = driver

    def go_to_login_page(self):
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()


    def fill_email_field(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password_field(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def is_logged(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(self.OK_LOGIN_TEXT)
            )
            return True
        except TimeoutError:
            return False

    def close_success_alert(self):
        self.driver.find_element(*self.OK_BUTTON).click()

    def there_is_logout(self):
        try:
            WebDriverWait(self.driver, 10).until(
                expected_conditions.visibility_of_element_located(self.LOGOUT_BUTTON)
            )
            return True
        except TimeoutError:
            return False


