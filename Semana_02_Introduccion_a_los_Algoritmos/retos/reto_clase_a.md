# Reto Clase A - El Algoritmo de la Mañana

## Tiempo estimado: 30 minutos
## Herramienta recomendada: VSCode, Excalidraw (para dibujar el algoritmo)

## Descripción

Un algoritmo es una serie de pasos ordenados para resolver un problema. Todos hacemos algoritmos sin darnos cuenta: cuando nos despertamos, seguimos un algoritmo de la mañana (levantarse, ducharse, desayunar, etc.).

En este reto, vamos a:
1. Escribir en pseudocódigo el algoritmo de NUESTRA mañana
2. Buscar ineficiencias
3. Optimizar pasos
4. Votar qué rutina es más eficiente
5. Programarla en Python

## Guión para el Profesor (Live Coding)

### Paso 1: Escribe TU algoritmo de la mañana en pseudocódigo
Dibuja en la pizarra o Excalidraw:
```
1. Despertarse
2. Salir de la cama
3. Ir al baño
4. Ducharse
5. ...
```

### Paso 2: Cuenta cuántos pasos tiene
"Mi mañana tiene 15 pasos"

### Paso 3: Identifica redundancias
"Veo que voy al baño dos veces, podría optimizar"

### Paso 4: Crea una versión mejorada
"Versión optimizada: 10 pasos"

### Paso 5: Codifica una versión simplificada en Python
Muestra cada paso como una función que imprime qué estamos haciendo

### Paso 6: Pide estudiantes que agreguen sus pasos
Crea una rutina colaborativa

## Código Inicio (escribir esto primero en vivo)

```python
# CLASE EN VIVO - Semana 2, Clase A
# Tema: Algoritmo de la Mañana (Introducción a Algoritmos)
# Herramienta: VSCode o Thonny

print("=" * 60)
print("EL ALGORITMO DE MI MAÑANA")
print("=" * 60 + "\n")

# Mi rutina matutina en pseudocódigo
# Paso 1: Levantarme
print("PASO 1: Abro los ojos")
print("PASO 1.1: Me siento en la cama")
print("PASO 1.2: Pongo los pies en el piso")

# Paso 2: Asearme
print("\nPASO 2: Voy al baño")
print("PASO 2.1: Me cepillo los dientes")
print("PASO 2.2: Me ducho")

# Paso 3: Desayunar
print("\nPASO 3: Voy a la cocina")
print("PASO 3.1: Preparo café")
print("PASO 3.2: Preparo tostadas")

# Contar pasos
pasos_totales = 7
tiempo_minutos = 45

print(f"\nTiempo total: {tiempo_minutos} minutos para {pasos_totales} pasos")
print(f"Promedio por paso: {tiempo_minutos / pasos_totales:.1f} minutos")
```

## Solución Esperada

