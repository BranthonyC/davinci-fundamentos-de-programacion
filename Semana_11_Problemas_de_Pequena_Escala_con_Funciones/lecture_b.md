# Semana 11 - Clase B: Workshop - Calculadora de Cuarto

## Objetivo
**Construir un programa modular para calcular cantidad de materiales y costo de un cuarto.**

---

## Especificación del Problema

### Entrada:
- Largo de cuarto (m)
- Ancho de cuarto (m)
- Alto de cuarto (m)

### Salida (Presupuesto):
1. **Piso**: área × precio/m² (azulejo)
2. **Paredes**: área paredes × precio/m² (pintura)
3. **Techo**: área × precio/m² (pintura)
4. **TOTAL**: suma de todo

---

## Funciones Necesarias

```python
def area_piso(largo, ancho):
    """Área del piso."""
    return largo * ancho

def area_paredes(largo, ancho, alto):
    """Área total de paredes (4 paredes)."""
    return 2 * (largo * alto) + 2 * (ancho * alto)

def area_techo(largo, ancho):
    """Área del techo."""
    return largo * ancho

def costo_materiales(largo, ancho, alto,
                     precio_azulejo=150,  # Q/m²
                     precio_pintura=25):  # Q/m²
    """Calcula costo total de materiales."""
    
    # Calcular áreas
    area_p = area_piso(largo, ancho)
    area_par = area_paredes(largo, ancho, alto)
    area_t = area_techo(largo, ancho)
    
    # Calcular costos
    costo_p = area_p * precio_azulejo
    costo_par = area_par * precio_pintura
    costo_t = area_t * precio_pintura
    
    # Retornar desglose
    return {
        "piso": costo_p,
        "paredes": costo_par,
        "techo": costo_t,
        "total": costo_p + costo_par + costo_t,
    }

def reporte_completo(largo, ancho, alto):
    """Genera reporte completo."""
    costos = costo_materiales(largo, ancho, alto)
    
    print(f"""
╔═══════════════════════════════════════════════════╗
║     PRESUPUESTO - CUARTO DE VIVIENDA             ║
╚═══════════════════════════════════════════════════╝

DIMENSIONES:
  Largo:  {largo} m
  Ancho:  {ancho} m
  Alto:   {alto} m

MATERIALES:
  Azulejo piso:     Q {costos['piso']:>10,.2f}
  Pintura paredes:  Q {costos['paredes']:>10,.2f}
  Pintura techo:    Q {costos['techo']:>10,.2f}

COSTO TOTAL:        Q {costos['total']:>10,.2f}

═══════════════════════════════════════════════════
""")
    
    return costos
```

---

## Uso en Programa Principal

```python
# Datos del cliente
largo_cuarto = 4.0
ancho_cuarto = 3.5
alto_cuarto = 2.8

# Generar reporte
reporte_completo(largo_cuarto, ancho_cuarto, alto_cuarto)
```

---

## Extensión: Múltiples Cuartos

```python
def presupuesto_casa(especificaciones):
    """Calcula presupuesto para toda una casa.
    
    Args:
        especificaciones: lista de (nombre, largo, ancho, alto)
    
    Returns:
        dict con presupuesto total
    """
    total = 0
    
    print("PRESUPUESTO CASA COMPLETA")
    print("=" * 60)
    
    for nombre, l, a, h in especificaciones:
        costos = costo_materiales(l, a, h)
        total += costos['total']
        print(f"{nombre}: Q {costos['total']:,.2f}")
    
    print("=" * 60)
    print(f"TOTAL CASA: Q {total:,.2f}")
    
    return total

# Uso
cuartos = [
    ("Sala", 6, 5, 2.8),
    ("Dormitorio 1", 4, 3.5, 2.8),
    ("Dormitorio 2", 3.5, 3, 2.8),
    ("Cocina", 3, 3, 2.8),
    ("Baño", 2, 2, 2.8),
]

presupuesto_total = presupuesto_casa(cuartos)
```

---

## Lecciones Aprendidas

✓ Funciones para cálculos específicos
✓ Una función que llama a otras
✓ Retornar estructuras (diccionarios)
✓ Programas modulares y escalables
✓ Reportes profesionales

**Próxima semana:** Diseño Top-Down (cómo planificar sistemas mayores).
