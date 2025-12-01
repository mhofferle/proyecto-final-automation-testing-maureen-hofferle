from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.mark.ui
# Prueba de la página de inventario
def test_inventory( driver ):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")

    assert inventory.is_at_page() # Verifica que estamos en la página de inventario 

    inventory.logout() # Cerrar sesión
        # Esperar hasta que la URL sea la de login
    WebDriverWait(driver, 10).until(
        EC.url_to_be("https://www.saucedemo.com/")
    )
    assert "https://www.saucedemo.com/" in driver.current_url # Verificar que volvimos a la página de login

@pytest.mark.ui
# Prueba de texto del footer en la página de inventario
def test_inventory_footer_info(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")
    assert inventory.is_at_page()
    footer_text = inventory.get_footer_info()
    assert footer_text == "© 2025 Sauce Labs. All Rights Reserved. Terms of Service | Privacy Policy"