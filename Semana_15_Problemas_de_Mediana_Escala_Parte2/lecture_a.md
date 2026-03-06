# Clase A: Implementación Completa - Semana 15

## Completar la Implementación

En esta semana completamos el sistema iniciado en Semana 14.

### Elementos Adicionales a Implementar

#### 1. Validación Robusta

```python
def validar_email(email):
    """Valida un formato de email"""
    return "@" in email and "." in email

def validar_nombre(nombre):
    """Valida el nombre"""
    return len(nombre) > 0 and nombre.replace(" ", "").isalpha()

def obtener_entrada_valida(solicitud, tipo, validador):
    """Obtiene entrada válida del usuario"""
    while True:
        try:
            entrada = input(solicitud)
            if validador(entrada):
                return entrada
            print("Entrada inválida")
        except Exception as e:
            print(f"Error: {e}")
```

#### 2. Manejo de Errores con Try/Except

```python
def agregar_calificacion_segura(estudiante, materia, calificacion_str):
    """Agrega calificación con manejo de errores"""
    try:
        calificacion = float(calificacion_str)
        
        if not (0 <= calificacion <= 100):
            return False, "Calificación debe estar entre 0 y 100"
        
        estudiante["calificaciones"][materia] = calificacion
        return True, "Calificación registrada"
    
    except ValueError:
        return False, "Debe ingresar un número válido"
    except Exception as e:
        return False, f"Error: {e}"
```

#### 3. Pruebas de Funciones

```python
def prueba_crear_estudiante():
    """Prueba la función crear_estudiante"""
    est = crear_estudiante("Juan", "juan@example.com")
    assert est["nombre"] == "Juan"
    assert est["email"] == "juan@example.com"
    print("✓ Prueba crear_estudiante pasada")

def prueba_calcular_promedio():
    """Prueba el cálculo de promedio"""
    est = crear_estudiante("Juan", "juan@example.com")
    est["calificaciones"] = {"Mat": 80, "Esp": 90}
    promedio = calcular_promedio_estudiante(est)
    assert promedio == 85
    print("✓ Prueba calcular_promedio pasada")

def ejecutar_pruebas():
    """Ejecuta todas las pruebas"""
    prueba_crear_estudiante()
    prueba_calcular_promedio()
    print("\n✓ Todas las pruebas pasaron")
```

#### 4. Características Avanzadas

**Búsqueda avanzada:**
```python
def buscar_estudiantes_por_estado(sistema, estado_buscado):
    """Busca estudiantes por estado"""
    resultados = []
    for est in sistema["estudiantes"]:
        promedio = calcular_promedio_estudiante(est)
        estado = obtener_estado(promedio)
        if estado == estado_buscado:
            resultados.append(est)
    return resultados
```

**Estadísticas:**
```python
def obtener_estadisticas(sistema):
    """Obtiene estadísticas del sistema"""
    promedios = []
    for est in sistema["estudiantes"]:
        promedios.append(calcular_promedio_estudiante(est))
    
    if not promedios:
        return None
    
    return {
        "cantidad_estudiantes": len(sistema["estudiantes"]),
        "promedio_general": sum(promedios) / len(promedios),
        "promedio_maximo": max(promedios),
        "promedio_minimo": min(promedios)
    }
```

---

**Próxima semana**: Presentación final del proyecto único.

