# ================================================================
# SEMANA 16 - CLASE A: EJEMPLO DE PROYECTO FINAL
# ================================================================
# Tema: Demostración de un proyecto completo y presentación
# Duración: 50 minutos (coding + presentación)
# Herramienta recomendada: VSCode + Presentador
# 
# Objetivo: Mostrar un proyecto real, bien estructurado,
# que sirva como modelo para los estudiantes
# ================================================================

# ================================================================
# PROYECTO EJEMPLO: GESTOR DE TAREAS PERSONAL
# ================================================================

# DESCRIPCIÓN:
# Un programa que permite gestionar una lista de tareas
# - Agregar tareas con prioridad
# - Marcar como completadas
# - Ver progreso
# - Listar tareas pendientes

print("="*70)
print("PROYECTO FINAL EJEMPLO: GESTOR DE TAREAS")
print("="*70)
print("""
Este proyecto demuestra:
1. Uso de clases (OOP)
2. Métodos y atributos
3. Validación de entrada
4. Manejo de datos
5. Interfaz de usuario
6. Testing
""")


# === CLASE PRINCIPAL ===

class GestorTareas:
    """
    Gestiona una lista personal de tareas.
    
    Permite agregar, completar, y ver tareas con prioridad.
    """
    
    def __init__(self):
        """Inicializa el gestor con lista vacía"""
        self.tareas = []
    
    def agregar_tarea(self, titulo, prioridad=1):
        """
        Agrega una nueva tarea a la lista.
        
        Parámetros:
        - titulo: string con el nombre de la tarea
        - prioridad: 1 (baja), 2 (media), 3 (alta)
        """
        if not self.validar_titulo(titulo):
            print("❌ Título inválido")
            return False
        
        tarea = {
            "titulo": titulo,
            "prioridad": prioridad,
            "completada": False
        }
        self.tareas.append(tarea)
        print(f"✓ Tarea agregada: {titulo} (Prioridad: {prioridad})")
        return True
    
    def validar_titulo(self, titulo):
        """Valida que el título sea válido"""
        return len(titulo.strip()) > 0 and len(titulo) <= 100
    
    def marcar_completada(self, indice):
        """Marca una tarea como completada"""
        if 0 <= indice < len(self.tareas):
            if self.tareas[indice]["completada"]:
                print("⚠️ Ya estaba completada")
            else:
                self.tareas[indice]["completada"] = True
                print(f"✓ Tarea completada: {self.tareas[indice]['titulo']}")
            return True
        else:
            print("❌ Índice inválido")
            return False
    
    def listar_tareas(self, filtro="todas"):
        """
        Lista las tareas con formato visual.
        
        Parámetro: filtro = "todas", "pendientes", "completadas"
        """
        if not self.tareas:
            print("No hay tareas registradas")
            return
        
        print("\n" + "="*60)
        print("MIS TAREAS")
        print("="*60)
        
        for i, tarea in enumerate(self.tareas):
            # Aplicar filtro
            if filtro == "pendientes" and tarea["completada"]:
                continue
            if filtro == "completadas" and not tarea["completada"]:
                continue
            
            # Mostrar tarea
            estado = "✓" if tarea["completada"] else "○"
            prioridad_str = "ALTA" if tarea["prioridad"] == 3 else \
                           "MEDIA" if tarea["prioridad"] == 2 else "BAJA"
            
            print(f"{i:2}. [{estado}] {tarea['titulo']:<40} [{prioridad_str}]")
        
        print("="*60)
    
    def obtener_estadisticas(self):
        """Calcula estadísticas de las tareas"""
        total = len(self.tareas)
        completadas = sum(1 for t in self.tareas if t["completada"])
        pendientes = total - completadas
        porcentaje = (completadas / total * 100) if total > 0 else 0
        
        return {
            "total": total,
            "completadas": completadas,
            "pendientes": pendientes,
            "porcentaje": porcentaje
        }
    
    def mostrar_estadisticas(self):
        """Imprime estadísticas formateadas"""
        stats = self.obtener_estadisticas()
        
        print("\n" + "="*60)
        print("ESTADÍSTICAS")
        print("="*60)
        print(f"Total de tareas: {stats['total']}")
        print(f"Completadas: {stats['completadas']}")
        print(f"Pendientes: {stats['pendientes']}")
        print(f"Progreso: {stats['porcentaje']:.1f}%")
        
        # Barra visual
        barra_llena = int(stats['porcentaje'] / 5)
        barra_vacia = 20 - barra_llena
        barra = "█" * barra_llena + "░" * barra_vacia
        print(f"Progreso: [{barra}] {stats['porcentaje']:.1f}%")
        print("="*60)


