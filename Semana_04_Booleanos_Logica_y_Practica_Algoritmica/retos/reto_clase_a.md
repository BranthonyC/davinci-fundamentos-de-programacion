# Reto Clase A - Semáforo Lógico

## Tiempo estimado: 25 minutos
## Herramienta recomendada: Python Tutor, Thonny

## Descripción

Un semáforo tiene 3 estados: ROJO, AMARILLO, VERDE. Cada uno tiene reglas:
- ROJO: detente completamente
- AMARILLO: prepárate para detenerte
- VERDE: continúa

Vamos a usar BOOLEANOS para controlar el semáforo y aprender operadores AND, OR, NOT.

## Guión para el Profesor

1. Dibuja un semáforo en la pizarra
2. Crea variables booleanas para cada color
3. Usa AND, OR, NOT para combinar condiciones
4. Muestra tablas de verdad en acción
5. Simula el cambio de luz

## Código Inicio

```python
# SEMÁFORO LÓGICO

# Solo una luz puede estar encendida a la vez
rojo = True
amarillo = False
verde = False

print(f"Rojo: {rojo}, Amarillo: {amarillo}, Verde: {verde}")

# Operaciones lógicas
puede_avanzar = verde and not rojo
print(f"¿Puede avanzar? {puede_avanzar}")

debe_parar = rojo or amarillo
print(f"¿Debe parar? {debe_parar}")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 4, Clase A
# Tema: Booleanos y Lógica - Semáforo

print("=" * 60)
print("SEMÁFORO LÓGICO")
print("=" * 60 + "\n")

# ESTADO 1: ROJO
print("ESTADO 1: ROJO")
rojo = True
amarillo = False
verde = False

print(f"  Rojo: {rojo}, Amarillo: {amarillo}, Verde: {verde}")

puede_avanzar = verde
print(f"  ¿Puedo avanzar? {puede_avanzar}")

debe_parar = rojo or amarillo
print(f"  ¿Debo parar? {debe_parar}")

# ESTADO 2: AMARILLO
print("\nESTADO 2: AMARILLO")
rojo = False
amarillo = True
verde = False

print(f"  Rojo: {rojo}, Amarillo: {amarillo}, Verde: {verde}")

debe_prepararse = amarillo
print(f"  ¿Debo prepararme para parar? {debe_prepararse}")

# ESTADO 3: VERDE
print("\nESTADO 3: VERDE")
rojo = False
amarillo = False
verde = True

print(f"  Rojo: {rojo}, Amarillo: {amarillo}, Verde: {verde}")

puede_avanzar = verde and not rojo and not amarillo
print(f"  ¿Puedo avanzar? {puede_avanzar}")

debe_parar = rojo or amarillo
print(f"  ¿Debo parar? {debe_parar}")

# Tabla de verdad
print("\n" + "=" * 60)
print("TABLA DE VERDAD - AND")
print("=" * 60)
print("\nA AND B = ambos verdaderos")
print(f"  True AND True = {True and True}")
print(f"  True AND False = {True and False}")
print(f"  False AND True = {False and True}")
print(f"  False AND False = {False and False}")

print("\n" + "=" * 60)
print("TABLA DE VERDAD - OR")
print("=" * 60)
print("\nA OR B = al menos uno verdadero")
print(f"  True OR True = {True or True}")
print(f"  True OR False = {True or False}")
print(f"  False OR True = {False or True}")
print(f"  False OR False = {False or False}")

print("\n" + "=" * 60)
print("TABLA DE VERDAD - NOT")
print("=" * 60)
print("\nNOT A = lo opuesto")
print(f"  NOT True = {not True}")
print(f"  NOT False = {not False}")
```

## Preguntas para la Clase

1. ¿Qué significa AND? Ambas condiciones DEBEN ser verdaderas
2. ¿Qué significa OR? Al menos UNA condición DEBE ser verdadera
3. ¿Qué hace NOT? Invierte el booleano: True → False, False → True
4. ¿Cuál operador es más "restrictivo": AND u OR? AND (requiere ambas)
5. ¿Cómo combinarías: NOT rojo AND NOT amarillo? Código: `not rojo and not amarillo`

