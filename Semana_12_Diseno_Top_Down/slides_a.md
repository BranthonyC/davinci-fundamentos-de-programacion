# Diapositivas: Diseño Top-Down - Semana 12

## Diapositiva 1: Top-Down vs Bottom-Up
```
Top-Down: Grande → Pequeño
  Problema → Subtareas → Funciones

Bottom-Up: Pequeño → Grande
  Funciones → Módulos → Programa
```

---

## Diapositiva 2: Analogía del Viaje
```
Objetivo: Viajar a París

Descomposición:
├─ Preparación
├─ Transporte
├─ Alojamiento
├─ Actividades
└─ Regreso
```

---

## Diapositiva 3: Proceso Top-Down
```
1. Identificar objetivo principal
   ↓
2. Descomponer en subtareas
   ↓
3. Descomponer más si es necesario
   ↓
4. Asignar a funciones
   ↓
5. Implementar
```

---

## Diapositiva 4: Ejemplo - Sistema de Calificaciones
```
Sistema de Calificaciones
├─ Gestión de Estudiantes
├─ Gestión de Calificaciones
├─ Cálculo de Promedios
└─ Generación de Reportes
```

---

## Diapositiva 5: Árbol de Descomposición
```
                   Problema
                      │
          ┌───────────┼───────────┐
        Tarea1      Tarea2      Tarea3
          │           │           │
        Sub1a       Sub2a       Sub3a
        Sub1b       Sub2b       Sub3b
```

---

## Diapositiva 6: Función para Cada Elemento
```
Cada elemento del árbol → Una función

Gestión de Estudiantes:
  - obtener_estudiante()
  - agregar_estudiante()
  - listar_estudiantes()
```

---

## Diapositiva 7: Niveles de Abstracción
```
Nivel Alto:
  procesar_clase()
  
Nivel Medio:
  procesar_estudiante()
  calcular_promedio()
  
Nivel Bajo:
  validar_entrada()
  guardar_datos()
```

---

## Diapositiva 8: Ventajas
```
✓ Estructura clara
✓ Código organizado
✓ Fácil de entender
✓ Fácil de mantener
✓ Fácil de extender
```

---

## Diapositiva 9: Refuerzo y Refinamiento
```
Versión 1:
  - Estructura general

Versión 2:
  - Agregar validaciones

Versión 3:
  - Agregar características

Versión final:
  - Pulir detalles
```

---

## Diapositiva 10: Cuándo Usar Top-Down
```
✓ Problemas grandes y complejos
✓ Trabajo en equipo
✓ Cuando sabes qué necesitas

✗ Problemas muy simples
✗ Cuando aún exploras el problema
```

