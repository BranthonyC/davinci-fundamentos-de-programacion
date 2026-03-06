# Diapositivas: Mini-Proyectos - Semana 11

## Diapositiva 1: ATM - Funciones
```
crear_cuenta() → cuenta
consultar_saldo(cuenta) → saldo
retirar(cuenta, monto) → exito, mensaje
depositar(cuenta, monto) → exito, mensaje
mostrar_historial(cuenta) → imprime
menu_atm(cuenta) → interactivo
```

---

## Diapositiva 2: Quiz - Estructura
```
crear_quiz()
  │
  ├─ pregunta: string
  ├─ respuesta: string
  └─ opciones: lista

ejecutar_quiz()
  ├─ mostrar_pregunta()
  ├─ obtener_respuesta()
  └─ validar_respuesta()
```

---

## Diapositiva 3: Inventario - Diccionario
```python
inventario = {
    "Laptop": {
        "cantidad": 5,
        "precio": 800
    },
    "Mouse": {
        "cantidad": 15,
        "precio": 25
    }
}
```

---

## Diapositiva 4: Flujo ATM
```
Crear cuenta (saldo=1000)
    ↓
Menú:
  [1] Retirar
  [2] Depositar
  [3] Historial
  [4] Salir
    ↓
Procesar operación
    ↓
Actualizar saldo
    ↓
Registrar transacción
```

---

## Diapositiva 5: Flujo Quiz
```
Crear lista de preguntas
    ↓
Para cada pregunta:
  - Mostrar pregunta y opciones
  - Obtener respuesta usuario
  - Validar respuesta
  - Sumar puntos si es correcta
    ↓
Mostrar puntuación final
```

---

## Diapositiva 6: Flujo Inventario
```
Crear inventario vacío
    ↓
Agregar productos
    ↓
Menú:
  [1] Ver inventario
  [2] Vender producto
  [3] Alertas
    ↓
Procesar y actualizar
```

---

## Diapositiva 7: Validación de Entrada
```
Para cada función:
  ✓ ¿Los parámetros son válidos?
  ✓ ¿Los valores están en rango?
  ✓ ¿Existe el recurso?
  ✓ Retorna (éxito, mensaje)
```

---

## Diapositiva 8: Foro 2 - Tema
```
"Pensamiento Modular en Programación"

Discute:
- ¿Por qué es importante la modularidad?
- ¿Cómo identificas módulos en un problema?
- Comparte tu enfoque para un problema
```

---

## Diapositiva 9: Proyecto Único - Requisitos
```
✓ Funciones bien diseñadas (5-10 funciones)
✓ Resuelve un problema real
✓ Entrada/salida clara
✓ Manejo de errores
✓ Documentado con comentarios
✓ Presentable (5-10 minutos)
```

---

## Diapositiva 10: Ejemplos de Proyecto Único
```
- Sistema de biblioteca
- Gestor de películas
- Aplicación de tareas
- Tienda en línea
- Calculadora avanzada
- Sistema de calificaciones
```

