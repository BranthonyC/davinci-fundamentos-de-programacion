# ALGORITMO 2+: Evaluación completa del estudiante
### Solo `if` / `else` anidados — Sin `elif`

---

## 📥 Código Python
```python
# ALGORITMO 2+: Evaluación completa del estudiante (solo if / else anidados)

nombre = input("Nombre del estudiante: ")
nota_mat = float(input("Nota de Matemática (0-100): "))
nota_len = float(input("Nota de Lenguaje (0-100): "))
nota_cie = float(input("Nota de Ciencias (0-100): "))
asistencia = int(input("% de asistencia (0-100): "))

promedio = (nota_mat + nota_len + nota_cie) / 3

if asistencia < 60:
    print(f"\n{nombre}: ❌ REPROBADO por inasistencia")
    print(f"Asistencia: {asistencia}% — Mínimo requerido: 60%")
else:
    if promedio >= 80:
        if asistencia >= 90:
            print(f"\n{nombre}: 🏆 EXCELENTE — Promedio: {promedio:.1f}")
        else:
            print(f"\n{nombre}: ✅ APROBADO CON DISTINCIÓN — Promedio: {promedio:.1f}")
    else:
        if promedio >= 70:
            print(f"\n{nombre}: ✅ APROBADO — Promedio: {promedio:.1f}")
        else:
            if promedio >= 55:
                if nota_mat < 50 or nota_len < 50 or nota_cie < 50:
                    print(f"\n{nombre}: ⚠️  RECUPERACIÓN — Promedio: {promedio:.1f}")
                    print("Tiene al menos una materia crítica (menor a 50)")
                else:
                    print(f"\n{nombre}: ⚠️  RECUPERACIÓN — Promedio: {promedio:.1f}")
            else:
                print(f"\n{nombre}: ❌ REPROBADO — Promedio: {promedio:.1f}")
```

---

## 🗺️ Árbol de decisiones
```
¿asistencia < 60?
├── SÍ  → REPROBADO por inasistencia
└── NO  → ¿promedio >= 80?
          ├── SÍ  → ¿asistencia >= 90?
          │         ├── SÍ  → 🏆 EXCELENTE
          │         └── NO  → ✅ APROBADO CON DISTINCIÓN
          └── NO  → ¿promedio >= 70?
                    ├── SÍ  → ✅ APROBADO
                    └── NO  → ¿promedio >= 55?
                              ├── SÍ  → ¿alguna materia < 50?
                              │         ├── SÍ  → ⚠️ RECUPERACIÓN + materia crítica
                              │         └── NO  → ⚠️ RECUPERACIÓN
                              └── NO  → ❌ REPROBADO
```

---

## 📌 Regla clave para el diagrama de flujo

| Palabra          | Figura en el diagrama | Camino            |
| ---------------- | --------------------- | ----------------- |
| `if`             | 🔷 Rombo               | Abre dos caminos  |
| `else`           | —                     | Camino del **NO** |
| `print`          | 📄 Paralelogramo       | Salida de datos   |
| `input`          | 📄 Paralelogramo       | Entrada de datos  |
| `promedio = ...` | ▭ Rectángulo          | Proceso / cálculo |

> 💡 **Cada `else` es simplemente el camino del "NO" en el rombo.**
> Los `if` se encadenan hacia adentro, nunca hacia los lados.