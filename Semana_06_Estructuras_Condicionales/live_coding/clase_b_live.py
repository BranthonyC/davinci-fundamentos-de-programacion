# ====================================================================
# CLASE EN VIVO - Semana 6, Clase B
# Tema: Mini Cajero Automático
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("MINI CAJERO AUTOMÁTICO")
print("=" * 70 + "\n")

# PIN
PIN_VALIDO = "1234"
saldo = 1000

print("Bienvenido al Banco Python")
print(f"Saldo actual: ${saldo}\n")

# === PASO 1: Verificar PIN ===

print("PASO 1: AUTENTICACIÓN")
print("-" * 70 + "\n")

pin_ingresado = input("Ingresa tu PIN de 4 dígitos: ")

if pin_ingresado == PIN_VALIDO:
    print("PIN correcto. Acceso concedido.\n")
    
    # === PASO 2: Menú de opciones ===
    
    print("PASO 2: MENÚ DE OPCIONES")
    print("-" * 70)
    print("\n1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")
    
    opcion = input("\n¿Qué operación deseas realizar? (1-4): ")
    
    # === PASO 3: Procesar opción ===
    
    print("\nPASO 3: PROCESANDO...\n")
    
    if opcion == "1":
        print(f"Tu saldo actual es: ${saldo}")
    
    elif opcion == "2":
        cantidad = float(input("¿Cuánto dinero deseas retirar? $"))
        
        if cantidad <= 0:
            print("La cantidad debe ser mayor a $0")
        elif cantidad > saldo:
            print("Fondos insuficientes")
            print(f"Tu saldo es ${saldo}, intentaste retirar ${cantidad}")
        else:
            saldo -= cantidad
            print(f"Retiro exitoso")
            print(f"Nuevo saldo: ${saldo}")
    
    elif opcion == "3":
        cantidad = float(input("¿Cuánto dinero deseas depositar? $"))
        
        if cantidad <= 0:
            print("La cantidad debe ser mayor a $0")
        else:
            saldo += cantidad
            print(f"Depósito exitoso")
            print(f"Nuevo saldo: ${saldo}")
    
    elif opcion == "4":
        print("Gracias por usar nuestro cajero. ¡Hasta luego!")
    
    else:
        print("Opción inválida")

else:
    print("PIN incorrecto. Acceso denegado.")
    print("Tu tarjeta ha sido retenida")

