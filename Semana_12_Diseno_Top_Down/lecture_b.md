# Clase B: Refinamiento Paso a Paso - Semana 12

## Refinamiento Iterativo

El diseño TOP-DOWN no es lineal. Generalmente pasamos por varias versiones:

### Versión 1: Estructura Básica
Defino la estructura general sin detalles.

```python
def gestionar_clase():
    """Estructura general"""
    # TODO: Implementar detalles
    pass
```

### Versión 2: Descomposición
Agrego el siguiente nivel de detalle.

```python
def gestionar_clase():
    estudiantes = []
    
    while True:
        opcion = input("Menú: ")
        
        if opcion == "1":
            agregar_estudiante(estudiantes)
        elif opcion == "2":
            registrar_calificacion(estudiantes)
        elif opcion == "3":
            mostrar_reportes(estudiantes)
        elif opcion == "4":
            break

def agregar_estudiante(estudiantes):
    pass  # Implementar después

def registrar_calificacion(estudiantes):
    pass  # Implementar después
```

### Versión 3: Implementación Completa
Implemento cada función.

```python
def agregar_estudiante(estudiantes):
    nombre = input("Nombre: ")
    email = input("Email: ")
    
    estudiante = {
        "id": len(estudiantes) + 1,
        "nombre": nombre,
        "email": email,
        "calificaciones": []
    }
    
    estudiantes.append(estudiante)
    print("Estudiante agregado")
```

## Ejemplo Detallado: Sistema de Biblioteca

### Fase 1: Diseño General
```
Sistema de Biblioteca
├─ Gestión de Libros
├─ Gestión de Préstamos
└─ Reportes
```

### Fase 2: Descomposición
```
Gestión de Libros:
  - agregar_libro()
  - buscar_libro()
  - listar_libros()
  - eliminar_libro()

Gestión de Préstamos:
  - prestar_libro()
  - devolver_libro()
  - listar_prestamos()

Reportes:
  - reportar_libros_disponibles()
  - reportar_libros_prestados()
```

### Fase 3: Estructuras de Datos
```python
# Libro
libro = {
    "id": 1,
    "titulo": "1984",
    "autor": "George Orwell",
    "disponible": True
}

# Préstamo
prestamo = {
    "id": 1,
    "libro_id": 1,
    "usuario": "Juan",
    "fecha_prestamo": "2024-01-15",
    "fecha_devolucion": None
}
```

### Fase 4: Implementación

```python
def crear_biblioteca():
    """Crea la estructura de datos de la biblioteca"""
    return {
        "libros": [],
        "prestamos": [],
        "siguiente_libro_id": 1,
        "siguiente_prestamo_id": 1
    }

def agregar_libro(biblioteca, titulo, autor):
    """Agrega un nuevo libro"""
    libro = {
        "id": biblioteca["siguiente_libro_id"],
        "titulo": titulo,
        "autor": autor,
        "disponible": True
    }
    biblioteca["libros"].append(libro)
    biblioteca["siguiente_libro_id"] += 1
    return libro

def buscar_libro(biblioteca, titulo):
    """Busca un libro por título"""
    for libro in biblioteca["libros"]:
        if libro["titulo"].lower() == titulo.lower():
            return libro
    return None

def prestar_libro(biblioteca, titulo, usuario):
    """Presta un libro a un usuario"""
    libro = buscar_libro(biblioteca, titulo)
    
    if not libro:
        return False, "Libro no existe"
    
    if not libro["disponible"]:
        return False, "Libro no está disponible"
    
    libro["disponible"] = False
    
    prestamo = {
        "id": biblioteca["siguiente_prestamo_id"],
        "libro_id": libro["id"],
        "usuario": usuario,
        "fecha_prestamo": "2024-01-15"
    }
    
    biblioteca["prestamos"].append(prestamo)
    biblioteca["siguiente_prestamo_id"] += 1
    
    return True, "Préstamo registrado"

def devolver_libro(biblioteca, titulo):
    """Devuelve un libro prestado"""
    libro = buscar_libro(biblioteca, titulo)
    
    if not libro:
        return False, "Libro no existe"
    
    libro["disponible"] = True
    
    # Marcar préstamo como devuelto
    for prestamo in biblioteca["prestamos"]:
        if prestamo["libro_id"] == libro["id"] and prestamo["fecha_devolucion"] is None:
            prestamo["fecha_devolucion"] = "2024-01-20"
            break
    
    return True, "Devolución registrada"

def listar_disponibles(biblioteca):
    """Lista todos los libros disponibles"""
    disponibles = [l for l in biblioteca["libros"] if l["disponible"]]
    return disponibles

def mostrar_reportes(biblioteca):
    """Muestra reportes de la biblioteca"""
    print("\n" + "="*50)
    print("REPORTE DE BIBLIOTECA")
    print("="*50)
    print(f"Total de libros: {len(biblioteca['libros'])}")
    print(f"Disponibles: {len(listar_disponibles(biblioteca))}")
    print(f"Total de préstamos: {len(biblioteca['prestamos'])}")
    print("="*50)
```

## Buenas Prácticas de Refinamiento

1. **Comienza simple**: Versión básica primero
2. **Itera**: Agrega complejidad gradualmente
3. **Prueba frecuentemente**: Verifica que todo funcione
4. **Refactoriza**: Mejora el código conforme avanzas
5. **Documenta**: Comenta cambios importantes

---

**Próxima semana**: Veremos el enfoque opuesto: BOTTOM-UP.

