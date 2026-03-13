# Reto de Clase A: Inspector de Concreto

## Objetivo

Crear un programa que **verifica si muestras de concreto cumplen normas** usando booleanos y condiciones.

---

## Especificaciones

El usuario ingresa:
- f'c medido (kg/cm²)
- Slump medido (cm)

El programa verifica:
- ¿f'c >= 210?
- ¿Slump entre 7 y 10 cm?

---

## Código Esperado

```python
print("=== INSPECTOR DE CONCRETO ===\n")

# Entrada
f_c = float(input("f'c medido (kg/cm²): "))
slump = float(input("Slump medido (cm): "))

# Verificaciones
f_c_cumple = f_c >= 210
slump_cumple = 7 <= slump <= 10

# Resultado
muestra_valida = f_c_cumple and slump_cumple

# Reporte
print(f"\n--- VERIFICACIÓN ---")
print(f"f'c: {f_c} kg/cm² - {'✓' if f_c_cumple else '✗'}")
print(f"Slump: {slump} cm - {'✓' if slump_cumple else '✗'}")
print(f"\nRESULTADO: {'APROBADO' if muestra_valida else 'RECHAZADO'}")
```

---

## Criterios

✓ Usa booleanos para verificaciones  
✓ Usa AND para decisión combinada  
✓ Muestra resultado claro  

