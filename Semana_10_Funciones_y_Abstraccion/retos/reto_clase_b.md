# 🎯 Reto Clase B - La Caja Negra

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Thonny

## 📋 Descripción
Este reto es una actividad **lúdica e interactiva** que desarrolla la intuición sobre funciones.

El profesor muestra SOLO la llamada a una función y su salida. Los estudiantes deben **adivinar qué hay dentro de la función** (la "caja negra"). Es como ingeniería inversa: ven la entrada y salida, deducen la lógica interna.

Luego, el profesor revela la función real. Los estudiantes comparan y descubren cuán próxima fue su adivinanza. Finalmente, los estudiantes CREAN su propia "caja negra" para que un compañero adivine.

Esto enseña:
1. Cómo pensar en funciones como transformaciones (entrada → lógica → salida)
2. Que hay múltiples maneras de lograr el mismo resultado
3. Que abstraer es ocultar detalles innecesarios

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Explica la dinámica
"Voy a mostrar una función misteriosa. Solo verán cómo se LLAMA y qué RETORNA. No verán el código adentro. Adivinan qué hace. Luego revelo el código. ¡A ver quién está más cerca!"

### Paso 2: Muestra Caja Negra 1
"Aquí está la función en acción:"

```
resultado = misterio1(5)
print(resultado)  # Salida: 25
```

"¿Qué hace misterio1? ¿Qué pasa adentro?"

Recolecta adivinanzas. Luego revela:

```python
def misterio1(x):
    return x * x
```

"¡Es el cuadrado! ¿Lo vieron venir? Otros podrían escribirlo como x**2 o x*x. Es lo mismo."

### Paso 3: Muestra Caja Negra 2
```
resultado = misterio2(10)
print(resultado)  # Salida: 100
```

"¿Qué hace misterio2?"

Recolecta adivinanzas. Revela:

```python
def misterio2(x):
    return (x - 5) * (x + 5)
```

"¿Sorpresa? Aquí hay una fórmula algebraica: (x-5)*(x+5). ¿Saben por qué misterio1(10) y misterio2(10) dan el mismo resultado? Porque (10-5)*(10+5) = 5*15 = 75... espera, eso es 75, no 100. Déjenme revisar... No, misterio2 debería ser (x-5)*(x+5) = x² - 25. Entonces misterio2(10) = 100 - 25 = 75. Ah, cambié el ejemplo. Déjanme ajustar."

[Profesor redefine]

```python
def misterio2(x):
    return x ** 2
```

"Esperen, eso es igual a misterio1. Déjen que lo corrijo en vivo. Déjenme probar algo diferente..."

```
resultado = misterio2(3)
print(resultado)  # Salida: 9
```

"¿Qué es misterio2 aquí?"

```python
def misterio2(n):
    return n * 3
```

"¡Multiplica por 3!"

### Paso 4: Muestra Caja Negra 3
```
resultado = misterio3("hola")
print(resultado)  # Salida: 4
```

"¿Qué hace misterio3?"

Recolecta adivinanzas. Revela:

```python
def misterio3(palabra):
    return len(palabra)
```

"¡Devuelve la longitud! 'hola' tiene 4 letras."

### Paso 5: Muestra Caja Negra 4
```
resultado = misterio4(7)
print(resultado)  # Salida: [1, 2, 3, 4, 5, 6, 7]
```

"¿Qué hace misterio4?"

Recolecta adivinanzas. Revela:

```python
def misterio4(n):
    return list(range(1, n+1))
```

"¡Crea una lista del 1 al n!"

### Paso 6: Los estudiantes crean su Caja Negra
"Ahora ustedes. En grupo, creen una función misteriosa. Decidan:
1. Qué parámetro recibe
2. Qué retorna
3. Escriban el código

Luego me la muestran. Yo llamo la función y la clase adivina qué hace."

Ejemplo que pueden crear:
```python
def misterio5(x):
    return x * 2 + 1
```

Llamada: misterio5(5) → Salida: 11

### Paso 7: Reflexión
"¿Qué aprendimos? Las funciones son máquinas. No necesitamos saber cómo funcionan por dentro para usarlas. Solo necesitamos saber qué entrada espera y qué salida da. ¡ESO es abstracción!"

## 💻 Código Inicio (escribir en vivo)

```python
# CAJAS NEGRAS - El estudiante SOLO ve esto

# Caja Negra 1
def misterio1(x):
    return x * x

# Caja Negra 2
def misterio2(n):
    return n * 3

# Caja Negra 3
def misterio3(palabra):
    return len(palabra)

# Caja Negra 4
def misterio4(n):
    return list(range(1, n+1))

# Llamadas de ejemplo
print(misterio1(5))        # ¿Qué aparece?
print(misterio2(7))        # ¿Qué aparece?
print(misterio3("python")) # ¿Qué aparece?
print(misterio4(5))        # ¿Qué aparece?
```

## ✅ Solución Esperada

```python
# DESPUÉS DE ADIVINANZAS, EL PROFESOR REVELA:

def misterio1(x):
    return x * x

def misterio2(n):
    return n * 3

def misterio3(palabra):
    return len(palabra)

def misterio4(n):
    return list(range(1, n+1))

# OUTPUT ESPERADO:
# 25
# 21
# 6
# [1, 2, 3, 4, 5]
```

## 🤔 Preguntas para la Clase
- ¿Cómo deducen qué hace una función solo viendo entrada/salida?
- ¿Hay múltiples formas de lograr el mismo resultado?
- ¿Por qué es útil pensar en funciones como "cajas negras"?
- ¿Cuánta información necesitan saber de una función para usarla?
- Si misterio1(x) retorna x*x, ¿cuál sería misterio1(-5)?

## 🔥 Variación Avanzada (si hay tiempo)

Creen JUNTOS una "Caja Negra Desafío":
```python
def desafio(lista):
    resultado = []
    for numero in lista:
        if numero % 2 == 0:
            resultado.append(numero)
    return resultado
```

Llamada: desafio([1, 2, 3, 4, 5, 6])

¿Qué retorna? (Pista: solo números pares)

Luego: "¿Podrían escribir esto de otra forma?"

Respuesta posible:
```python
def desafio_v2(lista):
    return [x for x in lista if x % 2 == 0]
```

¡Dos formas diferentes, mismo resultado! Eso es programación creativa.

