# 🛒 Tienda CLI - Sistema de E-commerce en Python

¡Bienvenido a **Tienda CLI**! Una aplicación de consola robusta y modular diseñada para simular la gestión y experiencia de compra en una tienda virtual.

## 📄 Descripción

Este proyecto es un sistema de gestión de ventas que permite la interacción de dos tipos de usuarios:
*   **Administradores**: Encargados de gestionar el inventario (Crear, Leer, Actualizar y Eliminar productos).
*   **Clientes**: Pueden explorar el catálogo, buscar productos por nombre o categoría, gestionar su carrito de compras y confirmar pedidos generando una boleta.

La aplicación destaca por su persistencia de datos en archivos de texto y un diseño orientado a objetos limpio y escalable.

## 🚀 Implementaciones Técnicas

El sistema ha sido construido utilizando **Python** y aplicando buenas prácticas de ingeniería de software:

*   **Programación Orientada a Objetos (POO)**: Uso extensivo de clases, herencia (`Usuario` -> `Admin`, `Cliente`) y composición (`Carrito`, `Catalogo`).
*   **Persistencia de Datos**: Lectura y escritura de archivos (`.txt`) para mantener el estado del catálogo y registrar las ventas.
*   **Manejo de Excepciones**: Implementación de errores personalizados en `excepciones.py` (`ProductoNoEncontradoError`, `CantidadInvalidaError`) para un control de flujo seguro.
*   **Modularidad**: Separación lógica del código en archivos específicos para facilitar el mantenimiento.

## 🛠️ Funciones y Utilidades Destacadas

Se han creado herramientas específicas en `utils.py` para potenciar la lógica de negocio:

*   **`normalizar(texto)`**: Una potente función que limpia el texto eliminando acentos y diacríticos, permitiendo búsquedas flexibles (ej. buscar "pantalon" encontrará "Pantalón").
*   **`obtener_correlativo_formateado()`**: Sistema de auto-incremento que gestiona los números de boleta, asegurando que sean únicos y tengan el formato correcto (ej. `000001`).

## 📂 Estructura del Sistema

El proyecto está organizado de la siguiente manera:

*   `main.py`: 🏁 Punto de entrada. Inicia la aplicación y permite seleccionar el rol.
*   `clases.py`: 🧠 Contiene la lógica de negocio (`Producto`, `Catalogo`, `Carrito`, `Usuario`, `Admin`, `Cliente`).
*   `utils.py`: 🔧 Funciones auxiliares y herramientas de formato.
*   `excepciones.py`: ⚠️ Definición de errores propios de la tienda.
*   `constantes.py`: 📍 Rutas absolutas a los archivos de datos.
*   `catalogo.txt`: 📦 Base de datos de productos.
*   `boleta.txt`: 🧾 Registro histórico de ventas.
*   `boleta_temporal.txt`: 🧾 Almacenamiento temporal de la boleta actual por si el cliente la desea visualizar.

## ▶️ Cómo Ejecutar

Asegúrate de tener Python instalado. Abre tu terminal en la carpeta del proyecto y ejecuta:

```bash
python main.py
```

Sigue las instrucciones en pantalla para navegar por los menús.

---
Hecho con ❤️ por GatoPobre 