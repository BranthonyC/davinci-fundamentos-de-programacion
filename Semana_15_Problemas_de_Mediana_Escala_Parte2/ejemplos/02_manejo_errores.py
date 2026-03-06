"""
MANEJO ROBUSTO DE ERRORES
==========================
Demuestra técnicas de manejo de errores en Python:
- Try-except básico
- Try-except-else
- Try-except-finally
- Errores específicos
- Excepciones personalizadas

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar robustez en código
"""

print("=" * 70)
print("DEMOSTRACIÓN: MANEJO DE ERRORES EN PYTHON")
print("=" * 70)

# ============================================================================
# SECCIÓN 1: TRY-EXCEPT BÁSICO
# ============================================================================

print("\n--- SECCIÓN 1: Try-Except Básico ---\n")

print("Caso 1: División por cero")
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Error: No puedes dividir entre cero")
    resultado = None

print(f"Resultado: {resultado}\n")

print("Caso 2: Conversión inválida")
try:
    numero = int("abc")
except ValueError:
    print("Error: 'abc' no es un número")
    numero = 0

print(f"Número: {numero}\n")

# ============================================================================
# SECCIÓN 2: MÚLTIPLES EXCEPCIONES
# ============================================================================

print("--- SECCIÓN 2: Múltiples Excepciones ---\n")

def obtener_valor_indice(lista, indice):
    """Obtiene valor de lista con manejo de errores"""
    try:
        return lista[indice]
    except IndexError:
        print(f"Error: Índice {indice} fuera de rango")
        return None
    except TypeError:
        print("Error: El índice debe ser número")
        return None

# Pruebas
lista = [1, 2, 3]

print("Obtener índice 1:", obtener_valor_indice(lista, 1))
print("Obtener índice 10:", obtener_valor_indice(lista, 10))
print("Obtener índice 'a':", obtener_valor_indice(lista, "a"))

# ============================================================================
# SECCIÓN 3: TRY-EXCEPT-ELSE
# ============================================================================

print("\n--- SECCIÓN 3: Try-Except-Else ---\n")

def dividir_seguro(a, b):
    """Divide con manejo de error y mensaje de éxito"""
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("Error: División por cero")
    else:
        # Se ejecuta solo si NO hay error
        print(f"Éxito: {a} ÷ {b} = {resultado}")
        return resultado

# Pruebas
print("10 ÷ 2:")
dividir_seguro(10, 2)

print("\n10 ÷ 0:")
dividir_seguro(10, 0)

# ============================================================================
# SECCIÓN 4: TRY-EXCEPT-FINALLY
# ============================================================================

print("\n--- SECCIÓN 4: Try-Except-Finally ---\n")

def procesar_archivo_simulado(nombre):
    """Simula lectura de archivo con finally"""
    try:
        print(f"Abriendo archivo '{nombre}'...")
        
        if nombre == "error.txt":
            raise FileNotFoundError(f"Archivo '{nombre}' no existe")
        
        print(f"Leyendo contenido...")
        print(f"Procesando datos...")
    
    except FileNotFoundError as e:
        print(f"Error: {e}")
    
    finally:
        # Siempre se ejecuta
        print("Cerrando archivo (limpieza)\n")

# Pruebas
procesar_archivo_simulado("datos.txt")
procesar_archivo_simulado("error.txt")

# ============================================================================
# SECCIÓN 5: OBTENER INFORMACIÓN DEL ERROR
# ============================================================================

print("--- SECCIÓN 5: Información del Error ---\n")

def obtener_numero_valido(prompt):
    """Obtiene número con información detallada de error"""
    try:
        return int(input(prompt))
    except ValueError as e:
        print(f"Error: {e}")
        print(f"Tipo de error: {type(e).__name__}")
        return 0

# No ejecutar input en test, solo mostrar el concepto
print("Función obtener_numero_valido() captura ValueError\n")

# ============================================================================
# SECCIÓN 6: VALIDACIÓN CON BUCLE
# ============================================================================

print("--- SECCIÓN 6: Validación con Bucle ---\n")

def obtener_edad_valida():
    """Obtiene edad válida usando bucle y manejo de error"""
    while True:
        try:
            edad = int(input("Ingresa edad (0-150): "))
            
            if edad < 0 or edad > 150:
                print("Error: Edad debe estar entre 0 y 150")
                continue
            
            print(f"✓ Edad válida: {edad}")
            return edad
        
        except ValueError:
            print("Error: Debe ingresar un número entero")

