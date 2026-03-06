# Diapositivas: Diseño Modular - Semana 11

## Diapositiva 1: ¿Qué es Modularidad?
```
Modularidad = Dividir un problema en partes
               pequeñas y independientes

Cada módulo (función):
- Hace UNA cosa bien
- Es reutilizable
- Es fácil de probar
- Es fácil de entender
```

---

## Diapositiva 2: Ventajas del Diseño Modular
```
✓ Claridad
✓ Reutilización
✓ Facilidad de prueba
✓ Mantenibilidad
✓ Flexibilidad
```

---

## Diapositiva 3: Pasos para Resolver Problemas
```
1. Entender el problema
   ↓
2. Identificar tareas principales
   ↓
3. Crear funciones para cada tarea
   ↓
4. Combinar las funciones
   ↓
5. Probar cada función
```

---

## Diapositiva 4: Ejemplo - Sistema de Calificaciones
```
Problema → Funciones:
- obtener_calificaciones()
- calcular_promedio()
- determinar_letra()
- es_aprobado()
- mostrar_resultado()
```

---

## Diapositiva 5: Diseño de Función
```
UNA responsabilidad = Una función

Malo:
def hacer_todo():
    # 100 líneas
    # hace 5 cosas diferentes

Bueno:
def tarea1():
    # 5 líneas
def tarea2():
    # 5 líneas
def tarea3():
    # 5 líneas
```

---

## Diapositiva 6: Flujo de Datos
```
Entrada → Función1 → Función2 → Función3 → Salida
```

---

## Diapositiva 7: Proyecto 1 - ATM
```
crear_cuenta()
  ↓
menu_atm()
  ├→ consultar_saldo()
  ├→ retirar()
  ├→ depositar()
  └→ mostrar_historial()
```

---

## Diapositiva 8: Proyecto 2 - Quiz
```
crear_quiz()
  ↓
ejecutar_quiz()
  ├→ mostrar_pregunta()
  ├→ obtener_respuesta()
  └→ validar_respuesta()
```

---

## Diapositiva 9: Proyecto 3 - Inventario
```
crear_inventario()
  ├→ agregar_producto()
  ├→ vender_producto()
  ├→ mostrar_inventario()
  └→ alertas_stock_bajo()
```

---

## Diapositiva 10: Proyecto Único
```
Características:
- Funciones bien organizadas
- Soluciona un problema real
- Completamente funcional
- Bien documentado
- Presentable en 5-10 minutos
```

