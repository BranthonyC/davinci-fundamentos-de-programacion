# Recurso: Funciones en Python

## ¿Qué es una Función?

Una función es un bloque de código reutilizable que realiza una tarea específica.

### Ventajas
- **Reutilización**: Escribes una vez, usas muchas
- **Organización**: Código más ordenado
- **Mantenibilidad**: Cambios en un solo lugar
- **Testing**: Pruebas más fáciles

## Definición y Llamada

```python
# Definición
def saludar(nombre):
    return f"Hola, {nombre}"

# Llamada
print(saludar("Juan"))  # Hola, Juan
```

## Componentes Principales

1. **def**: Palabra clave
2. **nombre**: Identificador único
3. **parámetros**: Valores de entrada
4. **docstring**: Documentación
5. **return**: Valor de salida
6. **Indentación**: Define el cuerpo

## Tipos de Funciones

### 1. Sin parámetros, sin retorno
```python
def saludar():
    print("Hola")
```

### 2. Con parámetros, sin retorno
```python
def saludar(nombre):
    print(f"Hola, {nombre}")
```

### 3. Sin parámetros, con retorno
```python
def obtener_mensaje():
    return "Hola"
```

### 4. Con parámetros y retorno
```python
def sumar(a, b):
    return a + b
```

## Alcance (Scope)

- **Local**: Variable dentro de la función
- **Global**: Variable en todo el programa
- **Nonlocal**: Variable en función exterior

```python
x = 10  # global

def funcion():
    x = 5  # local - no afecta al global
    print(x)

funcion()  # 5
print(x)   # 10
```

## Parámetros por Defecto

```python
def saludar(nombre="Amigo"):
    return f"Hola, {nombre}"

print(saludar())          # Hola, Amigo
print(saludar("Carlos"))  # Hola, Carlos
```

## Múltiples Retornos

```python
def obtener_datos():
    return "Juan", 25, "Madrid"

nombre, edad, ciudad = obtener_datos()
```

## Docstrings

```python
def calcular_imc(peso, altura):
    """
    Calcula IMC.
    
    Args:
        peso: kg
        altura: metros
    
    Returns:
        float: IMC
    """
    return peso / (altura ** 2)
```

