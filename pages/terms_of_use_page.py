from selenium.webdriver.common.by import By


class TermsOfUsePage:
    TERMS_OF_USE_NAV_LINK = (By.XPATH, "//a[@href='/terms-of-use']")
    HEADER = (By.XPATH, "//h1[normalize-space()='Terms and Conditions']")

    def __init__(self, driver):
        self.driver = driver

    def go_to_terms_of_use_page(self):
        self.driver.find_element(*self.TERMS_OF_USE_NAV_LINK).click()

    def is_there_header(self):
        return self.driver.find_element(*self.HEADER).is_displayed()



