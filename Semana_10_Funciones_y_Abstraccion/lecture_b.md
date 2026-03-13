# Semana 10 - Clase B: Funciones Avanzadas y Scope

## Hook Motivador
**"Ahora que sabes hacer funciones simples, vamos a construir un SISTEMA: múltiples funciones que se llaman entre ellas, como una biblioteca profesional de ingeniería."**

---

## Múltiples Parámetros y Valores por Defecto

### Función con muchos parámetros
```python
def costo_elemento_estructural(material, volumen, precio_unitario, factor_desperdicio=0.05):
    """Calcula costo de un elemento considerando desperdicio.
    
    Args:
        material: nombre del material (string)
        volumen: volumen en m³
        precio_unitario: precio por m³
        factor_desperdicio: % de desperdicio (default: 5%)
    
    Returns:
        (costo_sin_desperdicio, costo_con_desperdicio, cantidad_total)
    """
    costo_base = volumen * precio_unitario
    desperdicio = volumen * factor_desperdicio
    volumen_total = volumen + desperdicio
    costo_total = volumen_total * precio_unitario
    
    return costo_base, desperdicio, costo_total

# Llamar con argumentos posicionales
c1, d1, t1 = costo_elemento_estructural("Concreto", 5, 1500)

# Llamar con argumentos nombrados (mejor para lectura)
c2, d2, t2 = costo_elemento_estructural(
    material="Acero",
    volumen=0.5,
    precio_unitario=25000,
    factor_desperdicio=0.10
)

# Mezclar posicionales y nombrados
c3, d3, t3 = costo_elemento_estructural("Block", 10, 120, factor_desperdicio=0.08)
```

---

## Return Múltiple

```python
def analizar_concreto(fc_prueba, fc_minimo=210):
    """Analiza si concreto cumple especificación.
    
    Returns:
        (cumple: bool, exceso: float, estado: string)
    """
    cumple = fc_prueba >= fc_minimo
    exceso = fc_prueba - fc_minimo
    
    if cumple:
        if exceso > 50:
            estado = "EXCELENTE"
        else:
            estado = "CUMPLE"
    else:
        estado = "RECHAZADO"
    
    return cumple, exceso, estado

# Desempaquetar el return
ok, exc, est = analizar_concreto(245)
print(f"Cumple: {ok}, Exceso: {exc} kg/cm², Estado: {est}")
```

---

## Scope: Variables Locales vs Globales

### Variables Locales (dentro de la función)
```python
def calcular_area_losa(largo, ancho):
    # Esta variable SOLO existe dentro de la función
    area = largo * ancho
    return area

# Esto funciona
resultado = calcular_area_losa(10, 8)
print(resultado)  # 80

# Esto NO funciona (error: area no está definida aquí)
# print(area)  # NameError
```

### Variables Globales (fuera de la función)
```python
precio_concreto = 1500  # Variable GLOBAL

def calcular_costo_concreto(volumen):
    # Puedo USAR precio_concreto (es global)
    # Pero NO puedo modificarla desde aquí
    costo = volumen * precio_concreto
    return costo

print(calcular_costo_concreto(5))  # Q 7,500
```

### Usando Global (MALO en general)
```python
presupuesto = 10000  # Global

def gastar(cantidad):
    global presupuesto  # ← Indica que voy a MODIFICAR la global
    presupuesto -= cantidad
    return presupuesto

print(gastar(2000))  # Ahora presupuesto = 8000
print(presupuesto)   # 8000
```

**Regla:** En ingeniería profesional, NO uses `global`. Pasa variables como parámetros.

### Mejor: Pasar como parámetro
```python
def gastar(presupuesto_actual, cantidad):
    """Función pura: no modifica variables globales."""
    presupuesto_nuevo = presupuesto_actual - cantidad
    return presupuesto_nuevo

presupuesto = 10000
presupuesto = gastar(presupuesto, 2000)  # Asignar el resultado
print(presupuesto)  # 8000
```

---

## Funciones que Llaman Otras Funciones

### Biblioteca de Funciones Civiles

