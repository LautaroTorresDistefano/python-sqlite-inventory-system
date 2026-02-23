# 📦 Sistema de Gestión de Inventario (Python & SQLite)

Un sistema CRUD (Crear, Leer, Actualizar, Eliminar) desarrollado en Python para la gestión de inventarios, utilizando SQLite como motor de base de datos. 

Este proyecto fue diseñado con una perspectiva orientada a los datos, priorizando la **calidad de la información** desde el momento del ingreso y la **eficiencia en la extracción** para la toma de decisiones.

## 🚀 Características Principales

* **Integridad de Datos (Data Quality):** Implementación de un módulo robusto de validaciones (`Validaciones.py`) que previene el ingreso de datos nulos, strings vacíos o valores numéricos ilógicos (ej. precios o cantidades negativas), asegurando que la base de datos se mantenga limpia y confiable.
* **Consultas SQL Optimizadas:** La lógica de filtrado (como el reporte de stock crítico) está delegada al motor de SQLite mediante sentencias parametrizadas, evitando la sobrecarga de memoria en Python y previniendo ataques de Inyección SQL.
* **Actualización Dinámica:** Generación de sentencias `UPDATE` en tiempo de ejecución, permitiendo modificar únicamente los campos seleccionados por el usuario.
* **Arquitectura Modular:** El código está separado en lógica principal, interacción con la base de datos y validaciones, facilitando su mantenimiento y escalabilidad.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.14.2
* **Base de Datos:** SQLite3 (Librería estándar)
* **Paradigma:** Programación Estructurada y Modular

## ⚙️ Instrucciones de Uso

1. Clonar este repositorio en tu máquina local:
   ```bash
   git clone [https://github.com/LautaroTorresDistefano/python-sqlite-inventory-system.git](https://github.com/LautaroTorresDistefano/python-sqlite-inventory-system.git)
