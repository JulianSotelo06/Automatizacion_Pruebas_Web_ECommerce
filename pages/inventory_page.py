"""
Página de inventario de SauceDemo (productos).
Incluye acciones para agregar, quitar productos y abrir el carrito.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Representa la página de productos después del login."""

    # ----- Localizadores -----
    HEADER_TITLE = (By.CLASS_NAME, "title")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")
    SHOPPING_CART = (By.CLASS_NAME, "shopping_cart_link")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.btn_secondary")

    # ----- Acciones -----
    def get_page_title(self):
        """Obtiene el texto del encabezado principal."""
        return self.driver.find_element(*self.HEADER_TITLE).text

    def add_first_item_to_cart(self):
        """Agrega al carrito el primer producto disponible."""
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        if buttons:
            buttons[0].click()

    def add_item_by_name(self, name):
        """Agrega al carrito un producto específico según su nombre."""
        xpath = f"//div[@class='inventory_item' and .//div[text()='{name}']]//button[contains(@class,'btn_inventory')]"
        self.click((By.XPATH, xpath))

    def open_cart(self):
        """Abre el carrito de compras."""
        self.click(self.SHOPPING_CART)

    def remove_first_item(self):
        """Elimina el primer producto del carrito si existe."""
        if self.is_element_visible(self.REMOVE_BUTTON, timeout=1):
            self.click(self.REMOVE_BUTTON)
