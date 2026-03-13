# Diapositivas: ¿Por Qué un Ingeniero Civil Necesita Programar?

---

## Diapositiva 1: La Realidad de un Ingeniero

### 50 fundaciones, 2 opciones

```
SIN PYTHON: 3 horas + errores + frustración
[calculadora] [papel] [calculadora] [papel] ...

CON PYTHON: 1 segundo + exactitud + rastreabilidad
[código] [Enter] → 50 resultados
```

---

## Diapositiva 2: El Triángulo del Ingeniero Moderno

```
     DISEÑO
      / \
     /   \
    / CAD \
   /_______\
      |
   CÁLCULO (Python)
      |
   ANÁLISIS
```

- **CAD:** dibujar (AutoCAD, SketchUp)
- **Cálculo:** verificar (Python, Excel)
- **Análisis:** optimizar (Python, ANSYS)

---

## Diapositiva 3: Comparación de Herramientas

| Herramienta | Cálculos | Automatización | Costo |
|---|---|---|---|
| Calculadora | ✓ | ✗ | $ |
| Excel | ✓ | ✓✓ | $$ |
| **Python** | ✓✓✓ | ✓✓✓ | **GRATIS** |
| MATLAB | ✓✓✓ | ✓✓✓ | $$$ |

---

## Diapositiva 4: La Máquina (Computadora)

### Tres componentes clave

```
         CPU
       (Cerebro)
         ↓↑
        RAM
    (Escritorio)
         ↓↑
    Almacenamiento
      (Archivos)
```

- **CPU:** piensa y ejecuta (billones ops/seg)
- **RAM:** memoria temporal (se borra al apagar)
- **Almacenamiento:** guardado permanente

---

## Diapositiva 5: Python ¿Qué es?

### Un lenguaje que la CPU entiende

```
Tú escribes:        CPU recibe:
a = 10 + 5   →   [suma] [guarda] [dirección 0xA4F2]
print(a)     →   [obtén] [muestra]
```

- **Sintaxis simple:** parece casi inglés
- **Poderoso:** puede hacer lo que necesites
- **Gratuito:** código abierto, cualquiera puede mejorarlo

---

## Diapositiva 6: Ejemplo: Área de un Lote

### Antes (1 lote):
```
Ancho: 10 m
Largo: 15 m
Saca calculadora
10 × 15 = 150 m²
Escribe en papel
```

### Ahora (1 lote):
```python
area = 10 * 15
print(area)
```

### Ahora (50 lotes):
```python
for lote in lotes:
    area = lote["ancho"] * lote["largo"]
    print(area)
```

---

## Diapositiva 7: Lo Que Aprenderás Este Semestre

### 8 semanas, escalera de complejidad:

1. **Sem 1-2:** Conceptos (qué es Python, cómo funciona)
2. **Sem 3-4:** Variables y decisiones (if/else)
3. **Sem 5-6:** Ciclos (while/for) ← AUTOMATIZACIÓN
4. **Sem 7-8:** Proyectos prácticos

**Objetivo:** Escribir programas que resuelvan **problemas reales de ingeniería civil**

---

## Diapositiva 8: Tu "Aha Moment" Hoy

### En 10 minutos escribirás esto:

```python
print("Hola, Ingeniero Civil")
ancho = 10
largo = 15
area = ancho * largo
print(f"Área: {area} m²")
```

### Y harás que la computadora lo ejecute.

**Eso es magia. Bienvenido al siglo 21.**

