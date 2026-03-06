# 🎯 Reto Clase B - Detección de Errores

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Thonny / Python Tutor

## 📋 Descripción
Los estudiantes reciben 5 programas Python con **errores intencionales**. Su tarea es identificar qué está mal en cada uno. El profesor ejecuta cada programa, muestra el error, y luego lo **corrige en vivo** explicando:
1. ¿Cuál es el error?
2. ¿Por qué Python se queja?
3. ¿Cómo se arregla?
4. ¿Cómo evitar este error en el futuro?

Este reto es especialmente valioso antes del examen porque muchos errores comunes aparecerán en las preguntas.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Explica la dinámica
"Voy a mostrar 5 programas que tienen problemas. Ustedes me dicen: 1) ¿Hay error? 2) ¿Cuál? 3) ¿Cómo lo arreglarías? Luego yo lo corrijo en vivo y explicamos."

### Paso 2: Muestra Programa 1 y ejecuta
```python
# PROGRAMA 1: ERROR DE SINTAXIS
nombre = "Juan
print(nombre)
```
Espera reacción. Muestra el error: `SyntaxError: unterminated string literal`
Explica: "Falta la comilla de cierre. Python no sabe dónde termina el string."
Corrige:
```python
nombre = "Juan"
print(nombre)
```
Ejecuta exitosamente.

### Paso 3: Muestra Programa 2 y ejecuta
```python
# PROGRAMA 2: ERROR DE NOMBRE
edad = 25
print(edád)  # ¡Acento en la variable!
```
Espera reacción. Muestra el error: `NameError: name 'edád' is not defined`
Explica: "Python ve `edád` como una variable diferente a `edad`. Las tildes cuentan. Además, eviten acentos en variables."
Corrige:
```python
edad = 25
print(edad)
```
Ejecuta exitosamente.

### Paso 4: Muestra Programa 3 y ejecuta
```python
# PROGRAMA 3: ERROR DE TIPO
numero = "10"
resultado = numero + 5
print(resultado)
```
Espera reacción. Muestra el error: `TypeError: can only concatenate str (not "int") to str`
Explica: "Intentamos sumar string + int. Python no puede. Necesitamos convertir con int()."
Corrige:
```python
numero = "10"
resultado = int(numero) + 5
print(resultado)
```
Ejecuta exitosamente. Output: `15`

### Paso 5: Muestra Programa 4 y ejecuta
```python
# PROGRAMA 4: ERROR LÓGICO
for i in range(5):
print(i)
```
Espera reacción. Muestra el error: `IndentationError: expected an indented block`
Explica: "El código dentro del for NO está indentado. Python exige que el bloque esté adentro con espacios."
Corrige:
```python
for i in range(5):
    print(i)
```
Ejecuta exitosamente. Output: números del 0 al 4.

### Paso 6: Muestra Programa 5 y ejecuta
```python
# PROGRAMA 5: ERROR LÓGICO SUTIL
numero = 10
if numero = 10:
    print("Es diez")
```
Espera reacción. Muestra el error: `SyntaxError: invalid syntax`
Explica: "En condicionales usamos == (comparación), NO = (asignación). Una vez les cuesta caro."
Corrige:
```python
numero = 10
if numero == 10:
    print("Es diez")
```
Ejecuta exitosamente.

### Paso 7: Reflexión
"¿Cuál error sería más fácil olvidar en el examen? Levanten la mano. Hagamos un mini-ejercicio extra de ese tema."

## 💻 Código Inicio (escribir en vivo)

```python
# PROGRAMA 1: ERROR DE SINTAXIS
nombre = "Juan
print(nombre)

# PROGRAMA 2: ERROR DE NOMBRE
edad = 25
print(edád)

# PROGRAMA 3: ERROR DE TIPO
numero = "10"
resultado = numero + 5
print(resultado)

# PROGRAMA 4: ERROR DE INDENTACIÓN
for i in range(5):
print(i)

# PROGRAMA 5: ERROR LÓGICO (ASIGNACIÓN vs COMPARACIÓN)
numero = 10
if numero = 10:
    print("Es diez")
```

## ✅ Solución Esperada

```python
# PROGRAMA 1 - CORREGIDO
nombre = "Juan"
print(nombre)
# OUTPUT: Juan

# PROGRAMA 2 - CORREGIDO
edad = 25
print(edad)
# OUTPUT: 25

# PROGRAMA 3 - CORREGIDO
numero = "10"
resultado = int(numero) + 5
print(resultado)
# OUTPUT: 15

# PROGRAMA 4 - CORREGIDO
for i in range(5):
    print(i)
# OUTPUT:
# 0
# 1
# 2
# 3
# 4

# PROGRAMA 5 - CORREGIDO
numero = 10
if numero == 10:
    print("Es diez")
# OUTPUT: Es diez
```

## 🤔 Preguntas para la Clase
- En Programa 1: ¿Por qué Python se queja si falta una comilla?
- En Programa 2: ¿Pueden usarse acentos en nombres de variables? (Técnicamente sí, pero ¿por qué evitarlos?)
- En Programa 3: ¿Cuándo necesitamos int() y cuándo necesitamos str()?
- En Programa 4: ¿Por qué importa la indentación?
- En Programa 5: ¿Cuál es la diferencia entre = y == en Python?

## 🔥 Variación Avanzada (si hay tiempo)
"Ahora ustedes crean su propio Programa 6 con un error. Intercambien con un compañero. El compañero lo ejecuta, ve el error, y lo corrige. Luego discuten si fue fácil o difícil encontrarlo."

Ejemplo:
```python
# Programa 6 (creado por estudiantes)
suma = 0
for x in range(1 10):  # Falta coma entre 1 y 10
    suma += x
print(suma)
```

