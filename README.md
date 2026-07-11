# Proyecto de Automatización de Pruebas - Urban Routes

Este proyecto contiene una suite de pruebas automatizadas de extremo a extremo (E2E) para la aplicación **Urban Routes**, enfocándose en el flujo completo de solicitud de un taxi utilizando el patrón de diseño **Page Object Model (POM)**.

## 🚀 Descripción del Proyecto
Las pruebas cubren un flujo integrado por 9 acciones críticas del cliente:
1. Configuración de las direcciones (Origen y Destino).
2. Selección de la tarifa Comfort.
3. Validación e ingreso del número de teléfono a través de código SMS interceptado.
4. Vinculación de una tarjeta de crédito.
5. Envío de un comentario o nota para el conductor.
6. Solicitud de adicionales (Manta y pañuelos).
7. Compra de múltiples unidades de un producto (2 Helados).
8. Confirmación final de la orden de taxi.
9. Espera activa de asignación del conductor.

## 🛠️ Tecnologías y Técnicas Utilizadas
- **Lenguaje de Programación:** Python 3.14
- **Herramienta de Automatización:** Selenium WebDriver (configurado de manera personalizada para interactuar de forma nativa con **Microsoft Edge**).
- **Framework de Pruebas:** PyTest
- **Patrón de Diseño:** Page Object Model (POM), separando limpiamente los localizadores y métodos de acción (`UrbanRoutesPage`) de la lógica de aserciones (`TestUrbanRoutes`).

## 💻 Instrucciones de Ejecución

### Requisitos Previos
Asegúrate de contar con Python instalado y las librerías necesarias ejecutando en la terminal interna del proyecto:
```bash
pip install selenium pytest