from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import URL
from selenium.webdriver.common.by import By

# Page Object Model para la página de login
class LoginPage:

    _INPUT_NAME = (By.NAME, 'user-name')
    _INPUT_PASSWORD = (By.NAME, 'password')
    _LOGIN_BUTTON = (By.ID, 'login-button')

    def __init__(self , driver):
        self.driver = driver

    def open( self):
        self.driver.get(URL)

    # Método para realizar login e ingresar las credenciales + click en el botón de login
    def login(self , username , password ):

        WebDriverWait(self.driver,5).until(
            EC.element_to_be_clickable(self._INPUT_NAME)
        ).send_keys(username)

        WebDriverWait(self.driver,5).until(
            EC.element_to_be_clickable(self._INPUT_PASSWORD)
        ).send_keys(password)

        WebDriverWait(self.driver,5).until(
            EC.element_to_be_clickable(self._LOGIN_BUTTON)
        ).click()