# Semana 11 - Clase A: Problemas de Pequeña Escala con Funciones

## Hook Motivador
**"Ahora vamos a construir algo REAL: un calculador de presupuesto modular, como un proyecto civil pequeño con varias partidas."**

En la Semana 10 aprendiste a hacer funciones. Ahora las usarás para resolver PROBLEMAS COMPLETOS.

---

## Diseño: Calculadora de Presupuesto para Casa

### Pregunta: ¿Qué necesita un ingeniero para presupuestar una casa?

**DATOS DE ENTRADA:**
- Área total (m²)
- Número de pisos
- Zona sísmica (afecta especificaciones)
- Acabado (económico/medio/premium)

**CÁLCULOS NECESARIOS:**
1. Cimientos: perímetro × profundidad × ancho × precio
2. Columnas: número × volumen × precio
3. Losas: área × espesor × precio
4. Paredes: perímetro × altura × precio
5. Acabados: área × precio/tipo

**SALIDA (OUTPUT):**
- Desglose por partida
- Costo total
- Costo por m²
- Recomendaciones

---

## Arquitectura de Funciones

```
FUNCIONES NIVEL 1 (Cálculos básicos):
├─ area_rectangulo(base, altura)
├─ volumen_cilindro(radio, altura)
└─ peso_concreto(volumen)

FUNCIONES NIVEL 2 (Partidas de obra):
├─ costo_cimientos(perimetro, profundidad)
├─ costo_columnas(numero, radio, altura)
├─ costo_losa(largo, ancho, espesor)
├─ costo_paredes(perimetro, altura)
└─ costo_acabados(area, tipo_acabado)

FUNCIÓN NIVEL 3 (Programa principal):
└─ presupuesto_casa(area, pisos, acabado)
   └─ Llama a todas las funciones de NIVEL 2
   └─ Suma todo
   └─ Genera reporte
```

---

## Ejemplo: Calculadora de Muros de Block

Un cliente quiere saber cuánto cuesta un muro de block de concreto.

### Datos:
- Largo: 20 metros
- Alto: 3 metros
- Material: block de concreto 15×20cm
- Precio block: Q 8 la unidad
- Mortero: 1 saco por 5 m²
- Precio mortero: Q 50 por saco

### Funciones Necesarias:

```python
def area_muro(largo, alto):
    """Área del muro en m²."""
    return largo * alto

def bloques_necesarios(area, ancho_block=0.20, alto_block=0.15, desperdicio=0.05):
    """Cantidad de bloques incluyendo desperdicio."""
    bloques_perfectos = area / (ancho_block * alto_block)
    total_bloques = bloques_perfectos * (1 + desperdicio)
    return int(total_bloques)

def mortero_necesario(area, sacos_por_m2=1/5):
    """Sacos de mortero necesarios."""
    return area * sacos_por_m2

def costo_muro(largo, alto, precio_block=8, precio_mortero=50):
    """Costo total del muro."""
    area = area_muro(largo, alto)
    n_bloques = bloques_necesarios(area)
    n_mortero = mortero_necesario(area)
    
    costo_bloques = n_bloques * precio_block
    costo_mortero = n_mortero * precio_mortero
    
    return {
        "bloques": n_bloques,
        "mortero": n_mortero,
        "costo_bloques": costo_bloques,
        "costo_mortero": costo_mortero,
        "costo_total": costo_bloques + costo_mortero,
        "costo_m2": (costo_bloques + costo_mortero) / area,
    }
```

### Uso:

```python
presupuesto = costo_muro(20, 3)

print(f"""
PRESUPUESTO: MURO DE BLOCK
═══════════════════════════
Área: {presupuesto['bloques'] / (0.20 * 0.15):.0f} m²

Materiales:
  Bloques: {presupuesto['bloques']} unidades × Q8 = Q {presupuesto['costo_bloques']:,.0f}
  Mortero: {presupuesto['mortero']:.0f} sacos × Q50 = Q {presupuesto['costo_mortero']:,.0f}

TOTAL: Q {presupuesto['costo_total']:,.0f}
Costo por m²: Q {presupuesto['costo_m2']:.0f}
""")
```

---

## Diseño Top-Down vs Bottom-Up

### Top-Down (Descendente): PLAN PRIMERO
```
1. "¿Qué es presupuesto de casa?"
   → Suma de: cimientos + columnas + losas + paredes + acabados
   
2. "¿Cómo calculo cada partida?"
   → Funciones separadas para cada una
   
3. "¿Qué necesita cada función?"
   → Datos de entrada, fórmulas, cálculos
```

### Bottom-Up (Ascendente): COMPONENTES PRIMERO
```
1. "¿Qué cálculos básicos necesito?"
   → area_rectangulo(), volumen_cilindro(), peso_concreto()
   
2. "¿Cómo combino esos cálculos?"
   → Funciones de partidas
   
3. "¿Cómo armo el programa completo?"
   → Función principal que llama a todas
```

**Para este curso:** Empezamos con Top-Down (planificamos primero, luego código).

---

## Pasos para Resolver un Problema Pequeño

### Paso 1: Entender el problema
- ¿Qué datos recibo?
- ¿Qué debo calcular?
- ¿Qué debo mostrar?

### Paso 2: Diseñar las funciones
- ¿Qué funciones necesito?
- ¿Qué parámetros recibe cada una?
- ¿Qué retorna?

### Paso 3: Escribir skeleton (esqueleto)
```python
def funcion_1(params):
    """Descripción"""
    pass

def funcion_2(params):
    """Descripción"""
    pass

def principal():
    """Función principal"""
    pass
```

### Paso 4: Implementar funciones
- Una por una
- Probar cada una inmediatamente
- Luego pasar a la siguiente

### Paso 5: Integrar
- Función principal llama a todas
- Prueba el sistema completo

### Paso 6: Reportes
- Mostrar resultados de forma profesional
- Añadir validaciones
- Documentación

---

## Próxima Clase

Semana 11 Clase B: Resolver JUNTOS un problema pequeño (Calculadora de Columnas).
