# Clase B: Segunda Evaluación Parcial - Guía y Preparación - Semana 09

## Estructura del Examen

La Segunda Evaluación Parcial durará **2 horas** y consta de las siguientes partes:

### Parte 1: Preguntas Teóricas (20 minutos)
- 5 preguntas de múltiple opción sobre conceptos
- 2 preguntas cortas de definición
- Ejemplos: ¿Cuál es la diferencia entre int y float? ¿Qué hace break?

### Parte 2: Problemas Prácticos (100 minutos)
- 3 problemas de codificación
- Debes escribir programas completos en Python
- Cada problema evalúa integración de múltiples conceptos

### Criterios de Evaluación
1. **Corrección**: El código funciona correctamente
2. **Eficiencia**: Usa los conceptos apropiados
3. **Claridad**: Código legible y bien comentado
4. **Completitud**: Maneja casos especiales

## Problemas de Ejemplo con Soluciones

### Problema 1: Verificador de Contraseña
**Enunciado**: 
Escribe un programa que verifique si una contraseña es válida. 
Requisitos:
- Mínimo 8 caracteres
- Debe contener al menos un número
- Debe contener al menos una letra mayúscula
- Pide al usuario que intente hasta que sea válida

**Solución**:
```python
# Programa verificador de contraseña
def es_valida(contrasena):
    # Verificar longitud
    if len(contrasena) < 8:
        return False
    
    # Verificar si tiene número
    tiene_numero = False
    for char in contrasena:
        if char.isdigit():
            tiene_numero = True
            break
    
    # Verificar si tiene mayúscula
    tiene_mayuscula = False
    for char in contrasena:
        if char.isupper():
            tiene_mayuscula = True
            break
    
    # Retornar si todos los criterios se cumplen
    return len(contrasena) >= 8 and tiene_numero and tiene_mayuscula

# Programa principal
contraseña_valida = False
intentos = 0

while not contraseña_valida:
    contraseña = input("Ingresa una contraseña: ")
    intentos = intentos + 1
    
    if es_valida(contraseña):
        print("¡Contraseña válida!")
        contraseña_valida = True
    else:
        print("Contraseña inválida. Requisitos:")
        print("- Mínimo 8 caracteres")
        print("- Al menos un número")
        print("- Al menos una mayúscula")
        print(f"Intento {intentos}")

print(f"Contraseña establecida después de {intentos} intento(s).")
```

### Problema 2: Calculadora de Promedio
**Enunciado**:
Escribe un programa que calcule el promedio de calificaciones de un estudiante.
- Pide cuántas calificaciones habrá
- Pide cada calificación (entre 0 y 100)
- Calcula el promedio
- Determina letra de calificación (A=90+, B=80-89, C=70-79, D=60-69, F=<60)

**Solución**:
```python
# Calculadora de promedio
cantidad = int(input("¿Cuántas calificaciones tienes? "))

suma = 0
for i in range(cantidad):
    # Pedir calificación válida
    valida = False
    while not valida:
        calificacion = int(input(f"Calificación {i + 1}: "))
        if 0 <= calificacion <= 100:
            valida = True
            suma = suma + calificacion
        else:
            print("La calificación debe estar entre 0 y 100")

# Calcular promedio
promedio = suma / cantidad

# Determinar letra
if promedio >= 90:
    letra = "A"
elif promedio >= 80:
    letra = "B"
elif promedio >= 70:
    letra = "C"
elif promedio >= 60:
    letra = "D"
else:
    letra = "F"

print(f"\nPromedio: {promedio:.2f}")
print(f"Calificación: {letra}")
```

### Problema 3: Números Especiales
**Enunciado**:
Escribe un programa que identifique y cuente números especiales del 1 al N.
- Pide un número N (> 10)
- Cuenta cuántos números son pares
- Cuenta cuántos números son primos
- Imprime todos los números primos encontrados

**Solución**:
```python
# Programa de números especiales
n = int(input("Ingresa un número (mayor a 10): "))

while n <= 10:
    print("El número debe ser mayor a 10")
    n = int(input("Ingresa un número (mayor a 10): "))

pares = 0
primos = []

for numero in range(1, n + 1):
    # Contar pares
    if numero % 2 == 0:
        pares = pares + 1
    
    # Verificar si es primo
    es_primo = True
    if numero < 2:
        es_primo = False
    else:
        for divisor in range(2, numero):
            if numero % divisor == 0:
                es_primo = False
                break
    
    if es_primo:
        primos.append(numero)

print(f"\nResultados del 1 al {n}:")
print(f"Números pares: {pares}")
print(f"Números primos: {len(primos)}")
print(f"Primos encontrados: {primos}")
```

## Plantilla de Reflexión Post-Examen

Después de completar el examen, completa esto:

```
Nombre: _________________
Fecha: __________________

1. ¿Qué problema te resultó más fácil? ¿Por qué?
   _____________________________________

2. ¿Qué problema te resultó más difícil? ¿Por qué?
   _____________________________________

3. ¿Qué conceptos necesitas repasar?
   _____________________________________

4. ¿Cómo te sentiste en general en el examen?
   _____________________________________

5. ¿Qué harás diferente para el próximo examen?
   _____________________________________
```

## Recomendaciones Finales

1. **Duerme bien** la noche anterior
2. **Llega temprano** para calmarte
3. **Lee todo** antes de empezar
4. **Empieza con lo fácil** para ganar confianza
5. **No te apresures** - verifica tu código
6. **Pide aclaraciones** si algo no está claro

---

**¡Buena suerte en tu examen! Recuerda: este es un paso importante en tu aprendizaje.**
