# Semana 15 - Clase B: Refinamiento y Reportes

## Validación de Entradas

```python
def validar_datos(area_m2, num_pisos, acabado_nivel):
    """Valida que los datos tenga sentido."""
    
    errores = []
    
    if area_m2 <= 0:
        errores.append("Área debe ser > 0")
    
    if area_m2 > 10000:
        errores.append("Área parece demasiado grande")
    
    if num_pisos < 1 or num_pisos > 20:
        errores.append("Número de pisos debe estar entre 1 y 20")
    
    if acabado_nivel not in [1, 2, 3]:
        errores.append("Acabado debe ser 1 (económico), 2 (medio), o 3 (premium)")
    
    if errores:
        print("ERRORES EN DATOS:")
        for error in errores:
            print(f"  ✗ {error}")
        return False
    
    return True
```

---

## Generador de Reportes

```python
def reporte_presupuesto(resultado, area_m2, num_pisos, acabado_nivel):
    """Genera reporte profesional completo."""
    
    nombres_acabado = {1: "Económico", 2: "Medio", 3: "Premium"}
    
    print(f"""
╔════════════════════════════════════════════════════════╗
║     ESTIMADO DE PRESUPUESTO - VIVIENDA GUATEMALA     ║
╚════════════════════════════════════════════════════════╝

ESPECIFICACIONES TÉCNICAS:
  Área: {area_m2} m²
  Pisos: {num_pisos}
  Acabado: {nombres_acabado[acabado_nivel]}
  Zona Sísmica: 2 (estándar)

DESGLOSE DE COSTOS:
  Cimientos:        Q {resultado['cimientos']:>12,.2f}
  Columnas:         Q {resultado['columnas']:>12,.2f}
  Losas:            Q {resultado['losas']:>12,.2f}
  Paredes:          Q {resultado['paredes']:>12,.2f}
  Instalaciones:    Q {resultado['instalaciones']:>12,.2f}
  Acabados:         Q {resultado['acabados']:>12,.2f}
  ──────────────────────────────────────
  Subtotal:         Q {resultado['subtotal']:>12,.2f}
  Mano de obra (20%): Q {resultado['mano_obra']:>12,.2f}

RESUMEN FINAL:
  PRESUPUESTO TOTAL: Q {resultado['total']:>12,.2f}
  Costo por m²:      Q {resultado['costo_m2']:>12,.2f}

VALIDACIÓN:
  ✓ Presupuesto es estimativo
  ✓ Precios basados en mercado Guatemala 2026
  ✓ Para presupuesto definitivo, solicitar cotizaciones reales

════════════════════════════════════════════════════════
""")
```

---

## Uso Completo

```python
# Datos del proyecto
area = 100
pisos = 2
acabado = 2

# Validar
if validar_datos(area, pisos, acabado):
    # Calcular
    resultado = estimador_costo_casa(area, pisos, acabado)
    
    # Reportar
    reporte_presupuesto(resultado, area, pisos, acabado)
```

---

## Lo que Aprendiste

✓ Funciones complejas
✓ Múltiples datos entrada/salida
✓ Validación
✓ Reportes profesionales
✓ Código reutilizable

**Este programa es PROFESIONAL y USABLE en ingeniería real.**
