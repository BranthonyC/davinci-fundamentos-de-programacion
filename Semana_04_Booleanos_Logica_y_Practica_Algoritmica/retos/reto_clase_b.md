# Reto de Clase B: Verificador de Carga en Columna

## Objetivo

Programa que **verifica si una columna aguanta la carga** usando if/elif/else.

---

## Código Esperado

```python
print("=== VERIFICADOR DE CARGA ===\n")

carga = float(input("Carga actuante (kg): "))
capacidad = float(input("Capacidad (kg): "))

fs = capacidad / carga

print(f"\nFactor de seguridad: {fs:.2f}")

if fs >= 2.0:
    print("✓ MUY SEGURO (FS >= 2.0)")
elif fs >= 1.5:
    print("✓ SEGURO (FS >= 1.5)")
elif fs >= 1.0:
    print("⚠ CRÍTICO (FS < 1.5)")
else:
    print("✗ FALLA SEGURA (FS < 1.0)")
```

---

## Criterios

✓ Usa if/elif/else correctamente  
✓ Múltiples niveles de verificación  
✓ Indentación correcta  

