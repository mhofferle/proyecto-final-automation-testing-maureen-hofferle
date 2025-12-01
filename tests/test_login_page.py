import pytest
import json
from pages.login_page import LoginPage
from utils.example_json import get_login_json
from selenium.webdriver.common.by import By

# Cargar datos desde el json externo
with open('data/data_login.json') as f:
    data = json.load(f)

@pytest.mark.ui
# Parametrización de pruebas utilizando datos del archivo JSON
@pytest.mark.parametrize("username, password, login_bool", get_login_json())  
# Prueba de login
def test_login(driver, username, password, login_bool):
    #crear objeto (instanciarlo)
    loginPage = LoginPage(driver) 
    loginPage.open()
    loginPage.login(username, password)

    # Verificación del resultado del login en base a la variable login_bool y la pagina actual
    if login_bool:
        assert "inventory.html" in driver.current_url
    else:
        assert "inventory.html" not in driver.current_url

@pytest.mark.ui
def test_falla_a_proposito_para_screenshot(driver):
    loginPage = LoginPage(driver) 
    loginPage.open()
    loginPage.login("invalid_user", "invalid_pass")
    # Verificación intencionalmente incorrecta para capturar screenshot
    assert "inventory.html" in driver.current_url