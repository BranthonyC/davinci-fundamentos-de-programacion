# ================================================================
# SEMANA 16 - CLASE B: PORTFOLIO - PROGRESO DEL CURSO
# ================================================================
# Tema: Mostrar la evolución de código desde Semana 1 a Semana 16
# Duración: 50 minutos (presentación + reflexión)
# Herramienta recomendada: VSCode + Proyector
# 
# Objetivo: Mostrar visualmente cómo los estudiantes CRECIERON
# en 16 semanas de programación
# ================================================================

print("="*70)
print("SEMANA 16 - CLASE B: EVOLUCIÓN DEL APRENDIZAJE")
print("="*70)
print("""
Hoy mostraremos cómo EVOLUCIONARON desde Semana 1 a Semana 16.
Veremos el mismo programa escrito de 4 formas diferentes.
""")


# ================================================================
# VERSIÓN SEMANA 1: LO MÁS BÁSICO
# ================================================================

print("\n" + "="*70)
print("SEMANA 1: LO MÁS BÁSICO")
print("="*70)
print("""
CONCEPTO: Variables, input(), print()
LÍNEAS DE CÓDIGO: ~10
COMPLEJIDAD: Muy simple, sin lógica compleja
""")

def ejemplo_semana_1():
    """Código de Semana 1"""
    # Variables simples
    nombre = input("¿Cuál es tu nombre? ")
    edad = input("¿Cuántos años tienes? ")
    
    # Output
    print("Hola " + nombre)
    print("Tienes " + edad + " años")


# ================================================================
# VERSIÓN SEMANA 5: CON BUCLES Y CONDICIONALES
# ================================================================

print("\n" + "="*70)
print("SEMANA 5: BUCLES Y CONDICIONALES")
print("="*70)
print("""
CONCEPTO: for, if/else, listas
LÍNEAS DE CÓDIGO: ~25
COMPLEJIDAD: Algoritmos simples, procesamiento de datos
""")

def ejemplo_semana_5():
    """Código de Semana 5"""
    nombres = []
    
    print("Ingresa 3 nombres:")
    for i in range(3):
        nombre = input(f"Nombre {i+1}: ")
        nombres.append(nombre)
    
    print("\nNombres ingresados:")
    for nombre in nombres:
        if len(nombre) > 5:
            print(f"  {nombre} (más de 5 letras)")
        else:
            print(f"  {nombre} (5 letras o menos)")


# ================================================================
# VERSIÓN SEMANA 10: CON FUNCIONES
# ================================================================

print("\n" + "="*70)
print("SEMANA 10: FUNCIONES Y ABSTRACCIÓN")
print("="*70)
print("""
CONCEPTO: Funciones, parámetros, return
LÍNEAS DE CÓDIGO: ~40
COMPLEJIDAD: Código modular, reutilizable
""")

def ejemplo_semana_10():
    """Código de Semana 10"""
    
    def procesar_nombre(nombre):
        """Valida y procesa un nombre"""
        return len(nombre) > 5
    
    def obtener_nombres(cantidad):
        """Recolecta n nombres"""
        nombres = []
        for i in range(cantidad):
            nombre = input(f"Nombre {i+1}: ")
            nombres.append(nombre)
        return nombres
    
    def mostrar_resultado(nombres):
        """Muestra resultado"""
        print("\nResultado:")
        largos = [n for n in nombres if procesar_nombre(n)]
        print(f"Nombres largos: {largos}")
    
    # Uso
    nombres = obtener_nombres(3)
    mostrar_resultado(nombres)


# ================================================================
# VERSIÓN SEMANA 15: ORIENTADO A OBJETOS
# ================================================================

print("\n" + "="*70)
print("SEMANA 15: ORIENTACIÓN A OBJETOS")
print("="*70)
print("""
CONCEPTO: Clases, métodos, encapsulación
LÍNEAS DE CÓDIGO: ~80+
COMPLEJIDAD: Código profesional, escalable
""")

class GestorNombres:
    """Gestor profesional de nombres"""
    
    def __init__(self):
        self.nombres = []
    
    def validar(self, nombre):
        """Valida que el nombre sea válido"""
        return (len(nombre) > 0 and 
                len(nombre) <= 100 and 
                nombre.isalpha())
    
    def agregar(self, nombre):
        """Agrega un nombre validado"""
        if self.validar(nombre):
            self.nombres.append(nombre)
            return True
        return False
    
    def obtener_largos(self, umbral=5):
        """Retorna nombres más largos que el umbral"""
        return [n for n in self.nombres if len(n) > umbral]
    
    def obtener_estadisticas(self):
        """Retorna estadísticas"""
        if not self.nombres:
            return None
        
        largos = self.obtener_largos()
        return {
            "total": len(self.nombres),
            "largos": len(largos),
            "cortos": len(self.nombres) - len(largos)
        }
    
    def mostrar_reporte(self):
        """Muestra un reporte completo"""
        stats = self.obtener_estadisticas()
        if not stats:
            print("Sin datos")
            return
        
        print("\n" + "="*40)
        print("REPORTE DE NOMBRES")
        print("="*40)
        print(f"Total: {stats['total']}")
        print(f"Largos (>5): {stats['largos']}")
        print(f"Cortos (≤5): {stats['cortos']}")
        print(f"\nLista: {self.nombres}")
        print("="*40)


