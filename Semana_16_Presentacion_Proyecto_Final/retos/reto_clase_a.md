# 🎯 Reto Clase A - El Ensayo General

## ⏱️ Tiempo estimado: 25 min
## 🛠️ Herramienta recomendada: VSCode / Presentador

## 📋 Descripción
Esta es la semana final del curso. Los estudiantes presentarán sus proyectos finales ante la clase.

Este reto es un **ensayo general**: cada estudiante practica su presentación en 5 minutos máximo.

El profesor muestra un **ejemplo completo** de proyecto final en vivo. Muestra:
1. El programa funcionando
2. El código (explicando los puntos clave)
3. Responde preguntas
4. Reflexión sobre lo aprendido

Luego, los estudiantes practican. Reciben feedback inmediato.

## 🎬 Guión para el Profesor (Live Coding + Presentación)

### Paso 1: Introduce el formato
"Hoy es el ensayo general de presentaciones. Cada uno tiene 5 minutos para:
1. Mostrar el programa FUNCIONANDO
2. Explicar el CÓDIGO (puntos clave, no línea por línea)
3. Responder preguntas
4. Reflexionar sobre lo aprendido"

### Paso 2: Ejemplo: El profesor presenta un proyecto
```python
# PROYECTO EJEMPLO: Sistema de Tienda Online

# Mostrar el programa funcionando:
# - Usuario ve menú
# - Agrega productos al carrito
# - Calcula total
# - Genera factura

# Código clave:
class Carrito:
    def __init__(self):
        self.productos = []
    
    def agregar_producto(self, producto, cantidad):
        self.productos.append({"nombre": producto, "cantidad": cantidad})
    
    def calcular_total(self, precios):
        total = 0
        for item in self.productos:
            total += precios[item["nombre"]] * item["cantidad"]
        return total

# Explicar:
# "Usé una clase porque los datos (productos) y las acciones (agregar, calcular) 
#  están relacionadas. Esto es programación orientada a objetos."
```

### Paso 3: Mostrar puntos clave
"Lo más importante en mi proyecto es la SEPARACIÓN DE RESPONSABILIDADES:
- Una función obtiene datos del usuario
- Una función calcula
- Una función muestra el resultado

¿Ven cómo cada parte es independiente?"

### Paso 4: Responder preguntas
"¿Preguntas? Pueden preguntar lo que quieran."

Posibles preguntas:
- "¿Cuánto tiempo te tomó?"
- "¿Qué fue lo más difícil?"
- "¿Cómo testeaste?"
- "¿Podrías agregarle más features?"

### Paso 5: Reflexión personal
"En el camino aprendí que:
1. Planificar ANTES de codificar ahorra tiempo
2. Las funciones pequeñas son más fáciles de entender
3. El testing es importante
4. El código se puede mejorar siempre"

### Paso 6: Ahora los estudiantes practican
"Ustedes tienen 5 minutos cada uno. Practiquemos. Yo daré feedback."

Feedback para cada estudiante:
- "¿Qué fue lo más interesante?"
- "¿Qué fue lo más desafiante?"
- "¿Cómo lo resolv iste?"
- "¿Qué habrías hecho diferente?"

### Paso 7: Reflexión grupal
"Vieron 20 proyectos diferentes. 20 formas distintas de resolver problemas. Eso es programación. No hay una sola respuesta. Hay trade-offs."

## 💻 Código Ejemplo (Proyecto Final Modelo)

```python
# ================================================================
# PROYECTO FINAL EJEMPLO: GESTOR DE TAREAS PERSONAL
# ================================================================

class GestorTareas:
    """Gestiona una lista de tareas con prioridad y estado"""
    
    def __init__(self):
        self.tareas = []
    
    def agregar_tarea(self, titulo, prioridad=1):
        """Agrega una tarea nueva"""
        tarea = {
            "titulo": titulo,
            "prioridad": prioridad,
            "completada": False
        }
        self.tareas.append(tarea)
        print(f"✓ Tarea agregada: {titulo}")
    
    def marcar_completada(self, indice):
        """Marca una tarea como completada"""
        if 0 <= indice < len(self.tareas):
            self.tareas[indice]["completada"] = True
            print(f"✓ Tarea completada: {self.tareas[indice]['titulo']}")
    
    def listar_tareas(self):
        """Muestra todas las tareas"""
        if not self.tareas:
            print("No hay tareas")
            return
        
        print("\n=== MIS TAREAS ===")
        for i, tarea in enumerate(self.tareas):
            estado = "✓" if tarea["completada"] else "○"
            print(f"{i}. [{estado}] {tarea['titulo']} (Prioridad: {tarea['prioridad']})")
    
    def obtener_estadisticas(self):
        """Retorna estadísticas de las tareas"""
        total = len(self.tareas)
        completadas = sum(1 for t in self.tareas if t["completada"])
        pendientes = total - completadas
        
        return {
            "total": total,
            "completadas": completadas,
            "pendientes": pendientes,
            "porcentaje": (completadas / total * 100) if total > 0 else 0
        }


def main():
    """Programa principal"""
    gestor = GestorTareas()
    
    while True:
        print("\n1. Agregar tarea")
        print("2. Ver tareas")
        print("3. Marcar completada")
        print("4. Ver estadísticas")
        print("5. Salir")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            titulo = input("Título: ")
            gestor.agregar_tarea(titulo)
        
        elif opcion == "2":
            gestor.listar_tareas()
        
        elif opcion == "3":
            gestor.listar_tareas()
            indice = int(input("Índice de tarea a completar: "))
            gestor.marcar_completada(indice)
        
        elif opcion == "4":
            stats = gestor.obtener_estadisticas()
            print(f"Total: {stats['total']}")
            print(f"Completadas: {stats['completadas']}")
            print(f"Pendientes: {stats['pendientes']}")
            print(f"Progreso: {stats['porcentaje']:.1f}%")
        
        elif opcion == "5":
            print("¡Adiós!")
            break


if __name__ == "__main__":
    main()
```

## ✅ Solución Esperada

Cada estudiante entrega:
1. El programa funcionando (en vivo)
2. El código (en VSCode o Thonny)
3. Respuestas a preguntas
4. Reflexión personal

## 🤔 Preguntas para la Clase
- ¿Cuánto tiempo les tomó hacer el proyecto?
- ¿Cuál fue lo más difícil?
- ¿Qué funciones usaron?
- ¿Cómo testearon su código?
- ¿Qué hubieran hecho diferente?

## 🔥 Variación Avanzada (si hay tiempo)

Los estudiantes pueden extender sus proyectos:
- Guardar datos en archivo
- Interfaz gráfica (tkinter)
- Conexión a base de datos
- API REST

