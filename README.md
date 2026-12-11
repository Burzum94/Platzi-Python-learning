# 🐍 Platzi Python Learning — Fundamentos, Estructuras y POO

> **Colección completa de ejercicios, módulos de aprendizaje, manejo de estructuras de datos, programación orientada a objetos (POO) y retos de lógica desarrollados en Platzi.**

---

## 📌 1. Sobre el repositorio

Este repositorio guarda la consolidación práctica de conceptos fundamentales y avanzados del lenguaje **Python 3**. A través de scripts modulares guardados directamente en la raíz del proyecto, se explora desde la sintaxis básica e interpretación de tipos de datos, pasando por estructuras de control y colecciones complejas, hasta llegar a la modularización, tratamiento defensivo de errores y programación orientada a objetos.

### 🌟 Pilares del Aprendizaje
* **Fundamentos Sólidos:** Sintaxis limpia, variables, casting de tipos y manipulación de cadenas (`Variables.py`, `Operadores.py`, `strings.py`).
* **Lógica y Control:** Estructuras condicionales y bucles de iteración `for` y `while` (`condicionales.py`, `Bucles.py`, `Exceciones.py`).
* **Estructuras de Datos Nativas:** Colecciones (`Listas.py`, `Tuplas.py`, `Diccionarios.py` y `Sets.py`).
* **Modularización y Abstracción:** Creación de funciones reutilizables, importación de módulos y clases en POO (`Funciones.py`, `Modulos.py`, `clases.py`).
* **Resolución de Retos:** Aplicación práctica mediante scripts de desafíos algorítmicos (`Retos.py`, `Reto2.py`, `Reto3.py`).

## 📂 2. Catálogo estructurado de archivos del repositorio

| Archivo | Categoría | Descripción Técnica |
| :--- | :--- | :--- |
| 📄 `hola_mundo.py` | **Fundamentos** | Primer script de verificación del entorno e impresión estándar por consola. |
| 📄 `Variables.py` | **Fundamentos** | Asignación de variables, ámbitos, convención de nombres y conversión de tipos (*casting*). |
| 📄 `Operadores.py` | **Fundamentos** | Operadores aritméticos, de comparación (`==`, `!=`, `<`, `>`) y lógicos (`and`, `or`, `not`). |
| 📄 `strings.py` | **Fundamentos** | Formateo de cadenas, concatenación, *indexing*, *slicing* y métodos nativos (`upper`, `lower`, `replace`). |
| 📄 `condicionales.py` | **Control de Flujo** | Evaluaciones de toma de decisiones jerárquicas con estructuras `if`, `elif` y `else`. |
| 📄 `Bucles.py` | **Control de Flujo** | Iteraciones definidas con `for` (recorriendo rangos y secuencias) e indefinidas con `while`. |
| 📄 `Exceciones.py` | **Control de Flujo** | Manejo defensivo de errores y prevención de cierres inesperados usando bloques `try...except`. |
| 📄 `Listas.py` | **Estructuras de Datos** | Arreglos dinámicos mutables, indexing, ordenamiento y métodos (`append`, `pop`, `insert`, `sort`). |
| 📄 `Tuplas.py` | **Estructuras de Datos** | Secuencias inmutables de elementos de acceso rápido para protección de datos fijos. |
| 📄 `Diccionarios.py` | **Estructuras de Datos** | Tablas hash clave-valor (`Dict`), búsqueda en O(1), métodos (`keys`, `values`, `items`). |
| 📄 `Sets.py` | **Estructuras de Datos** | Conjuntos de elementos únicos no ordenados y operaciones matemáticas (`union`, `intersection`, `difference`). |
| 📄 `Funciones.py` | **Modularidad** | Definición de subrutinas con `def`, parámetros por defecto, argumentos posicionales y retorno con `return`. |
| 📄 `Modulos.py` | **Modularidad** | Reutilización de código mediante la importación de librerías nativas (`math`, `random`, `sys`). |
| 📄 `clases.py` | **POO** | Paradigma Orientado a Objetos: Clases, método constructor `__init__`, atributos y métodos de instancia. |
| 📄 `Retos.py` | **Algoritmos** | Primer conjunto de desafíos prácticos para afianzar el pensamiento lógico. |
| 📄 `Reto2.py` | **Algoritmos** | Retos intermedios con combinación de condicionales y ciclos iterativos. |
| 📄 `Reto3.py` | **Algoritmos** | Desafíos avanzados integrando estructuras de datos complejas y funciones. |

