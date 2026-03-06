# Recurso: Buenas Prácticas en Funciones

## 1. Nombres Descriptivos

```python
# Malo
def f(x):
    return x * 2

# Bueno
def duplicar(numero):
    return numero * 2
```

## 2. Una Responsabilidad

```python
# Malo - hace dos cosas
def obtener_y_imprimir_edad():
    edad = int(input("Edad: "))
    print(f"Tienes {edad} años")

# Bueno - responsabilidades separadas
def obtener_edad():
    return int(input("Edad: "))

def mostrar_edad(edad):
    print(f"Tienes {edad} años")
```

## 3. Documentación Clara

```python
def calcular_promedio(calificaciones):
    """
    Calcula el promedio de calificaciones.
    
    Args:
        calificaciones: lista de números
    
    Returns:
        float: promedio
    
    Ejemplo:
        >>> calcular_promedio([85, 90, 95])
        90.0
    """
    return sum(calificaciones) / len(calificaciones)
```

## 4. Parámetros Claros

```python
# Bueno - orden lógico
def crear_usuario(nombre, email, contraseña):
    pass

# Con valores por defecto
def crear_usuario(nombre, email, contraseña="default123"):
    pass
```

## 5. Retornos Consistentes

```python
# Malo - retorna diferentes tipos
def buscar(lista, item):
    if item in lista:
        return True
    else:
        return None

# Bueno - consistente
def buscar(lista, item):
    if item in lista:
        return True
    else:
        return False
```

## 6. Validar Entrada

```python
def calcular_promedio(notas):
    """Calcula promedio con validación"""
    if not notas:
        return 0
    
    if not all(0 <= n <= 100 for n in notas):
        return None
    
    return sum(notas) / len(notas)
```

## 7. Funciones Cortas

```python
# Mejor - función corta y clara
def es_par(numero):
    return numero % 2 == 0

# Mejor que
def revisar_numero(numero):
    if numero % 2 == 0:
        return True
    else:
        return False
```

## 8. Evitar Efectos Secundarios

```python
# Malo - modifica variable global
lista_global = []

def agregar(item):
    lista_global.append(item)

# Bueno - devuelve nueva lista
def agregar(lista, item):
    return lista + [item]
```

## Checklist de Calidad

- [ ] Nombre descriptivo
- [ ] Una responsabilidad
- [ ] Documentación
- [ ] Parámetros validados
- [ ] Retorno consistente
- [ ] Menos de 20 líneas
- [ ] Reutilizable
- [ ] Probada con ejemplos

