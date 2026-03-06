# Reto Clase B - Semana 6 - Mini Cajero Automático

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Thonny, diagrama de flujo

## Descripción

Crear un sistema que:
1. Pide PIN (hardcoded como 1234)
2. Si correcto: muestra menú (consultar saldo, retirar, depositar)
3. Si incorrecto: dice "PIN incorrecto"
4. Mantiene balance

Aprenderemos condicionales anidadas.

## Solución Esperada

```python
PIN_CORRECTO = "1234"
saldo = 1000

pin_ingresado = input("Ingresa tu PIN: ")

if pin_ingresado == PIN_CORRECTO:
    print("PIN correcto")
    opcion = input("¿Qué deseas? (1=saldo, 2=retirar, 3=depositar): ")
    
    if opcion == "1":
        print(f"Tu saldo es: ${saldo}")
    elif opcion == "2":
        cantidad = int(input("¿Cuánto retiras? "))
        if cantidad <= saldo:
            saldo -= cantidad
            print(f"Nuevo saldo: ${saldo}")
        else:
            print("Fondos insuficientes")
    elif opcion == "3":
        cantidad = int(input("¿Cuánto depositas? "))
        saldo += cantidad
        print(f"Nuevo saldo: ${saldo}")
else:
    print("PIN incorrecto")
```

