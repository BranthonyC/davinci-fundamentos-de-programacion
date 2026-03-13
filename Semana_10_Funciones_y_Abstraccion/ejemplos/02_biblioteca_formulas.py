"""
SEMANA 10 - EJEMPLO 02: Biblioteca de Fórmulas de Ingeniería Civil

Una colección de funciones básicas que TODO ingeniero necesita
Reutilizable en cualquier proyecto
"""

import math

print("\n" + "="*70)
print("EJEMPLO 02: Biblioteca de Fórmulas para Ingeniería Civil")
print("="*70)

# ==============================================================================
# GEOMETRÍA BÁSICA
# ==============================================================================

print("\n[1] FUNCIONES GEOMÉTRICAS BÁSICAS")
print("-"*70)

def area_rectangulo(base, altura):
    """Área de un rectángulo."""
    return base * altura

def area_circulo(radio):
    """Área de un círculo."""
    return math.pi * (radio ** 2)

def area_triangulo(base, altura):
    """Área de un triángulo."""
    return (base * altura) / 2

def area_trapecio(base1, base2, altura):
    """Área de un trapecio."""
    return ((base1 + base2) / 2) * altura

# Pruebas
print("area_rectangulo(10, 5) =", area_rectangulo(10, 5), "m²")
print("area_circulo(2) =", f"{area_circulo(2):.4f}", "m²")
print("area_triangulo(10, 5) =", area_triangulo(10, 5), "m²")
print("area_trapecio(5, 3, 2) =", area_trapecio(5, 3, 2), "m²")

# ==============================================================================
# VOLÚMENES
# ==============================================================================

print("\n[2] FUNCIONES DE VOLUMEN")
print("-"*70)

def volumen_cilindro(radio, altura):
    """Volumen de un cilindro."""
    return math.pi * (radio ** 2) * altura

def volumen_prisma(area_base, altura):
    """Volumen de cualquier prisma."""
    return area_base * altura

def volumen_losa(largo, ancho, espesor):
    """Volumen de una losa rectangular."""
    return largo * ancho * espesor

# Pruebas
print("volumen_cilindro(2, 4) =", f"{volumen_cilindro(2, 4):.4f}", "m³")
print("volumen_losa(10, 8, 0.15) =", volumen_losa(10, 8, 0.15), "m³")

# ==============================================================================
# PROPIEDADES DE MATERIALES
# ==============================================================================

print("\n[3] FUNCIONES DE PROPIEDADES DE MATERIALES")
print("-"*70)

def peso_concreto(volumen_m3, densidad=2400):
    """Peso de concreto (default: 2400 kg/m³)."""
    return volumen_m3 * densidad

def peso_acero(volumen_m3, densidad=7850):
    """Peso de acero (default: 7850 kg/m³)."""
    return volumen_m3 * densidad

def costo_material(volumen, precio_por_unidad):
    """Costo de un material."""
    return volumen * precio_por_unidad

# Pruebas
print("peso_concreto(5) =", peso_concreto(5), "kg")
print("peso_acero(1) =", peso_acero(1), "kg")
print("costo_material(10, 1500) = Q", costo_material(10, 1500))

# ==============================================================================
# ESTRUCTURAS COMUNES
# ==============================================================================

print("\n[4] FUNCIONES PARA ESTRUCTURAS COMUNES")
print("-"*70)

def peso_viga(largo, ancho, alto, densidad=2400):
    """Peso de viga rectangular de concreto."""
    volumen = largo * ancho * alto
    return peso_concreto(volumen, densidad)

def peso_columna(lado_base, altura, densidad=2400):
    """Peso de columna cuadrada de concreto."""
    base_m = lado_base / 100  # convertir cm a m
    volumen = (base_m ** 2) * altura
    return peso_concreto(volumen, densidad)

