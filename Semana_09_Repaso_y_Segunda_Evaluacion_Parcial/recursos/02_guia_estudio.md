# Guía de Estudio para la Segunda Evaluación Parcial

## Plan de Estudio de 7 Días

### Día 1: Variables y Tipos de Datos
**Objetivo**: Dominar la creación de variables y conversión de tipos.

Actividades:
1. Crea 5 variables de cada tipo (int, float, str, bool)
2. Practica conversión: "100" → 100 → 100.0
3. Resuelve: ¿Qué tipo es el resultado de `5 / 2`?
4. Escribe un programa que pida nombre, edad, altura

### Día 2: Operadores Aritméticos
**Objetivo**: Entender y aplicar operadores y precedencia.

Actividades:
1. Calcula mentalmente: 2 + 3 * 4 - 1
2. Practica operaciones: suma, resta, multiplicación, división
3. Entiende: diferencia entre `/` y `//` y `%`
4. Ejercicio: programa que calcula perímetro y área

### Día 3: Comparación y Lógica
**Objetivo**: Dominar expresiones booleanas.

Actividades:
1. Crea expresiones con ==, !=, <, >, <=, >=
2. Practica: and, or, not con ejemplos
3. Tabla de verdad: todos los casos de and, or, not
4. Ejercicio: validador de edad (mayor de 18)

### Día 4: Condicionales
**Objetivo**: Escribir condicionales complejos.

Actividades:
1. Práctica if/else: 5 programas simples
2. Práctica if/elif/else: máximo de 3 números
3. Condicionales anidados: categorías de edad
4. Desafío: programa con múltiples elif (ejemplo: calificaciones)

### Día 5: Bucles While
**Objetivo**: Dominar bucles con condiciones.

Actividades:
1. Bucles simples: contador del 1 al 10
2. Suma usando while: suma de 1 a N
3. Validación de entrada: pedir número válido
4. Desafío: adivina el número (juego)

### Día 6: Bucles For
**Objetivo**: Usar for para iteraciones conocidas.

Actividades:
1. For con range(): 1 a 10, números pares, etc.
2. For para procesar datos (lista de números)
3. Anidados: tablas de multiplicar
4. Desafío: patrones (triángulo, cuadrado)

### Día 7: Integración y Práctica Intensiva
**Objetivo**: Resolver problemas complejos.

Actividades:
1. Repasa cada concepto brevemente
2. Resuelve problemas de ejemplo (ver lecture_b.md)
3. Intenta problemas sin mirar soluciones
4. Simula un mini-examen

## Ejercicios de Práctica

### Nivel Básico (Comienza aquí)
```python
# 1. Suma de dos números
numero1 = int(input("Número 1: "))
numero2 = int(input("Número 2: "))
print(f"Suma: {numero1 + numero2}")

# 2. Promedio de tres números
n1 = int(input("N1: "))
n2 = int(input("N2: "))
n3 = int(input("N3: "))
promedio = (n1 + n2 + n3) / 3
print(f"Promedio: {promedio:.2f}")

# 3. Número par o impar
numero = int(input("Número: "))
if numero % 2 == 0:
    print("Es par")
else:
    print("Es impar")
```

### Nivel Medio
```python
# 4. Mayor de tres números
a = int(input("Número 1: "))
b = int(input("Número 2: "))
c = int(input("Número 3: "))

if a >= b and a >= c:
    print(f"Mayor: {a}")
elif b >= a and b >= c:
    print(f"Mayor: {b}")
else:
    print(f"Mayor: {c}")

# 5. Tabla de multiplicar
numero = int(input("Número: "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
```

### Nivel Avanzado
```python
# 6. Contar números primos
n = int(input("Hasta qué número: "))
primos = 0
for numero in range(2, n + 1):
    es_primo = True
    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primo = False
            break
    if es_primo:
        primos = primos + 1
print(f"Primos encontrados: {primos}")

# 7. Validación múltiple
edad = int(input("Edad: "))
while edad < 0 or edad > 150:
    print("Edad inválida (0-150)")
    edad = int(input("Edad: "))
print(f"Edad aceptada: {edad}")
```

## Estrategias de Examen

### Antes de Empezar
1. Respira profundamente
2. Lee TODO el examen
3. Asigna tiempo: teoría (20 min), programas (100 min)

### Durante el Examen
1. **Lee el enunciado 2 veces** antes de responder
2. **Escribe pseudocódigo** antes de codificar
3. **Empieza con lo fácil** para ganar confianza
4. **Prueba tu código** con ejemplos
5. **Comenta tu código** para claridad

### Errores que Debes Evitar
- Usar `=` en lugar de `==` en comparaciones
- Olvidar convertir input a int/float
- Bucles infinitos (siempre actualiza la condición)
- No validar entrada del usuario
- Código desorganizado o sin comentarios

## Recursos Adicionales

### Páginas Útiles
- Python.org documentación oficial
- W3Schools Python Tutorial
- Real Python (articles)

### Consejos Finales
1. Practica escribiendo código, no solo leyendo
2. Entiende el concepto, no solo memoriza
3. Explica el código a alguien más
4. Duerme bien la noche anterior
5. ¡Confía en ti mismo!

---

**Recuerda: Este examen evalúa lo que has aprendido en 8 semanas. Has hecho mucho progreso. ¡Tú puedes!**

