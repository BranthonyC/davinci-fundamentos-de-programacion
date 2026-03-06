"""
VALIDACIÓN ROBUSTA DE ENTRADA
==============================
Programa que demuestra técnicas completas de validación de entrada
usando while loops para asegurar datos válidos antes de procesarlos.

Valida:
- Números enteros
- Rangos específicos
- Opciones limitadas
- Formato de datos

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar patrones de validación con while
"""

print("=" * 70)
print("FORMULARIO CON VALIDACIÓN")
print("=" * 70)

# ============================================================================
# VALIDACIÓN 1: Edad (debe ser número entre 0 y 150)
# ============================================================================

print("\n--- EDAD ---")
edad = None

while edad is None:
    try:
        edad_input = input("Ingresa tu edad: ")
        edad = int(edad_input)
        
        # Validar rango
        if edad < 0 or edad > 150:
            print(f"Error: La edad debe estar entre 0 y 150 años")
            edad = None
        
    except ValueError:
        print(f"Error: '{edad_input}' no es un número válido")
        edad = None

print(f"✓ Edad registrada: {edad} años")

# ============================================================================
# VALIDACIÓN 2: Nombre (no vacío, solo letras y espacios)
# ============================================================================

print("\n--- NOMBRE ---")
nombre = None

while nombre is None:
    nombre_input = input("Ingresa tu nombre completo: ").strip()
    
    if len(nombre_input) == 0:
        print("Error: El nombre no puede estar vacío")
        nombre = None
    elif not nombre_input.replace(" ", "").isalpha():
        print("Error: El nombre solo debe contener letras y espacios")
        nombre = None
    else:
        nombre = nombre_input.title()

print(f"✓ Nombre registrado: {nombre}")

# ============================================================================
# VALIDACIÓN 3: Email (debe contener @)
# ============================================================================

print("\n--- EMAIL ---")
email = None

while email is None:
    email_input = input("Ingresa tu email: ").strip()
    
    if "@" not in email_input or "." not in email_input:
        print("Error: Email debe ser válido (ej: usuario@ejemplo.com)")
        email = None
    elif email_input.count("@") > 1:
        print("Error: Email debe tener solo un @")
        email = None
    else:
        email = email_input.lower()

print(f"✓ Email registrado: {email}")

# ============================================================================
# VALIDACIÓN 4: Teléfono (debe tener 8 dígitos para Guatemala)
# ============================================================================

print("\n--- TELÉFONO (Guatemala) ---")
telefono = None

while telefono is None:
    telefono_input = input("Ingresa tu teléfono (8 dígitos): ").strip()
    
    if not telefono_input.isdigit():
        print("Error: El teléfono debe contener solo números")
        telefono = None
    elif len(telefono_input) != 8:
        print(f"Error: El teléfono debe tener 8 dígitos (ingresaste {len(telefono_input)})")
        telefono = None
    else:
        telefono = telefono_input

print(f"✓ Teléfono registrado: {telefono}")

# ============================================================================
# VALIDACIÓN 5: País (debe ser una opción válida)
# ============================================================================

print("\n--- PAÍS ---")
paises_validos = ["guatemala", "honduras", "el salvador", "nicaragua", "costa rica"]
pais = None

while pais is None:
    pais_input = input("País (Guatemala/Honduras/El Salvador/Nicaragua/Costa Rica): ").strip().lower()
    
    if pais_input not in paises_validos:
        opciones = ", ".join(paises_validos)
        print(f"Error: País no válido. Opciones: {opciones}")
        pais = None
    else:
        pais = pais_input.title()

print(f"✓ País registrado: {pais}")

# ============================================================================
# VALIDACIÓN 6: Confirmar información (sí/no)
# ============================================================================

print("\n--- CONFIRMACIÓN ---")
confirmado = False

while not confirmado:
    print("\n¿Es correcta tu información?")
    respuesta = input("(s/n): ").strip().lower()
    
    if respuesta == "s":
        confirmado = True
    elif respuesta == "n":
        print("Información no confirmada. Por favor, completa el formulario nuevamente.")
        break
    else:
        print("Error: Ingresa 's' para sí o 'n' para no")

# ============================================================================
# SALIDA: Mostrar información confirmada
# ============================================================================

if confirmado:
    print("\n" + "=" * 70)
    print("INFORMACIÓN CONFIRMADA")
    print("=" * 70)
    
    print(f"\nNombre:      {nombre}")
    print(f"Edad:        {edad} años")
    print(f"Email:       {email}")
    print(f"Teléfono:    {telefono}")
    print(f"País:        {pais}")
    
    print("\n" + "=" * 70)
    print("¡Registro completado exitosamente!")
    print("=" * 70)
else:
    print("\n¡Registro cancelado!")
