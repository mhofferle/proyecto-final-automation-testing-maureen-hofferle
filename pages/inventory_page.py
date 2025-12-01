from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Page Object Model para la página de inventario
class InventoryPage:

    URL_CURRENT = '/inventory.html'
    MENU_BUTTON = (By.ID, 'react-burger-menu-btn')
    LINK_BUTTON = (By.ID, 'logout_sidebar_link')
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    CART_LINK = (By.CLASS_NAME, 'shopping_cart_link')

    def __init__(self , driver):
        self.driver = driver

    def is_at_page(self):
        WebDriverWait(self.driver, 5).until(
            EC.url_contains(self.URL_CURRENT)
        )
        return True
    
    # Agrega un producto al carrito por su index
    def add_product_to_cart(self, product_index=0):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.ADD_TO_CART_BUTTON)
        )
        add_buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTON)
        add_buttons[product_index].click()

    # Navega al carrito de compras
    def go_to_cart(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CART_LINK)
        ).click()
    
    # Cierra sesión en la web
    def logout( self ):
        self.driver.find_element(*self.MENU_BUTTON).click()
        time.sleep(5)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.LINK_BUTTON)
        ).click()
    
    # Footer info
    def get_footer_info(self):
        footer_element = self.driver.find_element(By.CLASS_NAME, 'footer_copy')
        return footer_element.text