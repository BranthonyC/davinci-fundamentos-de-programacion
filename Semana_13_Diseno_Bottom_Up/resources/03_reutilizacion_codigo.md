# Reutilización de Código

## ¿Por Qué Reutilizar?

- **DRY**: Don't Repeat Yourself (No repitas código)
- **Mantenimiento**: Un cambio en un lugar
- **Confiabilidad**: Código probado y verificado
- **Productividad**: Menos código, más funcionalidad
- **Calidad**: Código pulido después de uso múltiple

## Niveles de Reutilización

### Nivel 1: Funciones
```python
def calcular_descuento(precio, porcentaje):
    return precio * (1 - porcentaje)

# Reutilizar:
p1 = calcular_descuento(100, 0.10)
p2 = calcular_descuento(200, 0.15)
p3 = calcular_descuento(50, 0.05)
```

### Nivel 2: Módulos
```python
# archivo: operaciones.py
def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

# archivo: main.py
from operaciones import suma, resta

resultado = suma(10, 5)
```

### Nivel 3: Librerías
```python
import math
import datetime

# Reutilizar funciones existentes
area = math.pi * r ** 2
hoy = datetime.date.today()
```

## Patrones de Reutilización

### Patrón 1: Función Genérica
```python
# ❌ Código repetido
resultado1 = 10 * 0.10
resultado2 = 20 * 0.10
resultado3 = 30 * 0.10

# ✓ Función genérica
def calcular_diez_por_ciento(valor):
    return valor * 0.10

resultado1 = calcular_diez_por_ciento(10)
resultado2 = calcular_diez_por_ciento(20)
resultado3 = calcular_diez_por_ciento(30)
```

### Patrón 2: Parámetros Flexibles
```python
# ❌ Funciones específicas
def sumar_dos(a, b):
    return a + b

def sumar_tres(a, b, c):
    return a + b + c

# ✓ Función flexible
def sumar(*numeros):
    return sum(numeros)

sumar(2)
sumar(2, 3)
sumar(2, 3, 4)
sumar(1, 2, 3, 4, 5)
```

### Patrón 3: Funciones Auxiliares
```python
# Funciones pequeñas reutilizables
def es_par(n):
    return n % 2 == 0

def es_positivo(n):
    return n > 0

def contar_si(lista, condicion):
    """Reutiliza funciones de condición"""
    count = 0
    for item in lista:
        if condicion(item):
            count += 1
    return count

# Uso
numeros = [1, 2, 3, 4, 5, 6]
pares = contar_si(numeros, es_par)
positivos = contar_si(numeros, es_positivo)
```

## Ejemplo Completo: Sistema de Validación

```python
# ===== FUNCIONES BÁSICAS (REUTILIZABLES) =====

def es_numero(valor):
    """Verifica si es número"""
    try:
        float(valor)
        return True
    except ValueError:
        return False

def en_rango(valor, minimo, maximo):
    """Verifica si está en rango"""
    return minimo <= valor <= maximo

def no_vacio(texto):
    """Verifica si no está vacío"""
    return len(texto.strip()) > 0

# ===== VALIDADORES ESPECÍFICOS (REUTILIZAN BÁSICAS) =====

def validar_edad(edad_str):
    """Valida edad: número entre 0-150"""
    if not es_numero(edad_str):
        return False, "Debe ser número"
    
    edad = int(edad_str)
    if not en_rango(edad, 0, 150):
        return False, "Edad debe estar 0-150"
    
    return True, edad

def validar_nombre(nombre):
    """Valida nombre: no vacío"""
    if not no_vacio(nombre):
        return False, "Nombre no puede estar vacío"
    
    return True, nombre.title()

def validar_calificacion(calif_str):
    """Valida calificación: número 0-100"""
    if not es_numero(calif_str):
        return False, "Debe ser número"
    
    calif = float(calif_str)
    if not en_rango(calif, 0, 100):
        return False, "Calificación debe estar 0-100"
    
    return True, calif

# ===== PROGRAMA PRINCIPAL =====

def procesar_estudiante():
    """Reutiliza validadores"""
    
    # Obtener y validar datos
    nombre_input = input("Nombre: ")
    valido, nombre = validar_nombre(nombre_input)
    if not valido:
        print(f"Error: {nombre}")
        return
    
    edad_input = input("Edad: ")
    valido, edad = validar_edad(edad_input)
    if not valido:
        print(f"Error: {edad}")
        return
    
    calif_input = input("Calificación: ")
    valido, calif = validar_calificacion(calif_input)
    if not valido:
        print(f"Error: {calif}")
        return
    
    # Procesar
    print(f"\nEstudiante: {nombre}")
    print(f"Edad: {edad}")
    print(f"Calificación: {calif:.1f}")
```

## Mejores Prácticas

### 1. Nombra Funciones Claramente
```python
# ❌ Poco claro
def proc(x):
    pass

# ✓ Claro
def procesar_entrada_usuario(entrada):
    pass
```

### 2. Una Responsabilidad por Función
```python
# ❌ Hace demasiado
def procesar_todo(datos):
    # validar
    # calcular
    # guardar
    # notificar

# ✓ Una responsabilidad
def validar(datos):
    pass

def calcular(datos):
    pass

def guardar(datos):
    pass

def notificar(usuario):
    pass
```

### 3. Documenta para Reutilización
```python
def calcular_descuento(precio, porcentaje):
    """
    Calcula el precio con descuento aplicado.
    
    Args:
        precio (float): Precio original
        porcentaje (float): Porcentaje de descuento (0-1)
    
    Returns:
        float: Precio final con descuento
    
    Ejemplo:
        >>> calcular_descuento(100, 0.10)
        90.0
    """
    return precio * (1 - porcentaje)
```

## Conclusión

Código reutilizable es código que vale la pena escribir. Invierte tiempo en hacer funciones genéricas y bien documentadas.