---

## 💡 3. Módulos y Código Destacado

<details open>
<summary><b>1. 🐍 Manejo de Estructuras de Datos (`Listas.py`, `Diccionarios.py`, `Sets.py`)</b></summary>
<br>

> **Descripción:** Ejemplo práctico del manejo mutable de elementos y la optimización de búsquedas con colecciones en Python.

```python
# --- 📌 Listas Mutables ---
frutas = ["manzana", "banana", "cereza"]
frutas.append("pera")
print(f"Lista de frutas: {frutas}")

# --- 📌 Diccionarios Clave-Valor ---
estudiante = {
    "nombre": "Gonzalo",
    "curso": "Python Platzi",
    "activo": True
}
print(f"Estudiante: {estudiante['nombre']} | Curso: {estudiante['curso']}")

# --- 📌 Sets (Elementos Únicos sin Duplicados) ---
numeros_unicos = {1, 2, 3, 3, 4, 4, 5}
print(f"Set filtrado automáticamente: {numeros_unicos}") # {1, 2, 3, 4, 5}
```
</details>

<details>
<summary><b>2. ⚙️ Programación Orientada a Objetos (`clases.py`)</b></summary>
<br>

> **Descripción:** Encapsulamiento y creación de plantillas de objetos mediante la definición de clases y constructores.

```python
class Persona:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

    def saludar(self) -> str:
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."

# Instanciación de objetos
usuario1 = Persona("Gonzalo", 30)
print(usuario1.saludar())
```
</details>

<details>
<summary><b>3. 🛡️ Control Defensivo de Excepciones (`Exceciones.py`)</b></summary>
<br>

> **Descripción:** Captura elegante de errores de ejecución para asegurar la estabilidad del programa.

```python
def division_segura(a: float, b: float) -> float:
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        print("❌ Error: No se puede dividir entre cero.")
        return 0.0
    except TypeError:
        print("❌ Error: Los valores ingresados deben ser numéricos.")
        return 0.0

print(division_segura(10, 2))
print(division_segura(10, 0))
```
</details>

<details>
<summary><b>4. 🧩 Retos de Lógica Algorítmica (`Retos.py`, `Reto2.py`, `Reto3.py`)</b></summary>
<br>

> **Descripción:** Resolución de ejercicios prácticos para ejercitar la descomposición de problemas en pequeños bloques de código.

```python
# Ejemplo de iteración y filtrado condicional
numeros = [12, 45, 78, 23, 56, 89, 90]
pares = [n for n in numeros if n % 2 == 0]

print(f"Números pares filtrados: {pares}")
```
</details>

---

## 💡 4. Retos de Lógica

<details open>
<summary><b>💱 1. Conversor de Monedas Multidivisa</b></summary>
<br>

> **Descripción:** Script interactivo que convierte montos de moneda local (COP, MXN, ARS) a Dólares (USD) aplicando condicionales y funciones reutilizables.

```python
def convertir(tipo_pesos: str, valor_dolar: float) -> None:
    pesos = float(input(f"¿Cuántos pesos {tipo_pesos} tienes?: "))
    dolares = round(pesos / valor_dolar, 2)
    print(f"💰 Tienes ${dolares} USD")

menu = '''
💵 BIENVENIDO AL CONVERSOR DE MONEDAS 💵

1 - Pesos Colombianos (COP)
2 - Pesos Mexicanos (MXN)
3 - Pesos Argentinos (ARS)

Elige una opción: '''

opcion = input(menu)
if opcion == '1':
    convertir("colombianos", 3900.0)
elif opcion == '2':
    convertir("mexicanos", 17.5)
elif opcion == '3':
    convertir("argentinos", 850.0)
else:
    print("⚠️ Por favor ingresa una opción válida.")
```

</details>

<details>
<summary><b>🎮 2. Juego: Piedra, Papel o Tijera (vs Computadora)</b></summary>
<br>

> **Descripción:** Juego CLI donde el usuario compite contra la computadora usando el módulo `random` para la selección aleatoria de la máquina y control de turnos.

