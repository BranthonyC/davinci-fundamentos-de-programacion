# Ejemplos de Problemas de Pequeña Escala

## Ejemplo 1: Validador de Contraseña

**Requisito**: Verificar si una contraseña es segura
- Mínimo 8 caracteres
- Al menos 1 número
- Al menos 1 mayúscula

**Solución Modular**:
```python
def tiene_largo_minimo(contraseña, minimo=8):
    return len(contraseña) >= minimo

def tiene_numero(contraseña):
    for char in contraseña:
        if char.isdigit():
            return True
    return False

def tiene_mayuscula(contraseña):
    return any(char.isupper() for char in contraseña)

def es_contraseña_segura(contraseña):
    return (tiene_largo_minimo(contraseña) and 
            tiene_numero(contraseña) and 
            tiene_mayuscula(contraseña))

def validar_contraseña():
    while True:
        pwd = input("Contraseña: ")
        if es_contraseña_segura(pwd):
            return pwd
        print("Contraseña débil")
```

## Ejemplo 2: Conversor de Monedas

**Requisito**: Convertir entre diferentes monedas

**Solución Modular**:
```python
def obtener_tasa_cambio(de_moneda, a_moneda):
    tasas = {
        ("USD", "EUR"): 0.92,
        ("EUR", "USD"): 1.09,
        ("USD", "MXN"): 17.50
    }
    return tasas.get((de_moneda, a_moneda), 1)

def convertir(cantidad, de_moneda, a_moneda):
    tasa = obtener_tasa_cambio(de_moneda, a_moneda)
    return cantidad * tasa

def mostrar_conversion(cantidad, de_moneda, a_moneda):
    resultado = convertir(cantidad, de_moneda, a_moneda)
    print(f"{cantidad} {de_moneda} = {resultado:.2f} {a_moneda}")

def conversor_interactivo():
    cantidad = float(input("Cantidad: "))
    de = input("De (USD/EUR/MXN): ")
    a = input("A (USD/EUR/MXN): ")
    mostrar_conversion(cantidad, de, a)

conversor_interactivo()
```

## Ejemplo 3: Sistema de Reservas

**Requisito**: Reservar asientos en una sala

**Solución Modular**:
```python
def crear_sala(filas=5, columnas=5):
    return [[False for _ in range(columnas)] for _ in range(filas)]

def mostrar_sala(sala):
    for fila in sala:
        print("".join("X " if ocupado else "O " for ocupado in fila))

def esta_disponible(sala, fila, columna):
    return not sala[fila][columna]

def reservar(sala, fila, columna):
    if esta_disponible(sala, fila, columna):
        sala[fila][columna] = True
        return True
    return False

def contar_disponibles(sala):
    total = len(sala) * len(sala[0])
    ocupados = sum(row.count(True) for row in sala)
    return total - ocupados

# Usar el sistema
sala = crear_sala()
mostrar_sala(sala)
reservar(sala, 2, 2)
mostrar_sala(sala)
print(f"Disponibles: {contar_disponibles(sala)}")
```

