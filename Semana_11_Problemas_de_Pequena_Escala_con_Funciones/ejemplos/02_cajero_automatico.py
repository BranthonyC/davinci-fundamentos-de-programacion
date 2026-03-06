#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cajero Automático (ATM) Simple - Semana 11

Proyecto pequeño que demuestra modularidad.
"""

# ============================================================================
# FUNCIONES DE CUENTA
# ============================================================================

def crear_cuenta(saldo_inicial=1000):
    """Crea una nueva cuenta bancaria"""
    return {
        "saldo": saldo_inicial,
        "transacciones": [],
        "intentos_fallidos": 0
    }

def consultar_saldo(cuenta):
    """Retorna el saldo actual"""
    return cuenta["saldo"]

# ============================================================================
# FUNCIONES DE TRANSACCIONES
# ============================================================================

def retirar(cuenta, monto):
    """Retira dinero de la cuenta"""
    if monto <= 0:
        return False, "El monto debe ser positivo"
    
    if monto > cuenta["saldo"]:
        cuenta["intentos_fallidos"] += 1
        return False, f"Saldo insuficiente. Disponible: ${cuenta['saldo']:.2f}"
    
    cuenta["saldo"] -= monto
    cuenta["transacciones"].append(f"Retiro: -${monto:.2f}")
    cuenta["intentos_fallidos"] = 0
    return True, f"Retiro exitoso. Nuevo saldo: ${cuenta['saldo']:.2f}"

def depositar(cuenta, monto):
    """Deposita dinero en la cuenta"""
    if monto <= 0:
        return False, "El monto debe ser positivo"
    
    cuenta["saldo"] += monto
    cuenta["transacciones"].append(f"Depósito: +${monto:.2f}")
    cuenta["intentos_fallidos"] = 0
    return True, f"Depósito exitoso. Nuevo saldo: ${cuenta['saldo']:.2f}"

def transferir(cuenta_origen, cuenta_destino, monto):
    """Transfiere dinero entre cuentas"""
    exito, msg = retirar(cuenta_origen, monto)
    if exito:
        depositar(cuenta_destino, monto)
        return True, "Transferencia exitosa"
    return False, "Transferencia fallida: " + msg

# ============================================================================
# FUNCIONES DE INFORMACIÓN
# ============================================================================

def mostrar_transacciones(cuenta):
    """Muestra historial de transacciones"""
    if not cuenta["transacciones"]:
        print("Sin transacciones")
        return
    
    print("\n--- Historial de Transacciones ---")
    for i, trans in enumerate(cuenta["transacciones"], 1):
        print(f"{i}. {trans}")

def mostrar_saldo(cuenta):
    """Muestra el saldo actual"""
    print(f"\nSaldo actual: ${consultar_saldo(cuenta):.2f}")

# ============================================================================
# FUNCIONES DE MENÚ
# ============================================================================

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n" + "="*40)
    print("CAJERO AUTOMÁTICO")
    print("="*40)
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Ver historial")
    print("5. Salir")
    print("="*40)

def procesar_opcion(cuenta, opcion):
    """Procesa la opción del usuario"""
    if opcion == "1":
        mostrar_saldo(cuenta)
    
    elif opcion == "2":
        monto = float(input("Monto a retirar: "))
        exito, mensaje = retirar(cuenta, monto)
        print(mensaje)
    
    elif opcion == "3":
        monto = float(input("Monto a depositar: "))
        exito, mensaje = depositar(cuenta, monto)
        print(mensaje)
    
    elif opcion == "4":
        mostrar_transacciones(cuenta)
    
    elif opcion == "5":
        return False
    
    else:
        print("Opción inválida")
    
    return True

# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================

def main():
    """Programa principal del ATM"""
    cuenta = crear_cuenta(5000)
    activo = True
    
    print("¡Bienvenido al Cajero Automático!")
    print(f"Saldo inicial: ${consultar_saldo(cuenta):.2f}")
    
    while activo:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")
        activo = procesar_opcion(cuenta, opcion)
    
    print("\nGracias por usar nuestro ATM. ¡Hasta luego!")
    print(f"Saldo final: ${consultar_saldo(cuenta):.2f}")

if __name__ == "__main__":
    main()

