# Clase B: Scope, Parámetros Avanzados y Composición de Funciones - Semana 10

## Scope (Alcance) de Variables

### Variables Locales vs Globales

Una variable **local** existe solo dentro de una función. Una variable **global** existe en todo el programa.

### Ejemplo: Variable Local

```python
def crear_nombre():
    nombre = "Carlos"  # Variable LOCAL
    return nombre

print(crear_nombre())    # Carlos - Funciona
# print(nombre)         # Error - nombre no existe aquí
```

### Ejemplo: Variable Global

```python
contador = 0  # Variable GLOBAL

def incrementar():
    global contador  # Declarar que usamos la variable global
    contador = contador + 1

print(contador)  # 0
incrementar()
print(contador)  # 1
```

**Advertencia**: Evita usar `global` cuando sea posible. Es mejor pasar valores como parámetros.

### Regla de Scope

```python
def funcion_externa():
    variable_local = 10
    
    def funcion_interna():
        print(variable_local)  # Puede acceder a variable_local
    
    funcion_interna()

funcion_externa()  # 10
```

## Parámetros por Defecto

Los parámetros pueden tener valores por defecto:

```python
def saludar(nombre, saludo="Hola"):
    """
    Saluda a alguien
    
    Parámetros:
        nombre: nombre de la persona
        saludo: mensaje inicial (por defecto "Hola")
    """
    return f"{saludo}, {nombre}"

print(saludar("Juan"))                    # Hola, Juan
print(saludar("Juan", "Buenos días"))     # Buenos días, Juan
```

### Más Ejemplos

```python
def crear_cuenta(usuario, contraseña="1234"):
    """Crea una cuenta con contraseña opcional"""
    return f"Cuenta creada: {usuario}"

def calcular_precio(precio, descuento=0):
    """Aplica descuento (0% por defecto)"""
    return precio * (1 - descuento/100)

print(crear_cuenta("carlos"))                      # Usa contraseña por defecto
print(calcular_precio(100))                        # Sin descuento (0%)
print(calcular_precio(100, 10))                    # Con descuento de 10%
```

## Argumentos Nombrados (Keyword Arguments)

Puedes especificar argumentos por nombre:

```python
def presentarse(nombre, edad, ciudad):
    return f"{nombre} tiene {edad} años y vive en {ciudad}"

# Orden normal
print(presentarse("Juan", 25, "Madrid"))

# Con nombres (cualquier orden)
print(presentarse(edad=25, nombre="Juan", ciudad="Madrid"))

# Mezclar posicionales y nombrados
print(presentarse("Juan", ciudad="Madrid", edad=25))
```

## Múltiples Parámetros

### Número Variable de Argumentos (*args)

Cuando no sabes cuántos argumentos tendrás:

```python
def sumar_varios(*numeros):
    """Suma cualquier cantidad de números"""
    suma = 0
    for numero in numeros:
        suma = suma + numero
    return suma

print(sumar_varios(1, 2, 3))        # 6
print(sumar_varios(1, 2, 3, 4, 5))  # 15
print(sumar_varios(10))              # 10
```

### Parámetros Clave Variable (**kwargs)

Para parámetros nombrados variables:

```python
def crear_perfil(**datos):
    """Crea un perfil con datos variables"""
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

crear_perfil(nombre="Juan", edad=25, ciudad="Madrid")
# Salida:
# nombre: Juan
# edad: 25
# ciudad: Madrid
```

## Funciones Que Llaman Funciones

### Composición de Funciones

Las funciones pueden usar resultados de otras funciones:

```python
def obtener_nombre():
    """Obtiene el nombre del usuario"""
    return input("¿Cuál es tu nombre? ")

def obtener_edad():
    """Obtiene la edad del usuario"""
    return int(input("¿Cuántos años tienes? "))

def presentar_usuario():
    """Usa las otras funciones para presentar al usuario"""
    nombre = obtener_nombre()
    edad = obtener_edad()
    
    categoria = categorizar_edad(edad)
    mensaje = f"{nombre} es un {categoria}"
    
    return mensaje

def categorizar_edad(edad):
    """Categoriza la edad"""
    if edad < 13:
        return "niño"
    elif edad < 18:
        return "adolescente"
    else:
        return "adulto"

# Usar la función
print(presentar_usuario())
```

### Ejemplo: Calculadora Modular

```python
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

def operacion_combinada(a, b, c):
    """Suma a + b, luego multiplica por c"""
    suma = sumar(a, b)
    resultado = multiplicar(suma, c)
    return resultado

print(operacion_combinada(5, 3, 2))  # (5+3)*2 = 16
```

## Sistema de Calificaciones Completo

```python
def obtener_calificaciones():
    """Pide tres calificaciones al usuario"""
    cal1 = float(input("Calificación 1: "))
    cal2 = float(input("Calificación 2: "))
    cal3 = float(input("Calificación 3: "))
    return cal1, cal2, cal3

def calcular_promedio(cal1, cal2, cal3):
    """Calcula el promedio de tres calificaciones"""
    return (cal1 + cal2 + cal3) / 3

def determinar_letra(promedio):
    """Convierte promedio a letra"""
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"

def evaluar_estudiante():
    """Evaluación completa de un estudiante"""
    # Obtener calificaciones
    cal1, cal2, cal3 = obtener_calificaciones()
    
    # Calcular promedio
    promedio = calcular_promedio(cal1, cal2, cal3)
    
    # Determinar letra
    letra = determinar_letra(promedio)
    
    # Mostrar resultado
    print(f"\nPromedio: {promedio:.2f}")
    print(f"Calificación: {letra}")
    
    if letra in ["A", "B", "C", "D"]:
        print("¡Aprobado!")
    else:
        print("Reprobado")

# Ejecutar
evaluar_estudiante()
```

## Funciones sin Retorno pero con Efecto

Algunas funciones solo realizan acciones (como imprimir):

```python
def imprimir_tabla(numero, hasta=10):
    """Imprime la tabla de multiplicar de un número"""
    for i in range(1, hasta + 1):
        print(f"{numero} x {i} = {numero * i}")

imprimir_tabla(5)       # Tabla del 5 (hasta 10)
imprimir_tabla(3, 5)    # Tabla del 3 (hasta 5)
```

## Buenas Prácticas

1. **Nombres descriptivos**: `calcular_promedio` en lugar de `calc`
2. **Una responsabilidad**: Cada función hace UNA cosa
3. **Documentación**: Escribe docstrings
4. **Parámetros claros**: Ordena de lo general a lo específico
5. **Valores por defecto**: Para casos comunes
6. **Evita variables globales**: Usa parámetros en su lugar

---

**Próxima semana: Usaremos funciones para resolver problemas de pequeña escala.**

