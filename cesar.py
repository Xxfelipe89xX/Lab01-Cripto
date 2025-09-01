#!/usr/bin/env python3
import sys

def cifrar_cesar(texto, corrimiento):
    resultado = ""
    for char in texto:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            resultado += chr((ord(char) - base + corrimiento) % 26 + base)
        else:
            resultado += char
    return resultado

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python3 cesar.py \"texto\" corrimiento")
        sys.exit(1)
    
    texto = sys.argv[1]
    try:
        corrimiento = int(sys.argv[2])
    except ValueError:
        print("El corrimiento debe ser un número entero")
        sys.exit(1)
    
    texto_cifrado = cifrar_cesar(texto, corrimiento)
    print(texto_cifrado)