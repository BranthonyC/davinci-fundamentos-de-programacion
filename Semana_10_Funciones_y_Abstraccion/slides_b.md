# Diapositivas - Semana 10 Clase B: Funciones Avanzadas

## Diapositiva 1: Portada
```
SEMANA 10 - CLASE B: FUNCIONES AVANZADAS
Múltiples parámetros, return múltiple, scope, jerarquía
```

## Diapositiva 2: Return Múltiple
```
def analizar_concreto(fc_obtenido, fc_minimo=210):
    cumple = fc_obtenido >= fc_minimo
    exceso = fc_obtenido - fc_minimo
    return cumple, exceso, "CUMPLE"

ok, exc, estado = analizar_concreto(245)
# ok = True, exc = 35, estado = "CUMPLE"
```

## Diapositiva 3: Scope Local vs Global
```
def calcular():
    area = 10 * 5  ← Variable LOCAL
    return area

resultado = calcular()
print(resultado)  ← OK (5 está retornada)
print(area)       ← ERROR: area no existe aquí
```

## Diapositiva 4: Jerarquía de Funciones
```
NIVEL 1: Funciones geométricas básicas
area_circulo(r)
area_rectangulo(b, h)

        ↓ USAN NIVEL 1

NIVEL 2: Funciones de volumen
volumen_cilindro(r, h) → usa area_circulo
volumen_losa(l, a, e) → usa area_rectangulo

        ↓ USAN NIVEL 2

NIVEL 3: Funciones de costo
costo_cilindro(r, h) → usa volumen_cilindro
costo_losa(l, a, e) → usa volumen_losa

        ↓ USAN NIVEL 3

NIVEL 4: Sistema completo
presupuesto_estructura() → usa todas las anteriores
```

## Diapositiva 5: Biblioteca Completa
```
PROYECTO DE INGENIERÍA
       ↓
presupuesto_total()
       ↓
├─ costo_cimientos()
├─ costo_columnas()
├─ costo_losa()
├─ costo_paredes()
└─ costo_acabados()
```

## Diapositiva 6: Ventaja Profesional
```
Ingeniero 1 (Sin funciones):
- 500 líneas de código
- Cada proyecto repite código
- Si hay error, corregir en múltiples lugares

Ingeniero 2 (Con funciones):
- 50 líneas de código
- Reutiliza "biblioteca" de funciones
- Si hay error, corregir en 1 lugar
- Código elegante y profesional
```

## Diapositiva 7: Reglas Buenas
```
✓ Parámetros: Pasa datos a la función
✓ Return: Devuelve resultados
✗ Global: NO uses (mala práctica)
✓ Local: Variables dentro de función
✓ Docstring: Documentación clara
```

## Diapositiva 8: Ejemplo Real
```python
def verificar_columna(fc, base, altura, especificacion=210):
    # Verificar resistencia
    ok_fc = fc >= especificacion
    
    # Verificar dimensión
    ok_dim = abs(base - 30) < 0.5
    
    # Estado general
    ok_general = ok_fc and ok_dim
    
    return ok_general, ok_fc, ok_dim

estado, r, d = verificar_columna(245, 30.1, 3.2)
```

## Diapositiva 9: Próximas Semanas
```
Semana 11: Pequeños proyectos (presupuesto casa)
Semana 12: Diseño Top-Down (master plan → detalles)
Semana 13: Diseño Bottom-Up (piezas → edificio)
Semana 14-15: Proyectos MEDIANOS (completos)
Semana 16: Presentación final
```

## Diapositiva 10: Ya Sabes
```
✓ Variables: guardar datos
✓ Condicionales: tomar decisiones
✓ Ciclos: repetir acciones
✓ Funciones: reutilizar código

PRÓXIMO: Proyectos pequeños pero REALES
```