```python
import math

# NIVEL 1: Funciones básicas (geometría)

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    return math.pi * (radio ** 2)

def area_trapecio(b1, b2, altura):
    return ((b1 + b2) / 2) * altura

# NIVEL 2: Funciones de volumen (usan nivel 1)

def volumen_losa(largo, ancho, espesor):
    """Volumen = área × espesor"""
    area = area_rectangulo(largo, ancho)
    return area * espesor

def volumen_cilindro(radio, altura):
    """Volumen = área círculo × altura"""
    area = area_circulo(radio)
    return area * altura

# NIVEL 3: Funciones de costo (usan nivel 2)

def costo_losa(largo, ancho, espesor, precio_m3=1500):
    """Costo = volumen × precio"""
    vol = volumen_losa(largo, ancho, espesor)
    return vol * precio_m3

def costo_cilindro(radio, altura, precio_m3=1500):
    """Costo = volumen × precio"""
    vol = volumen_cilindro(radio, altura)
    return vol * precio_m3

# NIVEL 4: Función "maestra" (usa nivel 3)

def presupuesto_estructura(num_losas, long_l, anch_l, esp_l,
                          num_cilindros, rad_c, alt_c,
                          precio_concreto=1500):
    """Calcula presupuesto completo de estructura."""
    
    # Losas
    costo_losas = costo_losa(long_l, anch_l, esp_l, precio_concreto) * num_losas
    
    # Cilindros
    costo_cilindros = costo_cilindro(rad_c, alt_c, precio_concreto) * num_cilindros
    
    # Total
    costo_total = costo_losas + costo_cilindros
    
    return {
        "losas": costo_losas,
        "cilindros": costo_cilindros,
        "total": costo_total,
        "costo_m3": costo_total / (
            volumen_losa(long_l, anch_l, esp_l) * num_losas +
            volumen_cilindro(rad_c, alt_c) * num_cilindros
        )
    }

# USO
presupuesto = presupuesto_estructura(
    num_losas=3,
    long_l=10, anch_l=8, esp_l=0.15,
    num_cilindros=8,
    rad_c=0.25, alt_c=3.2,
    precio_concreto=1500
)

print(f"Costo losas: Q {presupuesto['losas']:,.2f}")
print(f"Costo cilindros: Q {presupuesto['cilindros']:,.2f}")
print(f"TOTAL: Q {presupuesto['total']:,.2f}")
print(f"Costo por m³: Q {presupuesto['costo_m3']:,.2f}")
```

---

## Ejemplo Completo: Sistema de Control de Calidad

```python
def verificar_resistencia(fc_obtenido, fc_especificado=210):
    """Verifica si f'c cumple especificación."""
    return fc_obtenido >= fc_especificado

def verificar_dimension(medida, especificacion, tolerancia=0.02):
    """Verifica si dimensión está dentro de tolerancia.
    
    Args:
        medida: lo que midió
        especificacion: lo especificado
        tolerancia: tolerancia permitida (default: 2%)
    
    Returns:
        (cumple: bool, diferencia: float)
    """
    minimo = especificacion * (1 - tolerancia)
    maximo = especificacion * (1 + tolerancia)
    cumple = minimo <= medida <= maximo
    diferencia = medida - especificacion
    return cumple, diferencia

def reportar_columna(numero, fc_obtenido, base_medida, base_especificada):
    """Genera reporte de control de calidad de columna."""
    
    # Verificar resistencia
    cumple_fc = verificar_resistencia(fc_obtenido)
    
    # Verificar dimensión
    cumple_dim, diferencia = verificar_dimension(base_medida, base_especificada)
    
    # Determinar estado general
    if cumple_fc and cumple_dim:
        estado = "✓ APROBADA"
    else:
        estado = "✗ RECHAZADA"
    
    # Generar reporte
    reporte = f"""
COLUMNA #{numero}
{'-' * 40}
f'c:  {fc_obtenido} kg/cm² {'✓' if cumple_fc else '✗'}
Base: {base_medida} cm (especificado: {base_especificada} cm) {'✓' if cumple_dim else '✗'}
      Diferencia: {diferencia:+.2f} cm

Estado: {estado}
"""
    return reporte

# USO
print(reportar_columna(1, 245, 30.1, 30.0))
print(reportar_columna(2, 185, 29.8, 30.0))
```

---

## Próxima Semana

Semana 11: **Problemas de Pequeña Escala** - Usarás funciones para construir programas pequeños pero REALES que un ingeniero usa.
