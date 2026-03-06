# Diapositivas: Lenguajes de Programación, Traductores e Introducción a Python

## Diapositiva 1: Título
**Lenguajes de Programación, Traductores e Introducción a Python**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 1, Clase B

---

## Diapositiva 2: El Problema
```
El CPU entiende:  10110010 01100001
Nosotros escribimos: Python, Java, C++

¿Cómo cerramos la brecha?
```

---

## Diapositiva 3: Jerarquía de Lenguajes
```
          BAJO NIVEL
         (Difícil, rápido)
               ↑
    - Código de Máquina
    - Ensamblador (Assembly)
    
         ALTO NIVEL
        (Fácil, slower)
               ↑
    - Python
    - Java
    - C++
    - JavaScript
```

---

## Diapositiva 4: Código de Máquina vs Ensamblador vs Python
```
Máquina: 10110000 01100001
Asm:     MOV AX, 5
Python:  x = 5
```

---

## Diapositiva 5: Compilador - Proceso
```
┌──────────────┐
│ Código Fuente│  Ejemplo: C++, Java, Rust
└──────┬───────┘
       │
       ↓ COMPILADOR (antes de ejecutar)
       │
       ↓
   Código Máquina
       │
       ↓ EJECUTAR
       ↓
     OUTPUT
```

---

## Diapositiva 6: Intérprete - Proceso
```
┌──────────────┐
│ Código Fuente│  Ejemplo: Python, JavaScript
└──────┬───────┘
       │
       ↓ EJECUTAR
       │ (INTÉRPRETE traduce línea por línea)
       ↓
     OUTPUT
```

---

## Diapositiva 7: Compilador vs Intérprete
| Característica | Compilador | Intérprete |
|---|---|---|
| Velocidad | Rápido | Lento |
| Desarrollo | Lento (compile) | Rápido |
| Errores | Antes de ejecutar | Mientras ejecuta |
| Portabilidad | Específico del SO | Universal |
| Ejemplo | C++, Java | Python, JavaScript |

---

## Diapositiva 8: ¿Por Qué Python?
```
✓ Fácil de aprender
✓ Sintaxis clara
✓ Muy versátil
✓ Enorme comunidad
✓ Usado por Google, Netflix, Spotify
```

---

## Diapositiva 9: Tu Primer Programa
```python
print("Hola Mundo")
```

**Eso es todo.**

- `print` = función para mostrar texto
- `"Hola Mundo"` = el mensaje
- Presiona Enter → Sale el resultado

---

## Diapositiva 10: Cómo Ejecutar Python
**Opción 1: Python IDLE**
- Aplicación gráfica
- Escribir y ejecutar directamente

**Opción 2: Terminal**
```bash
python archivo.py
```

**Opción 3: Google Colab (en línea)**
- colab.research.google.com
- Sin instalar nada

