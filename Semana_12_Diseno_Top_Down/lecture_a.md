# Clase A: Estrategia de Diseño Top-Down - Semana 12

## ¿Qué es Top-Down?

**Top-Down** significa "de arriba hacia abajo". Empiezas con el problema grande y lo descompones en partes más pequeñas.

### Analogía: Planificar un Viaje

Pregunta grande: "¿Cómo organizo un viaje a París?"

Descomposición:
1. ¿Cómo llego a París?
   - Comprar boleto de avión
   - Reservar hotel
   - Planificar transporte local
2. ¿Qué haré en París?
   - Visitar museos
   - Pasear por la ciudad
   - Probar la comida local
3. ¿Cómo regreso?
   - Comprar boleto de regreso

## Proceso Top-Down

### Paso 1: Identificar el Objetivo Principal
¿Cuál es el problema general?

Ejemplo: "Crear un sistema de gestión de estudiantes"

### Paso 2: Descomponer en Subtareas
¿Cuáles son los componentes principales?

```
Gestión de Estudiantes
├─ Gestión de Datos
│  ├─ Crear estudiante
│  ├─ Modificar estudiante
│  └─ Eliminar estudiante
├─ Reportes
│  ├─ Promedio por estudiante
│  ├─ Ranking de estudiantes
│  └─ Estudiantes de riesgo
└─ Validación
   ├─ Validar entrada
   └─ Verificar integridad de datos
```

### Paso 3: Descomponer Más si es Necesario
¿Se puede dividir aún más?

```
Crear Estudiante
├─ Validar entrada
├─ Crear registro
└─ Guardar datos
```

### Paso 4: Asignar a Funciones
Cada elemento = Una función

```python
def crear_estudiante(nombre, edad, email):
    if not validar_entrada(nombre, edad, email):
        return None
    
    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "email": email
    }
    
    guardar_estudiante(estudiante)
    return estudiante
```

## Ejemplo Completo: Sistema de Calificaciones Académicas

### Nivel 1: Objetivo Principal
```
Crear sistema de calificaciones
```

### Nivel 2: Descomposición Principal
```
Sistema de Calificaciones
├─ Gestión de Estudiantes
├─ Gestión de Calificaciones
├─ Cálculo de Promedios
└─ Generación de Reportes
```

### Nivel 3: Descomposición Detallada
```
Gestión de Estudiantes:
  - obtener_estudiante()
  - agregar_estudiante()
  - listar_estudiantes()

Gestión de Calificaciones:
  - registrar_calificacion()
  - obtener_calificacion()
  - actualizar_calificacion()

Cálculo de Promedios:
  - calcular_promedio_estudiante()
  - calcular_promedio_clase()

Generación de Reportes:
  - generar_reporte_estudiante()
  - generar_reporte_clase()
  - generar_reportes_especiales()
```

### Nivel 4: Implementación
```python
# Funciones de Gestión de Estudiantes
def obtener_estudiante(estudiantes, id):
    for est in estudiantes:
        if est["id"] == id:
            return est
    return None

def agregar_estudiante(estudiantes, nombre, email):
    nuevo_id = len(estudiantes) + 1
    estudiante = {
        "id": nuevo_id,
        "nombre": nombre,
        "email": email,
        "calificaciones": []
    }
    estudiantes.append(estudiante)
    return estudiante

# Funciones de Gestión de Calificaciones
def registrar_calificacion(estudiante, materia, calificacion):
    estudiante["calificaciones"].append({
        "materia": materia,
        "calificacion": calificacion
    })

def calcular_promedio_estudiante(estudiante):
    if not estudiante["calificaciones"]:
        return 0
    total = sum(c["calificacion"] for c in estudiante["calificaciones"])
    return total / len(estudiante["calificaciones"])

# Función de Reporte
def generar_reporte_estudiante(estudiante):
    promedio = calcular_promedio_estudiante(estudiante)
    print(f"\n{'='*40}")
    print(f"Estudiante: {estudiante['nombre']}")
    print(f"ID: {estudiante['id']}")
    print(f"Promedio: {promedio:.2f}")
    print(f"{'='*40}")
```

## Ventajas del Top-Down

1. **Claridad**: Ves la estructura completa primero
2. **Organización**: Código bien estructurado
3. **Escalabilidad**: Fácil agregar nuevas características
4. **Mantenibilidad**: Fácil encontrar y modificar código
5. **Colaboración**: Diferentes personas pueden trabajar en diferentes módulos

## Refuerzo/Refinamiento

Después de diseñar, es común refinar:
- Agregar más detalles a algunas funciones
- Simplificar otras
- Reorganizar la estructura

---

**Próxima clase**: Veremos refinamiento paso a paso con Python.