def ejemplo_semana_15():
    """Uso de la clase"""
    gestor = GestorNombres()
    
    nombres_entrada = ["Juan", "Alexandra", "Luis", "Mariana"]
    for nombre in nombres_entrada:
        if gestor.agregar(nombre):
            print(f"✓ {nombre} agregado")
        else:
            print(f"❌ {nombre} inválido")
    
    gestor.mostrar_reporte()


# ================================================================
# COMPARACIÓN VISUAL
# ================================================================

print("\n" + "="*70)
print("COMPARACIÓN DE EVOLUCIÓN")
print("="*70)

comparacion = """
MÉTRICA              | Semana 1  | Semana 5   | Semana 10  | Semana 15
--------------------|-----------|------------|------------|----------
Líneas de código     |    ~10    |    ~25     |    ~40     |    ~80+
Conceptos            |  Básico   |   Lógica   |  Funciones |   OOP
Complejidad          |   O(1)    |   O(n)     |   O(n)     |  O(n log n)
Reutilización        |   NO      |  Baja      |   Alta     |   Total
Testabilidad         |   NO      |  Difícil   |   Media    |   Fácil
Mantenibilidad       |   NO      |  Baja      |   Media    |   Excelente
Escalabilidad        |   NO      |   NO       |   Baja     |   Excelente

CARACTERÍSTICAS AGREGADAS POR SEMANA:

Semana 1:  Variables, print(), input()
Semana 5:  +Bucles, +Condicionales, +Listas
Semana 10: +Funciones, +Abstracción, +Modularidad
Semana 15: +Clases, +Métodos, +Encapsulación
"""

print(comparacion)


# ================================================================
# REFLEXIÓN FINAL
# ================================================================

print("\n" + "="*70)
print("REFLEXIÓN: ¿QUÉ APRENDIERON?")
print("="*70)

reflexion = """
En 16 semanas aprendieron:

1. PENSAMIENTO ALGORÍTMICO
   ✓ Descomponer problemas
   ✓ Pensar en soluciones paso a paso
   ✓ Analizar complejidad

2. CÓDIGO LIMPIO
   ✓ Nombres descriptivos
   ✓ Funciones pequeñas y enfocadas
   ✓ Sin duplicación

3. ARQUITECTURA DE SOFTWARE
   ✓ Diseño top-down y bottom-up
   ✓ Separación de responsabilidades
   ✓ Modularidad

4. PROFESIONALISMO
   ✓ Testing
   ✓ Code review
   ✓ Documentación

5. MENTALIDAD DE APRENDIZ
   ✓ Los primeros programas son "malos"
   ✓ La mejora es iterativa
   ✓ El refactoring es normal
   ✓ La práctica es fundamental

HITOS:
- Semana 1: "¡Hola Mundo!"
- Semana 5: "Puedo procesar datos"
- Semana 10: "Puedo crear funciones reutilizables"
- Semana 15: "Puedo hacer un proyecto real"
- Semana 16: "Soy programador"
"""

print(reflexion)


# ================================================================
# PRÓXIMOS PASOS
# ================================================================

print("\n" + "="*70)
print("PRÓXIMOS PASOS")
print("="*70)

proximo = """
QUÉ PUEDEN HACER AHORA:

1. PRACTICAR
   - HackerRank, LeetCode, CodeWars
   - Problemas de dificultad creciente
   - 30 minutos al día

2. PROYECTOS PERSONALES
   - Elige algo que te interese
   - Aplica lo aprendido
   - Itera y mejora

3. LEER CÓDIGO DE OTROS
   - GitHub
   - Entiende cómo hacen otros
   - Aprende nuevos patrones

4. ESPECIALIZARSE
   - Web (Django, Flask, FastAPI)
   - Datos (NumPy, Pandas, Scikit-learn)
   - Automatización (Selenium, requests)
   - Juegos (Pygame)

5. APRENDER OTROS LENGUAJES
   - JavaScript (Web)
   - Java (Sistemas)
   - Rust (Performance)
   - Go (Concurrencia)

RECUERDEN:
- El código es un ARTE y una CIENCIA
- No existe "perfecto", solo "mejor"
- El aprendizaje es de por vida
- ¡Sigan programando!

¡FELICIDADES POR COMPLETAR EL CURSO!
"""

print(proximo)