# === FUNCIÓN PRINCIPAL ===

def main():
    """Interfaz principal del gestor"""
    gestor = GestorTareas()
    
    # Pre-carga datos de ejemplo
    print("\nCargando tareas de ejemplo...")
    gestor.agregar_tarea("Estudiar Python", 3)
    gestor.agregar_tarea("Hacer ejercicios", 2)
    gestor.agregar_tarea("Proyecto final", 3)
    gestor.agregar_tarea("Revisar apuntes", 1)
    
    # Marcar una como completada
    gestor.marcar_completada(1)
    
    print("\n" + "="*70)
    print("GESTOR DE TAREAS - DEMOSTRACIÓN")
    print("="*70)
    
    while True:
        print("\n" + "-"*60)
        print("MENÚ PRINCIPAL")
        print("-"*60)
        print("1. Ver todas las tareas")
        print("2. Ver tareas pendientes")
        print("3. Agregar nueva tarea")
        print("4. Marcar tarea como completada")
        print("5. Ver estadísticas")
        print("6. Salir")
        print("-"*60)
        
        opcion = input("Opción (1-6): ").strip()
        
        if opcion == "1":
            gestor.listar_tareas("todas")
        
        elif opcion == "2":
            gestor.listar_tareas("pendientes")
        
        elif opcion == "3":
            titulo = input("Título de la tarea: ")
            print("Prioridad: 1=Baja, 2=Media, 3=Alta")
            prioridad = int(input("Prioridad (1-3): "))
            gestor.agregar_tarea(titulo, prioridad)
        
        elif opcion == "4":
            gestor.listar_tareas()
            try:
                indice = int(input("Índice de tarea a completar: "))
                gestor.marcar_completada(indice)
            except ValueError:
                print("❌ Índice inválido")
        
        elif opcion == "5":
            gestor.mostrar_estadisticas()
        
        elif opcion == "6":
            print("\n✓ ¡Gracias por usar el Gestor de Tareas!")
            print("✓ Recuerda: ¡Mantén el ritmo de trabajo!")
            break
        
        else:
            print("❌ Opción no válida")


# === TESTING ===

def pruebas():
    """Pruebas unitarias del gestor"""
    print("\n" + "="*70)
    print("EJECUTANDO PRUEBAS")
    print("="*70)
    
    gestor = GestorTareas()
    
    # Prueba 1: Agregar tarea
    assert gestor.agregar_tarea("Test 1", 1), "No agregó tarea"
    assert len(gestor.tareas) == 1, "No guardó tarea"
    print("✓ Prueba 1: Agregar tarea - PASÓ")
    
    # Prueba 2: Marcar completada
    assert gestor.marcar_completada(0), "No marcó como completada"
    assert gestor.tareas[0]["completada"], "No guardó completada"
    print("✓ Prueba 2: Marcar completada - PASÓ")
    
    # Prueba 3: Estadísticas
    gestor.agregar_tarea("Test 2", 2)
    stats = gestor.obtener_estadisticas()
    assert stats["completadas"] == 1, "Conteo incorrecto"
    assert stats["pendientes"] == 1, "Conteo incorrecto"
    print("✓ Prueba 3: Estadísticas - PASÓ")
    
    # Prueba 4: Validación
    assert not gestor.agregar_tarea("", 1), "No validó título vacío"
    print("✓ Prueba 4: Validación - PASÓ")
    
    print("\n✓ Todas las pruebas pasaron")


# === PUNTO DE ENTRADA ===

if __name__ == "__main__":
    # Descomenta para correr pruebas:
    # pruebas()
    
    # Ejecutar programa principal
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✓ Programa terminado")

