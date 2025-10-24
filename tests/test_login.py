import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_valid_login(driver):
    """
    Prueba de inicio de sesión exitoso.
    1. Abre la página.
    2. Ingresa usuario y contraseña válidos.
    3. Verifica que se redirige al inventario.
    """
    # Crear instancia de la página de inicio de sesión
    login_page = LoginPage(driver)

    # Abrir el sitio
    login_page.open()

    # Iniciar sesión con credenciales válidas
    login_page.login("standard_user", "secret_sauce")

    # Crear instancia de la página de inventario
    inventory_page = InventoryPage(driver)

    # Verificar que el encabezado de la página contenga "Products"
    assert inventory_page.get_page_title() == "Products", "El login falló o la página no cargó correctamente"

