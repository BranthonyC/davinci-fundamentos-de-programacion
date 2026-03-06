# 🎯 Reto Clase B - Reflexión Final: ¿Qué Aprendí?

## ⏱️ Tiempo estimado: 30 min
## 🛠️ Herramienta recomendada: Editor de texto / Word

## 📋 Descripción
Este es un reto **reflexivo**, no técnico.

Cada estudiante escribe:
1. **3 cosas que aprendí**
2. **1 cosa que aún no entiendo bien**
3. **1 idea de proyecto para el próximo curso**

Luego, el profesor hace un **portfolio visual**: muestra programas de Semana 1, 5, 10, 15 lado a lado. Los estudiantes ven cómo CRECIERON.

Finalmente, reflexión grupal sobre el viaje del curso.

## 🎬 Guión para el Profesor (Presentación + Reflexión)

### Paso 1: Cada estudiante escribe reflexión (10 min)
"Tomen 10 minutos para escribir:
1. Tres cosas que aprendieron este curso
2. Una cosa que aún no entienden bien
3. Una idea de proyecto para el próximo curso

Pueden escribir en papel o en la computadora."

### Paso 2: Comparten voluntariamente (10 min)
"¿Alguien quiere compartir lo que escribió?"

Ejemplos que pueden surgir:
- "Aprendí que las funciones hacen el código más limpio"
- "Aún no entiendo bien las clases"
- "Quiero hacer un juego"
- "Quiero aprender a conectar una base de datos"

### Paso 3: Profesor muestra el PROGRESO (10 min)
"Ahora quiero mostrarles cómo CRECIERON en 8 semanas."

Muestra código de:
- **Semana 1**: Variables, print, input simple
- **Semana 5**: Bucles, condicionales complejos
- **Semana 10**: Funciones, refactoring
- **Semana 15**: Sistema completo, code review

```python
# SEMANA 1
nombre = input("¿Cuál es tu nombre? ")
print("Hola, " + nombre)

# SEMANA 5
nombres = []
for i in range(3):
    nombre = input(f"Nombre {i+1}: ")
    nombres.append(nombre)

for nombre in nombres:
    if len(nombre) > 5:
        print(f"{nombre} tiene más de 5 letras")

# SEMANA 10
def procesar_nombres(nombres):
    largos = [n for n in nombres if len(n) > 5]
    return largos

nombres = ["Juan", "Alexandra", "Luis"]
resultado = procesar_nombres(nombres)
print(resultado)

# SEMANA 15
class GestorNombres:
    def __init__(self):
        self.nombres = []
    
    def agregar(self, nombre):
        if self.validar(nombre):
            self.nombres.append(nombre)
    
    def validar(self, nombre):
        return len(nombre) > 0 and nombre.isalpha()
    
    def obtener_largos(self):
        return [n for n in self.nombres if len(n) > 5]
```

"¿Ven la diferencia? Comenzaron imprimiendo 'Hola'. Terminaron con una clase completa."

### Paso 4: Reflexión grupal
"¿Qué aprendieron sobre programación?"

Posibles respuestas:
- "Es más fácil de lo que pensaba"
- "Necesito practicar más"
- "Entiendo que los problemas se pueden descomponer"
- "Las funciones son poderosas"

### Paso 5: Feedback positivo
"Quiero que sepan que:
- Aprendieron DE CERO a programar
- Pueden resolver problemas reales
- El código que escriben ahora es PROFESIONAL
- Todo lo aprendido aquí se aplica a otros lenguajes
- Python es solo el comienzo"

### Paso 6: Próximos pasos
"¿Qué sigue?
- Practica en sitios como HackerRank, LeetCode
- Haz proyectos personales
- Lee código de otros
- Aprende un framework (Django, Flask)
- Aprende otra cosa (HTML, CSS, JavaScript, etc.)

Pero lo más importante: ¡sigan programando!"

## 💻 Guía para la Reflexión Escrita

```
REFLEXIÓN PERSONAL - FUNDAMENTOS DE PROGRAMACIÓN

Nombre: ___________________
Fecha: ____________________

1. TRES COSAS QUE APRENDÍ:
   
   a) _______________________________________________
   b) _______________________________________________
   c) _______________________________________________

2. UNA COSA QUE AÚN NO ENTIENDO BIEN:
   
   _______________________________________________
   
   (¿Qué la hace confusa? ¿Necesitas ayuda?)

3. UNA IDEA DE PROYECTO PARA EL PRÓXIMO CURSO:
   
   Nombre del proyecto: ___________________
   
   ¿Qué haría?: ___________________________
   
   ¿Qué necesitarías aprender?: ____________

4. REFLEXIÓN PERSONAL:
   
   ¿Cómo te sentiste a lo largo del curso?
   ¿Qué momento fue más importante?
   ¿Qué consejo te darías a ti mismo?
   
   _______________________________________________
   _______________________________________________
   _______________________________________________
```

## ✅ Solución Esperada

Cada estudiante entrega una reflexión escrita auténtica que muestre:
- Autoconciencia de lo aprendido
- Honestidad sobre áreas de mejora
- Entusiasmo por aprender más

## 🤔 Preguntas para la Clase
- ¿Cuál fue tu momento "¡aha!"?
- ¿Cuál concepto tardaste más en entender?
- ¿Cómo explica rías Python a alguien que nunca programó?
- ¿Qué fue más valioso: el lenguaje o el pensamiento algorítmico?
- ¿Seguirás programando?

## 🔥 Actividad Final: Portfolio de Código

Profesor muestra "el camino" visual:

```
SEMANA 1          SEMANA 5          SEMANA 10         SEMANA 15
Variables         Bucles            Funciones         Clases
  ↓               Condicionales       ↓               Métodos
 print()          Listas            Refactoring        ↓
input()            ↓                  ↓              Sistema
  ↓             Primeros             Modularidad      Completo
¡Hola!          Algoritmos          Legibilidad       Profesional
(5 líneas)      (30 líneas)        (100 líneas)     (500+ líneas)


EVOLUCIÓN:
- Complejidad: O(1) → O(n) → O(n²)
- Líneas de código: 5 → 30 → 100 → 500
- Conceptos: Variables → Lógica → Funciones → OOP
- Confianza: "¿Esto funciona?" → "Sé que funciona"
```

"¡Felicidades! Han completado 16 semanas de Fundamentos de Programación."

