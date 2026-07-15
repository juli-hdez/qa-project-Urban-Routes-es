# Proyecto de Automatización de Pruebas - Urban Routes

**Estudiante:** Juliana Hernández
**Sprint:** 9

## 🚀 Descripción del Proyecto
Este proyecto contiene una suite completa de 9 pruebas automatizadas de extremo a extremo para la aplicación Urban Routes.

---

## 🛠️ Tecnologías y Técnicas Utilizadas

* **Python 3**: Lenguaje de programación principal para el desarrollo de los scripts.
* **Selenium WebDriver**: Framework de automatización para la interacción directa con el navegador web (Google Chrome).
* **Pytest**: Framework de pruebas encargado de estructurar, ejecutar y reportar los resultados de los casos de prueba.
* **Page Object Model (POM)**: Patrón de diseño que separa la representación de la interfaz de usuario (localizadores y métodos de interacción) de la lógica de las pruebas en sí.
* **Pruebas Independientes**: Cada caso de prueba se ejecuta de forma autónoma, iniciando una nueva sesión en el navegador y preparando sus propias precondiciones sin depender del estado de las pruebas anteriores.

---

## 🧪 Pruebas Automatizadas Incluidas

La suite valida de manera autónoma los siguientes flujos críticos:
1. **Configuración de la ruta**: Entrada de direcciones de origen y destino.
2. **Selección de tarifa**: Selección de la tarifa "Comfort".
3. **Registro de teléfono**: Ingreso del número y confirmación mediante código SMS obtenido de la red.
4. **Método de pago**: Vinculación exitosa de una tarjeta de crédito/débito.
5. **Mensaje al conductor**: Envío de instrucciones personalizadas para el viaje.
6. **Requerimientos adicionales**: Activación del interruptor de "Manta y pañuelos".
7. **Contador de productos**: Adición de múltiples unidades de helado al pedido.
8. **Confirmación del servicio**: Envío final de la solicitud para activar el modal de búsqueda de automóvil.
9. **Información de asignación**: Validación de la visualización del panel de información del conductor una vez asignado.