# Estructuras Condicionales en Python

## Slide 1: Introducción a las Condicionales
- **¿Por qué las necesitamos?** Programas que toman decisiones
- Hasta ahora: programación secuencial (línea a línea)
- Ahora: bifurcación del flujo (if/else)
- **Analógía**: "Si llueve, lleva paraguas. Si no, lleva gafas de sol"
- Permiten programas más inteligentes y flexibles

## Slide 2: Conceptos Básicos
- **Condición**: Expresión que es verdadera (True) o falsa (False)
- **Booleano**: Tipo de dato con dos valores: True o False
- **Evaluación**: Python evalúa condiciones de izquierda a derecha
- **Operadores de comparación**: ==, !=, <, >, <=, >=

**Ejemplos de Condiciones**:
```python
edad >= 18          # ¿Es mayor de edad?
calificacion > 70   # ¿Aprobó?
nombre == "Juan"    # ¿Es Juan?
x != 0              # ¿No es cero?
```

## Slide 3: Estructura IF Básica
**Sintaxis**:
```python
if condicion:
    # Código si es verdadero
    instrucción 1
    instrucción 2
```

**Características**:
- `:` (dos puntos) al final de la condición
- **Indentación** es obligatoria (espacios o tabs)
- Se ejecuta solo si la condición es True
- Si es False, se salta el bloque

**Ejemplo**:
```python
edad = 25
if edad >= 18:
    print("Eres mayor de edad")
    print("Puedes votar")
```

## Slide 4: Estructura IF-ELSE
**Sintaxis**:
```python
if condicion:
    # Si es verdadero
    instrucción A
else:
    # Si es falso
    instrucción B
```

**Características**:
- Proporciona alternativa (else)
- Una rama u otra se ejecuta, nunca ambas
- Útil para decisiones binarias

**Ejemplo**:
```python
edad = 15
if edad >= 18:
    print("Puedes votar")
else:
    print("Debes esperar", 18 - edad, "años")
```

## Slide 5: Estructura IF-ELIF-ELSE (Múltiples Condiciones)
**Sintaxis**:
```python
if condicion1:
    instrucción A
elif condicion2:
    instrucción B
elif condicion3:
    instrucción C
else:
    instrucción D
```

**Características**:
- Múltiples caminos posibles
- Se evalúa de arriba a abajo
- Solo se ejecuta el primer bloque verdadero
- else es opcional

**Ejemplo (Calificaciones)**:
```python
calificacion = 85
if calificacion >= 90:
    letra = "A"
elif calificacion >= 80:
    letra = "B"
elif calificacion >= 70:
    letra = "C"
else:
    letra = "F"
print(f"Calificación: {letra}")
```

## Slide 6: Operadores Lógicos
**AND** - Ambas condiciones deben ser verdaderas:
```python
if edad >= 18 and documento == "DNI":
    print("Puedes votar")
```

**OR** - Al menos una debe ser verdadera:
```python
if temperatura < 0 or temperatura > 35:
    print("Clima extremo")
```

**NOT** - Invierte el resultado:
```python
if not aprobado:
    print("Debe recuperar el examen")
```

## Slide 7: Errores Comunes
1. **Olvidar los dos puntos**: `if x > 5` ❌ Debe ser `if x > 5:`
2. **Indentación incorrecta**: Python es sensible a espacios
3. **Usar = en lugar de ==**: `if x = 5` ❌ Asigna, no compara
4. **Comparar strings incorrectamente**: Recuerda que "10" ≠ 10
5. **Anidar demasiado**: Mantén la lógica simple

**Código incorrecto**:
```python
if edad >= 18
    print("Mayor")  # ❌ Falta : y indentación
```

**Código correcto**:
```python
if edad >= 18:
    print("Mayor")  # ✓ Incluye : e indentación
```

## Slide 8: Mejores Prácticas
- ✓ Usa nombres descriptivos para variables
- ✓ Escribe condiciones claras y legibles
- ✓ Comenta lógica compleja
- ✓ Considera todos los casos posibles
- ✓ Prueba cada rama del programa
- ✗ No hagas condiciones demasiado complejas
- ✗ No olvides casos límite (valores en límites)
- ✗ No uses f-strings incorrectamente en condiciones
