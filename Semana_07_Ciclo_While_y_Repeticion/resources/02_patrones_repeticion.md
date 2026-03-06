# Patrones de Repetición

## Introducción

Los patrones son soluciones recurrentes a problemas comunes. Dominar patrones de repetición es clave para programación eficiente.

## Patrón 1: Contador (Loop Counter)

### Estructura
```python
contador = valor_inicial
while contador < valor_final:
    # Hacer algo
    contador = contador + 1
```

### Uso
- Repetir N veces
- Acceder a secuencias
- Generar secuencias

### Ejemplo
```python
# Imprimir números del 1 al 100
numero = 1
while numero <= 100:
    print(numero)
    numero = numero + 1
```

## Patrón 2: Acumulador (Accumulator)

### Estructura
```python
acumulador = valor_inicial
mientras condicion:
    acumulador = acumulador + valor
```

### Uso
- Sumar valores
- Contar elementos
- Calcular producto
- Encontrar máximo/mínimo

### Ejemplo: Suma
```python
suma = 0  # Acumulador
i = 1
while i <= 10:
    suma = suma + i
    i = i + 1
print(f"Suma 1-10: {suma}")  # 55
```

### Ejemplo: Contar
```python
contador = 0  # Acumulador (contador)
i = 1
while i <= 100:
    if i % 5 == 0:
        contador = contador + 1
    i = i + 1
print(f"Múltiplos de 5: {contador}")  # 20
```

## Patrón 3: Entrada Validada

### Estructura
```python
valor = obtener_entrada()
while not es_valido(valor):
    print("Error")
    valor = obtener_entrada()
```

### Uso
- Validar entrada del usuario
- Asegurar rango válido
- Asegurar tipo correcto

### Ejemplo
```python
edad = int(input("Edad: "))
while edad < 0 or edad > 150:
    print("Por favor, ingresa edad válida (0-150)")
    edad = int(input("Edad: "))
```

## Patrón 4: Bandera (Flag)

### Estructura
```python
bandera = True
while bandera:
    # Hacer algo
    if condicion:
        bandera = False
```

### Uso
- Control flexible del ciclo
- Múltiples condiciones de salida
- Menús interactivos

### Ejemplo
```python
seguir = True
while seguir:
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")
    opcion = input("Opción: ")
    
    if opcion == "3":
        seguir = False
    else:
        # Procesar opción
        pass
```

## Patrón 5: Lectura Centinela

### Estructura
```python
valor = obtener_entrada()
while valor != centinela:
    procesar(valor)
    valor = obtener_entrada()
```

### Uso
- Leer datos hasta un valor especial
- Procesar lista de entrada variable
- Entrada hasta terminar

### Ejemplo
```python
numeros = []
numero = int(input("Número (0 para terminar): "))
while numero != 0:
    numeros.append(numero)
    numero = int(input("Número (0 para terminar): "))

print(f"Suma: {sum(numeros)}")
print(f"Promedio: {sum(numeros)/len(numeros)}")
```

## Patrón 6: Búsqueda Lineal

### Estructura
```python
indice = 0
encontrado = False
while indice < len(lista) and not encontrado:
    if lista[indice] == valor:
        encontrado = True
    else:
        indice = indice + 1
```

### Uso
- Buscar elemento en lista
- Encontrar índice
- Verificar existencia

### Ejemplo
```python
lista = [2, 5, 8, 1, 9, 3]
buscado = 8
indice = 0
while indice < len(lista) and lista[indice] != buscado:
    indice = indice + 1

if indice < len(lista):
    print(f"Encontrado en posición {indice}")
else:
    print("No encontrado")
```

## Patrón 7: Nested Loop (Ciclos Anidados)

### Estructura
```python
i = 1
while i <= n:
    j = 1
    while j <= m:
        # Acción
        j = j + 1
    i = i + 1
```

### Uso
- Tablas de multiplicar
- Matrices
- Patrones de figuras

### Ejemplo
```python
i = 1
while i <= 3:
    j = 1
    while j <= 3:
        print(f"({i},{j})", end=" ")
        j = j + 1
    print()  # Salto de línea
    i = i + 1
# Salida:
# (1,1) (1,2) (1,3)
# (2,1) (2,2) (2,3)
# (3,1) (3,2) (3,3)
```

## Resumen de Patrones

| Patrón | Cuándo Usar |
|---|---|
| Contador | Repetir N veces |
| Acumulador | Sumar, contar, multiplicar |
| Entrada Validada | Validar datos del usuario |
| Bandera | Control flexible |
| Lectura Centinela | Entrada variable |
| Búsqueda | Encontrar elemento |
| Ciclos Anidados | Matrices, tablas |

## Conclusión

Estos patrones son bloques de construcción. Combinándolos puedes resolver casi cualquier problema de repetición.
