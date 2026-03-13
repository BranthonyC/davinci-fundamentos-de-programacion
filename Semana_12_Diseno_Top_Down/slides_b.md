# Semana 12 - Slides B: Implementación Top-Down

## Skeleton First
```
def presupuesto_casa(): pass
def costo_cimientos(): pass
def costo_columnas(): pass
def reporte(): pass
```

## Fill In Level by Level
```
def presupuesto_casa():
    c1 = costo_cimientos()  # Llamar funciones del nivel siguiente
    c2 = costo_columnas()
    return c1 + c2

def costo_cimientos():
    v = volumen()  # Llamar funciones del nivel siguiente
    return v * precio
```

## Resultado
Código limpio, mantenible, profesional.
