# 🎯 Reto Clase A - Desafío Relámpago x5

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: Python Tutor / Thonny / VSCode

## 📋 Descripción
Este reto es un repaso intensivo de 8 semanas de contenido. Consiste en 5 mini-desafíos cortos (5 minutos cada uno) que cubren todos los temas vistos: variables, operadores, condicionales, bucles y entrada/salida.

El objetivo es que los estudiantes **adivinen el output** ANTES de ejecutar el código. El profesor escribe cada programa en vivo mientras los estudiantes observan sin ver la salida, luego todos predicen qué pasará, finalmente se ejecuta y se verifica. Es una forma lúdica y rápida de revisar conceptos clave antes del examen.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Explica la dinámica
"Voy a escribir 5 programas. Ustedes me dicen qué creen que imprime ANTES de ejecutar. ¡Sin mirar la pantalla de output!"

### Paso 2: Escribe Desafío 1 en vivo
```python
# DESAFÍO 1: ¿Qué imprime?
x = 10
y = 3
print(x // y)
print(x % y)
```
Pausa. Pregunta: "¿Qué aparece en pantalla?" Recoge respuestas. Ejecuta.

### Paso 3: Escribe Desafío 2 en vivo
```python
# DESAFÍO 2: ¿Qué imprime?
nombre = "Python"
numero = 5
print(nombre * numero)
```
Pausa. Pregunta: "¿Qué aparece?" Recoge respuestas. Ejecuta.

### Paso 4: Escribe Desafío 3 en vivo
```python
# DESAFÍO 3: ¿Qué imprime?
for i in range(1, 4):
    print(i * 2)
```
Pausa. Pregunta: "¿Cuántas líneas? ¿Qué números?" Recoge respuestas. Ejecuta.

### Paso 5: Escribe Desafío 4 en vivo
```python
# DESAFÍO 4: ¿Qué imprime?
temperatura = 15
if temperatura < 10:
    print("Muy frío")
elif temperatura < 20:
    print("Frío")
else:
    print("Normal")
```
Pausa. Pregunta: "¿Cuál es el mensaje?" Recoge respuestas. Ejecuta.

### Paso 6: Escribe Desafío 5 en vivo
```python
# DESAFÍO 5: ¿Qué imprime?
suma = 0
for numero in range(1, 4):
    suma += numero
print(suma)
```
Pausa. Pregunta: "¿Cuál es el resultado final?" Recoge respuestas. Ejecuta.

### Paso 7: Reflexión
"¿Cuál fue el más difícil? ¿Por qué? Eso es exactamente lo que practicaremos en el examen."

## 💻 Código Inicio (escribir en vivo)
```python
# DESAFÍO 1
x = 10
y = 3
print(x // y)
print(x % y)

# DESAFÍO 2
nombre = "Python"
numero = 5
print(nombre * numero)

# DESAFÍO 3
for i in range(1, 4):
    print(i * 2)

# DESAFÍO 4
temperatura = 15
if temperatura < 10:
    print("Muy frío")
elif temperatura < 20:
    print("Frío")
else:
    print("Normal")

# DESAFÍO 5
suma = 0
for numero in range(1, 4):
    suma += numero
print(suma)
```

## ✅ Solución Esperada

```python
# DESAFÍO 1 - OUTPUT:
# 3
# 1

# DESAFÍO 2 - OUTPUT:
# PythonPythonPythonPythonPython

# DESAFÍO 3 - OUTPUT:
# 2
# 4
# 6

# DESAFÍO 4 - OUTPUT:
# Frío

# DESAFÍO 5 - OUTPUT:
# 6
```

## 🤔 Preguntas para la Clase
- En Desafío 1: ¿Cuál es la diferencia entre // y %?
- En Desafío 2: ¿Por qué la multiplicación de string por número repite el string?
- En Desafío 3: ¿Por qué el bucle imprime 3 números si range(1,4) empieza en 1?
- En Desafío 4: ¿Qué hubiera pasado si temperatura fuera 5? ¿Y si fuera 25?
- En Desafío 5: ¿Cómo cambiaría el resultado si range fuera range(1, 5)?

## 🔥 Variación Avanzada (si hay tiempo)
"Ahora ustedes inventan un Desafío 6. Pueden mezclar condicionales con bucles. Escriban el código y pruébenlo. ¿Cuál es el más confuso que pueden crear?"

Ejemplo:
```python
# Desafío 6 (creado por estudiantes)
for x in range(1, 6):
    if x % 2 == 0:
        print(x)
```

