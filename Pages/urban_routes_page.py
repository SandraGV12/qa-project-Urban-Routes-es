from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait




class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, 'button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert =(By.CSS_SELECTOR, '.tcard.active .tcard-title')
    number_phone_field = (By.CLASS_NAME,'np-button')
    phone_number_field = (By.ID, 'phone')
    next_icon = (By.XPATH, '//button[@class="button full" and text()="Siguiente"]')
    enter_the_code = (By.XPATH, '//input[@id="code"]')
    confirm_button = (By.XPATH, '//button[@class="button full" and text()="Confirmar"]')
    phone_number_field_assert = (By.CLASS_NAME, "np-text")
    payment_method_field = (By.XPATH, '//div[@class="pp-text" and text()="Método de pago"]')
    add_card_field = (By.XPATH, '//div[@class="pp-title" and text()="Agregar tarjeta"]')
    card_number_field = (By.ID, 'number')
    code_field = (By.NAME, 'code')
    change_of_focus = (By.CLASS_NAME,'plc')
    add_icon = (By.XPATH, '//button[@class="button full" and text()="Agregar"]')
    close_icon = (By.XPATH, '(//button[@class="close-button section-close"])[3]')
    payment_method_field_assert =(By.XPATH, '//div[@class="pp-value-text" and text()="Tarjeta"]')
    message_for_the_driver_field = (By.XPATH, '//input[@id="comment"]')
    message_for_the_driver_assert = (By.XPATH, '//input[@value="Muéstrame el camino"]')
    blanket_and_scarves_selector = (By.XPATH, '//div[contains(text(),"Manta y pañuelos")]/following-sibling::div[@class="r-sw"]//span[@class="slider round"]')
    blanket_and_scarves_selector_assert = (By.XPATH, '//div[contains(text(),"Manta y pañuelos")]/following-sibling::div[@class="r-sw"]//input[@class="switch-input"]')
    ice_cream_counter = (By.XPATH, '//div[contains(text(), "Helado")]/following-sibling::div[@class="r-counter"]//div[@class="counter-plus"]')
    ice_cream_counter_assert = (By.XPATH, '//div[contains(text(), "Helado")]/following-sibling::div[@class="r-counter"]//div[@class="counter-value"]')
    book_a_taxi = (By.CLASS_NAME, "smart-button-wrapper")
    book_a_taxi_assert = (By.CLASS_NAME, "order-header-title")


#Metodologia
#Paso 1. localizar el elmento: buscar el elemento en la pantalla
#Abrir Chrome Development Tools
#Identificar su etiqueta y atribuots
#Seleccionar el selector
#Crear un variable tipo tupla, agregar el selector y el localizador, como por ejemplo request_taxi_button = (By.CSS_SELECTOR, 'button.round')

#Paso 2 Obtener el elemento
#Copia el nombre del elemento del paso 1 y crea un metodo que inicie con la palabra get_nombre_del_elemento(self):
# def get_request_taxi_button(self):
#     return self.wait.until(
#   EC.element_to_be_clickable(self.request_taxi_button)
#   )

#Paso 3. Realizar la acción con el elmento
#SETTER cuando es un campo de texto , uso el nombre set_nombre_del_elemento(self) uso metodo send_keys()
#CLICKER en caso de ser un boton o un link, uso el nombre click_nombre_del_elemento(self): uso metodo click()
#READER  en caso de querer leer alguna propiedad del elemento uso la palabra reader_nombre_del_elemento(self):
#usar los metodos get_property('value'), get_property('checked') o el metodo .text

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def set_from(self, from_address):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )

    def reader_comfort_icon_assert(self):
        return self.get_comfort_icon_assert().text

    def get_number_phone_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.number_phone_field)
        )

    def click_number_phone_field(self):
        self.get_number_phone_field().click()

    def get_phone_number_field(self):
        return self.wait.until(
            EC.presence_of_element_located(self.phone_number_field)
        )

    def set_phone_number_field(self, phone_number):
        self.get_phone_number_field().send_keys(phone_number)

    def get_next_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_icon)
        )

    def click_next_icon(self):
        self.get_next_icon().click()

    def get_enter_the_code(self):
        return self.wait.until(
            EC.presence_of_element_located(self.enter_the_code)
        )

    def set_enter_the_code(self, code):
        self.get_enter_the_code().send_keys(code)

    def get_confirm_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_button)
        )

    def click_confirm_button(self):
        self.get_confirm_button().click()

    def get_phone_number_field_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.phone_number_field_assert)
        )

    def reader_phone_number_field_assert(self):
        return self.get_phone_number_field_assert().text

    def get_payment_method_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_method_field)
        )

    def click_payment_method_field(self):
        self.get_payment_method_field().click()

    def get_add_card_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_field)
        )

    def click_add_card_field(self):
        self.get_add_card_field().click()

    def get_card_number_field(self):
        return self.wait.until(
            EC.presence_of_element_located(self.card_number_field)
        )

    def click_card_number_field(self):
        self.get_card_number_field().click()

    def set_card_number_field(self, card_number):
        self.get_card_number_field().send_keys(card_number)


    def get_code_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.code_field)
        )


    def click_code_field(self):
        self.get_code_field().click()

    def set_code_field(self, code):
        self.get_code_field().send_keys(code)

    def get_change_of_focus_field(self):
        return self.wait.until(
            EC.presence_of_element_located(self.change_of_focus)
        )

    def click_change_of_focus_field(self):
        self.get_change_of_focus_field().click()

    def get_add_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_icon)
        )

    def click_add_icon(self):
        self.get_add_icon().click()

    def get_close_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.close_icon)
        )

    def click_close_icon(self):
        self.get_close_icon().click()


    def get_payment_method_field_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.payment_method_field_assert)
        )

    def reader_payment_method_field_assert(self):
        return self.get_payment_method_field_assert().text

    def get_message_for_the_driver_field(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.message_for_the_driver_field)
        )

    def set_message_for_the_driver_field(self, message_for_driver):
        self.get_message_for_the_driver_field().send_keys(message_for_driver)


    def get_message_for_the_driver_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.message_for_the_driver_assert)
        )

    def reader_message_for_the_driver_assert(self):
        return self.get_message_for_the_driver_assert().get_property('value')


    def get_blanket_and_scarves_selector(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.blanket_and_scarves_selector)
        )

    def click_blanket_and_scarves_selector(self):
        self.get_blanket_and_scarves_selector().click()


    def get_blanket_and_scarves_selector_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.blanket_and_scarves_selector_assert)
        )

    def reader_blanket_and_scarves_selector_assert(self):
        return self.get_blanket_and_scarves_selector_assert().get_property('checked')


    def get_ice_cream_counter(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ice_cream_counter)
        )


    def click_ice_cream_counter(self):
        self.get_ice_cream_counter().click()
        self.get_ice_cream_counter().click()

    def get_ice_cream_counter_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.ice_cream_counter_assert)
        )

    def reader_ice_cream_counter_assert(self):
        return self.get_ice_cream_counter_assert().text

    def get_book_a_taxi(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.book_a_taxi)
        )

    def click_book_a_taxi(self):
        self.get_book_a_taxi().click()

    def get_book_a_taxi_assert(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.book_a_taxi_assert)
        )

    def reader_book_a_taxi_assert(self):
        return self.get_book_a_taxi_assert().text