# Reto Clase B - Categoriza estos Programas

## Tiempo estimado: 30 minutos
## Herramienta recomendada: VSCode, Thonny

## Descripción

Existen miles de programas y lenguajes de programación en el mundo. ¿Cómo se clasifican? En esta clase, vamos a entender las diferencias entre:

- **Lenguajes de alto nivel vs bajo nivel**: ¿Qué tan cerca está el código del lenguaje de máquina?
- **Compilados vs Interpretados**: ¿Se compila a código de máquina primero, o se ejecuta línea por línea?
- **Sistemas Operativos vs Aplicaciones**: ¿Qué controla la máquina, qué corre sobre ella?

## Guión para el Profesor (Live Coding)

### Paso 1: Presenta una lista de programas y lenguajes
Muestra visualmente una lista de 20 elementos: Python, C, Java, Windows, Chrome, Assembly, Linux, Photoshop, JavaScript, Rust, etc.

### Paso 2: Crea una estructura de datos para categorizar
En Python, crea diccionarios o listas para guardar cada programa con sus características.

### Paso 3: Define las categorías claramente
Escribe las características de cada categoría como variables o comentarios.

### Paso 4: Crea una función que analiza un programa (AVANZADO)
Define funciones que clasifiquen programas según sus características.

### Paso 5: Ejecuta el programa y muestra los resultados
Imprime las clasificaciones de forma clara y organizada.

### Paso 6: Pide a estudiantes que sugieran nuevos programas
Agrégalos a la estructura e imprime de nuevo.

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 1, Clase B
# Tema: Categorización de Programas y Lenguajes
# Herramienta: VSCode o Thonny

# === PASO 1 ===
# Lista de programas y lenguajes que vamos a categorizar

programas = [
    "Python",
    "C",
    "Windows",
    "Chrome",
    "Java",
    "JavaScript",
    "Assembly",
    "Linux",
    "Photoshop",
    "Rust",
]

# === PASO 2 ===
# Definimos qué significa cada categoría

print("¿Qué significa cada categoría?")
print("=" * 60)
print("\nLENGUAJE DE ALTO NIVEL:")
print("  - Se parece a lenguaje humano")
print("  - Ejemplos: Python, Java, JavaScript")
print("  - Ventaja: Fácil de leer y escribir")
print("  - Desventaja: Puede ser más lento")

print("\nLENGUAJE DE BAJO NIVEL:")
print("  - Se parece a lenguaje de máquina")
print("  - Ejemplos: Assembly, C")
print("  - Ventaja: Muy rápido y eficiente")
print("  - Desventaja: Difícil de escribir y entender")

print("\nLENGUAJE COMPILADO:")
print("  - Se compila a código de máquina primero (paso extra)")
print("  - Ejemplos: C, Java, Rust")
print("  - Ventaja: Muy rápido en ejecución")
print("  - Desventaja: Tarda más en prepararse para ejecutar")

print("\nLENGUAJE INTERPRETADO:")
print("  - Se ejecuta línea por línea directamente")
print("  - Ejemplos: Python, JavaScript")
print("  - Ventaja: Rápido para empezar a ejecutar")
print("  - Desventaja: Más lento en ejecución")

print("\nSISTEMA OPERATIVO:")
print("  - Controla toda la computadora")
print("  - Ejemplos: Windows, Linux, macOS")

print("\nAPLICACIÓN:")
print("  - Programa que corre sobre un Sistema Operativo")
print("  - Ejemplos: Chrome, Photoshop, Visual Studio Code")

# === PASO 3 ===
# Creamos un diccionario para guardar la información de cada programa

print("\n\n" + "=" * 60)
print("CATEGORIZACIÓN DE PROGRAMAS")
print("=" * 60 + "\n")

# Diccionario: nombre del programa -> características
categorias = {
    "Python": {
        "nivel": "Alto",
        "tipo": "Interpretado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje moderno, fácil de aprender"
    },
    "C": {
        "nivel": "Bajo",
        "tipo": "Compilado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje antiguo, muy rápido"
    },
    "Windows": {
        "nivel": "Bajo/Medio",
        "tipo": "Compilado",
        "categoria": "Sistema Operativo",
        "descripcion": "Sistema operativo de Microsoft"
    },
    "Chrome": {
        "nivel": "Alto",
        "tipo": "Compilado/Interpretado Mix",
        "categoria": "Aplicación",
        "descripcion": "Navegador web de Google"
    },
    "Java": {
        "nivel": "Alto",
        "tipo": "Compilado a Bytecode",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje muy usado en empresas"
    },
    "JavaScript": {
        "nivel": "Alto",
        "tipo": "Interpretado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje de los navegadores web"
    },
    "Assembly": {
        "nivel": "Muy Bajo",
        "tipo": "Compilado (casi directamente)",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Se parece mucho a código de máquina"
    },
    "Linux": {
        "nivel": "Bajo/Medio",
        "tipo": "Compilado",
        "categoria": "Sistema Operativo",
        "descripcion": "Sistema operativo de código abierto"
    },
    "Photoshop": {
        "nivel": "Alto",
        "tipo": "Compilado",
        "categoria": "Aplicación",
        "descripcion": "Editor de imágenes de Adobe"
    },
    "Rust": {
        "nivel": "Medio",
        "tipo": "Compilado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje moderno, seguro y rápido"
    },
}

