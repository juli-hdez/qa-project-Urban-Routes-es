import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    phone_field_button = (By.CLASS_NAME, "np-text")  # El botón que abre el modal del teléfono
    phone_input = (By.ID, "phone")  # El campo de texto dentro del modal
    next_button_phone = (By.XPATH, "//button[contains(text(), 'Siguiente')]")
    confirmation_code_input = (By.ID, "code")  # Campo para el SMS
    confirm_button_phone = (By.XPATH, "//button[contains(text(), 'Confirmar')]")

    # Botón grande para avanzar tras poner las direcciones
    order_button = (By.XPATH, "//button[contains(text(), 'Pedir un taxi')]")

    # Tarjeta de la tarifa Comfort
    comfort_tariff_card = (By.XPATH, "//div[contains(text(), 'Comfort')]")
    # Elemento que confirma la tarifa activa (se usa para validar la selección)
    comfort_tariff_active = (By.XPATH,
                             "//div[contains(text(), 'Comfort')]/parent::div[contains(@class, 't-state-active')]")

    payment_method_button = (By.CLASS_NAME, "pp-text")  # El botón que dice 'Método de pago'
    add_card_button = (By.XPATH, "//div[contains(text(), 'Agregar tarjeta')]")
    card_number_input = (By.ID, "number")  # Campo número de tarjeta
    card_cvv_input = (By.NAME, "code")  # Campo CVV (id="code" clase="card-input")
    link_card_button = (By.XPATH, "//button[contains(text(), 'Enlace')]")
    close_payment_modal_button = (By.XPATH, "//div[@class='payment-picker modal']//button[@class='close-button']")
    # Elemento que representa la tarjeta añadida en la lista para verificarla
    card_added_checkbox = (By.XPATH, "//label[contains(text(), 'Tarjeta')]/preceding-sibling::input")

    comment_field = (By.ID, "comment")

    blanket_and_tissues_switch = (By.XPATH,
                                  "//div[contains(text(), 'Manta y pañuelos')]/..//input[@class='switch-input']")
    blanket_and_tissues_slider = (By.XPATH,
                                  "//div[contains(text(), 'Manta y pañuelos')]/..//span[@class='slider round']")

    ice_cream_counter_value = (By.XPATH, "//div[contains(text(), 'Helado')]/..//div[@class='counter-value']")
    ice_cream_plus_button = (By.XPATH, "//div[contains(text(), 'Helado')]/..//div[@class='counter-plus']")

    # El botón de confirmación final que dice "Pedir un taxi" abajo del todo
    final_order_button = (By.CLASS_NAME, "smart-button")
    # El encabezado o cuerpo del modal de búsqueda que aparece
    order_header_modal = (By.CLASS_NAME, "order-header")

    # El contenedor que muestra el coche asignado o el estado del viaje terminado
    driver_info_container = (By.CLASS_NAME, "order-button")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    # Paso 4:
    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_order_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.order_button)
        )
        self.driver.find_element(*self.order_button).click()

    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff_card)
        )
        self.driver.find_element(*self.comfort_tariff_card).click()

    def open_phone_modal(self):
        self.driver.find_element(*self.phone_field_button).click()

    def enter_phone_number(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.phone_input)
        )
        self.driver.find_element(*self.phone_input).send_keys(phone_number)

    def click_next_phone(self):
        self.driver.find_element(*self.next_button_phone).click()

    def enter_confirmation_code(self, code):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.confirmation_code_input)
        )
        self.driver.find_element(*self.confirmation_code_input).send_keys(code)

    def click_confirm_phone(self):
        self.driver.find_element(*self.confirm_button_phone).click()

    def open_payment_modal(self):
        self.driver.find_element(*self.payment_method_button).click()

    def click_add_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.add_card_button)
        )
        self.driver.find_element(*self.add_card_button).click()

    def enter_card_details(self, card_number, cvv):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.card_number_input)
        )
        self.driver.find_element(*self.card_number_input).send_keys(card_number)

        # Ingresamos el CVV y luego presionamos TAB
        cvv_field = self.driver.find_element(*self.card_cvv_input)
        cvv_field.send_keys(cvv)
        cvv_field.send_keys(Keys.TAB)

    def click_link_card(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.link_card_button)
        )
        self.driver.find_element(*self.link_card_button).click()

    def close_payment_modal(self):
        self.driver.find_element(*self.close_payment_modal_button).click()

    def enter_comment_for_driver(self, comment):
        self.driver.find_element(*self.comment_field).send_keys(comment)

    def toggle_blanket_and_tissues(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.blanket_and_tissues_slider)
        )
        self.driver.find_element(*self.blanket_and_tissues_slider).click()

    def is_blanket_and_tissues_selected(self) -> bool:
        return self.driver.find_element(*self.blanket_and_tissues_switch).is_selected()

    def add_ice_cream(self, quantity: int):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus_button)
        )
        plus_btn = self.driver.find_element(*self.ice_cream_plus_button)
        for _ in range(quantity):
            plus_btn.click()

    def get_ice_cream_count(self) -> str:
        return self.driver.find_element(*self.ice_cream_counter_value).text

    def click_final_order_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.final_order_button)
        )
        self.driver.find_element(*self.final_order_button).click()

    def is_order_modal_displayed(self) -> bool:
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.order_header_modal)
        )
        return self.driver.find_element(*self.order_header_modal).is_displayed()

    def wait_for_driver_assignment(self):
        WebDriverWait(self.driver, 60).until(
            expected_conditions.visibility_of_element_located(self.driver_info_container)
        )


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        # Paso 5
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.maximize_window()

    # 1. Configurar dirección
    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    # 2. Seleccionar tarifa Comfort (independiente)
    def test_select_comfort_tariff(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()
        # Assert: Validamos que la clase activa de Comfort esté presente
        assert self.driver.find_element(*routes_page.comfort_tariff_active).is_displayed()

    # 3. Rellenar el teléfono (independiente)
    def test_set_phone(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.open_phone_modal()
        routes_page.enter_phone_number(data.phone_number)
        routes_page.click_next_phone()

        code = retrieve_phone_code(self.driver)
        routes_page.enter_confirmation_code(code)
        routes_page.click_confirm_phone()

        # Assert: Validar que el valor mostrado coincida con el teléfono registrado
        assert self.driver.find_element(*routes_page.phone_field_button).text == data.phone_number

    # 4. Agregar una tarjeta de crédito
    def test_add_credit_card(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.open_payment_modal()
        routes_page.click_add_card()
        routes_page.enter_card_details(data.card_number, data.card_code)
        routes_page.click_link_card()

        # Assert: Verificar que la tarjeta de crédito quedó marcada como seleccionada
        assert self.driver.find_element(*routes_page.card_added_checkbox).is_selected()
        routes_page.close_payment_modal()

    # 5. Mensaje para el conductor
    def test_set_message_for_driver(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.enter_comment_for_driver(data.message_for_driver)
        assert routes_page.driver.find_element(*routes_page.comment_field).get_property(
            'value') == data.message_for_driver

    # 6. Pedir manta y pañuelos
    def test_order_blanket_and_handkerchiefs(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.toggle_blanket_and_tissues()
        assert routes_page.is_blanket_and_tissues_selected() is True

    # 7. Pedir helados
    def test_order_ice_cream(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.add_ice_cream(2)
        assert routes_page.get_ice_cream_count() == "2"

    # 8. Buscar un taxi
    def test_order_taxi(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        # Flujo indispensable para poder pedir el taxi
        routes_page.open_phone_modal()
        routes_page.enter_phone_number(data.phone_number)
        routes_page.click_next_phone()
        code = retrieve_phone_code(self.driver)
        routes_page.enter_confirmation_code(code)
        routes_page.click_confirm_phone()

        routes_page.click_final_order_button()
        assert routes_page.is_order_modal_displayed() is True

    # 9. Esperar información del conductor
    def test_driver_info_appears(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()

        routes_page.open_phone_modal()
        routes_page.enter_phone_number(data.phone_number)
        routes_page.click_next_phone()
        code = retrieve_phone_code(self.driver)
        routes_page.enter_confirmation_code(code)
        routes_page.click_confirm_phone()

        routes_page.click_final_order_button()
        routes_page.wait_for_driver_assignment()
        assert self.driver.find_element(*routes_page.driver_info_container).is_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()