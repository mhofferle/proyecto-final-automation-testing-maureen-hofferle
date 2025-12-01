# Proyecto Final Talento Tech - Curso Automatización QA - Comisión 252472 - Maureen Höfferle

Este repositorio contiene un **Framework de Automatización de Pruebas** (UI + API) desarrollado en Python. El proyecto implementa el patrón de diseño **Page Object Model (POM)** y **Data Driven Testing (DDT)**.

El objetivo es validar el flujo crítico de compra en el sitio **Swag Labs (SauceDemo)** y realizar pruebas de API sobre **JSONPlaceholder**.

---

## Características Principales

* **Page Object Model (POM):** Arquitectura escalable que separa la lógica de los tests de la interacción con la UI (páginas como Login, Inventory, Cart, Checkout).
* **Data Driven Testing:** Parametrización de pruebas utilizando archivos JSON externos (`data/data_login.json`) para correr múltiples escenarios con diferentes credenciales.
* **Pruebas Híbridas:** Cobertura tanto de Frontend (Selenium) como de API (Requests).
* **Gestión Automática de Drivers:** Uso de `webdriver-manager` para manejar los binarios del navegador Chrome.
* **Reportes:** Generación de reportes HTML detallados (`pytest-html`) con metadatos del entorno.
* **Evidencia de Fallos:** Captura de pantalla automática (**Screenshots**) cuando una prueba falla.
* **Logging:** Sistema de logs que registra la ejecución paso a paso en archivos `.log`.

---

## Tecnologías Utilizadas

* **Lenguaje:** Python
* **Web Automation:** Selenium WebDriver
* **Test Runner:** Pytest
* **API Client:** Requests
* **Gestión de Dependencias:** Pip / requirements.txt
* **Librerías Clave:**
    * `pytest-html`: Para reportes visuales.
    * `webdriver-manager`: Para gestión del driver de Chrome.
    * `pytest-check`: Para aserciones no bloqueantes.

---

## Estructura del Proyecto

- data/                   # Archivos de datos (JSON) para las pruebas<br>
data_login.json<br>
- logs/ # Historial de ejecución (historial.log)<br>
- pages/                  # Page Objects (POM)<br>
  login_page.py<br>
  inventory_page.py<br>
  cart_page.py<br>
  checkout_page.py<br>
- reports/                # Reportes HTML y Capturas de pantalla<br>
  screenshots/        # Se generan aquí si un test falla<br>
- tests/                  # Scripts de prueba (UI y API)<br>
  test_api.py<br>
  test_login_page.py<br>
  test_inventory_page.py<br>
  test_cart_page.py<br>
  test_checkout_page.py<br>
- utils/                  # Funciones de ayuda y configuración<br>
  helpers.py<br>
  example_json.py<br>
- conftest.py             # Fixtures y configuración global de Pytest<br>
- pytest.ini              # Configuración de marcadores y opciones por defecto<br>
- requirements.txt        # Lista de dependencias<br>
- README.md               # Documentación del proyecto<br>

---

## Instalación de Dependencias
Para instalar las librerías necesarias (como `pytest`, `selenium`, `requests`, `pytest-html`, etc.), ejecuta el siguiente comando en la raíz del proyecto:
```bash
pip install -r requirements.txt
```

---

## Ejecución de Pruebas
El proyecto utiliza pytest como ejecutor principal. La configuración predeterminada en pytest.ini ya incluye la generación del reporte HTML.

### Ejecutar todas las pruebas (Suite Completa)
Para correr tanto las pruebas de UI como las de API:
```bash
pytest
```

### Ejecutar pruebas específicas por Marcadores
Los marcadores están definidos en pytest.ini y permiten filtrar la ejecución:

Solo pruebas de Interfaz (UI):
```bash
pytest -m ui
```

Solo pruebas de API (según el método HTTP):
```bash
pytest -m get     # Pruebas GET
pytest -m post    # Pruebas POST
pytest -m delete  # Pruebas DELETE
```

### Ejecutar un archivo de prueba específico
```bash
pytest tests/test_login_page.py
```

---

## Interpretación de Reportes
El framework genera automáticamente evidencia detallada de cada ejecución:

### Reporte HTML
* **Ubicación:** reports/report.html (o con fecha/hora según configuración).

* **Contenido:** Muestra el resumen de la ejecución ("Suite UI + API completa"), la duración total, el estado (Passed/Failed) de cada test y detalles del entorno.

* **Detalles:** Al expandir cada test en el reporte, se pueden ver los logs capturados durante la ejecución.

### Capturas de Pantalla (Screenshots)
* **Ubicación:** reports/screenshots/.

* **Comportamiento:** El sistema está configurado en conftest.py para tomar una captura de pantalla únicamente cuando un test falla.

* **Ejemplo:** Si falla el test test_falla_a_proposito_para_screenshot, se generará un archivo .png con la fecha y hora correspondiente.

### Logs de Ejecución
* **Ubicación:** logs/historial.log.

* **Contenido:** Un registro cronológico de las acciones realizadas, incluyendo la inicialización del WebDriver, las peticiones API y los resultados de las operaciones.
