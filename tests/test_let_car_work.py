from pages.let_car_work_page import LetCarWorkPage


def test_let_car_work(web_driver):
    page = LetCarWorkPage(web_driver)
    page.go_to_let_car_work_page()
    page.is_there_a_header()
    page.is_there_city_field()
    page.is_there_make_field()
    page.is_there_model_field()
    page.is_there_year_field()
    page.is_there_fuel_field()
    page.is_there_gear_field()
    page.is_there_wd_field()
    page.is_there_doors_field()
    page.is_there_seats_field()
    page.is_there_car_class_field()
    page.is_there_car_registration_number_field()
    page.is_there_price_field()
    page.is_there_about_field()
    page.is_there_photo_url_field()
    page.is_there_photo_file_button()
    page.is_there_submit_button()




