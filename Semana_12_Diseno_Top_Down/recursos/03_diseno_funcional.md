# Recurso: Diseño Funcional

## Principios

### 1. Composición de Funciones
Las funciones grandes se componen de funciones pequeñas.

```python
def procesar_datos(datos):
    datos_limpios = limpiar_datos(datos)
    datos_validados = validar_datos(datos_limpios)
    datos_procesados = transformar_datos(datos_validados)
    return datos_procesados
```

### 2. Funciones Puras
Preferir funciones que no tienen efectos secundarios.

```python
# Impura - tiene efecto secundario (imprime)
def procesar_impuro(x):
    print(x)
    return x * 2

# Pura - solo transforma el dato
def procesar_puro(x):
    return x * 2
```

### 3. Responsabilidad Única
Cada función hace UNA cosa.

### 4. Interfaz Clara
Parámetros y retornos obvios.

## Estructura Recomendada

```python
# Nivel 1: Función principal
def main():
    datos = obtener_datos()
    resultado = procesar_datos(datos)
    mostrar_resultado(resultado)

# Nivel 2: Funciones de alto nivel
def procesar_datos(datos):
    return transformar(validar(limpiar(datos)))

# Nivel 3: Funciones de bajo nivel
def limpiar(datos):
    # Implementación
    pass

def validar(datos):
    # Implementación
    pass

def transformar(datos):
    # Implementación
    pass
```

