# Semana 16 - Clase A: Presentación Profesional

## Hook
**"Llegaste desde 'Hola Mundo' hasta hacer un estimador de costos real. Ahora muestras lo que lograste."**

---

## Cómo Presentar un Programa Profesionalmente

### Paso 1: Introducción (1 minuto)
```
"He desarrollado un Estimador de Costos para viviendas
en Guatemala. Calcula presupuestos basado en área,
número de pisos y nivel de acabado."
```

### Paso 2: Demo en Vivo (3 minutos)
```python
# Ejecutar el programa con datos de ejemplo
resultado = estimador_costo_casa(100, 2, 2)
reporte_presupuesto(resultado, 100, 2, 2)

# Mostrar cómo cambia con diferentes parámetros
resultado = estimador_costo_casa(150, 3, 3)
reporte_presupuesto(resultado, 150, 3, 3)
```

### Paso 3: Explicar Código Clave (2 minutos)
```
"La función principal divide el problema en partidas:
- Cimientos: volumen × precio
- Columnas: cantidad × altura × precio
- ...

Cada partida es una función independiente, lo que hace
el código mantenible y extensible."
```

### Paso 4: Preguntas (2 minutos)
```
¿Preguntas?
¿Cuáles serían las mejoras futuras?
¿Cómo se usa esto en ingeniería real?
```

---

## Estructura de Presentación

```
Inicio
  ↓
¿Qué es el programa?
  ↓
Demo ejecutando
  ↓
Arquitectura (funciones)
  ↓
Código clave (2-3 funciones importantes)
  ↓
Resultados / Salida
  ↓
Reflexión: Qué aprendiste
  ↓
Preguntas
  ↓
Fin
```

---

## Formato del Código

```python
"""
ESTIMADOR DE COSTOS - PROYECTO FINAL SEMANA 16

Autor: [Tu nombre]
Fecha: Marzo 2026

Descripción:
    Programa que estima el costo de construcción de una
    vivienda en Guatemala basado en especificaciones técnicas.

Funcionamiento:
    1. Recibe área, número de pisos, y nivel de acabado
    2. Calcula cantidades de materiales por partida
    3. Multiplica por precios de mercado
    4. Genera reporte profesional

Uso:
    resultado = estimador_costo_casa(100, 2, 2)
    reporte_presupuesto(resultado, 100, 2, 2)
"""
```

---

## Checklist de Presentación

- [ ] Código ejecutable (sin errores)
- [ ] Datos de ejemplo claros
- [ ] Docstrings completos
- [ ] Números realistas
- [ ] Reportes legibles
- [ ] Explicación clara de lógica
- [ ] Manejo de errores
- [ ] Código comentado en secciones complejas

---

## Próxima Clase

Presentaciones finales y reflexión.
