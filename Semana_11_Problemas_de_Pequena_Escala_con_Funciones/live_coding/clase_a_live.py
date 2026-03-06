# ================================================================
# SEMANA 11 - CLASE A: CALCULADORA MODULAR
# ================================================================
# Tema: Construir un programa con funciones especializadas
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Thonny
# 
# Objetivo: Ver cómo múltiples funciones se coordinan bajo
# una función main() para resolver un problema real
# ================================================================

# === PASO 1: FUNCIONES PARA OPERACIONES BÁSICAS ===
# Cada operación es su propia función
# Ventaja: Si queremos cambiar cómo suma, cambio en un lugar

def sumar(a, b):
    """Retorna la suma de dos números"""
    return a + b


def restar(a, b):
    """Retorna la resta de dos números"""
    return a - b


def multiplicar(a, b):
    """Retorna el producto de dos números"""
    return a * b


def dividir(a, b):
    """Retorna la división de dos números, validando división por cero"""
    if b == 0:
        return "Error: División por cero"
    return a / b


# === PASO 2: FUNCIÓN PARA MOSTRAR INTERFAZ ===
# Separamos la lógica de la presentación

def mostrar_menu():
    """Imprime el menú de opciones"""
    print("\n" + "="*35)
    print("        CALCULADORA MODULAR")
    print("="*35)
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    print("="*35)


# === PASO 3: PRUEBAS DE OPERACIONES ===
# Antes de integrar todo, probamos cada función

print("=== PRUEBAS RÁPIDAS DE FUNCIONES ===")
print(f"sumar(10, 5) = {sumar(10, 5)}")           # Esperado: 15
print(f"restar(10, 5) = {restar(10, 5)}")         # Esperado: 5
print(f"multiplicar(10, 5) = {multiplicar(10, 5)}")  # Esperado: 50
print(f"dividir(10, 5) = {dividir(10, 5)}")       # Esperado: 2.0
print(f"dividir(10, 0) = {dividir(10, 0)}")       # Esperado: Error


# === PASO 4: FUNCIÓN PRINCIPAL QUE COORDINA TODO ===
# Esta función controla el flujo completo

def main():
    """Función principal que coordina la calculadora"""
    
    while True:
        # Mostrar opciones
        mostrar_menu()
        opcion = input("Elige una opción (1-5): ")
        
        # Si usuario elige salir
        if opcion == "5":
            print("\n¡Gracias por usar la calculadora!")
            break
        
        # Si elige una operación válida
        if opcion in ["1", "2", "3", "4"]:
            try:
                # Entrada de datos
                num1 = float(input("Primer número: "))
                num2 = float(input("Segundo número: "))
                
            except ValueError:
                print("Error: Debes ingresar números válidos")
                continue
            
            # Ejecutar operación según opción
            if opcion == "1":
                resultado = sumar(num1, num2)
            elif opcion == "2":
                resultado = restar(num1, num2)
            elif opcion == "3":
                resultado = multiplicar(num1, num2)
            elif opcion == "4":
                resultado = dividir(num1, num2)
            
            # Mostrar resultado
            print(f"\nResultado: {resultado}")
        
        else:
            print("Opción no válida. Intenta de nuevo.")


# === PASO 5: EJECUTAR LA CALCULADORA ===
# Este bloque corre solo si el archivo se ejecuta directamente

if __name__ == "__main__":
    main()

# NOTAS PEDAGÓGICAS:
# - Cada función hace UNA cosa
# - Las operaciones no conocen nada del menú
# - El menú no conoce nada de las operaciones
# - main() coordina todo
# - Si queremos agregar "potencia", solo agregamos una función y una opción en main()
# - ¡MODULARIDAD!

