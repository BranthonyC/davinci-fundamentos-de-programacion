# Clase B: Refinamiento y Presentación - Semana 15

## Refinamiento del Código

### 1. Code Review Checklist

- [ ] Funciona sin errores
- [ ] Maneja casos especiales
- [ ] Nombres descriptivos
- [ ] Comentarios claros
- [ ] Sin código duplicado
- [ ] Funciones cortas (< 20 líneas)
- [ ] Validación de entrada
- [ ] Manejo de errores

### 2. Mejoras de Usabilidad

```python
def mejorar_menu():
    """Menú mejorado con opciones numeradas"""
    opciones = {
        "1": ("Agregar estudiante", agregar_estudiante_interactivo),
        "2": ("Agregar calificación", agregar_calificacion_interactiva),
        "3": ("Ver reporte", ver_reporte_interactivo),
        "4": ("Buscar estudiante", buscar_estudiante_interactivo),
        "5": ("Ver estadísticas", ver_estadisticas),
        "6": ("Salir", None)
    }
    
    for num, (texto, _) in opciones.items():
        print(f"{num}. {texto}")
    
    return input("Opción: ")
```

### 3. Guardar Datos (Persistencia Básica)

```python
import json

def guardar_sistema(sistema, archivo="sistema.json"):
    """Guarda el sistema en un archivo"""
    with open(archivo, "w") as f:
        json.dump(sistema, f, indent=2)
    print(f"Datos guardados en {archivo}")

def cargar_sistema(archivo="sistema.json"):
    """Carga el sistema de un archivo"""
    try:
        with open(archivo, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return crear_sistema()
```

## Preparación para la Presentación

### Estructura de Presentación

1. **Introducción** (1-2 minutos)
   - Nombre del proyecto
   - Propósito
   - Características principales

2. **Demostración** (5-7 minutos)
   - Mostrar funcionamiento
   - Casos de uso reales
   - Características especiales

3. **Explicación de Código** (2-3 minutos)
   - Estructura modular
   - Funciones principales
   - Decisiones de diseño

4. **Conclusiones** (1 minuto)
   - Resumen
   - Lecciones aprendidas
   - Posibles mejoras

### Tips de Presentación

1. **Prepárate bien**
   - Practica la demostración varias veces
   - Ten datos de prueba listos
   - Domina el flujo del programa

2. **Código limpio en pantalla**
   - Aumenta el tamaño de fuente
   - Comenta el código importante
   - Navega rápidamente

3. **Habla claro**
   - Explica lo que haces
   - Mantén ritmo constante
   - Evita tecnicismos innecesarios

4. **Manejo de preguntas**
   - Escucha la pregunta completa
   - Responde concisamente
   - Si no sabes, sé honesto

### Rúbrica de Evaluación Final

**Funcionalidad (40%)**
- ¿Funciona sin errores? (15%)
- ¿Maneja casos especiales? (15%)
- ¿Cumple con requisitos? (10%)

**Diseño Técnico (30%)**
- ¿Es modular? (10%)
- ¿Código de calidad? (10%)
- ¿Bien documentado? (10%)

**Presentación (20%)**
- ¿Demo clara? (10%)
- ¿Explicación buena? (10%)

**Actitud (10%)**
- ¿Demuestra dominio? (5%)
- ¿Responde preguntas? (5%)

---

**Próxima semana**: Presentación final del proyecto único (Semana 16).

