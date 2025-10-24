import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

def test_checkout_process(driver):
    """
    Prueba de flujo de compra completo:
    1. Iniciar sesión.
    2. Agregar producto al carrito.
    3. Completar proceso de compra.
    """
    # Iniciar sesión
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Navegar al inventario y agregar producto
    inventory_page = InventoryPage(driver)
    inventory_page.add_item_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()

    # Iniciar el checkout desde el carrito
    checkout_page = CheckoutPage(driver)
    checkout_page.open_cart_and_checkout()

    # Llenar formulario y finalizar compra
    checkout_page.fill_checkout_form("Julián", "Sotelo", "110111")
    checkout_page.finish_order()

    # Verificar mensaje final
    success_message = checkout_page.get_success_message()
    assert "Thank you" in success_message, "La compra no se completó correctamente"
