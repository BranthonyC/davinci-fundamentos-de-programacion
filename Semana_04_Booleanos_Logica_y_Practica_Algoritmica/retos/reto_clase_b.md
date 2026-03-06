# Reto Clase B - Validador de Contraseña

## Tiempo estimado: 30 minutos
## Herramienta recomendada: Thonny, Python Tutor

## Descripción

Una contraseña segura necesita:
- Mínimo 8 caracteres (LEN)
- Contiene números (verificar cada carácter)
- Contiene letras mayúsculas (verificar)
- No contiene espacios (verificar)

Usaremos expresiones booleanas COMPLEJAS con AND, OR, NOT.

## Guión para el Profesor

1. Define las reglas de contraseña
2. Pide una contraseña al usuario
3. Verifica cada regla con booleanos
4. Combina con AND (todas deben ser verdaderas)
5. Muestra mensaje personalizado

## Código Inicio

```python
# VALIDADOR DE CONTRASEÑA

password = input("Ingresa una contraseña: ")

tiene_longitud = len(password) >= 8
tiene_numero = any(c.isdigit() for c in password)
tiene_mayuscula = any(c.isupper() for c in password)
sin_espacios = " " not in password

es_valida = tiene_longitud and tiene_numero and tiene_mayuscula and sin_espacios

print(f"¿Contraseña válida? {es_valida}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 4, Clase B
# Tema: Expresiones Booleanas Complejas

print("=" * 60)
print("VALIDADOR DE CONTRASEÑA")
print("=" * 60)

print("\nReglas para contraseña segura:")
print("  1. Mínimo 8 caracteres")
print("  2. Contiene números")
print("  3. Contiene mayúsculas")
print("  4. NO contiene espacios\n")

# Pedir contraseña
password = input("Ingresa una contraseña: ")

# === Verificar cada regla ===

# Regla 1: Longitud mínima 8
longitud = len(password)
tiene_longitud = longitud >= 8
print(f"\n1. Longitud:")
print(f"   Tiene {longitud} caracteres")
print(f"   ¿>= 8? {tiene_longitud}")

# Regla 2: Tiene números
tiene_numero = False
for caracter in password:
    if caracter.isdigit():
        tiene_numero = True
        break
print(f"\n2. Números:")
print(f"   ¿Contiene números? {tiene_numero}")

# Regla 3: Tiene mayúsculas
tiene_mayuscula = False
for caracter in password:
    if caracter.isupper():
        tiene_mayuscula = True
        break
print(f"\n3. Mayúsculas:")
print(f"   ¿Contiene mayúsculas? {tiene_mayuscula}")

# Regla 4: Sin espacios
sin_espacios = " " not in password
print(f"\n4. Espacios:")
print(f"   ¿SIN espacios? {sin_espacios}")

# === Combinación de reglas ===

es_valida = tiene_longitud and tiene_numero and tiene_mayuscula and sin_espacios

print(f"\n" + "=" * 60)
print(f"RESULTADO FINAL:")
print(f"=" * 60)

if es_valida:
    print("✓ CONTRASEÑA VÁLIDA")
    print("Tu contraseña es segura y cumple todas las reglas.")
else:
    print("✗ CONTRASEÑA INVÁLIDA")
    print("\nProblemas encontrados:")
    if not tiene_longitud:
        print(f"  - Necesita {8 - longitud} caracteres más")
    if not tiene_numero:
        print(f"  - Debe contener al menos un número")
    if not tiene_mayuscula:
        print(f"  - Debe contener al menos una mayúscula")
    if not sin_espacios:
        print(f"  - No puede contener espacios")
```

## Preguntas para la Clase

1. ¿Por qué usamos AND en lugar de OR? Porque TODAS las reglas deben cumplirse
2. ¿Qué hace `.isdigit()`? Retorna True si el carácter es un número
3. ¿Qué hace `.isupper()`? Retorna True si es mayúscula
4. ¿Cómo checamos espacios? Con `" " not in password`
5. ¿Qué pasa si usáramos OR en lugar de AND? Aceptaría contraseñas inseguras

