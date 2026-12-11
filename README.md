# 🐍 Python Learning Journey — Platzi 🚀

> **Colección de ejercicios, retos de lógica y programas prácticos desarrollados durante mi ruta de aprendizaje de Python en Platzi.**

---

## 📌 1. Sobre este Repositorio

Bienvenido/a a mi repositorio personal de aprendizaje. Aquí guardo todos los algoritmos, retos de lógica y proyectos construidos durante la ruta de **Fundamentos de Python** y **Lógica de Programación** en **Platzi**.

El objetivo es consolidar las bases del lenguaje a través de la resolución de problemas reales, aplicando buenas prácticas de código (**PEP 8**), modularización con funciones y manejo adecuado de estructuras de datos.

---

## 🗺️ 2. Ruta de Aprendizaje (Mapa Visual)

```mermaid
flowchart TD
    classDef start fill:#121f3d,stroke:#98ca3f,stroke-width:2px,color:#fff;
    classDef module fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#fff;
    classDef logic fill:#312e81,stroke:#818cf8,stroke-width:2px,color:#fff;
    classDef project fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#fff;

    A[🚀 Inicio: Ruta Python Platzi] :::start --> B[📌 Módulo 1: Fundamentos & Sintaxis] :::module
    B --> C[📌 Módulo 2: Estructuras de Control & Flujo] :::module
    C --> D[📌 Módulo 3: Colecciones & Estructuras de Datos] :::module
    D --> E[📌 Módulo 4: Funciones & Modularización] :::module

    B --> P1[🎮 Mini-Proyecto 1: Conversor de Monedas] :::project
    C --> P2[🎲 Mini-Proyecto 2: Juego Piedra, Papel o Tijera] :::project
    D --> P3[🔢 Mini-Proyecto 3: Adivina el Número] :::project
    E --> P4[🔐 Mini-Proyecto 4: Generador de Contraseñas] :::project
    E --> P5[📋 Mini-Proyecto 5: Gestor de Tareas CLI CRUD] :::project

    P1 & P2 & P3 & P4 & P5 --> F[🏆 Dominio de Lógica & Sintaxis Base] :::logic
```

---

## 📂 3. Estructura del Repositorio

```text
platzi-python-learning/
│
├── 📁 01_fundamentos/           # Variables, tipos de datos y operadores
│   ├── 01_variables.py
│   ├── 02_tipos_de_datos.py
│   ├── 03_operadores_aritmeticos.py
│   └── 04_conversor_monedas.py
│
├── 📁 02_control_de_flujo/      # Condicionales (if/elif/else) y bucles (while/for)
│   ├── 01_condicionales.py
│   ├── 02_bucle_while.py
│   ├── 03_bucle_for.py
│   └── 04_juego_piedra_papel_tijera.py
│
├── 📁 03_estructuras_datos/     # Listas, tuplas, diccionarios y conjuntos (sets)
│   ├── 01_listas_y_metodos.py
│   ├── 02_tuplas_inmutables.py
│   ├── 03_diccionarios.py
│   └── 04_adivina_el_numero.py
│
├── 📁 04_funciones_y_modulos/    # Funciones, retornos, scope y módulos
│   ├── 01_funciones_basicas.py
│   ├── 02_generador_contrasenas.py
│   └── 03_gestor_tareas_crud.py
│
│
└── 📄 README.md
```

---

## 💡 4. Proyectos Destacados y Retos de Lógica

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

## 🛠️ 5. Tecnologías y Herramientas

- **Lenguaje:** Python 3.10+
- **Entorno de Desarrollo:** Visual Studio Code (VS Code)
- **Control de Versiones:** Git & GitHub
- **Plataforma Educativa:** Platzi

---

## ⚡ 6. Cómo Ejecutar los Proyectos

### Prerrequisitos
Tener instalado **Python 3.10+** en tu equipo.

### Ejecución en Consola

```bash
# 1. Clona tu repositorio
# git clone <https://github.com/Burzum94/Aprendiendo-python>

# 2. Entra a la carpeta del proyecto
# cd Platzi-Python-learning

# 3. Ejecuta cualquiera de los programas
python Listas.py
# En Windows (si utilizas el launcher nativo):
py Listas.py
```

---

## 🏆 7. Logros y Próximos Pasos

- [x] **Fundamentos de Programación & Sintaxis de Python**
- [x] **Estructuras de Control de Flujo & Condicionales**
- [x] **Colecciones de Datos (Listas, Tuplas, Diccionarios y Sets)**
- [x] **Funciones, Modularización y Manejo de Errores**
- [ ] **POO (Programación Orientada a Objetos) en Python**
- [ ] **Manejo de Archivos (CSV, JSON, txt)**
- [ ] **Entornos Virtuales (venv / pipenv) y Consumo de APIs REST**

---

<p align="center">
  <sub>Creado por Gonzalo Lizcano durante la Ruta de Python en <b>Platzi</b> • 2026</sub>
</p>
