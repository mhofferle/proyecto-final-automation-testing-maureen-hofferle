import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import time

@pytest.mark.ui
# Pruebas para la página de checkout
def test_checkout_process(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")
    time.sleep(4)
    
    # Agregar producto al carrito y proceder al checkout
    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    time.sleep(4)
    cart.go_to_checkout()
    time.sleep(3)
    
    assert checkout.is_at_page()
    
    # Llenar información
    checkout.fill_customer_info("John", "Doe", "12345")
    checkout.continue_to_overview()
    
    assert "checkout-step-two" in driver.current_url # Verificar que estamos en la página de overview

@pytest.mark.ui
# Prueba de validación en la página de checkout
def test_checkout_validation(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")

    time.sleep(4)
    
    inventory.add_product_to_cart(0) # Agregar primer producto al carrito
    inventory.go_to_cart() # Ir al carrito
    cart.go_to_checkout() # Ir a la página de checkout
    
    # Intentar continuar sin información
    checkout.continue_to_overview()
    
    error_message = checkout.get_error_message() # Obtener mensaje de error
    assert "First Name is required" in error_message # Verificar mensaje de error