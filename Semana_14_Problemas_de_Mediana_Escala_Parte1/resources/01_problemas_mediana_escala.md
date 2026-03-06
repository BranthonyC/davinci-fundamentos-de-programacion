# Problemas de Mediana Escala

## Definición

Un problema de mediana escala es aquel que requiere:
- 10-20 funciones
- Múltiples tipos de datos
- Operaciones sobre colecciones
- Interfaz de usuario compleja
- Potencial para crecimiento

## Características

### 1. Datos Complejos
```python
# No solo números, sino estructuras
estudiante = {
    'id': 1,
    'nombre': 'Juan',
    'edad': 20,
    'notas': [85, 90, 78],
    'email': 'juan@ejemplo.com'
}
```

### 2. Múltiples Operaciones
Sobre los mismos datos:
- Agregar
- Buscar
- Modificar
- Eliminar
- Ordenar
- Filtrar

### 3. Persistencia
Mantener datos durante la ejecución:
```python
estudiantes = []  # Lista que persiste en memoria

while True:
    # Usuario puede agregar, buscar, modificar
    # La lista se mantiene
```

### 4. Interfaz Rica
Menús, opciones, navegación:
```python
while True:
    mostrar_menu()
    opcion = input("Selecciona: ")
    
    if opcion == "1":
        crear_registro()
    elif opcion == "2":
        listar_registros()
    # ...
```

## Ejemplos Comunes

### Ejemplo 1: Sistema de Registros
```
Sistema de Estudiantes:
- Agregar estudiante
- Ver todos
- Buscar por nombre/ID
- Actualizar notas
- Eliminar estudiante
- Estadísticas (promedio, mejor, peor)
```

### Ejemplo 2: Gestión de Inventario
```
Sistema de Productos:
- Agregar producto
- Verificar stock
- Actualizar cantidad
- Vender
- Generar reportes
```

### Ejemplo 3: Agenda de Contactos
```
Sistema de Contactos:
- Agregar contacto
- Buscar
- Actualizar número
- Eliminar
- Mostrar todos
- Exportar
```

## Escala de Complejidad

| Característica | Pequeña | Mediana | Grande |
|---|---|---|---|
| Funciones | 1-5 | 10-20 | 50+ |
| Datos | Simples | Complejos | Muy complejos |
| Persistencia | No | En memoria | Base de datos |
| Usuarios | Uno | Pocos | Muchos |
| Interfaces | CLI básica | Menús ricos | GUI/Web |

## Requisitos Típicos

### Funcionalidad
1. CRUD completo
2. Búsqueda y filtrado
3. Validación robusta
4. Reportes/estadísticas

### Interfaz
1. Menú principal
2. Submenús
3. Mensajes claros
4. Confirmaciones

### Robustez
1. Validación de entrada
2. Manejo de errores
3. Casos límite
4. Recuperación de fallos

## Estructura Recomendada

```python
# 1. Constantes
MAX_ESTUDIANTES = 100

# 2. Funciones de Validación
def validar_edad(edad):
    pass

# 3. Funciones CRUD
def agregar_estudiante(lista, datos):
    pass

def buscar_estudiante(lista, id):
    pass

# 4. Funciones de Presentación
def mostrar_menu():
    pass

def mostrar_estudiante(est):
    pass

# 5. Función Principal
def main():
    datos = []
    while True:
        # Menú y opciones
        pass

# 6. Punto de entrada
if __name__ == "__main__":
    main()
```

## Pasos de Desarrollo

### Paso 1: Análisis
- Entender requisitos
- Identificar datos
- Planificar operaciones

### Paso 2: Diseño
- Estructura de datos
- Funciones necesarias
- Flujo de interfaz

### Paso 3: Codificación
- Empezar con CRUD
- Luego validación
- Finalmente presentación

### Paso 4: Pruebas
- Cada función
- Casos límite
- Integración

### Paso 5: Documentación
- Código comentado
- README
- Ejemplos de uso

## Diferencias Clave con Pequeña Escala

### Pequeña Escala
```python
# Generalmente una función
calificacion = int(input("Nota: "))
if calificacion >= 70:
    print("Aprobado")
else:
    print("Desaprobado")
```

### Mediana Escala
```python
# Múltiples funciones, datos persistentes
estudiantes = []

def agregar_estudiante():
    nombre = obtener_nombre_valido()
    id = generar_id()
    notas = obtener_notas_validas()
    est = crear_registro(nombre, id, notas)
    estudiantes.append(est)

def procesar_aplicacion():
    while True:
        mostrar_menu()
        opcion = input("Selecciona: ")
        
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            mostrar_todos(estudiantes)
        # ...
```

## Conclusión

Los problemas de mediana escala son el siguiente paso después de lo básico. Requieren mejora planificación y mejor organización, pero son alcanzables con lo que aprendiste.
