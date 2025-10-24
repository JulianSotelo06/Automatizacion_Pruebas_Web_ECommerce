"""
Página de inicio de sesión de SauceDemo.
Contiene los elementos y métodos necesarios para autenticarse.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Representa la página de Login y sus interacciones principales."""
    URL = "https://www.saucedemo.com/"
    # ----- Localizadores -----
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    # ----- Acciones -----
    def open(self):
        """Abre la página de login."""
        super().open(self.URL)

    def login(self, username, password):
        """Ingresa usuario y contraseña, luego da clic en Login."""
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_error_message(self):
        """Devuelve el texto del mensaje de error (si aparece)."""
        if self.is_element_visible(self.ERROR_MESSAGE, timeout=2):
            return self.get_text(self.ERROR_MESSAGE)
        return ""