```python
import random

opciones = ('piedra', 'papel', 'tijera')
victorias_usuario = 0
victorias_cpu = 0

while victorias_usuario < 2 and victorias_cpu < 2:
    user_option = input("\n👉 Elige piedra, papel o tijera: ").lower()
    if user_option not in opciones:
        print("⚠️ Opción no válida")
        continue

    computer_option = random.choice(opciones)
    print(f"🤖 La computadora eligió: {computer_option}")

    if user_option == computer_option:
        print("🤝 ¡Empate!")
    elif (user_option == 'piedra' and computer_option == 'tijera') or \
         (user_option == 'papel' and computer_option == 'pie' + 'dra') or \
         (user_option == 'tijera' and computer_option == 'papel'):
        print("🎉 ¡Ganaste este turno!")
        victorias_usuario += 1
    else:
        print("💻 La computadora gana este turno.")
        victorias_cpu += 1

    print(f"📊 Marcador -> Tú: {victorias_usuario} | CPU: {victorias_cpu}")
```

</details>

<details>
<summary><b>🔐 3. Generador de Contraseñas Seguras</b></summary>
<br>

> **Descripción:** Genera contraseñas aleatorias robustas combinando mayúsculas, minúsculas, números y caracteres especiales mediante el módulo `random`.

```python
import random

def generar_contrasena(longitud: int = 16) -> str:
    mayusculas = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
    minusculas = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
    simbolos = ['!', '#', '$', '%', '&', '/', '(', ')', '?']
    numeros = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']

    caracteres = mayusculas + minusculas + simbolos + numeros
    contrasena = []

    for _ in range(longitud):
        caracter_random = random.choice(caracteres)
        contrasena.append(caracter_random)

    return "".join(contrasena)

def run():
    nueva_pass = generar_contrasena(16)
    print(f"🔑 Tu nueva contraseña segura es: {nueva_pass}")

if __name__ == '__main__':
    run()
```

</details>

<details>
<summary><b>📋 4. Gestor de Tareas Interactivo (CLI CRUD)</b></summary>
<br>

> **Descripción:** Administración de tareas en memoria utilizando diccionarios y listas. Permite crear, listar y cambiar estados de tareas.

```python
tareas = []

def agregar_tarea(nombre: str) -> None:
    tareas.append({"id": len(tareas) + 1, "nombre": nombre, "completada": False})
    print(f"✅ Tarea '{nombre}' agregada con éxito.")

def listar_tareas() -> None:
    print("\n--- 📋 LISTA DE TAREAS ---")
    if not tareas:
        print("No hay tareas registradas.")
        return
    for t in tareas:
        estado = "🟢 Completada" if t["completada"] else "🔴 Pendiente"
        print(f"[{t['id']}] {t['nombre']} - {estado}")
```

</details>

---

## ⚡ 5. Instrucciones de Ejecución

### Prerrequisitos
* Tener instalado **Python 3.10** o superior en tu sistema operativo.

### Comandos de Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Burzum94/Platzi-Python-learning
   ```

2. **Ingresar al directorio:**
   ```bash
   cd Platzi-Python-learning
   ```

3. **Ejecutar cualquier script individual:**
   ```bash
   # En Linux / macOS:
   python3 Listas.py
   python3 clases.py
   python3 Retos.py

   # En Windows:
   python Listas.py
   # O usando el lanzador nativo de Windows:
   py clases.py
   ```

---

## 🏆 6. Checklist de Logros y Proyección

- [x] **Variables y Tipos de Datos Primitivos** (`Variables.py`, `strings.py`)
- [x] **Operadores y Expresiones Lógicas** (`Operadores.py`)
- [x] **Estructuras de Control Condicional e Iterativo** (`condicionales.py`, `Bucles.py`)
- [x] **Manejo Defensivo de Excepciones** (`Exceciones.py`)
- [x] **Dominio de Colecciones:** Listas, Tuplas, Diccionarios y Sets (`Listas.py`, `Tuplas.py`, `Diccionarios.py`, `Sets.py`)
- [x] **Modularización mediante Funciones y Módulos** (`Funciones.py`, `Modulos.py`)
- [x] **Fundamentos de Programación Orientada a Objetos (POO)** (`clases.py`)
- [x] **Solución de Retos de Lógica Algorítmica** (`Retos.py`, `Reto2.py`, `Reto3.py`)
- [ ] **Programación Avanzada POO (Herencia, Polimorfismo, Dunder Methods)**
- [ ] **Manejo de Archivos (I/O) y Persistencia (CSV, JSON, SQLite)**
- [ ] **Entornos Virtuales (`venv`) y Consumo de APIs RESTful (`requests`)**

---

<p align="center">
  <sub>Desarrollado con dedicación por Gonzalo Lizcano durante la Ruta de Aprendizaje de Python en Platzi • 2026</sub>
</p>
