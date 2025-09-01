#!/usr/bin/env python3
import sys
import scapy.all as scapy
from scapy.layers.inet import IP, ICMP

def descifrar_cesar(texto, corrimiento):
    resultado = ""
    for char in texto:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            resultado += chr((ord(char) - base - corrimiento) % 26 + base)
        else:
            resultado += char
    return resultado

def es_texto_probable(texto):
    palabras_comunes = ['y', 'en', 'la', 'de', 'que', 'el', 'es', 'un', 'por', 'con', 'se', 'los']
    palabras = texto.split()
    coincidencias = sum(1 for palabra in palabras if palabra.lower() in palabras_comunes)
    return coincidencias >= 2

def analizar_pcap(archivo_pcap):
    print(f"Analizando archivo: {archivo_pcap}")
    
    try:
        paquetes = scapy.rdpcap(archivo_pcap)
    except:
        print("Error: No se pudo leer el archivo pcap")
        return
    
    caracteres_cifrados = []
    
    for paquete in paquetes:
        if paquete.haslayer(ICMP) and paquete[ICMP].type == 8:
            payload = bytes(paquete[ICMP].payload)
            if len(payload) >= 9:
                char_cifrado = chr(payload[8])
                caracteres_cifrados.append(char_cifrado)
    
    if not caracteres_cifrados:
        print("No se encontraron paquetes ICMP con payload válido")
        return
    
    mensaje_cifrado = ''.join(caracteres_cifrados)
    print(f"\nMensaje cifrado extraído: {mensaje_cifrado}")
    print(f"Longitud: {len(mensaje_cifrado)} caracteres\n")
    
    print("Probando todos los shifts posibles...")
    opcion_correcta = None
    
    for shift in range(26):
        descifrado = descifrar_cesar(mensaje_cifrado, shift)
        probable = es_texto_probable(descifrado)
        
        if probable:
            opcion_correcta = (shift, descifrado)
            print(f"\033[92mShift {shift:2d}: {descifrado} ✓\033[0m")
        else:
            print(f"Shift {shift:2d}: {descifrado}")
    
    if opcion_correcta:
        print(f"\n\033[92mMENSAJE DESCIFRADO: '{opcion_correcta[1]}'")
        print(f"SHIFT UTILIZADO: {opcion_correcta[0]}\033[0m")
    else:
        print("\nNo se pudo detectar el mensaje claro")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: sudo python3 mitm.py archivo.pcapng")
        print("Ejemplo: sudo python3 mitm.py captura.pcapng")
        sys.exit(1)
    
    archivo_pcap = sys.argv[1]
    analizar_pcap(archivo_pcap)