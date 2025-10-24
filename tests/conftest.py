import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
    options.add_experimental_option("prefs", prefs)
    """
    Fixture que inicializa y cierra el navegador.
    Se ejecuta antes y después de cada prueba.
    """
    # Inicializa el navegador (por defecto Chrome)
    driver = webdriver.Chrome(options=options)

    # Maximiza la ventana
    driver.maximize_window()

    # Devuelve el controlador (driver) a la prueba
    yield driver

    # Al finalizar la prueba, cierra el navegador
    driver.quit()
