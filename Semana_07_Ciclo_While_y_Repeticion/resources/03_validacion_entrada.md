# Validación de Entrada de Datos

## ¿Por Qué es Importante?

- Los usuarios cometen errores o ingresan datos inválidos
- Validación previene comportamientos inesperados
- Hace programas más robustos
- Mejora experiencia del usuario

## Tipos de Validación

### 1. Validación de Tipo

Asegurar que el usuario ingresa el tipo correcto (número, texto, etc).

```python
# Usar try-except para capturar errores
while True:
    try:
        edad = int(input("Edad: "))
        break
    except ValueError:
        print("Por favor, ingresa un número entero")
```

### 2. Validación de Rango

Asegurar que el valor está dentro de límites aceptables.

```python
edad = int(input("Edad: "))
while edad < 0 or edad > 150:
    print("Edad debe estar entre 0 y 150")
    edad = int(input("Edad: "))
```

### 3. Validación de Formato

Asegurar que el valor cumple formato específico.

```python
# Email debe contener @
email = input("Email: ")
while "@" not in email:
    print("Email debe contener @")
    email = input("Email: ")
```

### 4. Validación de Opciones

Asegurar que el usuario elige una opción válida.

```python
opcion = input("¿Continuar? (s/n): ")
while opcion.lower() not in ["s", "n"]:
    print("Por favor, ingresa 's' o 'n'")
    opcion = input("¿Continuar? (s/n): ")
```

## Patrón General de Validación

```python
# Paso 1: Obtener entrada
valor = obtener_entrada()

# Paso 2: Validar en loop while
while not es_valido(valor):
    # Paso 3: Mostrar error
    print("Valor inválido")
    # Paso 4: Solicitar nuevamente
    valor = obtener_entrada()

# Paso 5: Usar valor validado
procesar(valor)
```

## Ejemplos Prácticos

### Ejemplo 1: Edad Válida

```python
print("Ingresa tu edad")
edad = input("Edad: ")

# Validación 1: Debe ser número
while not edad.isdigit():
    print("La edad debe ser un número")
    edad = input("Edad: ")

edad = int(edad)

# Validación 2: Rango razonable
while edad < 0 or edad > 150:
    print("La edad debe estar entre 0 y 150")
    edad = int(input("Edad: "))

# Edad válida
print(f"Edad registrada: {edad}")
```

### Ejemplo 2: Seleccionar Opción

```python
print("MENÚ:")
print("1. Opción 1")
print("2. Opción 2")
print("3. Salir")

opcion = input("\nSelecciona (1-3): ")

while opcion not in ["1", "2", "3"]:
    print("Opción inválida. Por favor, selecciona 1, 2 o 3")
    opcion = input("Selecciona (1-3): ")

# Opción válida
print(f"Has seleccionado: {opcion}")
```

### Ejemplo 3: Confirmación Sí/No

```python
while True:
    respuesta = input("¿Estás seguro? (s/n): ").lower()
    
    if respuesta == "s":
        print("Confirmado")
        break
    elif respuesta == "n":
        print("Cancelado")
        break
    else:
        print("Ingresa 's' o 'n'")
```

### Ejemplo 4: Contraseña

```python
# Solicitar contraseña hasta que sea válida
while True:
    contraseña = input("Contraseña (mín. 8 caracteres): ")
    
    if len(contraseña) < 8:
        print("Contraseña muy corta")
    elif not any(c.isdigit() for c in contraseña):
        print("Debe contener al menos un número")
    elif not any(c.isalpha() for c in contraseña):
        print("Debe contener al menos una letra")
    else:
        print("Contraseña válida")
        break
```

## Mejores Prácticas

1. **Mensajes claros**: Explica qué está mal y qué esperas
2. **No atajos**: Valida todos los casos posibles
3. **Loops infinitos**: Asegúrate de que hay forma de salir
4. **Retroalimentación**: Dile al usuario que fue correcto

## Errores Comunes

### Error 1: No validar entrada
```python
# ❌ Incorrecto
edad = int(input("Edad: "))  # Si ingresa texto → error

# ✓ Correcto
while True:
    try:
        edad = int(input("Edad: "))
        break
    except ValueError:
        print("Debes ingresar un número")
```

### Error 2: Validación incompleta
```python
# ❌ Incorrecto
edad = int(input("Edad: "))
if edad >= 0:  # Solo valida positivo

# ✓ Correcto
edad = int(input("Edad: "))
while age < 0 or age > 150:  # Valida rango completo
    edad = int(input("Edad: "))
```

### Error 3: Mensaje no claro
```python
# ❌ Incorrecto
while edad < 0 or edad > 150:
    edad = int(input("Inválido: "))  # ¿Qué es inválido?

# ✓ Correcto
while edad < 0 or edad > 150:
    print("Error: edad debe estar entre 0 y 150")
    edad = int(input("Edad: "))
```

## Conclusión

Validación es una habilidad esencial. Protege tu programa y mejora la experiencia del usuario.
