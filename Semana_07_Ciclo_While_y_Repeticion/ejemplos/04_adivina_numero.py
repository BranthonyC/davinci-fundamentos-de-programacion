"""
JUEGO: ADIVINA EL NÚMERO
========================
Juego interactivo donde el usuario intenta adivinar un número
secreto entre 1 y 100. El programa da pistas (muy alto/bajo)
y cuenta los intentos.

Características:
- Número aleatorio
- Pistas: demasiado alto/bajo
- Contador de intentos
- Opción de jugar de nuevo

Autor: Curso de Fundamentos de Programación
Propósito: Demostrar ciclos while en un contexto lúdico
"""

import random

print("=" * 70)
print("BIENVENIDO AL JUEGO: ADIVINA EL NÚMERO")
print("=" * 70)

# Control del programa principal
jugar_nuevamente = True

while jugar_nuevamente:
    
    # ========================================================================
    # INICIALIZACIÓN: Configurar juego
    # ========================================================================
    
    # Generar número secreto entre 1 y 100
    numero_secreto = random.randint(1, 100)
    
    # Variable de control
    adivinado = False
    intentos = 0
    
    print("\nTengo un número secreto entre 1 y 100.")
    print("¿Cuántos intentos necesitas para adivinarlo?")
    print("-" * 70)
    
    # ========================================================================
    # CICLO PRINCIPAL: Adivinar el número
    # ========================================================================
    
    while not adivinado:
        try:
            # Solicitar adivinanza del usuario
            adivinanza = int(input("\nIngresa tu adivinanza: "))
            
            # Validar rango
            if adivinanza < 1 or adivinanza > 100:
                print("Por favor, ingresa un número entre 1 y 100")
                continue
            
            # Incrementar contador de intentos
            intentos = intentos + 1
            
            # Verificar adivinanza
            if adivinanza == numero_secreto:
                # ¡Ganó!
                adivinado = True
                
                print("\n" + "=" * 70)
                print("¡¡¡ FELICITACIONES !!!")
                print("=" * 70)
                print(f"\n¡Adivinaste el número {numero_secreto}!")
                print(f"Lo hiciste en {intentos} intento(s)")
                
                # Evaluación de desempeño
                if intentos == 1:
                    print("¡Increíble! ¡Lo adivinaste a la primera!")
                elif intentos <= 5:
                    print("¡Muy bien! Excelente desempeño.")
                elif intentos <= 10:
                    print("Buen trabajo. Puedes mejorar.")
                elif intentos <= 20:
                    print("Necesitabas más pistas, pero lo lograste.")
                else:
                    print("Tardaste un poco, pero ganaste!")
                
            elif adivinanza < numero_secreto:
                # Número muy bajo
                diferencia = numero_secreto - adivinanza
                print(f"El número es MÁS ALTO (diferencia: {diferencia})")
                
                # Dar pista según diferencia
                if diferencia > 50:
                    print("Pista: Busca en la mitad superior")
                elif diferencia > 20:
                    print("Pista: Estás lejos, busca mucho más arriba")
                else:
                    print("Pista: Estás cerca, pero aún más arriba")
                
            else:
                # Número muy alto
                diferencia = adivinanza - numero_secreto
                print(f"El número es MÁS BAJO (diferencia: {diferencia})")
                
                # Dar pista según diferencia
                if diferencia > 50:
                    print("Pista: Busca en la mitad inferior")
                elif diferencia > 20:
                    print("Pista: Estás lejos, busca mucho más abajo")
                else:
                    print("Pista: Estás cerca, pero aún más abajo")
            
            # Mostrar progreso
            if not adivinado:
                print(f"Intentos realizados: {intentos}")
        
        except ValueError:
            print("Error: Debes ingresar un número entero")
    
    # ========================================================================
    # MENÚ DE JUGAR NUEVAMENTE
    # ========================================================================
    
    print("\n" + "-" * 70)
    print("¿JUGAR DE NUEVO?")
    
    respuesta_valida = False
    while not respuesta_valida:
        respuesta = input("\n¿Deseas jugar otro juego? (s/n): ").strip().lower()
        
        if respuesta == "s":
            respuesta_valida = True
            jugar_nuevamente = True
            print("\n" + "=" * 70)
        elif respuesta == "n":
            respuesta_valida = True
            jugar_nuevamente = False
        else:
            print("Por favor, ingresa 's' para sí o 'n' para no")

# ============================================================================
# CIERRE DEL PROGRAMA
# ============================================================================

print("\n" + "=" * 70)
print("¡GRACIAS POR JUGAR!")
print("=" * 70)
print("\nEspero que te haya divertido. ¡Hasta pronto!")
