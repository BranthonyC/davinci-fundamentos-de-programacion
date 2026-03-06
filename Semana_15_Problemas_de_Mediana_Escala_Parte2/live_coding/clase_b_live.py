# ================================================================
# SEMANA 15 - CLASE B: CODE REVIEW Y REFACTORING
# ================================================================
# Tema: Revisar código, identificar problemas, mejorar
# Duración: 50 minutos de live coding
# Herramienta recomendada: VSCode o Thonny
# 
# Objetivo: Mostrar que el código FUNCIONAL no es lo mismo
# que el código BUENO. Necesita refinamiento.
# ================================================================

print("="*70)
print("SEMANA 15 - CLASE B: CODE REVIEW")
print("="*70)
print("""
PROBLEMA: Tenemos código que FUNCIONA pero tiene DEFECTOS:
- Nombres confusos
- Código duplicado
- Validación insuficiente
- Sin comentarios claros

SOLUCIÓN: Code review + refactoring
""")

# ================================================================
# VERSIÓN 1: CÓDIGO CON PROBLEMAS (lo que un principiante escribe)
# ================================================================

print("\n" + "="*70)
print("VERSIÓN 1: CÓDIGO INICIAL (con problemas)")
print("="*70)

# PROBLEMA 1: Nombres muy cortos, poco claros
def calc_p(n):
    """¿Qué es calc? ¿Qué es p?"""
    if len(n) == 0:
        return 0
    return sum(n) / len(n)

# PROBLEMA 2: Duplicación de lógica
def gen_rep(e):
    """¿Qué es gen? ¿Qué es rep?"""
    print("=== ESTUDIANTE ===")
    print("Nombre: " + e["nombre"])  # Concatenación vieja
    
    # Lógica confusa
    tots = []
    for c in e["cursos"]:
        tots.append(calc_p(e["cursos"][c]))
    
    prom = sum(tots) / len(tots) if tots else 0
    
    # DUPLICACIÓN: Ya imprimió el nombre
    print("Nombre: " + e["nombre"])
    
    print("Promedio: " + str(prom))
    
    # PROBLEMA 3: Mensajes poco claros
    if prom >= 70:
        print("ESTADO: OK")
    else:
        print("ESTADO: NOT OK")

print("\nEjemplo de uso (con PROBLEMAS):")
est = {
    "nombre": "Juan",
    "cursos": {
        "Mate": [85, 90, 88],
        "Inglés": [92, 88, 90]
    }
}
gen_rep(est)

print("\n❌ PROBLEMAS IDENTIFICADOS:")
print("1. Nombres: calc_p, gen_rep, e, n, c - ¿Qué significan?")
print("2. Duplicación: 'Nombre:' impreso 2 veces")
print("3. Concatenación: usar + en lugar de f-strings")
print("4. Mensajes: 'OK' / 'NOT OK' no es claro")
print("5. Lógica: obtener promedio no está separado")

# ================================================================
# VERSIÓN 2: CÓDIGO REFACTORIZADO (mejorado)
# ================================================================

print("\n" + "="*70)
print("VERSIÓN 2: CÓDIGO REFACTORIZADO (mejorado)")
print("="*70)

# SOLUCIÓN 1: Nombres descriptivos
def calcular_promedio(notas):
    """
    Calcula el promedio aritmético de una lista de notas.
    
    Parámetro: notas (lista de números)
    Retorna: número (el promedio)
    """
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


# SOLUCIÓN 2: Separar responsabilidades
def calcular_promedio_estudiante(estudiante):
    """
    Calcula el promedio general de un estudiante.
    
    Parámetro: estudiante (diccionario)
    Retorna: número (promedio general)
    """
    if not estudiante["cursos"]:
        return 0
    
    promedios = [calcular_promedio(notas) 
                 for notas in estudiante["cursos"].values()]
    return sum(promedios) / len(promedios)


def obtener_estado(promedio):
    """
    Determina el estado académico según el promedio.
    
    Parámetro: promedio (número)
    Retorna: string ("Aprobado" o "Reprobado")
    """
    return "Aprobado" if promedio >= 70 else "Reprobado"


# SOLUCIÓN 3: Función clara sin duplicación
def mostrar_reporte_estudiante(estudiante):
    """
    Imprime un reporte completo y bien formateado del estudiante.
    
    Parámetro: estudiante (diccionario)
    """
    # Calcular una sola vez
    promedio_general = calcular_promedio_estudiante(estudiante)
    estado = obtener_estado(promedio_general)
    
    # Imprimir una sola vez, de forma clara
    print("\n" + "="*60)
    print("REPORTE DEL ESTUDIANTE")
    print("="*60)
    print(f"Nombre: {estudiante['nombre']}")  # f-string, no +
    
    print("\nDetalle por curso:")
    for curso, notas in estudiante["cursos"].items():
        promedio_curso = calcular_promedio(notas)
        print(f"  {curso}: {promedio_curso:.2f}")
    
    print(f"\nPromedio general: {promedio_general:.2f}")
    print(f"Estado: {estado}")
    print("="*60)


print("\nEjemplo de uso (REFACTORIZADO):")
mostrar_reporte_estudiante(est)

print("\n✅ MEJORAS APLICADAS:")
print("1. Nombres: calcular_promedio, mostrar_reporte_estudiante")
print("2. Sin duplicación: 'Nombre' impreso UNA sola vez")
print("3. f-strings: código más limpio y moderno")
print("4. Mensajes claros: 'Aprobado' / 'Reprobado'")
print("5. Responsabilidad única: cada función hace una cosa")

# ================================================================
# COMPARACIÓN LADO A LADO
# ================================================================

print("\n" + "="*70)
print("COMPARACIÓN: ANTES vs DESPUÉS")
print("="*70)

print("""
ASPECTO               | VERSIÓN 1 (Problemas)    | VERSIÓN 2 (Mejorada)
--------------------|---------------------------|----------------------
Nombres              | Cortos, confusos         | Descriptivos, claros
Duplicación          | "Nombre" 2 veces         | Una sola vez
Sintaxis strings     | Concatenación con +      | f-strings
Mensajes             | "OK" / "NOT OK"          | "Aprobado" / "Reprobado"
Claridad del código  | Confuso                  | Claro y legible
Documentación        | Sin docstrings           | Con docstrings
Separación lógica    | Mezclada                 | Cada función una cosa
Facilidad de cambio  | Difícil (duplicada)      | Fácil (un lugar)
Reutilización        | Imposible                | Posible (funciones pequeñas)

CONCLUSIÓN: El código refactorizado es MUCHO mejor.
""")

# ================================================================
# PATRÓN DE MEJORA
# ================================================================

print("\n" + "="*70)
print("PATRÓN DE REFACTORING")
print("="*70)

print("""
1. NOMBRES CLAROS
   ❌ calc_p, gen_rep, e, n, c
   ✓ calcular_promedio, mostrar_reporte_estudiante, estudiante
   
2. SIN DUPLICACIÓN (DRY: Don't Repeat Yourself)
   ❌ Lógica de "promedio" en 2 lugares
   ✓ Función calcular_promedio (reutilizable)
   
3. SINTAXIS MODERNA
   ❌ "Promedio: " + str(p)
   ✓ f"Promedio: {p:.2f}"
   
4. VALIDACIÓN
   ❌ Sin validación
   ✓ Chequeos de lista vacía, etc.
   
5. DOCUMENTACIÓN
   ❌ Sin comentarios
   ✓ Docstrings explicativos
   
6. RESPONSABILIDAD ÚNICA
   ❌ Una función hace todo
   ✓ Cada función hace una cosa bien
""")

