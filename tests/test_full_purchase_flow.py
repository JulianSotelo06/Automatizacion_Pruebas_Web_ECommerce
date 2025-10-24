import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_full_purchase_flow(driver):
    """
    Flujo completo de compra:
    1. Inicia sesión en SauceDemo.
    2. Agrega un producto al carrito.
    3. Completa el checkout y finaliza la compra.
    """

    # --- Paso 1: Login ---
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # Confirmar que estamos en la página de inventario
    inventory_page = InventoryPage(driver)
    assert "Products" in inventory_page.get_page_title()

    # --- Paso 2: Agregar producto ---
    inventory_page.add_item_by_name("Sauce Labs Backpack")
    inventory_page.open_cart()

    # --- Paso 3: Checkout ---
    checkout_page = CheckoutPage(driver)
    checkout_page.open_cart_and_checkout()
    checkout_page.fill_checkout_form("Julián", "Sotelo", "110111")
    checkout_page.finish_order()

    # --- Verificación final ---
    success_msg = checkout_page.get_success_message()
    assert "Thank you" in success_msg

    # Esperar un poco para ver el resultado visualmente
    time.sleep(3)
