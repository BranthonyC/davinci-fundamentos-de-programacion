# Ciclo While - Repetición Condicional

## Definición

El ciclo **while** es una estructura de control que repite un bloque de código mientras una condición sea verdadera. Cuando la condición se vuelve falsa, el ciclo se detiene.

## Sintaxis

```python
while condicion:
    # Bloque que se repite
    instrucción 1
    instrucción 2
    instrucción 3
```

## Componentes

1. **Palabra clave while**: Inicia el ciclo
2. **Condición**: Expresión booleana evaluada cada iteración
3. **Dos puntos**: Indica el inicio del bloque
4. **Bloque indentado**: Código que se repite

## Cómo Funciona

```
┌─────────────────────┐
│  Evaluar condición  │
└──────────┬──────────┘
           │
      ¿Verdadera?
      /         \
    Sí          No → Salir
     │
     ↓
┌─────────────────────┐
│  Ejecutar bloque    │
└──────────┬──────────┘
           │
           ↓
    (Vuelve al inicio)
```

## Ejemplo Básico

```python
contador = 1
while contador <= 5:
    print(f"Iteración {contador}")
    contador = contador + 1

# Salida:
# Iteración 1
# Iteración 2
# Iteración 3
# Iteración 4
# Iteración 5
```

## Requisito Crítico: Variable de Control

**Cada ciclo while DEBE tener una variable que cambia**

```python
contador = 1  # Variable de control
while contador <= 5:
    print(contador)
    contador = contador + 1  # DEBE cambiar
```

Sin cambiar la variable, el ciclo nunca termina (bucle infinito).

## Patrones Comunes

### Patrón 1: Contador Simple
```python
i = 1
while i <= 10:
    print(i)
    i = i + 1
```

### Patrón 2: Acumulador
```python
suma = 0
i = 1
while i <= 100:
    suma = suma + i
    i = i + 1
print(f"Suma: {suma}")
```

### Patrón 3: Lectura Repetida
```python
numero = int(input("Número: "))
while numero != 0:
    print(numero * 2)
    numero = int(input("Número: "))
```

### Patrón 4: Bandera (Flag)
```python
continuar = True
while continuar:
    nombre = input("Ingresa nombre (o 'salir'): ")
    if nombre == "salir":
        continuar = False
    else:
        print(f"Hola {nombre}")
```

## Operadores Comunes en Condiciones

| Operador | Significado |
|---|---|
| `==` | Igual |
| `!=` | Diferente |
| `<` | Menor que |
| `>` | Mayor que |
| `<=` | Menor o igual |
| `>=` | Mayor o igual |

## Break y Continue

### Break (Romper)
Termina el ciclo inmediatamente.

```python
while True:
    numero = int(input("Número (0 para salir): "))
    if numero == 0:
        break  # Sale del ciclo
    print(numero ** 2)
```

### Continue (Continuar)
Salta al siguiente ciclo sin ejecutar resto de bloque.

```python
i = 0
while i < 10:
    i = i + 1
    if i % 2 == 0:
        continue  # Salta pares
    print(i)  # Solo impares
```

## Errores Comunes

### Error 1: Bucle Infinito
```python
while True:
    print("¡Nunca termina!")
    # No hay forma de salir
```

### Error 2: Olvidar Actualizar Variable
```python
i = 1
while i < 10:
    print(i)
    # ¡Falta i = i + 1!
    # Bucle infinito
```

### Error 3: Condición Nunca Verdadera
```python
i = 10
while i < 5:  # Nunca es verdadera
    print(i)
    i = i + 1
# No se ejecuta nada
```

## Cuando Usar While

- ✓ No sabes cuántas iteraciones necesitas
- ✓ Depende de entrada del usuario
- ✓ Condición compleja
- ✗ Sabes exactamente cuántas iteraciones (mejor usar for)

## Conclusión

While es poderoso para repetir código un número variable de veces. Requiere cuidado para evitar bucles infinitos, pero es fundamental en programación.
