# 🎯 Reto Clase B - Top-Down vs Bottom-Up: ¡Batalla!

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: VSCode / Python Tutor

## 📋 Descripción
Este es el reto más divertido de la semana: **comparación en vivo**.

El profesor propone un MISMO problema. La clase se divide en 2 grupos:
- **Grupo A**: Usa top-down (como en Semana 12)
- **Grupo B**: Usa bottom-up (como en Clase A de esta semana)

El profesor (o ayudantes) codifican ambos enfoques EN VIVO en paralelo, en dos pantallas o alternando. Al final, comparan:
- ¿Cuál fue más rápido?
- ¿Cuál código es más legible?
- ¿Cuál es más fácil de cambiar?
- ¿Cuál es más reutilizable?

Los estudiantes ven visceralmente las VENTAJAS y DESVENTAJAS de cada enfoque. Es una lección práctica sobre arquitectura de software.

## 🎬 Guión para el Profesor (Live Coding)

### Paso 1: Plantea el problema
"Ambos grupos resolverán LO MISMO: 'Crear un sistema de validación y registro de usuarios'. Grupo A: top-down. Grupo B: bottom-up. ¡Veamos quién llega primero!"

### Paso 2: Grupo A - TOP-DOWN
Escribir primero el esqueleto:

```python
def main():
    """Orquesta todo"""
    pass

def registrar_usuario():
    """Obtiene datos del usuario"""
    pass

def validar_usuario(usuario):
    """Valida los datos"""
    pass

def guardar_usuario(usuario):
    """Guarda el usuario"""
    pass
```

"Empezamos diciendo QUÉ hace, sin detalles."

### Paso 3: Grupo B - BOTTOM-UP
Escribir las funciones pequeñas primero:

```python
def es_email_valido(email):
    """Valida que email tenga @"""
    return "@" in email

def es_contrasena_fuerte(pwd):
    """Valida que contraseña tenga 8+ caracteres"""
    return len(pwd) >= 8

def es_nombre_valido(nombre):
    """Valida que nombre no esté vacío"""
    return len(nombre.strip()) > 0
```

"Empezamos con herramientas pequeñas."

### Paso 4: Grupo A - IMPLEMENTAR TOP-DOWN
Llena los stubs:

```python
def obtener_datos_usuario():
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    return {"email": email, "pwd": pwd, "nombre": nombre}

def validar_usuario(usuario):
    if "@" not in usuario["email"]:
        return False
    if len(usuario["pwd"]) < 8:
        return False
    if not usuario["nombre"].strip():
        return False
    return True

def mostrar_resultado(valido):
    if valido:
        print("Registro exitoso")
    else:
        print("Datos inválidos")

def main():
    usuario = obtener_datos_usuario()
    valido = validar_usuario(usuario)
    mostrar_resultado(valido)
```

"Implementamos desde lo general a lo específico."

### Paso 5: Grupo B - COMBINAR BOTTOM-UP
Ahora combina las herramientas:

```python
def registrar_usuario():
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    
    # Usar validadores
    if es_email_valido(email) and es_contrasena_fuerte(pwd) and es_nombre_valido(nombre):
        print("Registro exitoso")
        return True
    else:
        print("Datos inválidos")
        return False

def main():
    registrar_usuario()
```

"Combinamos las herramientas pequeñas."

### Paso 6: COMPARACIÓN EN VIVO
Ejecutamos ambos y analizamos:

**Top-Down (Grupo A)**:
```
VENTAJAS:
+ Planificación clara
+ Cada función tiene un propósito obvio
+ Fácil de entender el flujo general

DESVENTAJAS:
- Funciones validadoras están mezcladas con lógica
- Difícil reutilizar validadores en otro programa
```

**Bottom-Up (Grupo B)**:
```
VENTAJAS:
+ Validadores son funciones independientes
+ Fácil reutilizar en otros programas
+ Funciones pequeñas son más fáciles de testear

DESVENTAJAS:
- Necesitas "imaginar" qué herramientas necesitarás
- Si te falta una herramienta, tienes que agregarla después
```

### Paso 7: Versión HÍBRIDA
"La realidad es que los buenos programadores mezclan ambos."

```python
# Herramientas (bottom-up)
def es_email_valido(email):
    return "@" in email

def es_contrasena_fuerte(pwd):
    return len(pwd) >= 8

def es_nombre_valido(nombre):
    return len(nombre.strip()) > 0

# Funciones mayores (top-down)
def obtener_datos_usuario():
    return {
        "email": input("Email: "),
        "pwd": input("Contraseña: "),
        "nombre": input("Nombre: ")
    }

def validar_usuario(usuario):
    return (es_email_valido(usuario["email"]) and
            es_contrasena_fuerte(usuario["pwd"]) and
            es_nombre_valido(usuario["nombre"]))

def main():
    usuario = obtener_datos_usuario()
    if validar_usuario(usuario):
        print("Registro exitoso")
    else:
        print("Datos inválidos")
```

