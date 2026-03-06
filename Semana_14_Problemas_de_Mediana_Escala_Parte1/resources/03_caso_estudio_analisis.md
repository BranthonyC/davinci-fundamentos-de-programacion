# Caso de Estudio: Análisis de un Sistema de Registro

## Problema: Sistema de Estudiantes

### Requisitos
Se necesita un programa para gestionar estudiantes de una escuela:
- Agregar nuevo estudiante
- Ver lista completa
- Buscar estudiante por ID o nombre
- Actualizar información
- Eliminar estudiante
- Ver estadísticas (cantidad, promedio de edad)

### Datos de Estudiante
```python
{
    'id': 1,              # Identificador único
    'nombre': 'Juan',     # Nombre completo
    'edad': 20,           # Edad en años
    'email': 'juan@...',  # Correo
    'notas': [85, 90, 78] # Lista de calificaciones
}
```

## Análisis de Requisitos

### ¿Qué datos almacenar?
```
✓ Lista de estudiantes (persisten durante ejecución)
✓ ID único por estudiante
✓ Múltiples campos por estudiante
✓ Notas como lista (para promedio)
```

### ¿Qué operaciones realizar?
```
CREAR: agregar_estudiante(nombre, edad, email, notas)
LEER: buscar_estudiante(id), listar_todos(), obtener_promedio()
ACTUALIZAR: actualizar_estudiante(id, nuevos_datos)
ELIMINAR: eliminar_estudiante(id)
```

### ¿Cómo presentar interfaz?
```
Menú principal
├─ 1. Agregar estudiante
├─ 2. Ver lista completa
├─ 3. Buscar estudiante
├─ 4. Actualizar información
├─ 5. Eliminar estudiante
├─ 6. Ver estadísticas
└─ 7. Salir
```

## Diseño de la Solución

### Estructura de Datos
```python
estudiantes = [
    {'id': 1, 'nombre': 'Juan', 'edad': 20, ...},
    {'id': 2, 'nombre': 'Ana', 'edad': 21, ...},
    {'id': 3, 'nombre': 'Bob', 'edad': 19, ...},
]
```

### Funciones Necesarias

#### Nivel 1: Funciones Básicas de Validación
```
validar_edad(edad) → bool
validar_nombre(nombre) → bool
validar_email(email) → bool
validar_id_unico(lista, id) → bool
```

#### Nivel 2: Funciones CRUD
```
crear_registro(nombre, edad, email, notas) → dict
buscar_por_id(lista, id) → dict o None
buscar_por_nombre(lista, nombre) → lista de dict
actualizar_registro(lista, id, datos) → bool
eliminar_registro(lista, id) → bool
```

#### Nivel 3: Funciones de Presentación
```
mostrar_menu() → None
mostrar_estudiante(est) → None
mostrar_lista(lista) → None
mostrar_estadisticas(lista) → None
```

#### Nivel 4: Función Orquestadora
```
main() → None
```

## Implementación Paso a Paso

### Paso 1: Estructura Base
```python
estudiantes = []
proximo_id = 1

def main():
    global proximo_id
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona: ")
        
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            listar_estudiantes()
        # ...
        elif opcion == "7":
            break
```

### Paso 2: Función CREAR
```python
def agregar_estudiante():
    global proximo_id
    
    # Validar entrada
    nombre = input("Nombre: ")
    if not validar_nombre(nombre):
        print("Nombre inválido")
        return
    
    edad = int(input("Edad: "))
    if not validar_edad(edad):
        print("Edad inválida")
        return
    
    # Crear registro
    est = {
        'id': proximo_id,
        'nombre': nombre,
        'edad': edad,
        # ...
    }
    
    estudiantes.append(est)
    proximo_id += 1
    print("Estudiante agregado")
```

### Paso 3: Función LEER
```python
def buscar_estudiante():
    id = int(input("Ingresa ID a buscar: "))
    
    for est in estudiantes:
        if est['id'] == id:
            mostrar_estudiante(est)
            return
    
    print("No encontrado")
```

### Paso 4: Función ACTUALIZAR
```python
def actualizar_estudiante():
    id = int(input("ID a actualizar: "))
    
    for est in estudiantes:
        if est['id'] == id:
            campo = input("¿Qué actualizar? (nombre/edad/email): ")
            nuevo_valor = input(f"Nuevo {campo}: ")
            est[campo] = nuevo_valor
            print("Actualizado")
            return
    
    print("No encontrado")
```

### Paso 5: Función ELIMINAR
```python
def eliminar_estudiante():
    id = int(input("ID a eliminar: "))
    
    for i, est in enumerate(estudiantes):
        if est['id'] == id:
            estudiantes.pop(i)
            print("Eliminado")
            return
    
    print("No encontrado")
```

## Flujo de Ejecución Ejemplo

```
USUARIO: Ejecuta programa
├─ SISTEMA: Muestra menú
├─ USUARIO: Elige opción 1 (agregar)
├─ SISTEMA: Pide datos
├─ USUARIO: Ingresa "Juan", 20, "juan@email.com"
├─ SISTEMA: Valida datos
├─ SISTEMA: Agrega a lista
├─ SISTEMA: Muestra menú
├─ USUARIO: Elige opción 2 (ver lista)
├─ SISTEMA: Muestra todos los estudiantes
└─ ... (más operaciones)
```

## Consideraciones de Calidad

### Validación
```
✓ ¿Es edad un número?
✓ ¿Está edad en rango válido?
✓ ¿Es nombre no-vacío?
✓ ¿Es email formato válido?
✓ ¿Existe ID duplicado?
```

### Manejo de Errores
```
✓ Si búsqueda no encuentra: Mensaje claro
✓ Si entrada inválida: Solicitar de nuevo
✓ Si ocurre excepción: Capturar y manejar
```

### Experiencia Usuario
```
✓ Menús claros y organizados
✓ Mensajes descriptivos
✓ Confirmaciones después de acciones
✓ Opción para salir siempre disponible
```

## Extensiones Futuras

```
1. Persistencia en archivo
2. Búsquedas avanzadas
3. Reportes y gráficos
4. Autenticación de usuarios
5. Base de datos
```

## Conclusión

Este análisis demuestra cómo abordar un problema de mediana escala:
1. Entender requisitos
2. Identificar datos
3. Planificar operaciones
4. Diseñar estructura
5. Implementar paso a paso
6. Validar y refinar
