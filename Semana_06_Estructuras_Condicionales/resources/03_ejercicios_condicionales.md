# Ejercicios con Estructuras Condicionales

## Nivel Básico

### Ejercicio 1: Mayor de Edad
Escribir un programa que pida la edad y determine si la persona es mayor o menor de edad.

**Entrada**: Número entero
**Salida**: Mensaje indicando si es mayor o menor de edad

```python
# Solución
edad = int(input("¿Cuántos años tienes? "))
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")
```

### Ejercicio 2: Par o Impar
Determinar si un número es par o impar.

**Entrada**: Número entero
**Salida**: "Es par" o "Es impar"

```python
# Solución
numero = int(input("Ingresa un número: "))
if numero % 2 == 0:
    print("Es par")
else:
    print("Es impar")
```

### Ejercicio 3: Número Positivo, Negativo o Cero
Clasificar un número según su signo.

**Entrada**: Número
**Salida**: "Positivo", "Negativo" o "Cero"

```python
# Solución
numero = float(input("Ingresa un número: "))
if numero > 0:
    print("Es positivo")
elif numero < 0:
    print("Es negativo")
else:
    print("Es cero")
```

## Nivel Intermedio

### Ejercicio 4: Validar Credenciales
Pedir usuario y contraseña. Validar acceso.

**Entrada**: Usuario, contraseña
**Salida**: "Acceso permitido" o "Acceso denegado"

```python
# Solución
usuario = input("Usuario: ")
contraseña = input("Contraseña: ")

if usuario == "admin" and contraseña == "12345":
    print("Acceso permitido")
else:
    print("Acceso denegado")
```

### Ejercicio 5: Determinar Mayor de Tres Números
Encontrar cuál es el número más grande entre tres.

**Entrada**: Tres números
**Salida**: El número mayor

```python
# Solución
a = float(input("Número 1: "))
b = float(input("Número 2: "))
c = float(input("Número 3: "))

if a >= b and a >= c:
    print(f"El mayor es: {a}")
elif b >= a and b >= c:
    print(f"El mayor es: {b}")
else:
    print(f"El mayor es: {c}")
```

### Ejercicio 6: Descuento por Monto de Compra
- Compra < 50: Sin descuento
- Compra 50-100: 10% descuento
- Compra > 100: 20% descuento

**Entrada**: Monto de compra
**Salida**: Monto final con descuento

```python
# Solución
monto = float(input("Monto de compra: Q"))

if monto < 50:
    descuento = 0
elif monto <= 100:
    descuento = monto * 0.10
else:
    descuento = monto * 0.20

final = monto - descuento
print(f"Descuento: Q{descuento:.2f}")
print(f"Total: Q{final:.2f}")
```

## Nivel Avanzado

### Ejercicio 7: Validar Fecha
Verificar si una fecha es válida (considerar años bisiestos).

**Entrada**: Día, mes, año
**Salida**: "Fecha válida" o "Fecha inválida"

```python
# Solución simplificada (sin años bisiestos)
dia = int(input("Día: "))
mes = int(input("Mes: "))
año = int(input("Año: "))

valido = True

if mes < 1 or mes > 12:
    valido = False
elif dia < 1:
    valido = False
elif mes in [1, 3, 5, 7, 8, 10, 12] and dia > 31:
    valido = False
elif mes in [4, 6, 9, 11] and dia > 30:
    valido = False
elif mes == 2 and dia > 29:  # Simplificado
    valido = False

if valido:
    print("Fecha válida")
else:
    print("Fecha inválida")
```

### Ejercicio 8: Calculadora de Rango de Edad
Clasificar persona en rango de edad.

**Entrada**: Edad
**Salida**: Categoría (bebé, niño, adolescente, adulto, senior)

```python
# Solución
edad = int(input("Edad: "))

if edad < 1:
    categoria = "No válido"
elif edad < 3:
    categoria = "Bebé"
elif edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
elif edad < 60:
    categoria = "Adulto"
else:
    categoria = "Senior"

print(f"Categoría: {categoria}")
```

## Desafíos

### Desafío 1: Triángulo Válido
Dado tres lados, verificar si forman un triángulo válido.

**Condición**: Suma de dos lados > tercer lado (3 veces)

### Desafío 2: Calificación con Redondeo
Redondear calificación al 0.5 más cercano (68.3 → 68.5, 68.2 → 68)

### Desafío 3: Juego de Piedra, Papel, Tijera
Implementar un juego simple contra la máquina (random)

## Consejos para Resolver Ejercicios

1. **Lee bien el problema** antes de empezar
2. **Identifica todos los casos** posibles
3. **Prueba con casos límite** (0, números negativos)
4. **Usa variables descriptivas**
5. **Comenta tu código**
6. **Verifica cada rama** del programa

## Conclusión

Practicar con condicionales es crucial. Resuelve todos estos ejercicios hasta dominar la lógica.
