import pytest
from conftest import driver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import time

@pytest.mark.ui
# Función para probar operaciones en la página del carrito
def test_cart_operations(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")
    time.sleep(3)
    
    # Agregar producto e ir al carrito
    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    
    assert cart.is_at_page() # Verifica que esté en la página del carrito
    assert cart.get_cart_items_count() == 1 # Verifica que haya 1 ítem en el carrito
    
    # Continuar comprando
    cart.continue_shopping()
    assert inventory.is_at_page() # Verifica que esté en la página de inventario

@pytest.mark.ui
def test_remove_from_cart(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)

    login.open()
    login.login("standard_user", "secret_sauce")
    time.sleep(5)
    
    inventory.add_product_to_cart(0)
    inventory.go_to_cart()
    assert cart.is_at_page()
    
    initial_count = cart.get_cart_items_count() # Verifica el número inicial de ítems en el carrito
    cart.remove_item(0) # Elimina el ítem del carrito
    
    assert cart.get_cart_items_count() == initial_count - 1 # Verifica que el conteo haya bajado en 1