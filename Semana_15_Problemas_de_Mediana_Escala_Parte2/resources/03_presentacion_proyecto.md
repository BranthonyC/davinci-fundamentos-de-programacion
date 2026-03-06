# Presentación de Proyectos

## Preparación para Presentar

### 1. Conoce tu Código
- Entiende cada parte
- Puedes explicar decisiones
- Puedes responder preguntas
- Practicado y seguro

### 2. Prepara Demostración
```
1. Caso normal
2. Casos límite
3. Manejo de errores
4. Características especiales
```

### 3. Material de Apoyo
- Código impreso (opcional)
- Diapositivas con puntos clave
- Ejemplos de entrada/salida
- Documentación clara

## Estructura de Presentación

### Introducción (1-2 minutos)
- Nombre del proyecto
- Objetivo
- Problema que resuelve
- Por qué importante

### Análisis (1-2 minutos)
- Requisitos identificados
- Datos que maneja
- Operaciones principales

### Diseño (1-2 minutos)
- Estructura de datos
- Funciones principales
- Cómo está organizado

### Demostración (3-5 minutos)
- Ejecutar programa
- Mostrar funcionalidades
- Casos de uso reales
- Manejo de errores

### Resultados (1 minuto)
- Lo que funciona bien
- Limitaciones
- Posibles mejoras

### Conclusión (1 minuto)
- Resumen
- Aprendizajes
- Gracias y preguntas

## Tips de Presentación

### Comunicación Verbal
- ✓ Habla claro y despacio
- ✓ Mira a la audiencia
- ✓ Usa lenguaje simple
- ✓ Evita términos técnicos innecesarios
- ✗ No leas el código verbatim
- ✗ No hables demasiado rápido

### Uso de Pantalla
- ✓ Asegúrate que se vea bien
- ✓ Fuente grande
- ✓ Scroll lentamente
- ✓ Enseña entrada y salida
- ✗ No muestres problemas del código
- ✗ No hagas cambios durante presentación

### Manejo de Tiempo
```
Guión de 10 minutos:
- Introducción: 1 min
- Análisis: 1 min
- Diseño: 1 min
- Demostración: 5 min
- Conclusión: 1 min
- Preguntas: 1 min
```

## Documentación del Proyecto

### README.md
```markdown
# Nombre del Proyecto

## Descripción
[Qué hace el programa]

## Cómo Usar
1. Ejecutar: python archivo.py
2. Seleccionar opción del menú
3. Ingresar datos cuando se pida

## Funcionalidades
- Agregar registro
- Buscar
- Actualizar
- Eliminar

## Requisitos
- Python 3.6+
- [Librerías externas si aplica]

## Autor
[Tu nombre]

## Fecha
[Fecha]
```

### Comentarios en Código
```python
def buscar_por_id(lista, id):
    """
    Busca estudiante por ID.
    
    Args:
        lista: Lista de estudiantes
        id: ID a buscar
    
    Returns:
        dict: Estudiante encontrado o None
    
    Ejemplo:
        >>> est = buscar_por_id(estudiantes, 1)
        >>> est['nombre']
        'Juan'
    """
```

## Responder Preguntas

### Preparación
- Anticipa preguntas comunes
- Prepara respuestas
- Practica explicaciones

### Durante Presentación
- ✓ Escucha completamente la pregunta
- ✓ Toma tiempo antes de responder
- ✓ Si no sabes, sé honesto
- ✗ No interrumpas
- ✗ No defiendas agresivamente

### Respuestas Estratégicas
```
Pregunta: "¿Por qué elegiste esa estructura?"
Respuesta: "Porque permite búsquedas rápidas y
es fácil de entender"

Pregunta: "¿Cuál es la limitación?"
Respuesta: "Actualmente solo funciona en memoria.
En futuro podría guardar en archivo."

Pregunta: "¿Qué mejorarías?"
Respuesta: "Agregaría persistencia en base de datos
y una interfaz gráfica"
```

## Evaluación del Proyecto

Típicamente se evalúa:

### Funcionalidad (40%)
- ¿Hace lo que promete?
- ¿CRUD funciona?
- ¿Manejo de errores?

### Código (30%)
- ¿Está bien organizado?
- ¿Funciones claras?
- ¿Comentarios útiles?

### Presentación (20%)
- ¿Se entiende bien?
- ¿Demostración clara?
- ¿Responde preguntas?

### Documentación (10%)
- ¿README claro?
- ¿Código comentado?
- ¿Instrucciones de uso?

## Checklist Final

Antes de presentar:
- [ ] Código funciona completamente
- [ ] Practicaste demostración
- [ ] Tienes ejemplos listos
- [ ] Documentación está completa
- [ ] Puedes explicar decisiones
- [ ] Preparado para preguntas
- [ ] Presentación está timed
- [ ] Vestuario apropiado
- [ ] Descansaste bien
- [ ] ¡Estás nervioso pero listo!

## Después de la Presentación

### Obtener Feedback
- Pide retroalimentación
- Escucha crítica constructiva
- Toma notas de mejoras

### Documentar Aprendizajes
```
- Qué funcionó bien:
- Qué fue difícil:
- Qué mejoraría:
- Qué aprendí:
```

## Conclusión

Una buena presentación muestra no solo tu código, sino tu capacidad de comunicar y defender tus decisiones. Es tan importante como el código mismo.
