# Clase A: Funciones y Abstracción - Semana 10

## ¿Por Qué Necesitamos Funciones?

### El Principio DRY (Don't Repeat Yourself)

Imagina que necesitas calcular el promedio de calificaciones de 50 estudiantes. Sin funciones, escribirías el mismo código 50 veces. Con funciones, lo escribes una vez y lo usas 50 veces.

**Sin funciones** (malo):
```python
# Para estudiante 1
cal1 = 85
cal2 = 90
cal3 = 78
promedio1 = (cal1 + cal2 + cal3) / 3
print(f"Promedio: {promedio1}")

# Para estudiante 2
cal1 = 92
cal2 = 88
cal3 = 95
promedio2 = (cal1 + cal2 + cal3) / 3
print(f"Promedio: {promedio2}")

# ... y así 50 veces ...
```

**Con funciones** (bueno):
```python
def calcular_promedio(cal1, cal2, cal3):
    promedio = (cal1 + cal2 + cal3) / 3
    return promedio

# Para estudiante 1
promedio1 = calcular_promedio(85, 90, 78)
print(f"Promedio: {promedio1}")

# Para estudiante 2
promedio2 = calcular_promedio(92, 88, 95)
print(f"Promedio: {promedio2}")
```

### Analogía: La Función es una Receta

Una función es como una receta de cocina:
- **Ingredientes** = Parámetros (lo que necesitas)
- **Instrucciones** = Cuerpo de la función (lo que haces)
- **Resultado final** = Valor de retorno (lo que obtienes)

## Sintaxis Básica de Funciones

### La Estructura General

```python
def nombre_funcion(parametro1, parametro2):
    """
    Docstring: Descripción de qué hace la función
    """
    # Cuerpo: instrucciones que ejecuta la función
    resultado = parametro1 + parametro2
    return resultado
```

### Componentes Principales

1. **def**: Palabra clave para definir una función
2. **nombre_funcion**: Nombre descriptivo (usa_guiones_bajos)
3. **parametro1, parametro2**: Valores de entrada
4. **Docstring**: Descripción entre comillas triples
5. **return**: Palabra clave para devolver un valor
6. **Llamada**: nombre_funcion(valor1, valor2)

## Ejemplos Simples

### Función: Saludar

```python
def saludar(nombre):
    """Saluda a una persona por su nombre"""
    mensaje = f"¡Hola, {nombre}!"
    return mensaje

# Llamar la función
resultado = saludar("Juan")
print(resultado)  # ¡Hola, Juan!
```

### Función: Sumar Dos Números

```python
def sumar(a, b):
    """Suma dos números y devuelve el resultado"""
    return a + b

# Usar la función
suma = sumar(5, 3)
print(suma)  # 8
```

### Función: Multiplicar

```python
def multiplicar(x, y):
    """Multiplica dos números"""
    producto = x * y
    return producto

resultado = multiplicar(4, 7)
print(resultado)  # 28
```

## Parámetros y Argumentos

### Sin Parámetros

```python
def obtener_bienvenida():
    """Devuelve un mensaje de bienvenida"""
    return "Bienvenido al curso de Python"

print(obtener_bienvenida())
```

### Con Un Parámetro

```python
def duplicar(numero):
    """Duplica un número"""
    return numero * 2

print(duplicar(5))  # 10
```

### Con Múltiples Parámetros

```python
def area_rectangulo(ancho, alto):
    """Calcula el área de un rectángulo"""
    return ancho * alto

print(area_rectangulo(5, 3))  # 15
```

## Valor de Retorno

### Retornar Un Valor

```python
def obtener_edad():
    """Solicita y devuelve la edad"""
    edad = int(input("¿Cuántos años tienes? "))
    return edad

mi_edad = obtener_edad()
print(f"Tu edad es: {mi_edad}")
```

### Retornar Múltiples Valores

```python
def obtener_datos():
    """Retorna nombre y edad como tupla"""
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    return nombre, edad

nombre, edad = obtener_datos()
print(f"{nombre} tiene {edad} años")
```

### Sin Retorno Explícito (Retorna None)

```python
def saludar_simple(nombre):
    """Solo imprime, no retorna nada"""
    print(f"Hola, {nombre}")

resultado = saludar_simple("Ana")
print(resultado)  # None
```

## Docstrings

Una buena documentación es importante:

```python
def calcular_imc(peso, altura):
    """
    Calcula el Índice de Masa Corporal (IMC).
    
    Argumentos:
        peso: Peso en kilogramos (float)
        altura: Altura en metros (float)
    
    Retorna:
        IMC como número decimal (float)
    """
    imc = peso / (altura ** 2)
    return imc

# Ver la documentación
print(calcular_imc.__doc__)
```

## Funciones Matemáticas Útiles

```python
def potencia(base, exponente):
    """Calcula base elevado a exponente"""
    return base ** exponente

def maximo(a, b):
    """Retorna el número mayor"""
    if a > b:
        return a
    else:
        return b

def minimo(a, b):
    """Retorna el número menor"""
    if a < b:
        return a
    else:
        return b

def valor_absoluto(numero):
    """Retorna el valor absoluto de un número"""
    if numero < 0:
        return -numero
    else:
        return numero

# Usar las funciones
print(potencia(2, 3))      # 8
print(maximo(10, 5))       # 10
print(minimo(10, 5))       # 5
print(valor_absoluto(-7))  # 7
```

## Resumen de Ventajas de Funciones

1. **Reutilización**: Escribe una vez, usa muchas veces
2. **Claridad**: El código es más fácil de entender
3. **Mantenibilidad**: Cambios en un solo lugar
4. **Modularidad**: Divide problemas grandes en partes pequeñas
5. **Testing**: Prueba cada función por separado

## Próximas Lecciones

En la siguiente clase veremos:
- **Scope** (alcance): Local vs Global
- **Funciones avanzadas**: parámetros por defecto, argumentos nombrados
- **Funciones llamando funciones**: composición

---

**Recuerda: Una buena función hace UNA cosa y la hace bien.**

