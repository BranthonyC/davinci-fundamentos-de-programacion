# Recurso: Introducción a Python

## ¿Por qué Python para Fundamentos de Programación?

1. **Sintaxis clara** - Legible como pseudocódigo
2. **Flexible** - Funciona para casi cualquier problema
3. **Comunidad enorme** - Ayuda fácil de encontrar
4. **Múltiples aplicaciones** - Web, AI, ciencia datos, automatización
5. **Empleabilidad** - Las empresas buscan Python developers

## Instalación

### Windows
1. Descarga desde python.org
2. Ejecuta el installer
3. **IMPORTANTE:** Marca "Add Python to PATH"
4. Verifica: Abre cmd y escribe `python --version`

### macOS
```bash
# Usando Homebrew
brew install python3
python3 --version
```

### Linux
```bash
sudo apt install python3
python3 --version
```

### Alternativa: Google Colab (sin instalar)
- Ve a colab.research.google.com
- Haz login con Google
- Nuevo notebook → Comienza a escribir

## Tu Primer Programa

```python
# Comentario: esto no se ejecuta
print("Hola Mundo")
```

**Línea por línea:**
- `#` inicia un comentario (ignorado)
- `print()` es una función que muestra texto
- `"Hola Mundo"` es el texto a mostrar

## Variaciones

```python
# Múltiples líneas
print("Hola")
print("Mundo")

# Imprimir números
print(42)

# Imprimir el resultado de una operación
print(5 + 3)  # Muestra: 8

# Texto y números combinados
print("El resultado es " + str(8))
```

## Conceptos Clave

### Función
- Un bloque de código reutilizable
- Ejemplo: `print()` es una función que muestra cosas

### Argumentos
- Información que le das a una función
- Ejemplo: `print("Hola")` - "Hola" es el argumento

### Salida (Output)
- Lo que el programa muestra
- Generado por `print()`

## Estructura de un Programa Python

```python
# 1. Importar librerías (si necesitas)
# import math

# 2. Definir funciones (lo veremos después)
# def saludar():
#     print("Hola")

# 3. Código principal
print("Mi primer programa")
print("¡Estoy programando!")
```

## Recursos

- **Documentación oficial:** python.org/docs
- **Tutorial interactivo:** codecademy.com
- **Prácticas:** codewars.com (Python)
- **Comunidad:** stackoverflow.com (busca Python)