# === PASO 4 ===
# Imprimimos la información de cada programa

for nombre, info in categorias.items():
    print(f"\n{nombre}:")
    print(f"  - Nivel: {info['nivel']}")
    print(f"  - Tipo: {info['tipo']}")
    print(f"  - Categoría: {info['categoria']}")
    print(f"  - Descripción: {info['descripcion']}")

# === PASO 5 ===
# Contamos cuántos hay de cada tipo

print("\n\n" + "=" * 60)
print("ESTADÍSTICAS")
print("=" * 60 + "\n")

lenguajes = 0
sistemas = 0
aplicaciones = 0

for nombre, info in categorias.items():
    if info['categoria'] == "Lenguaje de Programación":
        lenguajes += 1
    elif info['categoria'] == "Sistema Operativo":
        sistemas += 1
    elif info['categoria'] == "Aplicación":
        aplicaciones += 1

print(f"Lenguajes de Programación: {lenguajes}")
print(f"Sistemas Operativos: {sistemas}")
print(f"Aplicaciones: {aplicaciones}")
print(f"Total: {lenguajes + sistemas + aplicaciones}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 1, Clase B
# Tema: Categorización de Programas y Lenguajes
# Herramienta: VSCode o Thonny

# === PASO 1 ===
# Lista de programas y lenguajes que vamos a categorizar

programas = [
    "Python",
    "C",
    "Windows",
    "Chrome",
    "Java",
    "JavaScript",
    "Assembly",
    "Linux",
    "Photoshop",
    "Rust",
]

# === PASO 2 ===
# Definimos qué significa cada categoría

print("¿Qué significa cada categoría?")
print("=" * 60)
print("\nLENGUAJE DE ALTO NIVEL:")
print("  - Se parece a lenguaje humano")
print("  - Ejemplos: Python, Java, JavaScript")
print("  - Ventaja: Fácil de leer y escribir")
print("  - Desventaja: Puede ser más lento")

print("\nLENGUAJE DE BAJO NIVEL:")
print("  - Se parece a lenguaje de máquina")
print("  - Ejemplos: Assembly, C")
print("  - Ventaja: Muy rápido y eficiente")
print("  - Desventaja: Difícil de escribir y entender")

print("\nLENGUAJE COMPILADO:")
print("  - Se compila a código de máquina primero (paso extra)")
print("  - Ejemplos: C, Java, Rust")
print("  - Ventaja: Muy rápido en ejecución")
print("  - Desventaja: Tarda más en prepararse para ejecutar")

print("\nLENGUAJE INTERPRETADO:")
print("  - Se ejecuta línea por línea directamente")
print("  - Ejemplos: Python, JavaScript")
print("  - Ventaja: Rápido para empezar a ejecutar")
print("  - Desventaja: Más lento en ejecución")

print("\nSISTEMA OPERATIVO:")
print("  - Controla toda la computadora")
print("  - Ejemplos: Windows, Linux, macOS")

print("\nAPLICACIÓN:")
print("  - Programa que corre sobre un Sistema Operativo")
print("  - Ejemplos: Chrome, Photoshop, Visual Studio Code")

# === PASO 3 ===
# Creamos un diccionario para guardar la información de cada programa

print("\n\n" + "=" * 60)
print("CATEGORIZACIÓN DE PROGRAMAS")
print("=" * 60 + "\n")

# Diccionario: nombre del programa -> características
categorias = {
    "Python": {
        "nivel": "Alto",
        "tipo": "Interpretado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje moderno, fácil de aprender"
    },
    "C": {
        "nivel": "Bajo",
        "tipo": "Compilado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje antiguo, muy rápido"
    },
    "Windows": {
        "nivel": "Bajo/Medio",
        "tipo": "Compilado",
        "categoria": "Sistema Operativo",
        "descripcion": "Sistema operativo de Microsoft"
    },
    "Chrome": {
        "nivel": "Alto",
        "tipo": "Compilado/Interpretado Mix",
        "categoria": "Aplicación",
        "descripcion": "Navegador web de Google"
    },
    "Java": {
        "nivel": "Alto",
        "tipo": "Compilado a Bytecode",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje muy usado en empresas"
    },
    "JavaScript": {
        "nivel": "Alto",
        "tipo": "Interpretado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje de los navegadores web"
    },
    "Assembly": {
        "nivel": "Muy Bajo",
        "tipo": "Compilado (casi directamente)",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Se parece mucho a código de máquina"
    },
    "Linux": {
        "nivel": "Bajo/Medio",
        "tipo": "Compilado",
        "categoria": "Sistema Operativo",
        "descripcion": "Sistema operativo de código abierto"
    },
    "Photoshop": {
        "nivel": "Alto",
        "tipo": "Compilado",
        "categoria": "Aplicación",
        "descripcion": "Editor de imágenes de Adobe"
    },
    "Rust": {
        "nivel": "Medio",
        "tipo": "Compilado",
        "categoria": "Lenguaje de Programación",
        "descripcion": "Lenguaje moderno, seguro y rápido"
    },
}

# === PASO 4 ===
# Imprimimos la información de cada programa

for nombre, info in categorias.items():
    print(f"\n{nombre}:")
    print(f"  - Nivel: {info['nivel']}")
    print(f"  - Tipo: {info['tipo']}")
    print(f"  - Categoría: {info['categoria']}")
    print(f"  - Descripción: {info['descripcion']}")

# === PASO 5 ===
# Contamos cuántos hay de cada tipo

print("\n\n" + "=" * 60)
print("ESTADÍSTICAS")
print("=" * 60 + "\n")

lenguajes = 0
sistemas = 0
aplicaciones = 0

for nombre, info in categorias.items():
    if info['categoria'] == "Lenguaje de Programación":
        lenguajes += 1
    elif info['categoria'] == "Sistema Operativo":
        sistemas += 1
    elif info['categoria'] == "Aplicación":
        aplicaciones += 1

print(f"Lenguajes de Programación: {lenguajes}")
print(f"Sistemas Operativos: {sistemas}")
print(f"Aplicaciones: {aplicaciones}")
print(f"Total: {lenguajes + sistemas + aplicaciones}")

# === PASO 6 (INTERACTIVO) ===
# El estudiante agrega su propio programa

print("\n\n" + "=" * 60)
print("AÑADE TU PROPIO PROGRAMA")
print("=" * 60 + "\n")

nuevo_nombre = input("¿Nombre del programa? ")
nuevo_nivel = input("¿Nivel (Alto/Bajo/Medio)? ")
nuevo_tipo = input("¿Tipo (Compilado/Interpretado/Mix)? ")
nueva_categoria = input("¿Categoría (Lenguaje/Sistema/Aplicación)? ")
nueva_descripcion = input("¿Descripción breve? ")

# Añadir al diccionario
categorias[nuevo_nombre] = {
    "nivel": nuevo_nivel,
    "tipo": nuevo_tipo,
    "categoria": nueva_categoria,
    "descripcion": nueva_descripcion
}

print(f"\n'{nuevo_nombre}' ha sido agregado al registro.")
print(f"Total de programas ahora: {len(categorias)}")
```

## Preguntas para la Clase

1. **¿Por qué Python es más fácil de aprender que C, si ambos son lenguajes de programación?**
   - Respuesta esperada: Python está más cerca del lenguaje humano (alto nivel), C está más cerca del lenguaje de máquina (bajo nivel).

2. **Si JavaScript es interpretado, ¿por qué los navegadores web son rápidos?**
   - Respuesta esperada: Los navegadores modernos tienen compiladores "just-in-time" (JIT) que hacen que JavaScript sea más rápido. También Chrome está escrito en C++, que es compilado.

3. **¿Cuál es la diferencia entre un "Sistema Operativo" y una "Aplicación"?**
   - Respuesta esperada: El SO controla la máquina física. Las aplicaciones corren sobre el SO y NO pueden acceder directamente al hardware.

4. **¿Qué lenguajes de programación usados en clase son compilados vs interpretados?**
   - En nuestra clase: Python es interpretado. C es compilado.

5. **Si tuvieras que elegir entre aprender un lenguaje compilado o interpretado primero, ¿cuál elegirías y por qué?**
   - Respuesta esperada: Interpretado (como Python) porque es más fácil y rápido ver resultados. Luego aprendes compilados para velocidad.

## Variación Avanzada (si hay tiempo)

Si terminan rápido, pueden hacer esto:

### Reto Avanzado: Crear un "Clasificador Inteligente"

```python
# Función que clasifica automáticamente
def clasificar_programa(nombre, caracteristicas):
    """
    Clasifica un programa basado en sus características.
    
    Parámetros:
    - nombre: string con el nombre
    - caracteristicas: diccionario con propiedades
    
    Retorna: un resumen de clasificación
    """
    resumen = f"\n{nombre}:\n"
    
    for clave, valor in caracteristicas.items():
        resumen += f"  {clave.upper()}: {valor}\n"
    
    return resumen

# Usar la función
resultado = clasificar_programa("Python", {
    "nivel": "Alto",
    "tipo": "Interpretado",
    "categoria": "Lenguaje",
})

print(resultado)

# Hacer lo mismo para varios programas
lista_programas = [
    ("Python", {"nivel": "Alto", "tipo": "Interpretado"}),
    ("C", {"nivel": "Bajo", "tipo": "Compilado"}),
    ("Java", {"nivel": "Alto", "tipo": "Compilado a Bytecode"}),
]

print("\n\nCLASIFICACIÓN AUTOMÁTICA DE TODOS:")
print("=" * 60)

for nombre, caracteres in lista_programas:
    print(clasificar_programa(nombre, caracteres))
```

