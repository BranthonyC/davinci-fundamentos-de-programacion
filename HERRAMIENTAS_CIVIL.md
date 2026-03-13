# Herramientas Open Source para Ingenieros Civiles que Programan

Una guía de recursos gratuitos y de código abierto para aprender y trabajar con Python en ingeniería civil.

---

## 1. Para Visualizar Código en Ejecución: Python Tutor

**Sitio:** https://pythontutor.com

**Qué hace:**
- Visualiza paso a paso cómo se ejecuta tu código
- Muestra el valor de variables en tiempo real
- Perfecto para entender qué está pasando

**Aplicación para ingeniería civil:**
```python
# Copiar este código en Python Tutor:
volumen = 0.3 * 0.3 * 3.2
peso = volumen * 2400
costo = volumen * 1500

# VERÁS en tiempo real:
# ↓ volumen = 0.288
# ↓ peso = 691.2
# ↓ costo = 432.0
```

**Ventaja:** Entiendes exactamente qué hace tu código, variable por variable.

---

## 2. Para Diagramas de Flujo: draw.io / diagrams.net

**Sitio:** https://app.diagrams.net (completamente gratis, sin registro)

**Qué hace:**
- Dibuja diagramas de flujo, arquitecturas, diagramas UML
- Exporta a múltiples formatos (PNG, PDF, SVG)
- Colaborativo (compartir enlace)

**Aplicación para ingeniería civil:**
```
Algoritmo: Presupuesto de Casa
         ↓
    Leer datos (área, material)
         ↓
    ¿Presupuesto > Q50,000?
    /            \
  SÍ              NO
  ↓               ↓
Económico      Presupuesto
```

**Ventaja:** Visualizar el flujo lógico ANTES de programar.

---

## 3. Para Diagramas en Texto: Mermaid Live Editor

**Sitio:** https://mermaid.live

**Qué hace:**
- Convierte código de texto en diagramas hermosos
- Los archivos `.mmd` de este curso abren aquí
- Gratis y sin instalar nada

**Ejemplo (usa los archivos en `diagramas/*.mmd`):**
```mermaid
graph TD
    A[Función volumen_cilindro] --> B[Recibe radio, altura]
    B --> C[Calcula π × r² × h]
    C --> D[Retorna volumen]
```

**Ventaja:** Visualizar la estructura jerárquica de funciones.

---

## 4. Para Programar Online: repl.it

**Sitio:** https://replit.com

**Qué hace:**
- Ejecuta Python en el navegador (sin instalar nada)
- Comparte proyecto con estudiantes/compañeros
- Colaborar en tiempo real

**Aplicación:**
```python
# Código en línea 1
# Ejecuta automáticamente en el navegador
# Comparte enlace: replit.com/@nombre/proyecto
```

**Ventaja:** 
- Cero instalación
- Perfecto para clase (compartir código)
- Acceso desde cualquier dispositivo

---

## 5. Para Visualizar Datos: Jupyter Notebook

**Instalación:**
```bash
pip install jupyter
jupyter notebook
```

**Qué hace:**
- Mezcla código Python con anotaciones
- Ejecuta por bloques (como Excel pero con Python)
- Excelente para análisis de datos

**Aplicación para ingeniería:**
```python
# Bloque 1: Cargar datos
cargas = [5, 6, 7, 8, 9, 10]  # Toneladas
profundidades = [1, 1.2, 1.4, 1.6, 1.8, 2]  # Metros

# Bloque 2: Visualizar (con gráficos)
import matplotlib.pyplot as plt
plt.plot(cargas, profundidades)
plt.xlabel("Carga (T)")
plt.ylabel("Profundidad (m)")
plt.show()
```

**Ventaja:** Análisis de datos y reportes profesionales.

---

## 6. Para Live Coding en Clase: Thonny

**Instalación:** https://thonny.org (o `pip install thonny`)

**Qué hace:**
- Editor Python con visualización de variables en tiempo real
- Panel de variables que se actualiza al ejecutar
- Perfecto para enseñanza

**Ventaja principal:**
```
Sin Thonny: ¿Qué valor tiene 'volumen'?
Debo ejecutar print(volumen)

Con Thonny:
↓ Veo TODAS las variables en panel derecho
↓ Se actualizan en tiempo real
↓ Entiendo el flujo del programa
```

---

## 7. Para Pizarrón Virtual en Clase: Excalidraw

**Sitio:** https://excalidraw.com

**Qué hace:**
- Dibuja en tiempo real (flujos, esquemas, diagramas)
- Comparte enlace para colaborar
- Estilo "dibujado a mano" muy profesional

