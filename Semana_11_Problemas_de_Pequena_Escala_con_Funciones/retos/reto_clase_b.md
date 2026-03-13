# Retos Clase B - Semana 11: Calculadora de Columnas Completa

## Tarea: Sistema de Cálculo para Columnas

**Especificaciones:**
- N columnas cuadradas (lado 30cm, 40cm, 50cm)
- Altura variable por columna
- Densidad concreto: 2400 kg/m³
- Precio concreto: Q1500/m³
- Precio acero: Q25/kg (aprox 1% del volumen)

**Funciones a implementar:**

1. `volumen_columna(lado_cm, altura_m)`

2. `peso_columna(lado_cm, altura_m, densidad=2400)`

3. `costo_columna(lado_cm, altura_m, precio_m3=1500)`

4. `reporte_columnas(lista_especificaciones)` → tabla completa

**Entrada:**
```python
columnas = [
    ("C1", 30, 3.2),
    ("C2", 40, 3.5),
    ("C3", 30, 3.2),
    # ... más columnas
]
```

**Salida:**
```
Columna  Volumen  Peso     Costo
C1       0.288    691.2    Q 432
C2       0.560    1344     Q 840
...
TOTAL    ...      ...      Q XXX
```
