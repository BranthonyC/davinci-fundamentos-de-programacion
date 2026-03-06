"""
LIBRERÍA DE UTILIDADES - DISEÑO BOTTOM-UP
==========================================
Programa que demuestra el diseño bottom-up construyendo una librería
de funciones útiles desde lo más simple hacia lo más complejo.

Organización:
- Funciones matemáticas básicas
- Funciones de string
- Funciones de validación
- Funciones de procesamiento

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar diseño bottom-up con reutilización
"""

# ============================================================================
# NIVEL 1: FUNCIONES MATEMÁTICAS BÁSICAS
# ============================================================================

def sumar(a, b):
    """Suma dos números"""
    return a + b

def restar(a, b):
    """Resta dos números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dos números"""
    return a * b

def dividir(a, b):
    """Divide dos números (evita división por cero)"""
    if b == 0:
        return None
    return a / b

def potencia(base, exponente):
    """Calcula base elevado a exponente"""
    return base ** exponente

def porcentaje(valor, porcentaje):
    """Calcula el porcentaje de un valor"""
    return (valor * porcentaje) / 100

# ============================================================================
# NIVEL 2: FUNCIONES DE STRING
# ============================================================================

def convertir_mayuscula(texto):
    """Convierte texto a mayúscula"""
    return texto.upper()

def convertir_minuscula(texto):
    """Convierte texto a minúscula"""
    return texto.lower()

def capitalizar(texto):
    """Capitaliza texto (primer letra mayúscula)"""
    return texto.capitalize()

def invertir_texto(texto):
    """Invierte un texto"""
    return texto[::-1]

def contar_caracteres(texto):
    """Cuenta caracteres en un texto"""
    return len(texto)

def reemplazar(texto, original, nuevo):
    """Reemplaza substring en texto"""
    return texto.replace(original, nuevo)

# ============================================================================
# NIVEL 3: FUNCIONES DE VALIDACIÓN
# ============================================================================

def es_numero(valor):
    """Valida si un valor es número"""
    try:
        float(valor)
        return True
    except (ValueError, TypeError):
        return False

def es_entero(valor):
    """Valida si un valor es entero"""
    try:
        int(valor)
        return str(valor).isdigit() or (str(valor)[0] == '-' and str(valor)[1:].isdigit())
    except (ValueError, TypeError, IndexError):
        return False

def es_positivo(valor):
    """Valida si un número es positivo"""
    try:
        return float(valor) > 0
    except (ValueError, TypeError):
        return False

def en_rango(valor, minimo, maximo):
    """Valida si valor está en rango"""
    try:
        num = float(valor)
        return minimo <= num <= maximo
    except (ValueError, TypeError):
        return False

def no_vacio(texto):
    """Valida si texto no está vacío"""
    return len(str(texto).strip()) > 0

# ============================================================================
# NIVEL 4: FUNCIONES DE PROCESAMIENTO (REUTILIZAN ANTERIORES)
# ============================================================================

def calcular_promedio(numeros):
    """Calcula promedio de una lista (usa sumar)"""
    if not numeros:
        return 0
    suma = 0
    for num in numeros:
        suma = sumar(suma, num)
    return dividir(suma, len(numeros))

def aplicar_descuento(precio, descuento_porcentaje):
    """Aplica descuento a precio (usa porcentaje, multiplicar)"""
    desc = porcentaje(precio, descuento_porcentaje)
    return restar(precio, desc)

def obtener_edad_en_anos(fecha_nacimiento_ano):
    """Calcula edad en años (usa restar)"""
    ano_actual = 2026
    return restar(ano_actual, fecha_nacimiento_ano)

def dar_formato_moneda(cantidad):
    """Formatea cantidad como moneda"""
    return f"Q{cantidad:.2f}"

def estadisticas_lista(numeros):
    """Calcula estadísticas de lista (usa funciones matemáticas)"""
    if not numeros:
        return None
    
    suma = sum(numeros)
    promedio = dividir(suma, len(numeros))
    maximo = max(numeros)
    minimo = min(numeros)
    
    return {
        'suma': suma,
        'promedio': promedio,
        'maximo': maximo,
        'minimo': minimo,
        'cantidad': len(numeros)
    }

