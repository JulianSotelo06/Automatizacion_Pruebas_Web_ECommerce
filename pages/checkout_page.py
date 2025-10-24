"""
Página de checkout (proceso de compra).
Incluye los pasos para llenar el formulario y finalizar la orden.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage(BasePage):
    """Contiene los métodos necesarios para completar el proceso de compra."""

    # ----- Localizadores -----
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    # ----- Acciones -----
    def open_cart_and_checkout(self):
        """Inicia el proceso de checkout desde el carrito."""
        self.click(self.CHECKOUT_BUTTON)

    def fill_checkout_form(self, first, last, postal):
        """Completa los campos del formulario de información del comprador."""
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE_BUTTON)

    def finish_order(self):
        """Finaliza la compra haciendo clic en el botón 'Finish'."""
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))
        self.click(self.FINISH_BUTTON)

    def get_success_message(self):
        """Obtiene el mensaje de confirmación al finalizar la compra."""
        if self.is_element_visible(self.SUCCESS_MESSAGE, timeout=3):
            return self.get_text(self.SUCCESS_MESSAGE)
        return ""
