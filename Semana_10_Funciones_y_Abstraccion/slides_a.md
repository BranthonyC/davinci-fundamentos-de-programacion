# Diapositivas - Semana 10 Clase A: Funciones

## Diapositiva 1: Portada
```
┌─────────────────────────────────────────────┐
│      SEMANA 10 - FUNCIONES Y ABSTRACCIÓN    │
│                                             │
│  "Las funciones = Fórmulas reutilizables"  │
└─────────────────────────────────────────────┘
```

## Diapositiva 2: El Problema
```
TAREA: Calcular volumen de 50 cilindros diferentes

SIN FUNCIÓN:
┌──────────────────────────┐
│ volumen1 = 3.14 * r1² * h1
│ volumen2 = 3.14 * r2² * h2
│ volumen3 = 3.14 * r3² * h3
│ ...  (50 veces)
│ volumen50 = 3.14 * r50² * h50
│
│ = 150 líneas de código repetido
└──────────────────────────┘

CON FUNCIÓN:
┌────────────────────────────────────┐
│ def volumen(r, h):                 │
│     return 3.14159 * r**2 * h      │
│                                    │
│ for i in range(50):                │
│     vol = volumen(radios[i], altos[i])
│                                    │
│ = 6 líneas elegantes
└────────────────────────────────────┘
```

## Diapositiva 3: Anatomía de Función
```
def volumen_cilindro(radio, altura):
    """Calcula volumen de cilindro."""
    return math.pi * (radio ** 2) * altura

 ↓         ↓         ↓          ↓
palabra   nombre    parámetros  cuerpo
clave     función
```

## Diapositiva 4: Parámetros y Return
```
PARÁMETROS = Entrada (lo que la función RECIBE)
RETURN = Salida (lo que la función DEVUELVE)

def area_rectangulo(base, altura):  ← PARÁMETROS
    """Calcula área."""
    area = base * altura
    return area                      ← RETURN

area = area_rectangulo(10, 5)  ← Llamar con argumentos
# area = 50
```

## Diapositiva 5: Ventaja Mayor
```
SIN FUNCIÓN: Cambiar fórmula = cambiar en 50 lugares
CON FUNCIÓN: Cambiar fórmula = cambiar en 1 lugar

Antes:
def volumen(r, h):
    return 3.14159 * r**2 * h  ← Solo aquí

Ahora todas las 50 llamadas usan la nueva fórmula
```

## Diapositiva 6: Docstring (Documentación)
```
def area_trapecio(b1, b2, altura):
    """
    Calcula área de trapecio.
    Fórmula: A = ((b1+b2)/2) × h
    
    Args:
        b1: base mayor (m)
        b2: base menor (m)
        altura: altura (m)
    
    Returns:
        float: área en m²
    """
    return ((b1 + b2) / 2) * altura

← Esto es ESPECIFICACIÓN DE INGENIERÍA
```

## Diapositiva 7: Biblioteca de Funciones
```
"Biblioteca Civil"

area_rectangulo(b, h)
area_circulo(r)
area_trapecio(b1, b2, h)
volumen_cilindro(r, h)
peso_concreto(vol_m3, densidad=2400)
costo_material(vol_m3, precio)

→ Una función para cada cálculo común
→ Reutilizar en TODOS los proyectos
```

## Diapositiva 8: Valores por Defecto
```
def costo_concreto(volumen, precio_m3=1500):
    return volumen * precio_m3

# Sin especificar precio (usa default 1500)
costo1 = costo_concreto(5)  → Q 7,500

# Especificando precio diferente
costo2 = costo_concreto(5, 1800)  → Q 9,000
```

## Diapositiva 9: Comparación Código
```
SEMANA 9 (Sin funciones):
═════════════════════════
volumen = 0.3 * 0.3 * 3.2
peso = volumen * 2400
costo = volumen * 1500
...

SEMANA 10 (Con funciones):
═════════════════════════
volumen = volumen_columna(0.3, 3.2)
peso = peso_concreto(volumen)
costo = costo_concreto(volumen)
...

← Más limpio, profesional, mantenible
```

## Diapositiva 10: Próxima Clase
```
Clase B: Funciones más complejas
  • Múltiples parámetros
  • Return múltiple
  • Scope de variables
  • Funciones que llaman otras funciones
```