# ============================================================================
# PROGRAMA DE DEMOSTRACIÓN
# ============================================================================

def main():
    print("=" * 70)
    print("LIBRERÍA DE UTILIDADES - DISEÑO BOTTOM-UP")
    print("=" * 70)
    
    # ====================================================================
    # NIVEL 1: Funciones Matemáticas
    # ====================================================================
    print("\n--- FUNCIONES MATEMÁTICAS BÁSICAS ---\n")
    
    print(f"sumar(10, 5) = {sumar(10, 5)}")
    print(f"restar(10, 5) = {restar(10, 5)}")
    print(f"multiplicar(10, 5) = {multiplicar(10, 5)}")
    print(f"dividir(10, 5) = {dividir(10, 5)}")
    print(f"potencia(2, 8) = {potencia(2, 8)}")
    print(f"porcentaje(200, 15) = {porcentaje(200, 15)}")
    
    # ====================================================================
    # NIVEL 2: Funciones de String
    # ====================================================================
    print("\n--- FUNCIONES DE STRING ---\n")
    
    texto = "python"
    print(f"Texto original: '{texto}'")
    print(f"Mayúscula: '{convertir_mayuscula(texto)}'")
    print(f"Minúscula: '{convertir_minuscula(texto)}'")
    print(f"Capitalizado: '{capitalizar(texto)}'")
    print(f"Invertido: '{invertir_texto(texto)}'")
    print(f"Caracteres: {contar_caracteres(texto)}")
    print(f"Reemplazar 'o' por '0': '{reemplazar(texto, 'o', '0')}'")
    
    # ====================================================================
    # NIVEL 3: Funciones de Validación
    # ====================================================================
    print("\n--- FUNCIONES DE VALIDACIÓN ---\n")
    
    valores = ["25", "-10", "12.5", "abc", "0"]
    
    for valor in valores:
        es_num = es_numero(valor)
        es_ent = es_entero(valor)
        es_pos = es_positivo(valor) if es_numero(valor) else False
        en_r = en_rango(valor, 0, 100) if es_numero(valor) else False
        
        print(f"Valor '{valor}':")
        print(f"  ¿Número? {es_num}")
        print(f"  ¿Entero? {es_ent}")
        print(f"  ¿Positivo? {es_pos}")
        print(f"  ¿En rango 0-100? {en_r}")
    
    # ====================================================================
    # NIVEL 4: Funciones de Procesamiento
    # ====================================================================
    print("\n--- FUNCIONES DE PROCESAMIENTO ---\n")
    
    # Promedio
    notas = [75, 85, 90, 78, 95]
    print(f"Notas: {notas}")
    print(f"Promedio: {calcular_promedio(notas):.2f}")
    
    # Descuento
    precio = 500
    descuento = 20
    precio_final = aplicar_descuento(precio, descuento)
    print(f"\nPrecio original: {dar_formato_moneda(precio)}")
    print(f"Descuento: {descuento}%")
    print(f"Precio final: {dar_formato_moneda(precio_final)}")
    
    # Edad
    ano_nac = 2000
    edad = obtener_edad_en_anos(ano_nac)
    print(f"\nAño de nacimiento: {ano_nac}")
    print(f"Edad: {edad} años")
    
    # Estadísticas
    numeros = [15, 23, 18, 45, 30, 12, 42]
    stats = estadisticas_lista(numeros)
    print(f"\nNúmeros: {numeros}")
    print(f"Estadísticas:")
    for clave, valor in stats.items():
        if isinstance(valor, float):
            print(f"  {clave}: {valor:.2f}")
        else:
            print(f"  {clave}: {valor}")
    
    print("\n" + "=" * 70)
    print("¡Demostración completada!")
    print("=" * 70)

if __name__ == "__main__":
    main()
