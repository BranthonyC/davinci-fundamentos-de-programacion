# 🎯 Reto Clase A - Del Código Repetido a la Función

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Python Tutor / VSCode

## 📋 Descripción
Este reto es el corazón de por qué existen las funciones: **eliminar repetición**.

Los estudiantes ven un programa que hace lo mismo 3 veces (por ejemplo, convertir temperaturas de Celsius a Fahrenheit). Es un caos de líneas duplicadas. El profesor, EN VIVO, **refactoriza** ese código:
1. Identifica el patrón repetido
2. Crea una función que encapsula ese patrón
3. Reemplaza cada bloque duplicado con una llamada a la función
4. Muestra cómo una función ahorra líneas y hace el código legible

Esto es **visceral**: los estudiantes VEN el antes y después y entienden inmediatamente por qué las funciones son poderosas.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Muestra el problema
"Miren este código. ¿Qué hace? Convierte temperaturas de Celsius a Fahrenheit. ¿Lo ven?"

```python
# CÓDIGO CON REPETICIÓN (MALO)
celsius1 = 0
fahrenheit1 = (celsius1 * 9/5) + 32
print(f"{celsius1}°C = {fahrenheit1}°F")

celsius2 = 100
fahrenheit2 = (celsius2 * 9/5) + 32
print(f"{celsius2}°C = {fahrenheit2}°F")

celsius3 = 37
fahrenheit3 = (celsius3 * 9/5) + 32
print(f"{celsius3}°C = {fahrenheit3}°F")
```

Pausa. Pregunta: "¿Qué está repetido aquí?"

### Paso 2: Identifica el patrón
"La fórmula (celsius * 9/5) + 32 aparece TRES veces. El print aparece TRES veces. Si quiero agregar más temperaturas, ¿hago copy-paste 100 veces?"

### Paso 3: Define la función en vivo
"Voy a crear una función que encapsule este patrón."

```python
def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
```

Explica: "Nombre: celsius_a_fahrenheit (qué hace). Parámetro: celsius (qué recibe). Return: el resultado."

### Paso 4: Reemplaza las llamadas duplicadas
"Ahora, en lugar de escribir la fórmula 3 veces, llamo a la función."

```python
def celsius_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

# Ahora simplemente llamamos
temperatura1 = celsius_a_fahrenheit(0)
print(f"0°C = {temperatura1}°F")

temperatura2 = celsius_a_fahrenheit(100)
print(f"100°C = {temperatura2}°F")

temperatura3 = celsius_a_fahrenheit(37)
print(f"37°C = {temperatura3}°F")
```

### Paso 5: Refactoriza aún más
"Podemos hacer esto aún más elegante. El print también es repetido."

```python
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def mostrar_temperatura(celsius):
    fahrenheit = celsius_a_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")

# Ahora todo es limpio
mostrar_temperatura(0)
mostrar_temperatura(100)
mostrar_temperatura(37)
```

### Paso 6: Comparación visual
"Miren: el código original tenía 10 líneas con repetición. Ahora tenemos 3 líneas principales. ¡Mucho más fácil de mantener!"

### Paso 7: Reflexión
"¿Qué pasa si mañana descubrimos que la fórmula estaba mal? En el primer código, hay que corregir 3 lugares. En el segundo, solo 1 función. ¡Eso es abstracción!"

## 💻 Código Inicio (escribir en vivo)

```python
# VERSIÓN INICIAL CON REPETICIÓN
celsius1 = 0
fahrenheit1 = (celsius1 * 9/5) + 32
print(f"{celsius1}°C = {fahrenheit1}°F")

celsius2 = 100
fahrenheit2 = (celsius2 * 9/5) + 32
print(f"{celsius2}°C = {fahrenheit2}°F")

celsius3 = 37
fahrenheit3 = (celsius3 * 9/5) + 32
print(f"{celsius3}°C = {fahrenheit3}°F")
```

## ✅ Solución Esperada

```python
# VERSIÓN REFACTORIZADA CON FUNCIONES
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def mostrar_temperatura(celsius):
    fahrenheit = celsius_a_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")

# Ahora todo es limpio y mantenible
mostrar_temperatura(0)
mostrar_temperatura(100)
mostrar_temperatura(37)

# OUTPUT ESPERADO:
# 0°C = 32.0°F
# 100°C = 212.0°F
# 37°C = 98.6°F
```

## 🤔 Preguntas para la Clase
- ¿Cuántas líneas tenía el código original? ¿Cuántas tiene la versión refactorizada?
- ¿Qué hubiera pasado si quisiéramos convertir 100 temperaturas diferentes?
- ¿Podemos reutilizar la función celsius_a_fahrenheit en otro programa?
- ¿Qué nombres son más descriptivos: temperatura1, temperatura2, temperatura3 o simplemente llamar a mostrar_temperatura()?
- ¿Dónde apariría el beneficio de las funciones si hubiera 1000 líneas de código repetidas?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguemos más conversiones:
```python
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def celsius_a_kelvin(celsius):
    return celsius + 273.15

def mostrar_conversiones(celsius):
    f = celsius_a_fahrenheit(celsius)
    k = celsius_a_kelvin(celsius)
    print(f"{celsius}°C = {f}°F = {k}K")

# Prueben:
mostrar_conversiones(0)
mostrar_conversiones(100)
```

¿Ven cómo las funciones pequeñas y enfocadas se pueden combinar para hacer cosas más complejas?

