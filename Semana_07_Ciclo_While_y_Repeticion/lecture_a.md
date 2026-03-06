# Clase A: Ciclo while - Repetición Controlada

## ¿Qué es un Ciclo?

Un ciclo (loop) repite un bloque de código mientras una condición sea verdadera.

**Analogía:** Lavadora

```
MIENTRAS la ropa esté sucia
  REPETIR lavar
```

---

## Ciclo while

### Sintaxis

```python
while condición:
    # instrucciones que se repiten
```

### Ejemplo Simple

```python
contador = 1

while contador <= 5:
    print(f"Contador: {contador}")
    contador = contador + 1

print("Fin del ciclo")
```

**Salida:**
```
Contador: 1
Contador: 2
Contador: 3
Contador: 4
Contador: 5
Fin del ciclo
```

---

## Variables de Control

### Contador

Aumenta en cada iteración:

```python
contador = 0
while contador < 3:
    print(f"Iteración {contador}")
    contador += 1
```

### Acumulador

Suma valores:

```python
suma = 0
numero = 1

while numero <= 5:
    suma = suma + numero
    numero += 1

print(f"Suma: {suma}")  # 15
```

---

## Peligro: Infinito Loop

**ADVERTENCIA:** Si la condición nunca se vuelve falsa, el ciclo nunca termina.

```python
# CICLO INFINITO - NO EJECUTAR
contador = 1
while contador > 0:
    print(contador)
    # contador nunca disminuye
```

Para detenerlo: presiona Ctrl+C

---

## break y continue

### break - Salir del Ciclo

```python
numero = 0
while numero < 10:
    if numero == 5:
        break  # Sale del ciclo
    print(numero)
    numero += 1

print("Fin")
```

**Salida:** 0, 1, 2, 3, 4, Fin

### continue - Saltar Iteración

```python
numero = 0
while numero < 5:
    numero += 1
    if numero == 3:
        continue  # Salta a la siguiente
    print(numero)
```

**Salida:** 1, 2, 4, 5

---

## Validación de Entrada

Ciclo while para asegurar entrada válida:

```python
edad = -1

while edad < 0 or edad > 150:
    edad = int(input("Ingresa edad (0-150): "))

print(f"Edad válida: {edad}")
```

---

## Ciclo de Menú

```python
opcion = 0

while opcion != 4:
    print("\n=== MENÚ ===")
    print("1. Ver datos")
    print("2. Guardar datos")
    print("3. Eliminar datos")
    print("4. Salir")
    
    opcion = int(input("Elige: "))
    
    if opcion == 1:
        print("Viendo datos...")
    elif opcion == 2:
        print("Guardando datos...")
    elif opcion == 3:
        print("Eliminando datos...")
    elif opcion == 4:
        print("Hasta luego!")
```

---

## Resumen

| Concepto | Uso |
|----------|-----|
| while | Repetir mientras condición sea verdadera |
| contador | Variable que aumenta |
| acumulador | Variable que suma |
| break | Salir del ciclo |
| continue | Saltar a siguiente iteración |

