# Recurso: Guía de Pseudocódigo

## Sintaxis Completa

### Estructura Básica

```
ALGORITMO nombre_descriptivo
  {Comentario del algoritmo}
  
  ENTRADA: variable1, variable2, ...
  SALIDA: resultado esperado
  
  INICIO
    {Cuerpo del algoritmo}
  FIN
```

### Asignación

```
variable = expresión

Ejemplos:
x = 5
suma = a + b
nombre = "Juan"
verdadero = SI
```

### Entrada/Salida

```
LEER variable1, variable2, ...
ESCRIBIR variable1, variable2, ...

Ejemplos:
LEER edad
ESCRIBIR "Tu edad es: ", edad
```

### Estructuras de Control

#### IF-THEN-ELSE

```
SI condición ENTONCES
  instrucciones si verdadero
FIN SI

SI condición ENTONCES
  instrucciones si verdadero
SINO
  instrucciones si falso
FIN SI

SI condición1 ENTONCES
  instrucciones 1
SINO SI condición2 ENTONCES
  instrucciones 2
SINO
  instrucciones 3
FIN SI
```

#### WHILE Loop

```
MIENTRAS condición HACER
  instrucciones que se repiten
FIN MIENTRAS
```

#### FOR Loop

```
PARA variable = valor_inicial HASTA valor_final HACER
  instrucciones
FIN PARA

PARA variable = valor_inicial HASTA valor_final PASO incremento HACER
  instrucciones
FIN PARA

Ejemplo:
PARA i = 1 HASTA 10 PASO 2 HACER
  ESCRIBIR i
FIN PARA
{Imprime: 1, 3, 5, 7, 9}
```

#### DO-WHILE

```
REPETIR
  instrucciones
HASTA condición
```

### Funciones

```
FUNCIÓN nombre(parametros)
  ENTRADA: parámetros
  SALIDA: qué retorna
  
  INICIO
    {cuerpo}
    RETORNAR resultado
  FIN FUNCIÓN

Llamada:
resultado = nombre(argumentos)
```

### Operadores

#### Aritméticos
```
+ (suma)
- (resta)
* (multiplicación)
/ (división)
MOD (módulo, residuo)
^ o ** (potencia)
```

#### Comparación
```
= (igual)
!= (no igual)
< (menor que)
> (mayor que)
<= (menor o igual)
>= (mayor o igual)
```

#### Lógicos
```
Y (AND) - ambas verdaderas
O (OR) - al menos una verdadera
NO (NOT) - invierte valor
```

### Arreglos

```
DECLARAR array[tamaño]

arreglo[1] = 10
arreglo[2] = 20

PARA i = 1 HASTA tamaño HACER
  ESCRIBIR arreglo[i]
FIN PARA
```

## Ejemplo Completo: Suma de N Números

```
ALGORITMO SumaN
  {Calcula la suma de N números ingresados por el usuario}
  
  ENTRADA: N (cantidad de números)
  SALIDA: suma total
  
  INICIO
    LEER N
    suma = 0
    
    PARA i = 1 HASTA N HACER
      LEER numero
      suma = suma + numero
    FIN PARA
    
    promedio = suma / N
    
    ESCRIBIR "Suma: ", suma
    ESCRIBIR "Promedio: ", promedio
  FIN
```

## Buenas Prácticas

1. **Nombres descriptivos:** usa `suma`, no `s`
2. **Comentarios:** explica la lógica compleja
3. **Indentación:** mantén código legible
4. **Validación:** maneja entradas inválidas
5. **Claridad:** prefer simplicidad sobre brevedad

## Ejemplo: Validación de Entrada

```
ALGORITMO EdadValida
  INICIO
    edad = -1
    
    MIENTRAS edad < 0 O edad > 150 HACER
      LEER edad
      SI edad < 0 O edad > 150 ENTONCES
        ESCRIBIR "Edad inválida. Intenta de nuevo."
      FIN SI
    FIN MIENTRAS
    
    ESCRIBIR "Edad válida: ", edad
  FIN
```