```python
# CLASE EN VIVO - Semana 2, Clase A
# Tema: Algoritmo de la Mañana (Introducción a Algoritmos)
# Herramienta: VSCode o Thonny

print("=" * 60)
print("EL ALGORITMO DE MI MAÑANA")
print("=" * 60 + "\n")

# Mi rutina matutina detallada
print("VERSIÓN INICIAL (Ineficiente):")
print("1. Despertarme")
print("2. Salir de la cama")
print("3. Ir al baño")
print("4. Cepillarme dientes")
print("5. Ducharme")
print("6. Secarse")
print("7. Ir a la habitación")
print("8. Buscar ropa")
print("9. Ponerse ropa")
print("10. Ir a la cocina")
print("11. Preparar café")
print("12. Esperar a que se prepare")
print("13. Preparar tostadas")
print("14. Esperar a que se calienten")
print("15. Desayunar")

pasos_iniciales = 15
tiempo_inicial = 60  # minutos

print(f"\nPasos: {pasos_iniciales}")
print(f"Tiempo: {tiempo_inicial} minutos")

# Ahora vamos a optimizar
print("\n" + "=" * 60)
print("VERSIÓN OPTIMIZADA (Eficiente):")
print("=" * 60 + "\n")

# Optimizaciones
print("Cambios:")
print("- Poner café mientras nos duchamos (paralelismo)")
print("- Poner tostadas mientras nos visten (paralelismo)")
print("- Eliminar búsqueda de ropa (preparar la noche anterior)")

optimizaciones = [
    "Poner café mientras ducha",
    "Poner tostadas mientras viste",
    "Ropa preparada noche anterior"
]

print("\nAlgoritmo optimizado:")
paso = 1
print(f"{paso}. Despertarme")
paso += 1
print(f"{paso}. Salir de la cama")
paso += 1
print(f"{paso}. Poner café (mientras me ducho)")
paso += 1
print(f"{paso}. Ir al baño")
paso += 1
print(f"{paso}. Ducharme")
paso += 1
print(f"{paso}. Secarse y ponerse ropa (preparada)")
paso += 1
print(f"{paso}. Poner tostadas")
paso += 1
print(f"{paso}. Desayunar")

pasos_optimizados = paso - 1
tiempo_optimizado = 35  # minutos

print(f"\nPasos: {pasos_optimizados}")
print(f"Tiempo: {tiempo_optimizado} minutos")

# Comparación
print("\n" + "=" * 60)
print("COMPARACIÓN")
print("=" * 60)
print(f"\nPasos reducidos: {pasos_iniciales} -> {pasos_optimizados} ({pasos_iniciales - pasos_optimizados} pasos menos)")
print(f"Tiempo reducido: {tiempo_inicial} -> {tiempo_optimizado} ({tiempo_inicial - tiempo_optimizado} minutos menos)")
print(f"Eficiencia mejorada: {((tiempo_inicial - tiempo_optimizado) / tiempo_inicial) * 100:.1f}%")

# Ahora preguntamos a los estudiantes
print("\n" + "=" * 60)
print("¿CUÁL ES TU RUTINA MATUTINA?")
print("=" * 60 + "\n")

tu_tiempo_minutos = int(input("¿Cuántos minutos te toma? "))
tu_pasos = int(input("¿Cuántos pasos principales tienes? "))

print(f"\nTu rutina: {tu_pasos} pasos en {tu_tiempo_minutos} minutos")
print(f"Promedio por paso: {tu_tiempo_minutos / tu_pasos:.1f} minutos")

# Comparar
if tu_tiempo_minutos < tiempo_optimizado:
    print(f"¡Eres más rápido que el profesor en {tiempo_optimizado - tu_tiempo_minutos} minutos!")
elif tu_tiempo_minutos > tiempo_inicial:
    print(f"Podrías optimizar {tu_tiempo_minutos - tiempo_inicial} minutos")
else:
    print("Tu rutina es bastante eficiente")
```

## Preguntas para la Clase

1. **¿Qué significa que un algoritmo sea "eficiente"?**
   - Respuesta esperada: Que use menos pasos o menos tiempo para lograr el mismo resultado.

2. **¿Cuál es la diferencia entre los pasos 1 a 5 de mi algoritmo y los pasos 1 a 8 del tuyo?**
   - Respuesta esperada: Que tenemos diferentes formas de hacer las mismas cosas. Ambas son válidas, pero una puede ser más rápida.

3. **¿Dónde encontraste la mayor pérdida de tiempo en TU rutina?**
   - Dejar que piensen: buscar ropa, esperar café, distracciones

4. **¿Podrías paralelizar (hacer simultáneamente) algún paso de tu rutina?**
   - Respuesta esperada: Sí, muchas tareas pueden hacerse en paralelo si se planifican bien.

5. **¿Cuál sería el algoritmo de la mañana más RÁPIDO posible? ¿Sacrificarías algo?**
   - Dejar que discutan: menos higiene, menos desayuno, etc.

## Variación Avanzada (si hay tiempo)

```python
# Implementar un sistema de prioridades

rutinas = {
    "Profesor Carlos": {
        "pasos": 8,
        "tiempo": 35,
        "optimizaciones": ["Paralelismo", "Preparación previa"]
    },
    "Estudiante 1": {
        "pasos": 12,
        "tiempo": 50,
        "optimizaciones": []
    },
    "Estudiante 2": {
        "pasos": 6,
        "tiempo": 25,
        "optimizaciones": ["Muchas", "Demasiadas"]
    }
}

print("RANKING DE EFICIENCIA:")
print("-" * 60)

# Ordenar por tiempo
rutinas_ordenadas = sorted(rutinas.items(), key=lambda x: x[1]["tiempo"])

posicion = 1
for nombre, datos in rutinas_ordenadas:
    print(f"{posicion}. {nombre}: {datos['tiempo']} minutos ({datos['pasos']} pasos)")
    print(f"   Optimizaciones: {', '.join(datos['optimizaciones']) if datos['optimizaciones'] else 'Ninguna'}")
    posicion += 1
```

