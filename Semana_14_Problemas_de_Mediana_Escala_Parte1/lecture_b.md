# Clase B: Diseño y Comienzo de Implementación - Semana 14

## Fase de Diseño

### Paso 1: Estructura de Datos

Para el sistema de estudiantes:

```python
def crear_sistema():
    """Crea la estructura del sistema"""
    return {
        "estudiantes": [],
        "siguiente_id": 1,
        "materias": ["Matemáticas", "Español", "Historia", "Ciencias"]
    }

def crear_estudiante(nombre, email):
    """Crea un nuevo estudiante"""
    return {
        "id": None,  # Se asignará al agregar
        "nombre": nombre,
        "email": email,
        "calificaciones": {}
    }
```

### Paso 2: Funciones de Gestión de Datos

```python
def agregar_estudiante(sistema, nombre, email):
    """Agrega un estudiante al sistema"""
    estudiante = crear_estudiante(nombre, email)
    estudiante["id"] = sistema["siguiente_id"]
    sistema["estudiantes"].append(estudiante)
    sistema["siguiente_id"] += 1
    return estudiante

def obtener_estudiante(sistema, estudiante_id):
    """Obtiene un estudiante por ID"""
    for est in sistema["estudiantes"]:
        if est["id"] == estudiante_id:
            return est
    return None

def buscar_estudiante_por_nombre(sistema, nombre):
    """Busca estudiantes por nombre"""
    resultados = []
    for est in sistema["estudiantes"]:
        if nombre.lower() in est["nombre"].lower():
            resultados.append(est)
    return resultados
```

### Paso 3: Funciones de Calificaciones

```python
def agregar_calificacion(estudiante, materia, calificacion):
    """Agrega una calificación a un estudiante"""
    if 0 <= calificacion <= 100:
        estudiante["calificaciones"][materia] = calificacion
        return True
    return False

def calcular_promedio_estudiante(estudiante):
    """Calcula el promedio de un estudiante"""
    if not estudiante["calificaciones"]:
        return 0
    
    total = sum(estudiante["calificaciones"].values())
    cantidad = len(estudiante["calificaciones"])
    return total / cantidad

def obtener_estado(promedio):
    """Obtiene el estado basado en promedio"""
    if promedio >= 80:
        return "Excelente"
    elif promedio >= 70:
        return "Bueno"
    elif promedio >= 60:
        return "Aceptable"
    else:
        return "En Riesgo"
```

### Paso 4: Funciones de Reporte

```python
def generar_reporte_estudiante(estudiante):
    """Genera un reporte para un estudiante"""
    promedio = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio)
    
    reporte = f"""
    {'='*50}
    REPORTE DE ESTUDIANTE
    {'='*50}
    ID: {estudiante['id']}
    Nombre: {estudiante['nombre']}
    Email: {estudiante['email']}
    
    Calificaciones:
    {generar_tabla_calificaciones(estudiante)}
    
    Promedio: {promedio:.2f}
    Estado: {estado}
    {'='*50}
    """
    
    return reporte

def generar_tabla_calificaciones(estudiante):
    """Genera una tabla de calificaciones"""
    tabla = ""
    for materia, calificacion in estudiante["calificaciones"].items():
        tabla += f"    {materia}: {calificacion}\n"
    return tabla
```

### Paso 5: Menú Principal

```python
def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN DE ESTUDIANTES")
    print("="*50)
    print("1. Agregar estudiante")
    print("2. Agregar calificación")
    print("3. Ver reporte de estudiante")
    print("4. Listar todos los estudiantes")
    print("5. Buscar estudiante")
    print("6. Salir")
    return input("Opción: ")

def procesar_opcion(sistema, opcion):
    """Procesa la opción del usuario"""
    if opcion == "1":
        nombre = input("Nombre: ")
        email = input("Email: ")
        agregar_estudiante(sistema, nombre, email)
        print("Estudiante agregado")
    
    elif opcion == "2":
        est_id = int(input("ID del estudiante: "))
        est = obtener_estudiante(sistema, est_id)
        
        if est:
            materia = input("Materia: ")
            calificacion = float(input("Calificación: "))
            
            if agregar_calificacion(est, materia, calificacion):
                print("Calificación registrada")
            else:
                print("Calificación inválida")
        else:
            print("Estudiante no encontrado")
    
    elif opcion == "3":
        est_id = int(input("ID del estudiante: "))
        est = obtener_estudiante(sistema, est_id)
        
        if est:
            print(generar_reporte_estudiante(est))
        else:
            print("Estudiante no encontrado")
    
    elif opcion == "6":
        return False
    
    return True

def main():
    """Programa principal"""
    sistema = crear_sistema()
    activo = True
    
    while activo:
        opcion = mostrar_menu()
        activo = procesar_opcion(sistema, opcion)
    
    print("Hasta luego")

if __name__ == "__main__":
    main()
```

---

**Próxima semana**: Completar implementación, testing y refinamiento.