"¡Lo mejor de ambos mundos!"

### Paso 8: Reflexión final
"¿Cuándo usar cada uno?
- TOP-DOWN: cuando tienes clara la estructura general
- BOTTOM-UP: cuando sabes qué herramientas necesitarás
- HÍBRIDO: cuando combinas ambos (lo más común)"

## 💻 Código Inicio (escribir en vivo)

```python
# ======================== ENFOQUE TOP-DOWN ========================

def obtener_datos_usuario():
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    return {"email": email, "pwd": pwd, "nombre": nombre}

def validar_usuario(usuario):
    # Validaciones directas en la función
    if "@" not in usuario["email"]:
        print("Email inválido")
        return False
    if len(usuario["pwd"]) < 8:
        print("Contraseña muy corta")
        return False
    if not usuario["nombre"].strip():
        print("Nombre inválido")
        return False
    return True

def registrar_usuario_topdown():
    usuario = obtener_datos_usuario()
    if validar_usuario(usuario):
        print("✓ Registro exitoso")
        return True
    else:
        print("✗ Registro fallido")
        return False


# ======================== ENFOQUE BOTTOM-UP ========================

def es_email_valido(email):
    """Valida email"""
    return "@" in email

def es_contrasena_fuerte(pwd):
    """Valida contraseña"""
    return len(pwd) >= 8

def es_nombre_valido(nombre):
    """Valida nombre"""
    return len(nombre.strip()) > 0

def registrar_usuario_bottomup():
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    
    # Usar herramientas validadoras
    if es_email_valido(email) and es_contrasena_fuerte(pwd) and es_nombre_valido(nombre):
        print("✓ Registro exitoso")
        return True
    else:
        print("✗ Registro fallido")
        return False


# ======================== ENFOQUE HÍBRIDO ========================

def validar_email(email):
    """Herramienta pequeña (bottom-up)"""
    return "@" in email

def validar_contrasena(pwd):
    """Herramienta pequeña (bottom-up)"""
    return len(pwd) >= 8

def validar_nombre(nombre):
    """Herramienta pequeña (bottom-up)"""
    return len(nombre.strip()) > 0

def obtener_y_validar_datos():
    """Función mayor que usa herramientas (top-down)"""
    email = input("Email: ")
    pwd = input("Contraseña: ")
    nombre = input("Nombre: ")
    
    # Validar usando herramientas
    errores = []
    if not validar_email(email):
        errores.append("Email inválido")
    if not validar_contrasena(pwd):
        errores.append("Contraseña muy corta (mín 8 caracteres)")
    if not validar_nombre(nombre):
        errores.append("Nombre inválido")
    
    if errores:
        for error in errores:
            print(f"✗ {error}")
        return None
    
    return {"email": email, "pwd": pwd, "nombre": nombre}

def registrar_usuario_hibrido():
    usuario = obtener_y_validar_datos()
    if usuario:
        print("✓ Registro exitoso")
        return True
    else:
        return False


# ======================== COMPARACIÓN ========================
# Descomentar para probar cada enfoque:

# print("\n=== TOP-DOWN ===")
# registrar_usuario_topdown()

# print("\n=== BOTTOM-UP ===")
# registrar_usuario_bottomup()

print("\n=== HÍBRIDO ===")
registrar_usuario_hibrido()
```

## ✅ Solución Esperada

Cuando se ejecuta el código híbrido con datos válidos:
```
Email: juan@example.com
Contraseña: miPassword123
Nombre: Juan Perez
✓ Registro exitoso
```

Cuando se ejecuta con datos inválidos:
```
Email: juan
Contraseña: 123
Nombre: 
✗ Email inválido
✗ Contraseña muy corta (mín 8 caracteres)
✗ Nombre inválido
```

## 🤔 Preguntas para la Clase
- ¿Cuál enfoque es más fácil de entender a primera vista?
- ¿Cuál es más fácil de cambiar (ej: cambiar la longitud mínima de contraseña)?
- ¿Podrían usar es_email_valido() en otro programa si fuera top-down?
- ¿Qué enfoque elegiría para un proyecto pequeño? ¿Y para uno grande?
- ¿Es posible mezclar ambos enfoques?

## 🔥 Variación Avanzada (si hay tiempo)

Agreguen persistencia (guardar en archivo):
```python
def guardar_usuario(usuario):
    """Guarda usuario en archivo (bottom-up tool)"""
    with open("usuarios.txt", "a") as f:
        f.write(f"{usuario['email']},{usuario['nombre']}\n")

def registrar_usuario_con_persistencia():
    usuario = obtener_y_validar_datos()
    if usuario:
        guardar_usuario(usuario)
        print("✓ Usuario guardado")
        return True
    return False
```

¿Ven cómo agregar features es simple con funciones pequeñas?

