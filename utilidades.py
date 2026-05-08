"""
Funciones auxiliares para el E-commerce
"""

import os
import platform


def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    sistema = platform.system()
    if sistema == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter"""
    input("\n⏸️  Presiona ENTER para continuar...")


def validar_opcion(mensaje, opciones_validas):
    """Valida que el usuario ingrese una opción válida"""
    while True:
        opcion = input(mensaje).strip()
        if opcion in opciones_validas:
            return opcion
        print(f"❌ Opción inválida. Opciones válidas: {', '.join(opciones_validas)}")


def validar_numero(mensaje, minimo=None, maximo=None, tipo=int):
    """Valida que el usuario ingrese un número válido"""
    while True:
        try:
            numero = tipo(input(mensaje))
            
            if minimo is not None and numero < minimo:
                print(f"❌ El número debe ser mayor o igual a {minimo}")
                continue
            
            if maximo is not None and numero > maximo:
                print(f"❌ El número debe ser menor o igual a {maximo}")
                continue
            
            return numero
        
        except ValueError:
            print(f"❌ Por favor, ingresa un número válido")


def confirmar_accion(mensaje="¿Estás seguro? (s/n): "):
    """Pide confirmación al usuario"""
    respuesta = validar_opcion(mensaje, ["s", "n", "S", "N"])
    return respuesta.lower() == "s"