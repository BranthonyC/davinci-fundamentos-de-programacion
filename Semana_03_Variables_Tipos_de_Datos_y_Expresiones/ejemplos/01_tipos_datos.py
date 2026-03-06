#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Ejemplo 1: Tipos de Datos en Python
====================================

Demuestra los cuatro tipos de datos básicos y cómo verificarlos.
"""

print("=== Tipos de Datos en Python ===\n")

# Tipo 1: Enteros (int)
print("ENTEROS (int)")
edad = 25
temperatura = -5
cantidad = 0

print(f"edad = {edad}, tipo: {type(edad)}")
print(f"temperatura = {temperatura}, tipo: {type(temperatura)}")
print(f"cantidad = {cantidad}, tipo: {type(cantidad)}")
print()

# Tipo 2: Decimales (float)
print("DECIMALES (float)")
altura = 1.75
pi = 3.14159
precio = 99.99

print(f"altura = {altura}, tipo: {type(altura)}")
print(f"pi = {pi}, tipo: {type(pi)}")
print(f"precio = {precio}, tipo: {type(precio)}")
print()

# Tipo 3: Cadenas (str)
print("CADENAS (str)")
nombre = "Juan"
apellido = 'García'
mensaje = "Hola Mundo"

print(f"nombre = {nombre}, tipo: {type(nombre)}")
print(f"apellido = {apellido}, tipo: {type(apellido)}")
print(f"mensaje = {mensaje}, tipo: {type(mensaje)}")
print()

# Tipo 4: Booleanos (bool)
print("BOOLEANOS (bool)")
verdadero = True
falso = False
activo = True

print(f"verdadero = {verdadero}, tipo: {type(verdadero)}")
print(f"falso = {falso}, tipo: {type(falso)}")
print(f"activo = {activo}, tipo: {type(activo)}")

