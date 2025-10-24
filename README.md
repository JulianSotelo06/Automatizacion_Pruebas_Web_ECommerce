# 🧪 SauceDemo Automation Project

Este proyecto automatiza el flujo completo de inicio de sesión,  
agregado de productos al carrito y proceso de compra en la página  
**[SauceDemo](https://www.saucedemo.com/)** utilizando **Python, Selenium y Pytest** bajo el patrón **Page Object Model (POM)**.


---

## ✨ Características

- ✅ **Page Object Model (POM)**: estructura modular con separación entre localizadores, acciones y pruebas.  
- ✅ **Pytest + Fixtures**: permite reutilizar el driver y mantener el código limpio.  
- ✅ **webdriver-manager**: gestión automática del ChromeDriver.  
- ✅ **Esperas explícitas (WebDriverWait)**: mayor estabilidad en las pruebas.  
- ✅ **Código comentado y documentado** para facilitar la lectura y mantenimiento.

---

## 🗂️ Estructura del Proyecto

### 📂 `pages/`
Contiene los **Page Objects** que representan cada página de la aplicación.  
Aquí se definen los localizadores y métodos para interactuar con cada vista.

- **`base_page.py`**  
  - Contiene métodos reutilizables: `click()`, `type()`, `get_text()`, `is_element_visible()`, etc.  

- **`login_page.py`**  
  - Maneja el flujo de inicio de sesión.  
  - Métodos principales:
    - `open()` → abre la página principal.  
    - `login(username, password)` → realiza el login.  

- **`inventory_page.py`**  
  - Interactúa con el listado de productos.  
  - Métodos principales:
    - `add_item_by_name(product_name)` → agrega productos al carrito.  
    - `open_cart()` → abre el carrito de compras.  

- **`checkout_page.py`**  
  - Contiene los pasos del proceso de compra.  
  - Métodos principales:
    - `fill_checkout_form(first, last, postal)` → llena el formulario de información del comprador.  
    - `finish_order()` → finaliza la orden.  
    - `get_success_message()` → obtiene el mensaje de confirmación.

---

### 📂 `tests/`
Contiene los **casos de prueba** automatizados con **Pytest**.

- **`test_login.py`**  
  - Verifica el inicio de sesión exitoso con credenciales válidas.  

- **`test_checkout.py`**  
  - Caso de prueba end-to-end que:  
    1. Inicia sesión.  
    2. Agrega un producto al carrito.  
    3. Completa el formulario de checkout.  
    4. Finaliza la compra y valida el mensaje de confirmación.  

---

### 📄 `conftest.py`
Archivo especial de **Pytest** donde se configuran las **fixtures**.  
- Inicia y cierra el navegador automáticamente antes y después de cada prueba.  
- Permite que las funciones de prueba reciban el objeto `driver` sin duplicar código.

---

### 📄 `requirements.txt`
Lista de dependencias necesarias para ejecutar el proyecto.  
Incluye:
```
selenium==4.24.0
pytest==8.3.2
webdriver-manager==4.0.2
```
---
### 📄 `README.md`
Este documento que estás leyendo 😎.  
Explica el objetivo del proyecto, cómo instalarlo, ejecutarlo y la descripción de cada archivo.

---

## 🔧 Requisitos

- Python **3.10+**  
- Google Chrome (última versión)  
- ChromeDriver (se instala automáticamente con webdriver-manager)