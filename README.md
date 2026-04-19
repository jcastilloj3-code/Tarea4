# Tarea 4 Árbol AVL en Python

## 👥 Integrantes
- **Nombre:** Jorge Mario Romualdo Castillo Jiménez
- **Carnet:** 9490-24-25738
- **Participación:** 100%  


##  Descripción
Este proyecto implementa un programa interactivo en **Python** que permite crear, manipular y visualizar un **Árbol AVL**, el cual extiende la funcionalidad de un **Árbol Binario de Búsqueda (ABB)** mediante **herencia**.  
El programa incluye las operaciones básicas de un árbol (inserción, búsqueda y eliminación), además de la carga de datos desde archivos CSV y la visualización gráfica utilizando **Graphviz**.

---

##  Estructura del proyecto
Tarea4_Jorge
│── main.py          # Menú interactivo (CLI)
│── bst.py           # Clase ABB (Árbol Binario de Búsqueda)
│── avl.py           # Clase AVL que hereda de ABB
│── graphviz_utils.py # Funciones auxiliares (CSV y visualización con Graphviz)
│── README.md        # Documentación del proyecto
│── data/            # Archivos CSV de prueba
│   ├── ejemplo1.csv
│   ├── ejemplo2.csv
│   └── ejemplo3.csv
Tambien lleva añadido un archivo PNG de la prueba hecha por mi persona. 

---

##  Funcionalidades principales
- **Inserción**: agrega un número al árbol AVL y lo balancea automáticamente.  
- **Búsqueda**: localiza un número en el árbol.  
- **Eliminación**: borra un número y reequilibra el árbol.  
- **Carga desde CSV**: lee un archivo CSV y carga sus números en el árbol.  
- **Visualización**: genera un archivo `arbol_avl.png` con la representación gráfica del árbol.  
- **Menú interactivo**: interfaz en consola para ejecutar todas las operaciones.

---

## ⚙️ Requisitos previos
- **Python** 3.13 o superior  
- Librería `graphviz` instalada:
  ```bash
  pip install graphviz

---

##  Ejecución del programa
1. Clonar o descargar el repositorio desde GitHub.

2. Abrir la carpeta Tarea4_Jorge en Visual Studio Code.

3. Ejecutar el programa desde la terminal: python main.py

4. Se mostrará el menú interactivo:
--- MENÚ AVL ---
1. Insertar número
2. Buscar número
3. Eliminar número
4. Cargar desde CSV
5. Visualizar árbol
6. Salir
Seleccione una opción:


## Manual de usuario
 Opción 1: **Insertar número**
Permite ingresar un número manualmente.
El árbol se balancea automáticamente.
Ejemplo: Ingrese número: 25

Opción 2: **Buscar número**
Permite verificar si un número existe en el árbol.
Ejemplo:Ingrese número: 20
Resultado: Encontrado

Opción 3: **Eliminar número**
Elimina un número del árbol si existe.
El árbol se reequilibra automáticamente.
Ejemplo:Ingrese número: 30
Resultado: Número 30 eliminado (si existía).

Opción 4: **Cargar desde CSV**
Carga automáticamente números desde un archivo CSV ubicado en la carpeta data/.
Ejemplo: Nombre del archivo CSV: data/ejemplo1.csv

Opción 5: **Visualizar árbol**
Genera un archivo arbol_avl.png en la carpeta del proyecto.
El gráfico muestra los nodos y sus conexiones.
Ejemplo: Árbol generado en 'arbol_avl.png'

Opción 6: **Salir**
Finaliza el programa.

## Observaciones
La clase AVL extiende a la clase ABB utilizando herencia.

El código está modularizado en diferentes archivos para mayor claridad.

Se incluyen tres archivos CSV de ejemplo en la carpeta data/.