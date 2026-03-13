# Semana 12 - Clase A: Diseño Top-Down

## Hook
**"Top-Down es como diseñar un edificio: primero el master plan, luego los planos estructurales, luego los detalles de cada columna."**

---

## Qué es Top-Down

```
NIVEL 1: VISIÓN GENERAL (¿Qué necesito en total?)
         ↓ ¿Cómo descompongo en partes?
NIVEL 2: FUNCIONES MAYORES (cimientos, columnas, losas)
         ↓ ¿Cómo calculo cada parte?
NIVEL 3: FUNCIONES MENORES (área, volumen, peso)
         ↓ ¿Qué fórmulas necesito?
NIVEL 4: OPERACIONES BÁSICAS (+ - * /)
```

---

## Ejemplo: Presupuesto de Casa

```
NIVEL 1:
presupuesto_casa(area, pisos, acabado)
    ├─ NIVEL 2: costo_cimientos()
    ├─ NIVEL 2: costo_columnas()
    ├─ NIVEL 2: costo_losas()
    ├─ NIVEL 2: costo_paredes()
    └─ NIVEL 2: costo_acabados()
        └─ NIVEL 3: area_rectangulo()
        └─ NIVEL 3: volumen_cilindro()
            └─ NIVEL 4: math.pi * r²
```

---

## Paso 1: Seudocódigo (SIN código)

```
presupuesto_casa():
  1. Calcular cimientos
  2. Calcular columnas
  3. Calcular losas
  4. Calcular paredes
  5. Calcular acabados
  6. Sumar todo
  7. Mostrar reporte
```

---

## Paso 2: Skeleton (solo nombres y docstrings)

```python
def presupuesto_casa(area_m2, num_pisos, acabado):
    """Calcula presupuesto completo de casa."""
    pass

def costo_cimientos(area, perimetro):
    """Calcula costo de cimientos."""
    pass

def costo_columnas(num_pisos, area):
    """Calcula costo de columnas."""
    pass

# ... más funciones

def reporte_final(costos):
    """Genera reporte profesional."""
    pass
```

---

## Ventaja

- Planificas ANTES de código
- Código sigue estructura lógica
- Fácil de mantener
- Profesional

---

## Próxima Clase

Bottom-Up: hacer las partes primero, luego ensamblar.
