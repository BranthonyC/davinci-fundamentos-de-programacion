# ====================================================================
# CLASE EN VIVO - Semana 4, Clase A
# Tema: Booleanos y Lógica
# Duración: 50 minutos
# ====================================================================

print("=" * 70)
print("BOOLEANOS Y OPERADORES LÓGICOS")
print("=" * 70 + "\n")

print("Booleano = Variable que es VERDADERA o FALSA")
print("Operadores: AND (y), OR (o), NOT (no)\n")

# === PASO 1: Variables Booleanas Simples ===

print("PASO 1: Variables Booleanas")
print("-" * 70)

lluvia = True
tengo_paraguas = False
puedo_salir = False

print(f"lluvia = {lluvia}")
print(f"tengo_paraguas = {tengo_paraguas}")
print(f"puedo_salir = {puedo_salir}")

# === PASO 2: Operador AND (Y) ===

print("\n\nPASO 2: AND - Ambos deben ser verdaderos")
print("-" * 70)

print("\nEjemplo: ¿Puedo salir si llueve Y tengo paraguas?")
puedo_salir_lluvia = lluvia and tengo_paraguas
print(f"  lluvia ({lluvia}) AND tengo_paraguas ({tengo_paraguas}) = {puedo_salir_lluvia}")

print("\nLa lluvia es falsa y tengo paraguas es falso:")
print(f"  {True} AND {False} = {True and False}")
print(f"  {False} AND {False} = {False and False}")

# === PASO 3: Operador OR (O) ===

print("\n\nPASO 3: OR - Al menos uno debe ser verdadero")
print("-" * 70)

print("\nEjemplo: ¿Puedo divertirme si juego fútbol O voy al cine?")
juego_futbol = True
voy_al_cine = False
me_divierto = juego_futbol or voy_al_cine
print(f"  juego_futbol ({juego_futbol}) OR voy_al_cine ({voy_al_cine}) = {me_divierto}")

print("\nTodas las combinaciones:")
print(f"  True OR True = {True or True}")
print(f"  True OR False = {True or False}")
print(f"  False OR True = {False or True}")
print(f"  False OR False = {False or False}")

# === PASO 4: Operador NOT (NO) ===

print("\n\nPASO 4: NOT - Invierte el valor")
print("-" * 70)

print("\nEjemplo: Si NO llueve, puedo salir sin paraguas")
print(f"  lluvia = {lluvia}")
print(f"  NOT lluvia = {not lluvia}")

print("\nOtro ejemplo:")
no_lluvia = not lluvia
print(f"  no_lluvia = not {lluvia} = {no_lluvia}")

# === PASO 5: Comparaciones retornan booleanos ===

print("\n\nPASO 5: Comparaciones")
print("-" * 70)

edad = 18
es_adulto = edad >= 18
print(f"\n¿20 >= 18? {es_adulto}")

nota = 75
aprobado = nota >= 60
print(f"¿75 >= 60? {aprobado}")

nombre = "Juan"
es_juan = nombre == "Juan"
print(f"¿'{nombre}' == 'Juan'? {es_juan}")

# === PASO 6: Combinaciones complejas ===

print("\n\nPASO 6: Expresiones Complejas")
print("-" * 70)

edad = 18
tiene_licencia = True
tiene_auto = False

puede_conducir = tiene_licencia and (edad >= 18)
print(f"\n¿Puede conducir si tiene licencia Y >= 18?")
print(f"  {tiene_licencia} AND ({edad} >= 18) = {puede_conducir}")

tiene_transporte = tiene_auto or edad >= 16
print(f"\n¿Tiene transporte si tiene auto O tiene >= 16?")
print(f"  {tiene_auto} OR ({edad} >= 16) = {tiene_transporte}")

# === PASO 7: Usuario ingresa booleanos ===

print("\n\nPASO 7: Entrada del Usuario")
print("-" * 70 + "\n")

respuesta = input("¿Llueve ahora? (si/no): ")
lluvia_ahora = respuesta.lower() == "si"

paraguas_texto = input("¿Tienes paraguas? (si/no): ")
tiene_paraguas_ahora = paraguas_texto.lower() == "si"

puedo_salir_mojado = not lluvia_ahora or tiene_paraguas_ahora
print(f"\n¿Puedo salir? (Llueve: {lluvia_ahora}, Paraguas: {tiene_paraguas_ahora})")
print(f"  {not lluvia_ahora} OR {tiene_paraguas_ahora} = {puedo_salir_mojado}")

