# Ciclo While - Estructura de Repetición

## Slide 1: ¿Por Qué Necesitamos Ciclos?
- Programación secuencial: cada instrucción una sola vez
- **Ciclos**: Permiten repetir código múltiples veces
- **Evita duplicación**: En lugar de copiar código, lo repetimos
- **Ejemplo**: Sumar 100 números sin escribir 100 sumas
- Fundamental para algoritmos y procesamiento de datos

## Slide 2: Concepto de While
- **while**: Significa "mientras"
- Repite un bloque mientras una condición sea verdadera
- En el momento que la condición es falsa → salida del ciclo
- **Estructura**: Condición → Bloque → Verificar → Repetir o salir

**Análogía**: "Mientras haya comida en el plato, sigue comiendo"

## Slide 3: Sintaxis Básica de While
```python
while condicion:
    # Bloque que se repite
    instrucción 1
    instrucción 2
    instrucción 3
```

**Características**:
- Dos puntos (`:`) después de la condición
- Indentación obligatoria
- Condición se evalúa cada iteración
- IMPORTANTE: Debe haber forma de salir (cambiar condición)

## Slide 4: Ejemplo Simple - Contador
```python
contador = 1
while contador <= 5:
    print(f"Número: {contador}")
    contador = contador + 1  # CRUCIAL: cambiar la variable

# Salida:
# Número: 1
# Número: 2
# Número: 3
# Número: 4
# Número: 5
```

**Análisis**:
- Condición inicial: contador = 1 ≤ 5 → Verdadera
- Se ejecuta bloque, contador aumenta
- Se verifica condición de nuevo
- Cuando contador = 6 → Falsa → Salida del ciclo

## Slide 5: Patrones Comunes

### Patrón 1: Contador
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
```

### Patrón 3: Lectura de Datos
```python
numero = int(input("Número: "))
while numero != 0:  # Hasta que ingrese 0
    print(numero * 2)
    numero = int(input("Número: "))
```

## Slide 6: Errores Comunes - Bucle Infinito
**PELIGRO**: Si la condición nunca se vuelve falsa → bucle infinito

❌ **Incorrecto**:
```python
contador = 1
while contador <= 5:
    print(contador)
    # ¡Olvida incrementar contador!
    # contador = contador + 1
# ¡NUNCA termina!
```

✓ **Correcto**:
```python
contador = 1
while contador <= 5:
    print(contador)
    contador = contador + 1  # Debe cambiar
```

## Slide 7: Control de Flujo - Break y Continue
**break**: Salir del ciclo inmediatamente
```python
while True:
    numero = int(input("Número (0 para salir): "))
    if numero == 0:
        break  # Salir del ciclo
    print(numero * 2)
```

**continue**: Saltar a la siguiente iteración
```python
i = 0
while i < 10:
    i = i + 1
    if i % 2 == 0:
        continue  # Salta pares
    print(i)  # Solo imprime impares
```

## Slide 8: Resumen y Mejores Prácticas
**Puntos clave**:
- ✓ While repite mientras condición es verdadera
- ✓ SIEMPRE debe haber forma de salir
- ✓ Usa contadores o acumuladores correctamente
- ✓ Indentación es crítica
- ✗ No olvides actualizar variables de control
- ✗ Evita bucles infinitos

**Próximos**: Ciclo for, for-else, y combinaciones de estructuras
