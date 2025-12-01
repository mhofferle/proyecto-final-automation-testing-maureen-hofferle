from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Page Object Model para la página del Carrito
class CartPage:
    URL_CURRENT = '/cart.html'
    CHECKOUT_BUTTON = (By.ID, 'checkout')
    CONTINUE_SHOPPING_BUTTON = (By.ID, 'continue-shopping')
    CART_ITEM = (By.CLASS_NAME, 'cart_item')
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove-']")
    CART_BADGE = (By.CLASS_NAME, 'shopping_cart_badge')
    CART_CONTAINER = (By.ID, "cart_contents_container")

    def __init__(self, driver):
        self.driver = driver

    # Verifica si estamos en la página del carrito
    def is_at_page(self):
        WebDriverWait(self.driver, 5).until(
            EC.url_contains(self.URL_CURRENT)
        )
        return True

    # Navega a la página de checkout
    def go_to_checkout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()

    # Continúa comprando
    def continue_shopping(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CONTINUE_SHOPPING_BUTTON)
        ).click()

    # Obtiene la cantidad de productos en el carrito
    def get_cart_items_count(self):
        WebDriverWait(self.driver, 5).until(
            EC.presence_of_element_located(self.CART_CONTAINER)
        )
        items = self.driver.find_elements(*self.CART_ITEM)
        return len(items)

    # Elimina un ítem del carrito por su index
    def remove_item(self, item_index=0):
        remove_buttons = self.driver.find_elements(*self.REMOVE_BUTTON)
        if remove_buttons and item_index < len(remove_buttons):
            remove_buttons[item_index].click()

    # Obtiene el número que se ve en el badge del carrito
    def get_cart_badge_count(self):
        try:
            badge = self.driver.find_element(*self.CART_BADGE)
            return int(badge.text)
        except:
            return 0