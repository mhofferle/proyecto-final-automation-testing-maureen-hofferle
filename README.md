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

proyecto-final-automation/
├── data/                   # Archivos de datos (JSON) para las pruebas
│   └── data_login.json
├── logs/                   # Historial de ejecución (historial.log)
├── pages/                  # Page Objects (POM)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── reports/                # Reportes HTML y Capturas de pantalla
│   └── screenshots/        # Se generan aquí si un test falla
├── tests/                  # Scripts de prueba (UI y API)
│   ├── test_api.py
│   ├── test_login_page.py
│   ├── test_inventory_page.py
│   ├── test_cart_page.py
│   └── test_checkout_page.py
├── utils/                  # Funciones de ayuda y configuración
│   ├── helpers.py
│   └── example_json.py
├── conftest.py             # Fixtures y configuración global de Pytest
├── pytest.ini              # Configuración de marcadores y opciones por defecto
├── requirements.txt        # Lista de dependencias
└── README.md               # Documentación del proyecto

---

## Instalación de Dependencias
Para instalar las librerías necesarias (como `pytest`, `selenium`, `requests`, `pytest-html`, etc.), ejecuta el siguiente comando en la raíz del proyecto:
```bash
pip install -r requirements.txt
```

---

## Ejecución de Pruebas
El proyecto utiliza pytest como ejecutor principal. La configuración predeterminada en pytest.ini ya incluye la generación del reporte HTML.

# Ejecutar todas las pruebas (Suite Completa)
Para correr tanto las pruebas de UI como las de API:
```bash
pytest
```

# Ejecutar pruebas específicas por Marcadores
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

# Ejecutar un archivo de prueba específico
```bash
pytest tests/test_login_page.py
```

---

## Interpretación de Reportes
El framework genera automáticamente evidencia detallada de cada ejecución:

# Reporte HTML
* **Ubicación:** reports/report.html (o con fecha/hora según configuración).

* **Contenido:** Muestra el resumen de la ejecución ("Suite UI + API completa"), la duración total, el estado (Passed/Failed) de cada test y detalles del entorno.

* **Detalles:** Al expandir cada test en el reporte, se pueden ver los logs capturados durante la ejecución.

# Capturas de Pantalla (Screenshots)
* **Ubicación:** reports/screenshots/.

* **Comportamiento:** El sistema está configurado en conftest.py para tomar una captura de pantalla únicamente cuando un test falla.

* **Ejemplo:** Si falla el test test_falla_a_proposito_para_screenshot, se generará un archivo .png con la fecha y hora correspondiente.

# Logs de Ejecución
* **Ubicación:** logs/historial.log.

* **Contenido:** Un registro cronológico de las acciones realizadas, incluyendo la inicialización del WebDriver, las peticiones API y los resultados de las operaciones.