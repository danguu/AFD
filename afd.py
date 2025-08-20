def leer_config(archivo):
    with open(archivo, "r") as f:
        lineas = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    estados = lineas[0].split(":")[1].split(",")
    alfabeto = lineas[1].split(":")[1].split(",")
    inicio = lineas[2].split(":")[1]
    finales = lineas[3].split(":")[1].split(",")
    transiciones = {}
    for l in lineas[5:]:
        izq, der = l.split("->")
        estado, simbolo = izq.split(",")
        transiciones[(estado.strip(), simbolo.strip())] = der.strip()
    return estados, alfabeto, inicio, finales, transiciones

def procesar_cadena(cadena, inicio, finales, transiciones):
    estado = inicio
    for c in cadena:
        if (estado, c) not in transiciones:
            return False
        estado = transiciones[(estado, c)]
    return estado in finales

import sys
if len(sys.argv) != 3:
    print("Uso: python3 afd.py config.txt cadenas.txt")
    sys.exit(1)

estados, alfabeto, inicio, finales, transiciones = leer_config(sys.argv[1])

with open(sys.argv[2]) as f:
    for linea in f:
        cadena = linea.strip()
        if cadena == "ε": cadena = ""
        if procesar_cadena(cadena, inicio, finales, transiciones):
            print(linea.strip(), "ACEPTADA")
        else:
            print(linea.strip(), "RECHAZADA")