def peso_losa(largo, ancho, espesor, densidad=2400):
    """Peso de losa rectangular de concreto."""
    volumen = volumen_losa(largo, ancho, espesor)
    return peso_concreto(volumen, densidad)

# Pruebas
print("peso_viga(5, 0.25, 0.4) =", f"{peso_viga(5, 0.25, 0.4):.0f}", "kg")
print("peso_columna(30, 3.2) =", f"{peso_columna(30, 3.2):.0f}", "kg")
print("peso_losa(10, 8, 0.15) =", f"{peso_losa(10, 8, 0.15):.0f}", "kg")

# ==============================================================================
# CONTROL DE CALIDAD
# ==============================================================================

print("\n[5] FUNCIONES DE CONTROL DE CALIDAD")
print("-"*70)

def resistencia_cumple(fc_obtenido, fc_minimo=210):
    """Verifica si f'c cumple especificación (kg/cm²)."""
    return fc_obtenido >= fc_minimo

def verificar_tolerancia(medida, especificacion, tolerancia=0.05):
    """Verifica si medida está dentro de tolerancia.
    
    Args:
        medida: lo que se midió
        especificacion: valor especificado
        tolerancia: tolerancia porcentual (default: 5%)
    
    Returns:
        bool: True si está dentro de tolerancia
    """
    minimo = especificacion * (1 - tolerancia)
    maximo = especificacion * (1 + tolerancia)
    return minimo <= medida <= maximo

# Pruebas
print("resistencia_cumple(245) =", resistencia_cumple(245))
print("resistencia_cumple(180) =", resistencia_cumple(180))
print("verificar_tolerancia(30.2, 30, 0.05) =", verificar_tolerancia(30.2, 30, 0.05))

# ==============================================================================
# CONVERSIONES DE UNIDADES
# ==============================================================================

print("\n[6] FUNCIONES DE CONVERSIÓN DE UNIDADES")
print("-"*70)

def m_a_cm(metros):
    """Convierte metros a centímetros."""
    return metros * 100

def cm_a_m(centimetros):
    """Convierte centímetros a metros."""
    return centimetros / 100

def ton_a_kg(toneladas):
    """Convierte toneladas a kilogramos."""
    return toneladas * 1000

def kg_a_ton(kilogramos):
    """Convierte kilogramos a toneladas."""
    return kilogramos / 1000

# Pruebas
print("m_a_cm(3.2) =", m_a_cm(3.2), "cm")
print("cm_a_m(320) =", cm_a_m(320), "m")
print("ton_a_kg(5) =", ton_a_kg(5), "kg")
print("kg_a_ton(2400) =", kg_a_ton(2400), "ton")

# ==============================================================================
# EJEMPLOS DE USO COMBINADO
# ==============================================================================

print("\n[APLICACIÓN COMPLETA] Presupuesto de Columna")
print("="*70)

# Especificaciones
base = 30  # cm
altura = 3.2  # m
fc_obtenido = 245  # kg/cm²
precio_concreto = 1500  # Q/m³

# Cálculos
peso = peso_columna(base, altura)
volumen = (base/100) ** 2 * altura
costo = volumen * precio_concreto
cumple_fc = resistencia_cumple(fc_obtenido)

# Reporte
print(f"""
COLUMNA CUADRADA 30×30 cm × 3.2 m

Volumen:      {volumen:.4f} m³
Peso:         {peso:,.0f} kg
Costo:        Q {costo:,.2f}

Especificación f'c:  210 kg/cm²
f'c obtenido:        {fc_obtenido} kg/cm²
Cumple:              {'✓ SÍ' if cumple_fc else '✗ NO'}

CONCLUSIÓN:
La columna cumple todas las especificaciones.
Presupuesto estimado: Q {costo:,.2f}
""")

print("="*70)
print("\n💡 NOTA:")
print("   Esta biblioteca es extensible. Puedes agregar más funciones")
print("   para otros tipos de estructuras, materiales, etc.")
print("   Es la base para sistemas más complejos.")