**Aplicación:**
- Dibujar estructura de casa mientras explicas
- Estudiantes ven en tiempo real
- Guardar imagen del diagrama

**Ventaja:** Interactivo y visual.

---

## 8. Bonus: OpenStreetMap + Python

**Biblioteca:** Folium

```bash
pip install folium
```

**Aplicación:**
```python
import folium

# Crear mapa
mapa = folium.Map(location=[14.6349, -90.5069], zoom_start=12)  # Gua
mapa.add_child(folium.CircleMarker(
    location=[14.6349, -90.5069],
    radius=100,  # metros
    popup="Sitio de construcción"
))
mapa.save("proyecto.html")
```

**Ventaja:** Mapear proyectos de ingeniería en ubicaciones reales.

---

## 9. Bonus: Python + AutoCAD

**Para el futuro (después de este curso):**

AutoCAD permite scripting en Python (versión 2022+).

**Lo que podrás hacer:**
```python
# Pseudocódigo (requiere módulo pyautocad)
# Dibujar automáticamente una estructura desde Python
# Generar planos sin hacer click mil veces

dibujar_columna(x=10, y=8, lado=0.30, altura=3.2)
dibujar_losa(x=0, y=0, largo=10, ancho=8, espesor=0.15)
exportar_pdf("estructura.pdf")
```

---

## Flujo de Clase Recomendado

Este es el orden ideal para usar las herramientas:

### Paso 1: VER la estructura (Mermaid)
```
Abre el archivo .mmd en mermaid.live
→ Entiende el diagrama de flujo del tema
```

### Paso 2: PLANIFICAR con pizarra (Excalidraw)
```
Dibuja en excalidraw.com
→ Diseña la solución antes de código
```

### Paso 3: CODIFICAR viendo variables (Thonny)
```
Abre Thonny
→ Escribe el código
→ Ejecuta y ve variables en tiempo real
```

### Paso 4: ENTENDER paso a paso (Python Tutor)
```
Si algo no funciona:
→ Copia código a pythontutor.com
→ Ejecuta línea por línea
→ Identifica el error
```

### Paso 5: COMPARTIR (replit)
```
Sube proyecto a replit.com
→ Comparte enlace con profesor/compañeros
→ Colaboren en tiempo real
```

### Paso 6: ANALIZAR datos (Jupyter)
```
Para proyectos grandes:
→ Usa Jupyter para análisis
→ Crea reportes profesionales
```

---

## Instalación Rápida (Recomendada)

Si quieres instalar TODO en tu computadora:

```bash
# 1. Python 3.10+ (desde python.org)

# 2. Editor de texto (VS Code)
# Descargar desde code.visualstudio.com

# 3. Extensión Python en VS Code
# Dentro de VS Code: Extensions → busca "Python" → instala Microsoft

# 4. Terminal (cmd/PowerShell en Windows, Terminal en Mac/Linux)

# 5. Herramientas Python
pip install jupyter thonny pygame matplotlib pandas
```

---

## Recursos Oficiales en Español

1. **Documentación Python:** https://docs.python.org/es/
2. **Tutorial Python:** https://www.python.org/about/gettingstarted/
3. **Real Python (en español):** https://realpython.com/es/

---

## Próximos Pasos Después de Este Curso

**Semanas 10-16 (este semestre):**
- Funciones
- Pequeños proyectos
- Proyectos medianos
- Presentación final

**Semestres posteriores:**
- Listas y arreglos (NumPy)
- Archivos (importar datos reales)
- Bases de datos (almacenar proyectos)
- Interfaz gráfica (programas profesionales)
- Integración con AutoCAD o Revit

---

## Preguntas Frecuentes

**P: ¿Necesito instalar algo para la clase?**
R: No. Puedes usar replit.com desde el navegador. Pero es bueno tener Python + Thonny para trabajar en casa.

**P: ¿Cuál herramienta es la más importante?**
R: Thonny (para ver variables en tiempo real mientras aprendes) + Python Tutor (para debugging).

**P: ¿Puedo usar otras herramientas?**
R: Claro. Visual Studio Code es profesional, PyCharm es más poderoso. Pero para este curso, Thonny es más simple.

**P: ¿Hay recursos en YouTube?**
R: Sí, busca "Thonny tutorial" o "Python para ingeniería civil". Pero asegúrate que sea Python 3.

---

**Recuerda:** Las mejores herramientas son las que USAS. Elige 1-2 y domínalas. Luego explora otras.
