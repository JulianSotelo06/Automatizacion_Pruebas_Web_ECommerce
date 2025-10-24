"""
Clase base para todas las páginas del proyecto.
Contiene métodos comunes para interactuar con la interfaz web:
clics, escritura, obtención de texto y manejo de esperas explícitas.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import datetime


class BasePage:
    """Clase base que define acciones reutilizables para todas las páginas."""

    def __init__(self, driver, timeout=10):
        # Inicializa el driver y define un tiempo de espera explícito (por defecto 10 segundos)
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        """
        Abre una URL en el navegador.
        Si no se pasa una URL, usa la definida en la página hija.
        """
        if url:
            self.driver.get(url)
        elif hasattr(self, "URL"):
            self.driver.get(self.URL)
        else:
            raise ValueError("No se proporcionó ninguna URL para abrir.")

    def click(self, locator):
        """Hace clic sobre un elemento identificado por el locator."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text, clear_first=True):
        """
        Escribe texto en un campo de entrada.
        clear_first: limpia el campo antes de escribir.
        """
        elem = self.wait.until(EC.visibility_of_element_located(locator))
        if clear_first:
            elem.clear()
        elem.send_keys(text)

    def get_text(self, locator):
        """Obtiene el texto visible de un elemento."""
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_element_visible(self, locator, timeout=None):
        """
        Verifica si un elemento es visible en la página.
        Devuelve True si lo encuentra, False si expira el tiempo.
        """
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def take_screenshot(self, name_prefix="screenshot"):
        """
        Toma una captura de pantalla y la guarda en la carpeta 'reports/'.
        Retorna la ruta completa del archivo generado.
        """
        reports_dir = os.path.join(os.getcwd(), "reports")
        os.makedirs(reports_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name_prefix}_{timestamp}.png"
        path = os.path.join(reports_dir, filename)
        self.driver.save_screenshot(path)
        return path
