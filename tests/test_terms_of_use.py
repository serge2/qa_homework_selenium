from pages.terms_of_use_page import TermsOfUsePage


def test_terms_of_use(web_driver):
    page = TermsOfUsePage(web_driver)
    page.go_to_terms_of_use_page()
    assert page.is_there_header() is True


