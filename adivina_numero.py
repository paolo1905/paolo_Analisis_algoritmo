#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Juego: Adivina el número
La computadora elige un número al azar y tú debes adivinarlo.
Te dirá si el número que ingresaste es mayor o menor que el correcto.
"""

import random

def pedir_entero(mensaje: str) -> int:
    """Pide un entero al usuario con manejo de errores."""
    while True:
        entrada = input(mensaje).strip()
        if entrada.startswith(("+", "-")) and entrada[1:].isdigit():
            return int(entrada)
        if entrada.isdigit():
            return int(entrada)
        print("⚠️ Ingresa un número entero válido.")

def jugar(rango_min=1, rango_max=100):
    print("🎯 Bienvenido/a a 'Adivina el número'")
    print(f"Estoy pensando en un número entre {rango_min} y {rango_max}.")

    secreto = random.randint(rango_min, rango_max)
    intentos = 0

    while True:
        intento = pedir_entero("Tu intento: ")
        intentos += 1

        if intento < rango_min or intento > rango_max:
            print(f"📏 Recuerda: debe estar entre {rango_min} y {rango_max}.")
            continue

        if intento < secreto:
            print("🔼 Es mayor.")
        elif intento > secreto:
            print("🔽 Es menor.")
        else:
            print(f"✅ ¡Correcto! El número era {secreto}. Lo lograste en {intentos} intentos.")
            break

def seleccionar_rango():
    print("\nElige la dificultad (o define tu propio rango):")
    print("1) Fácil   (1 a 50)")
    print("2) Normal  (1 a 100)")
    print("3) Difícil (1 a 1,000)")
    print("4) Personalizar rango")

    while True:
        opcion = input("Opción (1-4): ").strip()
        if opcion in {"1", "2", "3", "4"}:
            break
        print("⚠️ Opción inválida. Elige 1, 2, 3 o 4.")

    if opcion == "1":
        return 1, 50
    if opcion == "2":
        return 1, 100
    if opcion == "3":
        return 1, 1000
    # Personalizado
    while True:
        minimo = pedir_entero("Ingresa el mínimo del rango: ")
        maximo = pedir_entero("Ingresa el máximo del rango: ")
        if minimo < maximo:
            return minimo, maximo
        print("⚠️ El máximo debe ser mayor que el mínimo. Inténtalo de nuevo.")

def main():
    while True:
        print("\n==============================")
        rmin, rmax = seleccionar_rango()
        jugar(rmin, rmax)

        otra = input("\n¿Jugar de nuevo? (s/n): ").strip().lower()
        if not otra or otra[0] != "s":
            print("👋 ¡Gracias por jugar!")
            break

if __name__ == "__main__":
    main()
