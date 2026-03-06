# Clase B: Mini-Proyectos con Funciones - Semana 11

## Proyecto 1: Cajero Automático Simple

### Problema:
Crear un sistema ATM que permita:
- Consultar saldo
- Retirar dinero
- Depositar dinero
- Ver historial de transacciones

### Solución:

```python
def crear_cuenta(saldo_inicial=1000):
    """Crea una nueva cuenta"""
    return {
        "saldo": saldo_inicial,
        "transacciones": []
    }

def consultar_saldo(cuenta):
    """Muestra el saldo actual"""
    return cuenta["saldo"]

def retirar(cuenta, monto):
    """Retira dinero si hay saldo suficiente"""
    if monto > cuenta["saldo"]:
        return False, "Saldo insuficiente"
    
    cuenta["saldo"] = cuenta["saldo"] - monto
    cuenta["transacciones"].append(f"Retiro: ${monto}")
    return True, f"Retiro exitoso. Saldo: ${cuenta['saldo']}"

def depositar(cuenta, monto):
    """Deposita dinero"""
    if monto <= 0:
        return False, "El monto debe ser positivo"
    
    cuenta["saldo"] = cuenta["saldo"] + monto
    cuenta["transacciones"].append(f"Depósito: ${monto}")
    return True, f"Depósito exitoso. Saldo: ${cuenta['saldo']}"

def mostrar_historial(cuenta):
    """Muestra todas las transacciones"""
    print("\nHistorial de transacciones:")
    for transaccion in cuenta["transacciones"]:
        print(f"  - {transaccion}")

def menu_atm(cuenta):
    """Menú principal del ATM"""
    while True:
        print(f"\n--- ATM ---")
        print(f"Saldo: ${consultar_saldo(cuenta)}")
        print("1. Retirar")
        print("2. Depositar")
        print("3. Historial")
        print("4. Salir")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            monto = float(input("Monto a retirar: "))
            exito, mensaje = retirar(cuenta, monto)
            print(mensaje)
        elif opcion == "2":
            monto = float(input("Monto a depositar: "))
            exito, mensaje = depositar(cuenta, monto)
            print(mensaje)
        elif opcion == "3":
            mostrar_historial(cuenta)
        elif opcion == "4":
            print("Hasta luego")
            break

# Usar el ATM
mi_cuenta = crear_cuenta(5000)
menu_atm(mi_cuenta)
```

## Proyecto 2: Quiz Interactivo

### Problema:
Crear un juego de preguntas y respuestas que:
- Haga preguntas
- Valide respuestas
- Lleve puntuación
- Muestre resultados

### Solución:

```python
def crear_quiz():
    """Crea un quiz con preguntas"""
    return [
        {
            "pregunta": "¿Cuál es la capital de Francia?",
            "respuesta": "París",
            "opciones": ["París", "Londres", "Berlín", "Madrid"]
        },
        {
            "pregunta": "¿2 + 2 es igual a?",
            "respuesta": "4",
            "opciones": ["3", "4", "5", "6"]
        },
        {
            "pregunta": "¿Cuál es el planeta más grande?",
            "respuesta": "Júpiter",
            "opciones": ["Tierra", "Marte", "Júpiter", "Saturno"]
        }
    ]

def mostrar_pregunta(pregunta_obj, numero):
    """Muestra una pregunta con opciones"""
    print(f"\nPregunta {numero}: {pregunta_obj['pregunta']}")
    for i, opcion in enumerate(pregunta_obj['opciones'], 1):
        print(f"{i}. {opcion}")

def obtener_respuesta_usuario(pregunta_obj):
    """Obtiene la respuesta del usuario"""
    while True:
        respuesta = input("Tu respuesta: ").strip()
        if respuesta in pregunta_obj['opciones']:
            return respuesta
        print("Opción inválida, intenta de nuevo")

def validar_respuesta(respuesta_usuario, respuesta_correcta):
    """Verifica si la respuesta es correcta"""
    return respuesta_usuario.lower() == respuesta_correcta.lower()

def ejecutar_quiz():
    """Ejecuta el quiz completo"""
    quiz = crear_quiz()
    puntuacion = 0
    
    print("="*50)
    print("BIENVENIDO AL QUIZ")
    print("="*50)
    
    for i, pregunta in enumerate(quiz, 1):
        mostrar_pregunta(pregunta, i)
        respuesta_usuario = obtener_respuesta_usuario(pregunta)
        
        if validar_respuesta(respuesta_usuario, pregunta['respuesta']):
            print("¡Correcto!")
            puntuacion = puntuacion + 1
        else:
            print(f"Incorrecto. La respuesta correcta era: {pregunta['respuesta']}")
    
    # Mostrar resultado
    total = len(quiz)
    porcentaje = (puntuacion / total) * 100
    print(f"\n{'='*50}")
    print(f"RESULTADOS: {puntuacion}/{total} ({porcentaje:.1f}%)")
    print(f"{'='*50}")

ejecutar_quiz()
```

## Proyecto 3: Sistema de Inventario

### Características:
- Agregar productos
- Registrar ventas
- Ver inventario
- Alertas de bajo stock

### Código:

```python
def crear_inventario():
    """Crea un inventario vacío"""
    return {}

def agregar_producto(inventario, nombre, cantidad, precio):
    """Agrega un producto al inventario"""
    inventario[nombre] = {
        "cantidad": cantidad,
        "precio": precio
    }

def vender_producto(inventario, nombre, cantidad):
    """Vende una cantidad de un producto"""
    if nombre not in inventario:
        return False, "Producto no existe"
    
    if inventario[nombre]["cantidad"] < cantidad:
        return False, "Stock insuficiente"
    
    inventario[nombre]["cantidad"] = inventario[nombre]["cantidad"] - cantidad
    return True, f"Venta registrada"

def mostrar_inventario(inventario):
    """Muestra todos los productos"""
    print("\n" + "="*50)
    print("INVENTARIO")
    print("="*50)
    for nombre, info in inventario.items():
        estado = "✓" if info["cantidad"] > 5 else "⚠"
        print(f"{estado} {nombre:20} Cant: {info['cantidad']:>3} Precio: ${info['precio']:.2f}")

def alertas_stock_bajo(inventario):
    """Muestra alertas de stock bajo"""
    bajos = []
    for nombre, info in inventario.items():
        if info["cantidad"] < 5:
            bajos.append(nombre)
    
    if bajos:
        print(f"\n⚠ ALERTA: Stock bajo en: {', '.join(bajos)}")

# Usar el sistema
inventario = crear_inventario()
agregar_producto(inventario, "Laptop", 5, 800)
agregar_producto(inventario, "Mouse", 15, 25)
agregar_producto(inventario, "Teclado", 3, 75)

mostrar_inventario(inventario)
alertas_stock_bajo(inventario)

vender_producto(inventario, "Laptop", 2)
mostrar_inventario(inventario)
alertas_stock_bajo(inventario)
```

## Introducción a Foro 2 y Proyecto Único

### Foro 2: Discusión sobre Diseño Modular
- Discute por qué la modularidad es importante
- Comparte tu enfoque modular para un problema
- Comenta soluciones de compañeros

### Proyecto Único
El proyecto final debe:
1. Usar funciones bien diseñadas
2. Resolver un problema del mundo real
3. Ser completamente funcional
4. Estar bien documentado
5. Poder ser presentado en 5-10 minutos

**Ejemplos posibles:**
- Sistema de biblioteca
- Gestor de películas
- Aplicación de tareas
- Tienda en línea
- Sistema de calificaciones

---

**Próxima semana**: Aprenderemos **diseño TOP-DOWN** para abordar problemas grandes.

