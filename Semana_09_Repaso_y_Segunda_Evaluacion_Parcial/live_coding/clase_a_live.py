# ================================================================
# SEMANA 09 - CLASE A: DESAFÍO RELÁMPAGO x5 (Repaso Intensivo)
# ================================================================
# Tema: Revisión de todos los conceptos de Semanas 1-8
# Duración: 50 minutos de live coding
# Herramienta recomendada: Python Tutor o Thonny
# 
# Estrategia: El profesor ESCRIBE cada desafío en vivo. Los estudiantes
# ADIVINAN el output. Luego se ejecuta. Aprendes del contraste entre
# lo que esperaban y lo que pasó realmente.
# ================================================================

# === DESAFÍO 1: OPERADORES ARITMÉTICOS ===
# Objetivo: Repasar // (división entera) y % (módulo)
# Los estudiantes predicen la salida ANTES de ejecutar

# Escribe esto en vivo:
x = 10
y = 3
print(x // y)  # ¿Qué imprime? (respuesta: 3)
print(x % y)   # ¿Qué imprime? (respuesta: 1)

# Explicación: 10 dividido 3 = 3 con residuo 1
# // da el cociente (parte entera)
# % da el residuo (lo que sobra)

# OUTPUT ESPERADO:
# 3
# 1


# === DESAFÍO 2: MULTIPLICACIÓN DE STRINGS ===
# Objetivo: Entender que * entre string y número REPITE el string
# ¿Qué pasa cuando multiplicas un string?

# Escribe esto en vivo:
nombre = "Python"
numero = 5
print(nombre * numero)  # ¿Qué imprime?

# Explicación: No es multiplicación matemática
# "Python" * 5 = "Python" + "Python" + "Python" + "Python" + "Python"

# OUTPUT ESPERADO:
# PythonPythonPythonPythonPython


# === DESAFÍO 3: BUCLE for CON RANGE ===
# Objetivo: Repasar range(inicio, fin) y la iteración
# ¿Cuántas líneas imprime? ¿Cuáles números?

# Escribe esto en vivo:
for i in range(1, 4):  # ¿Qué números toma i?
    print(i * 2)       # ¿Qué imprime cada vez?

# Explicación: range(1, 4) = [1, 2, 3]
# Cuando i=1: imprime 1*2=2
# Cuando i=2: imprime 2*2=4
# Cuando i=3: imprime 3*2=6

# OUTPUT ESPERADO:
# 2
# 4
# 6


# === DESAFÍO 4: CONDICIONALES CON elif ===
# Objetivo: Repasar if-elif-else y cómo elige Python la rama correcta
# ¿Cuál rama se ejecuta?

# Escribe esto en vivo:
temperatura = 15
if temperatura < 10:
    print("Muy frío")
elif temperatura < 20:
    print("Frío")
else:
    print("Normal")

# Explicación: temperatura=15
# ¿15 < 10? No → sigue al elif
# ¿15 < 20? Sí → ejecuta "Frío" y se detiene (no chequea else)

# OUTPUT ESPERADO:
# Frío


# === DESAFÍO 5: BUCLE CON ACUMULADOR ===
# Objetivo: Repasar += y cómo un bucle acumula valores
# ¿Cuál es el resultado final?

# Escribe esto en vivo:
suma = 0
for numero in range(1, 4):  # numero toma valores 1, 2, 3
    suma += numero          # suma = suma + numero
print(suma)

# Explicación paso a paso:
# Inicio: suma = 0
# Iteración 1: numero=1, suma = 0+1 = 1
# Iteración 2: numero=2, suma = 1+2 = 3
# Iteración 3: numero=3, suma = 3+3 = 6
# Imprime: 6

# OUTPUT ESPERADO:
# 6

