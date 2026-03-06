# Diapositivas: Funciones y Abstracción - Semana 10

## Diapositiva 1: ¿Por Qué Funciones?
```
Problema: Código repetido
Solución: Funciones (reutilización)

def calcular_promedio(cal1, cal2, cal3):
    return (cal1 + cal2 + cal3) / 3

# Usa muchas veces
p1 = calcular_promedio(85, 90, 78)
p2 = calcular_promedio(92, 88, 95)
```

---

## Diapositiva 2: Analogía - Función como Receta
```
Receta de Pizza:

Ingredientes = PARÁMETROS
- Harina
- Tomate
- Queso

Instrucciones = CUERPO

Pizza terminada = RETORNO (return)
```

---

## Diapositiva 3: Sintaxis Básica
```python
def nombre_funcion(parámetros):
    """Docstring: qué hace"""
    # cuerpo de la función
    return valor
```

Ejemplo:
```python
def sumar(a, b):
    """Suma dos números"""
    return a + b
```

---

## Diapositiva 4: Partes de una Función
```
┌─────────────────────────────────────┐
│ def sumar(a, b):                    │ ← Definición
│     """Suma a + b"""                │ ← Docstring
│     resultado = a + b               │ ← Cuerpo
│     return resultado                │ ← Retorno
└─────────────────────────────────────┘

suma = sumar(5, 3)  ← Llamada
print(suma)         ← Resultado: 8
```

---

## Diapositiva 5: Ejemplos de Funciones
```python
# Sin parámetros
def obtener_bienvenida():
    return "Bienvenido"

# Con un parámetro
def duplicar(n):
    return n * 2

# Con múltiples parámetros
def area_rectangulo(ancho, alto):
    return ancho * alto

# Con múltiples retornos
def obtener_datos():
    return "Juan", 25
```

---

## Diapositiva 6: Parámetros vs Argumentos
```
Definición:
def saludar(nombre):     ← 'nombre' es PARÁMETRO
    return f"Hola, {nombre}"

Llamada:
saludar("Juan")          ← "Juan" es ARGUMENTO
```

---

## Diapositiva 7: Valor de Retorno
```python
# Retorna un valor
def obtener_edad():
    return 25

edad = obtener_edad()
print(edad)  # 25

# Retorna múltiples
def obtener_datos():
    return "Juan", 25

nombre, edad = obtener_datos()

# Sin retorno (None)
def solo_imprimir():
    print("Hola")

resultado = solo_imprimir()
print(resultado)  # None
```

---

## Diapositiva 8: Docstrings - Documentación
```python
def calcular_imc(peso, altura):
    """
    Calcula el Índice de Masa Corporal.
    
    Parámetros:
        peso: kg
        altura: metros
    
    Retorna:
        IMC (float)
    """
    return peso / (altura ** 2)
```

---

## Diapositiva 9: Funciones Matemáticas
```python
def maximo(a, b):
    if a > b:
        return a
    else:
        return b

def minimo(a, b):
    return b if b < a else a

def valor_absoluto(n):
    return n if n >= 0 else -n
```

---

## Diapositiva 10: Ventajas de Funciones
```
✓ Reutilización
✓ Claridad del código
✓ Mantenibilidad
✓ Modularidad
✓ Fácil de probar
```