# No ejecutar en demo, pero aquí está la lógica

# ============================================================================
# SECCIÓN 7: EXCEPCIÓN PERSONALIZADA
# ============================================================================

print("--- SECCIÓN 7: Excepciones Personalizadas ---\n")

class EdadInvalidaError(Exception):
    """Excepción personalizada para edad inválida"""
    pass

def validar_edad_personalizado(edad):
    """Valida edad y lanza excepción personalizada"""
    try:
        edad_num = int(edad)
        
        if edad_num < 0 or edad_num > 150:
            raise EdadInvalidaError(f"La edad {edad_num} está fuera de rango")
        
        return edad_num
    
    except ValueError:
        raise EdadInvalidaError(f"'{edad}' no es un número válido")

# Pruebas de excepción personalizada
print("Validar edad '25':")
try:
    resultado = validar_edad_personalizado("25")
    print(f"✓ Válido: {resultado}\n")
except EdadInvalidaError as e:
    print(f"Error personalizado: {e}\n")

print("Validar edad '200':")
try:
    resultado = validar_edad_personalizado("200")
    print(f"✓ Válido: {resultado}\n")
except EdadInvalidaError as e:
    print(f"Error personalizado: {e}\n")

print("Validar edad 'abc':")
try:
    resultado = validar_edad_personalizado("abc")
    print(f"✓ Válido: {resultado}\n")
except EdadInvalidaError as e:
    print(f"Error personalizado: {e}\n")

# ============================================================================
# SECCIÓN 8: ERRORES COMUNES Y CÓMO EVITARLOS
# ============================================================================

print("--- SECCIÓN 8: Errores Comunes ---\n")

print("Error 1: Acceder a diccionario con clave que no existe")
estudiante = {'nombre': 'Juan', 'edad': 20}

# ❌ Sin manejo
# print(estudiante['email'])  # KeyError

# ✓ Con manejo
try:
    email = estudiante['email']
except KeyError:
    print("Error: Campo 'email' no existe")
    email = "no registrado"

print(f"Email: {email}\n")

# ============================================================================
# SECCIÓN 9: BUENAS PRÁCTICAS
# ============================================================================

print("--- SECCIÓN 9: Buenas Prácticas ---\n")

# ✓ BUENO: Especificar excepción
try:
    valor = int("abc")
except ValueError:
    print("✓ Bien: Captura ValueError específico")

# ❌ MALO: Capturar todo
# try:
#     valor = int("abc")
# except:
#     print("Error")  # Demasiado genérico

# ✓ BUENO: Proporcionar contexto
try:
    valor = int("abc")
except ValueError as e:
    print(f"✓ Bien: Error '{e}' al convertir entrada")

# ✓ BUENO: Registrar y recuperar
try:
    valor = int("abc")
except ValueError:
    print("✓ Bien: Registrar error y usar valor por defecto")
    valor = 0

# ============================================================================
# SECCIÓN 10: PATRÓN DE VALIDACIÓN ROBUSTA
# ============================================================================

print("\n--- SECCIÓN 10: Patrón de Validación Robusta ---\n")

def obtener_numero(prompt, minimo=None, maximo=None):
    """
    Obtiene número del usuario con validación completa.
    
    Args:
        prompt: Mensaje para mostrar
        minimo: Valor mínimo válido (opcional)
        maximo: Valor máximo válido (opcional)
    
    Returns:
        int: Número válido
    """
    while True:
        try:
            # Obtener entrada
            entrada = input(prompt)
            
            # Convertir
            numero = int(entrada)
            
            # Validar rango
            if minimo is not None and numero < minimo:
                print(f"Error: Debe ser mayor o igual a {minimo}")
                continue
            
            if maximo is not None and numero > maximo:
                print(f"Error: Debe ser menor o igual a {maximo}")
                continue
            
            # Válido
            return numero
        
        except ValueError:
            print(f"Error: '{entrada}' no es un número válido")
        except KeyboardInterrupt:
            print("\nOperación cancelada")
            return None

# Demostración (comentado para no pedir input)
print("Función obtener_numero() implementa patrón robusto:\n")
print("- Captura ValueError para entrada inválida")
print("- Valida rango mínimo/máximo")
print("- Captura KeyboardInterrupt (Ctrl+C)")
print("- Repite hasta obtener entrada válida")

print("\n" + "=" * 70)
print("Demostración completada")
print("=" * 70)
