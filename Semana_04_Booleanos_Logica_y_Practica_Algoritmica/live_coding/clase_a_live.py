# ====================================
# LIVE CODING - CLASE A: Booleanos
# ====================================

print("Paso 1: Operadores de comparación")
print("-" * 40)

f_c = 215
print(f"f'c = {f_c}")
print(f"f'c >= 210: {f_c >= 210}")
print(f"f'c == 210: {f_c == 210}")
print(f"f'c > 280: {f_c > 280}")

print("\n\nPaso 2: AND (ambas verdaderas)")
print("-" * 40)

carga = 50000
capacidad = 75000
fs_min = 1.5

carga_ok = carga <= capacidad
fs = capacidad / carga
fs_ok = fs >= fs_min

print(f"Carga OK: {carga_ok}")
print(f"Factor OK: {fs_ok} (FS = {fs:.2f})")
print(f"Ambas: {carga_ok and fs_ok}")

print("\n\nPaso 3: OR (al menos una verdadera)")
print("-" * 40)

tipo_suelo = "Arena"
puede_cimentar = (tipo_suelo == "Arena") or (tipo_suelo == "Grava")
print(f"Tipo: {tipo_suelo}")
print(f"Puede cimentar: {puede_cimentar}")

print("\n\nPaso 4: NOT (inverso)")
print("-" * 40)

aprobado = True
rechazado = not aprobado
print(f"Aprobado: {aprobado}")
print(f"Rechazado: {rechazado}")

