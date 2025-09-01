#!/usr/bin/env python3
import sys
import time
import scapy.all as scapy
from scapy.layers.inet import IP, ICMP

def generar_payload_estandar(caracter):
    """Genera payload de 48 bytes como ping real con timestamp"""
    # Primeros 8 bytes: timestamp actual (como ping real)
    timestamp = int(time.time() * 1000)  # Timestamp en milisegundos
    header = timestamp.to_bytes(8, byteorder='big')
    
    # Siguientes 40 bytes: pattern 0x10-0x37
    payload_completo = bytearray()
    
    # Llenar con pattern 0x10-0x37 (40 bytes)
    for i in range(16, 56):  # 0x10 a 0x37
        payload_completo.append(i)
    
    # Insertar el carácter en la posición 8 del payload (después del timestamp)
    if len(payload_completo) > 8:
        payload_completo[0] = ord(caracter)
    
    return header + payload_completo

def enviar_caracteres_stealth(mensaje):
    objetivo = "8.8.8.8"  # Google DNS IPv4 por defecto
    
    print(f"Enviando mensaje cifrado a {objetivo}")
    print(f"Mensaje: {mensaje}")
    print(f"Longitud: {len(mensaje)} caracteres\n")
    
    for i, char in enumerate(mensaje):
        # Generar payload completo de 48 bytes con timestamp real
        payload = generar_payload_estandar(char)
        
        # Construir paquete ICMP
        paquete = IP(dst=objetivo)/ICMP(
            id=12345,    # ID coherente
            seq=i+1      # Sequence number incremental
        )/payload
        
        # Enviar paquete
        scapy.send(paquete, verbose=False)
        print(f"Paquete {i+1}: enviado carácter '{char}'")
        time.sleep(0.1)
    
    print(f"\n✓ Envío completado: {len(mensaje)} paquetes ICMP")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: sudo python3 pingv4.py \"mensaje_cifrado\"")
        print("Ejemplo: sudo python3 pingv4.py \"larycxpajorj h bnpdarnjn nw annnb\"")
        sys.exit(1)
    
    mensaje = sys.argv[1]
    enviar_caracteres_stealth(mensaje)