# Implementación de Proyectos de Mediana Escala

## Fases de Implementación

### Fase 1: Configuración Inicial
```python
# Definir constantes
MAX_REGISTROS = 1000
EDAD_MINIMA = 0
EDAD_MAXIMA = 150

# Inicializar estructuras
datos = []
```

### Fase 2: Funciones Básicas
Implementar primero lo más simple:
```python
def validar_entrada(valor):
    pass

def crear_registro(datos):
    pass

def agregar_a_lista(lista, elemento):
    pass
```

### Fase 3: Funciones Complejas
Usar las básicas:
```python
def buscar_y_actualizar(lista, id, datos):
    # Usa búsqueda (básica)
    # Usa actualización (básica)
    pass
```

### Fase 4: Interfaz de Usuario
```python
def mostrar_menu():
    pass

def procesar_entrada():
    pass

def main():
    while True:
        mostrar_menu()
        opcion = obtener_opcion()
        procesar(opcion)
```

## Estrategia Incremental

### Iteración 1: MVP (Mínimo Viable)
```
- CRUD básico
- Menú simple
- Validación mínima
```

### Iteración 2: Mejoras
```
- Búsqueda avanzada
- Estadísticas
- Validación robusta
```

### Iteración 3: Pulido
```
- Mejora de UX
- Optimizaciones
- Documentación
```

## Manejo de Errores en Implementación

### Try-Except Básico
```python
try:
    valor = int(input("Número: "))
except ValueError:
    print("Debe ser número")
```

### Con Mensajes Específicos
```python
try:
    valor = int(input())
    if valor < 0:
        raise ValueError("Debe ser positivo")
except ValueError as e:
    print(f"Error: {e}")
```

### Recuperación
```python
while True:
    try:
        valor = int(input())
        break
    except ValueError:
        print("Intenta de nuevo")
```

## Testing Durante Implementación

### Test Manual de Función
```python
# Después de implementar buscar_por_id

# Caso 1: ID existe
resultado = buscar_por_id(lista, 1)
assert resultado is not None

# Caso 2: ID no existe
resultado = buscar_por_id(lista, 999)
assert resultado is None

# Caso 3: Lista vacía
resultado = buscar_por_id([], 1)
assert resultado is None
```

### Test de Integración
```python
# Después de implementar todo
1. Agregar estudiante → verificar que aparece en lista
2. Buscar estudiante → verificar que lo encuentra
3. Actualizar → verificar que cambió
4. Eliminar → verificar que desapareció
```

## Debugging

### Técnicas Básicas
```python
# Usar print para ver qué pasa
print(f"DEBUG: variable = {variable}")

# Ver contenido de estructura
print(f"DEBUG: lista = {lista}")

# Pausar ejecución
input("Presiona ENTER para continuar...")
```

### Errores Comunes
- Off-by-one (índice incorrecto)
- Modificar lista mientras se itera
- Olvidar return
- Variables sin inicializar

## Conclusión

Implementación cuidadosa ahorra tiempo después. Mejor hacer bien la primera vez.
