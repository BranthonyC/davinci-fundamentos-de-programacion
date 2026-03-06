# ================================================================
# SEMANA 13 - CLASE B: TOP-DOWN vs BOTTOM-UP (Comparación)
# ================================================================
# Tema: Resolver el MISMO problema con dos enfoques diferentes
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Python Tutor
# 
# Objetivo: Ver en vivo las VENTAJAS y DESVENTAJAS de cada enfoque
# ================================================================

# ======================== ENFOQUE 1: TOP-DOWN ========================
# Empezamos con la estructura general y bajamos a detalles

def registrar_usuario_topdown():
    """Flujo top-down: vemos el QUÉ primero"""
    
    print("\n=== REGISTRO DE USUARIO (TOP-DOWN) ===")
    
    # Paso 1: Obtener datos
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    
    # Paso 2: Validar (las validaciones están AQUÍ, directas)
    valido = True
    errores = []
    
    if "@" not in email:
        valido = False
        errores.append("- Email debe contener @")
    
    if len(pwd) < 8:
        valido = False
        errores.append("- Contraseña muy corta (mínimo 8 caracteres)")
    
    if not nombre.strip():
        valido = False
        errores.append("- Nombre no puede estar vacío")
    
    # Paso 3: Mostrar resultado
    if valido:
        print("✓ ¡Registro exitoso!")
        print(f"  Usuario: {nombre}")
        print(f"  Email: {email}")
    else:
        print("✗ Errores en el registro:")
        for error in errores:
            print(f"  {error}")
    
    return valido


# ======================== ENFOQUE 2: BOTTOM-UP ========================
# Empezamos con herramientas pequeñas y las combinamos

# Herramientas (pequeñas, reutilizables)
def validar_email(email):
    """Herramienta: valida email"""
    return "@" in email

def validar_contrasena(pwd):
    """Herramienta: valida contraseña"""
    return len(pwd) >= 8

def validar_nombre(nombre):
    """Herramienta: valida nombre"""
    return len(nombre.strip()) > 0

def formatear_nombre_usuario(nombre):
    """Herramienta: formatea nombre"""
    return nombre.strip().title()

# Funciones medias que usan herramientas
def obtener_y_validar_usuario():
    """Obtiene y valida datos usando herramientas"""
    
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    
    # Usar las herramientas
    errores = []
    
    if not validar_email(email):
        errores.append("- Email debe contener @")
    
    if not validar_contrasena(pwd):
        errores.append("- Contraseña muy corta (mínimo 8 caracteres)")
    
    if not validar_nombre(nombre):
        errores.append("- Nombre no puede estar vacío")
    
    if errores:
        return None, errores
    
    return {
        "nombre": formatear_nombre_usuario(nombre),
        "email": email,
        "pwd": pwd
    }, []

def registrar_usuario_bottomup():
    """Flujo bottom-up: combinamos herramientas"""
    
    print("\n=== REGISTRO DE USUARIO (BOTTOM-UP) ===")
    
    usuario, errores = obtener_y_validar_usuario()
    
    if usuario is not None:
        print("✓ ¡Registro exitoso!")
        print(f"  Usuario: {usuario['nombre']}")
        print(f"  Email: {usuario['email']}")
        return True
    else:
        print("✗ Errores en el registro:")
        for error in errores:
            print(f"  {error}")
        return False


# ======================== ENFOQUE 3: HÍBRIDO (LO MEJOR DE AMBOS) ========================

# Herramientas (bottom-up)
def es_email_valido(email):
    return "@" in email

def es_contrasena_fuerte(pwd):
    return len(pwd) >= 8

def es_nombre_valido(nombre):
    return len(nombre.strip()) > 0

def formatear_nombre(nombre):
    return nombre.strip().title()

# Función mayores (top-down, pero usando herramientas)
def obtener_datos():
    """Obtiene datos sin validar"""
    return {
        "nombre": input("Nombre: "),
        "email": input("Email: "),
        "pwd": input("Contraseña: ")
    }

def generar_errores(usuario):
    """Genera lista de errores usando herramientas"""
    errores = []
    
    if not es_email_valido(usuario["email"]):
        errores.append("Email inválido")
    
    if not es_contrasena_fuerte(usuario["pwd"]):
        errores.append("Contraseña muy corta")
    
    if not es_nombre_valido(usuario["nombre"]):
        errores.append("Nombre inválido")
    
    return errores

def procesar_registro(usuario, errores):
    """Procesa el registro (muestra resultado)"""
    if not errores:
        usuario["nombre"] = formatear_nombre(usuario["nombre"])
        print("✓ ¡Registro exitoso!")
        print(f"  Usuario: {usuario['nombre']}")
        print(f"  Email: {usuario['email']}")
        return True
    else:
        print("✗ Errores:")
        for error in errores:
            print(f"  - {error}")
        return False

def registrar_usuario_hibrido():
    """Flujo híbrido: top-down pero con herramientas bottom-up"""
    
    print("\n=== REGISTRO DE USUARIO (HÍBRIDO) ===")
    
    usuario = obtener_datos()
    errores = generar_errores(usuario)
    return procesar_registro(usuario, errores)


# ======================== COMPARACIÓN Y ANÁLISIS ========================

def mostrar_comparacion():
    """Muestra análisis de ventajas/desventajas"""
    
    print("\n" + "="*60)
    print("COMPARACIÓN: TOP-DOWN vs BOTTOM-UP vs HÍBRIDO")
    print("="*60)
    
    print("\nTOP-DOWN:")
    print("✓ VENTAJAS:")
    print("  - Flujo claro y obvio")
    print("  - Fácil de leer y entender")
    print("✗ DESVENTAJAS:")
    print("  - Código duplicado si necesitas validar en otros lugares")
    print("  - Difícil reutilizar validadores")
    
    print("\nBOTTOM-UP:")
    print("✓ VENTAJAS:")
    print("  - Validadores reutilizables en otros programas")
    print("  - Fácil testear funciones pequeñas")
    print("  - Modular y flexible")
    print("✗ DESVENTAJAS:")
    print("  - Requiere 'imaginar' qué herramientas necesitarás")
    print("  - Más funciones = más complejo al principio")
    
    print("\nHÍBRIDO (LO MEJOR):")
    print("✓ VENTAJAS:")
    print("  - Herramientas reutilizables (bottom-up)")
    print("  - Flujo claro (top-down)")
    print("  - Flexible y mantenible")
    print("✗ DESVENTAJAS:")
    print("  - Necesita experiencia para balance correcto")
    
    print("\n" + "="*60)


# ======================== EJECUCIÓN ========================

if __name__ == "__main__":
    
    # Descomentar la opción que quieras probar:
    
    # registrar_usuario_topdown()
    # registrar_usuario_bottomup()
    registrar_usuario_hibrido()
    
    # mostrar_comparacion()

