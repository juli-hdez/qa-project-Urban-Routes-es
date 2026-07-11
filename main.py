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

    # Localizador para el botón o tarjeta de la tarifa Comfort
    comfort_tariff_button = (By.XPATH, "//div[contains(text(), 'Comfort')]")

    payment_method_button = (By.CLASS_NAME, "pp-text")  # El botón que dice 'Método de pago'
    add_card_button = (By.XPATH, "//div[contains(text(), 'Agregar tarjeta')]")
    card_number_input = (By.ID, "number")  # Campo número de tarjeta
    card_cvv_input = (By.NAME, "code")  # Campo CVV (id="code" clase="card-input")
    link_card_button = (By.XPATH, "//button[contains(text(), 'Enlace')]")
    close_payment_modal_button = (By.XPATH, "//div[@class='payment-picker modal']//button[@class='close-button']")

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
    driver_info_container = (By.CLASS_NAME,
                             "order-button")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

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

    def click_comfort_tariff(self):
        # Esperamos a que el botón de la tarifa sea visible antes de hacer clic
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.comfort_tariff_button)
        )
        self.driver.find_element(*self.comfort_tariff_button).click()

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

        # Ingresamos el CVV y luego presionamos TAB para perder el enfoque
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
        # Espera que aparezca el modal de búsqueda para validar que se abrió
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
        # Configuramos EdgeOptions para poder capturar el código de confirmación de teléfono
        from selenium.webdriver.edge.options import Options as EdgeOptions
        options = EdgeOptions()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        # Iniciamos el navegador Microsoft Edge
        cls.driver = webdriver.Edge(options=options)
        cls.driver.maximize_window()  # Tip extra: Maximiza la ventana para ver todo claro

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort_tariff(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_order_button()
        routes_page.select_comfort_tariff()
        # Verificar si la tarifa se seleccionó

    def test_select_comfort_tariff(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_comfort_tariff()
        # Verificar que la tarifa cambió a Comfort

    def test_fill_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open_phone_modal()

        # Número de teléfono de prueba
        phone_number = "+1234567890"
        routes_page.enter_phone_number(phone_number)
        routes_page.click_next_phone()

        # Obtenemos el código
        code = retrieve_phone_code(self.driver)
        routes_page.enter_confirmation_code(code)
        routes_page.click_confirm_phone()

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.open_payment_modal()
        routes_page.click_add_card()

        # Datos TC
        routes_page.enter_card_details("1234 5678 9101 1121", "111")
        routes_page.click_link_card()
        routes_page.close_payment_modal()

    def test_comment_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        comment = "Traiga cambio de 100, por favor"
        routes_page.enter_comment_for_driver(comment)
        assert routes_page.driver.find_element(*routes_page.comment_field).get_property('value') == comment

    def test_order_blanket_and_tissues(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.toggle_blanket_and_tissues()
        assert routes_page.is_blanket_and_tissues_selected() is True

    def test_add_two_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_ice_cream(2)
        assert routes_page.get_ice_cream_count() == "2"

    def test_submit_car_order(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_final_order_button()
        assert routes_page.is_order_modal_displayed() is True

    def test_wait_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.wait_for_driver_assignment()


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()