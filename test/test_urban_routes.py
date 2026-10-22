from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from Pages.urban_routes_page import UrbanRoutesPage
from utils.retrive_code import retrieve_phone_code


class TestUrbanRoutes:

    @classmethod
    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs",{'performance':'ALL'})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    def test_1_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        assert self.routes_page.reader_comfort_icon_assert()=="Comfort"

    def test_3_add_number_phone(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_number_phone_field()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_icon()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code(code)
        self.routes_page.click_confirm_button()
        assert self.routes_page.reader_phone_number_field_assert() == "+11231231212"


    def test_4_add_payment_method(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_payment_method_field()
        self.routes_page.click_add_card_field()
        self.routes_page.click_card_number_field()
        self.routes_page.set_card_number_field(data.card_number)
        self.routes_page.click_code_field()
        self.routes_page.set_code_field(data.card_code)
        self.routes_page.click_change_of_focus_field()
        self.routes_page.click_add_icon()
        self.routes_page.click_close_icon()
        assert self.routes_page.reader_payment_method_field_assert() == "Tarjeta"


    def test_5_message_for_the_driver(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.set_message_for_the_driver_field(data.message_for_driver)
        assert self.routes_page.reader_message_for_the_driver_assert() == "Muéstrame el camino"


    def test_6_order_requirements_blanket_and_scarves(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_number_phone_field()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_icon()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code(code)
        self.routes_page.click_confirm_button()
        self.routes_page.click_blanket_and_scarves_selector()
        assert self.routes_page.reader_blanket_and_scarves_selector_assert() == True


    def test_7_order_requirements_ice_cream(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_number_phone_field()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_icon()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code(code)
        self.routes_page.click_confirm_button()
        self.routes_page.click_ice_cream_counter()
        assert self.routes_page.reader_ice_cream_counter_assert() == "2"


    def test_8_book_a_taxi(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_number_phone_field()
        self.routes_page.set_phone_number_field(data.phone_number)
        self.routes_page.click_next_icon()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code(code)
        self.routes_page.click_confirm_button()
        self.routes_page.click_payment_method_field()
        self.routes_page.click_add_card_field()
        self.routes_page.click_card_number_field()
        self.routes_page.set_card_number_field(data.card_number)
        self.routes_page.click_code_field()
        self.routes_page.set_code_field(data.card_code)
        self.routes_page.click_change_of_focus_field()
        self.routes_page.click_add_icon()
        self.routes_page.click_close_icon()
        self.routes_page.set_message_for_the_driver_field(data.message_for_driver)
        self.routes_page.click_blanket_and_scarves_selector()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_book_a_taxi()
        assert self.routes_page.reader_book_a_taxi_assert() == "Buscar automóvil"

    def teardown_method(self):
        self.driver.quit()
