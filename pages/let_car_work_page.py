from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class LetCarWorkPage:
    LET_CAR_WORK_NAV_LINK = (By.CSS_SELECTOR, "a[href='/let-car-work']")
    HEADER = (By.XPATH, "//h1[normalize-space()='Let the car work']")
    CITY_FIELD = (By.CSS_SELECTOR, "input[id='city']")
    MAKE_FIELD = (By.CSS_SELECTOR, "input[name='manufacture']")
    MODEL_FIELD = (By.CSS_SELECTOR, "input[name='model']")
    YEAR_FIELD = (By.CSS_SELECTOR, "input[name='year']")
    FUEL_FIELD = (By.CSS_SELECTOR, "select[name='fuel']")
    GEAR_FIELD = (By.CSS_SELECTOR, "select[name='gear']")
    WD_FIELD = (By.CSS_SELECTOR, "select[name='wheelsDrive']")
    SEATS_FIELD = (By.CSS_SELECTOR, "input[name='seats']")
    DOORS_FIELD = (By.CSS_SELECTOR, "input[name='doors']")
    CAR_CLASS_FIELD = (By.CSS_SELECTOR, "input[name='carClass']")
    CAR_REGISTRATION_NUMBER_FIELD = (By.CSS_SELECTOR, "input[name='serialNumber']")
    PRICE_FIELD = (By.CSS_SELECTOR, "input[name='pricePerDay']")
    ABOUT_FIELD = (By.CSS_SELECTOR, "textarea[name='about']")
    PHOTO_URL_FIELD = (By.CSS_SELECTOR, "input[name='image']")
    PHOTO_FILE_BUTTON = (By.CSS_SELECTOR, "input[id='photo-file'][type='file']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")



    def __init__(self, driver):
        self.driver = driver

    def go_to_let_car_work_page(self):
        self.driver.find_element(*self.LET_CAR_WORK_NAV_LINK).click()

    def is_there_a_header(self):
        self.driver.find_element(*self.HEADER)

    def is_there_city_field(self):
        self.driver.find_element(*self.CITY_FIELD)

    def is_there_make_field(self):
        self.driver.find_element(*self.MAKE_FIELD)

    def is_there_model_field(self):
        self.driver.find_element(*self.MODEL_FIELD)

    def is_there_year_field(self):
        self.driver.find_element(*self.YEAR_FIELD)

    def is_there_fuel_field(self):
        self.driver.find_element(*self.FUEL_FIELD)

    def is_there_gear_field(self):
        self.driver.find_element(*self.GEAR_FIELD)

    def is_there_wd_field(self):
        self.driver.find_element(*self.WD_FIELD)

    def is_there_seats_field(self):
        self.driver.find_element(*self.SEATS_FIELD)

    def is_there_doors_field(self):
        self.driver.find_element(*self.DOORS_FIELD)

    def is_there_car_class_field(self):
        self.driver.find_element(*self.CAR_CLASS_FIELD)

    def is_there_car_registration_number_field(self):
        self.driver.find_element(*self.CAR_REGISTRATION_NUMBER_FIELD)

    def is_there_price_field(self):
        self.driver.find_element(*self.PRICE_FIELD)

    def is_there_about_field(self):
        self.driver.find_element(*self.ABOUT_FIELD)

    def is_there_photo_url_field(self):
        self.driver.find_element(*self.PHOTO_URL_FIELD)

    def is_there_photo_file_button(self):
        self.driver.find_element(*self.PHOTO_FILE_BUTTON)

    def is_there_submit_button(self):
        self.driver.find_element(*self.SUBMIT_BUTTON)

