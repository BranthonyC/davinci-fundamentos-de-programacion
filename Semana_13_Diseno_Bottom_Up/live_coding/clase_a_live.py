# ================================================================
# SEMANA 13 - CLASE A: DISEÑO BOTTOM-UP (Caja de Herramientas)
# ================================================================
# Tema: Construir una librería de funciones pequeñas y reutilizables
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Thonny
# 
# Objetivo: Ver cómo partir de operaciones PEQUEÑAS y combinarlas
# para hacer cosas complejas (opuesto a top-down)
# ================================================================

# === NIVEL 1: HERRAMIENTAS DE VALIDACIÓN ===
# Funciones pequeñas que verifican si algo es válido

def es_nombre_valido(nombre):
    """Retorna True si el nombre tiene caracteres"""
    return len(nombre.strip()) > 0


def es_nota_valida(nota):
    """Retorna True si la nota está entre 0 y 100"""
    try:
        numero = float(nota)
        return 0 <= numero <= 100
    except ValueError:
        return False


def es_email_valido(email):
    """Retorna True si el email contiene @"""
    return "@" in email and len(email) > 5


def es_edad_valida(edad):
    """Retorna True si la edad está entre 0 y 120"""
    try:
        numero = int(edad)
        return 0 <= numero <= 120
    except ValueError:
        return False


# === NIVEL 2: HERRAMIENTAS DE FORMATEO ===
# Funciones pequeñas que transforman datos

def formatear_nombre(nombre):
    """Convierte nombre a formato título (ej: Juan Perez)"""
    return nombre.strip().title()


def formatear_nota(nota):
    """Retorna la nota con 2 decimales"""
    return f"{float(nota):.2f}"


def formatear_email(email):
    """Convierte email a minúsculas"""
    return email.strip().lower()


def formatear_edad(edad):
    """Convierte edad a entero"""
    return int(edad)


# === NIVEL 3: HERRAMIENTAS DE CÁLCULO ===
# Funciones pequeñas que calculan cosas

def calcular_promedio(notas):
    """Calcula el promedio de una lista de números"""
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def obtener_letra_asignada(promedio):
    """Convierte promedio numérico a letra (A, B, C, D, F)"""
    if promedio >= 90:
        return "A"
    elif promedio >= 80:
        return "B"
    elif promedio >= 70:
        return "C"
    elif promedio >= 60:
        return "D"
    else:
        return "F"


def obtener_categoria_edad(edad):
    """Clasifica la edad en categoría"""
    if edad < 13:
        return "Niño"
    elif edad < 18:
        return "Adolescente"
    elif edad < 65:
        return "Adulto"
    else:
        return "Adulto Mayor"


# === PRUEBAS RÁPIDAS ===
# Probamos cada herramienta independientemente

print("=== PRUEBAS DE VALIDADORES ===")
print(f"es_nombre_valido('Juan'): {es_nombre_valido('Juan')}")        # True
print(f"es_nombre_valido(''): {es_nombre_valido('')}")                # False
print(f"es_nota_valida(85): {es_nota_valida(85)}")                    # True
print(f"es_nota_valida(150): {es_nota_valida(150)}")                  # False
print(f"es_email_valido('juan@example.com'): {es_email_valido('juan@example.com')}")  # True
print(f"es_edad_valida(25): {es_edad_valida(25)}")                    # True

print("\n=== PRUEBAS DE FORMATEADORES ===")
print(f"formatear_nombre('juan perez'): {formatear_nombre('juan perez')}")  # Juan Perez
print(f"formatear_nota(87.666): {formatear_nota(87.666)}")            # 87.67
print(f"formatear_email('JUAN@EXAMPLE.COM'): {formatear_email('JUAN@EXAMPLE.COM')}")  # juan@example.com

print("\n=== PRUEBAS DE CALCULADORES ===")
print(f"calcular_promedio([85, 90, 80]): {calcular_promedio([85, 90, 80])}")      # 85.0
print(f"obtener_letra_asignada(85): {obtener_letra_asignada(85)}")                # B
print(f"obtener_categoria_edad(15): {obtener_categoria_edad(15)}")                # Adolescente


# === NIVEL 4: COMBINAR HERRAMIENTAS EN FUNCIONES MAYORES ===
# Ahora usamos las herramientas pequeñas para hacer cosas complejas

def crear_perfil_estudiante(nombre, edad, email, notas):
    """Crea un perfil completo validando todos los datos"""
    
    # VALIDAR todos los datos
    if not es_nombre_valido(nombre):
        print("Error: Nombre inválido")
        return None
    
    if not es_edad_valida(edad):
        print("Error: Edad inválida")
        return None
    
    if not es_email_valido(email):
        print("Error: Email inválido")
        return None
    
    # Si todas las notas son válidas
    for nota in notas:
        if not es_nota_valida(nota):
            print("Error: Alguna nota es inválida")
            return None
    
    # FORMATEAR todos los datos
    nombre_fmt = formatear_nombre(nombre)
    edad_fmt = formatear_edad(edad)
    email_fmt = formatear_email(email)
    notas_fmt = [float(n) for n in notas]
    
    # CALCULAR propiedades
    promedio = calcular_promedio(notas_fmt)
    letra = obtener_letra_asignada(promedio)
    categoria_edad = obtener_categoria_edad(edad_fmt)
    
    # RETORNAR perfil completo
    return {
        "nombre": nombre_fmt,
        "edad": edad_fmt,
        "email": email_fmt,
        "notas": [formatear_nota(n) for n in notas_fmt],
        "promedio": formatear_nota(promedio),
        "letra": letra,
        "categoria_edad": categoria_edad
    }


def mostrar_perfil(perfil):
    """Imprime un perfil de forma bonita"""
    if perfil is None:
        return
    
    print("\n" + "="*50)
    print("PERFIL DEL ESTUDIANTE")
    print("="*50)
    print(f"Nombre: {perfil['nombre']}")
    print(f"Email: {perfil['email']}")
    print(f"Edad: {perfil['edad']} ({perfil['categoria_edad']})")
    print(f"Notas: {', '.join(perfil['notas'])}")
    print(f"Promedio: {perfil['promedio']} ({perfil['letra']})")
    print("="*50)


# === PRUEBA FINAL: COMBINAR HERRAMIENTAS ===
print("\n=== PRUEBA FINAL: CREAR PERFIL ===")

perfil = crear_perfil_estudiante(
    nombre="juan perez",
    edad=17,
    email="JUAN@EXAMPLE.COM",
    notas=[85, 90, 88]
)

mostrar_perfil(perfil)

# Esperado output:
# ==================================================
# PERFIL DEL ESTUDIANTE
# ==================================================
# Nombre: Juan Perez
# Email: juan@example.com
# Edad: 17 (Adolescente)
# Notas: 85.00, 90.00, 88.00
# Promedio: 87.67 (B)
# ==================================================

