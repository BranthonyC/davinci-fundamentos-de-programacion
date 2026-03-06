# Diapositivas: Variables, Tipos de Datos y Asignación

## Diapositiva 1: Título
**Variables, Tipos de Datos y Asignación**
- Universidad Da Vinci de Guatemala
- Fundamentos de Programación 1
- Semana 3, Clase A

---

## Diapositiva 2: ¿Qué es una Variable?
```
Una caja etiquetada en la memoria

┌──────────────┐
│ edad = 25    │
└──────────────┘

Puedes:
- Crear variables
- Guardar valores
- Cambiar valores
- Usar valores
```

---

## Diapositiva 3: Reglas de Nombres
```
✓ Pueden comenzar con: letra o _
✓ Pueden contener: letras, números, _
✓ Son case-sensitive: edad ≠ Edad

✗ NO comienzan con número: 2edad
✗ NO contienen espacios: mi edad
✗ NO son palabras reservadas: if, for
```

---

## Diapositiva 4: Asignación
```
variable = valor

Lee de DERECHA A IZQUIERDA:
El valor se ASIGNA a la variable

edad = 25
nombre = "Juan"
altura = 1.75
activo = True
```

---

## Diapositiva 5: Tipos de Datos - int
```
ENTEROS (int)

edad = 25
temperatura = -5
cantidad = 0

type(edad) → <class 'int'>

Operaciones: +, -, *, /, //, %, **
```

---

## Diapositiva 6: Tipos de Datos - float
```
DECIMALES (float)

altura = 1.75
pi = 3.14159
precio = 99.99

type(altura) → <class 'float'>

Python usa PUNTO para decimales
```

---

## Diapositiva 7: Tipos de Datos - str
```
CADENAS (str)

nombre = "Juan"
apellido = 'García'
mensaje = "Hola Mundo"

type(nombre) → <class 'str'>

Pueden usar "comillas dobles" o 'simples'
```

---

## Diapositiva 8: Tipos de Datos - bool
```
BOOLEANOS (bool)

verdadero = True
falso = False
estoy_activo = True

type(verdadero) → <class 'bool'>

Solo dos valores: True o False
```

---

## Diapositiva 9: Función type()
```
Para saber el tipo de una variable:

type(25)        → <class 'int'>
type(3.14)      → <class 'float'>
type("hola")    → <class 'str'>
type(True)      → <class 'bool'>
```

---

## Diapositiva 10: Conversión de Tipos
```
int()   - convertir a entero
float() - convertir a decimal
str()   - convertir a cadena
bool()  - convertir a booleano

int("25")      → 25
float("3.14")  → 3.14
str(100)       → "100"
```

