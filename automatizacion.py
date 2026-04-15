def mostrar_menu():
    print("\n" + "="*40)
    print("  HERRAMIENTA DE AUTOMATIZACIÓN SDN")
    print("="*40)
    print("  1. Escanear red")
    print("  2. Ver interfaces virtuales")
    print("  3. Verificar conectividad (ping)")
    print("  4. Salir")
    print("="*40)

def escanear_red():
    print("\n[*] Escaneando red 192.168.1.0/24...")
    print("[+] Host activo: 192.168.1.1 (Gateway)")
    print("[+] Host activo: 192.168.1.10")
    print("[+] Escaneo completado.")

def ver_interfaces():
    print("\n[*] Interfaces virtuales disponibles:")
    print("  - eth0: 192.168.1.5")
    print("  - lo:   127.0.0.1")
    print("  - veth0: 10.0.0.1")

def verificar_conectividad():
    host = input("\n[?] Ingresa la IP a verificar: ")
    print(f"[*] Haciendo ping a {host}...")
    print(f"[+] {host} responde correctamente (simulado).")

def main():
    while True:
        mostrar_menu()
        opcion = input("  Selecciona una opción: ")

        if opcion == "1":
            escanear_red()
        elif opcion == "2":
            ver_interfaces()
        elif opcion == "3":
            verificar_conectividad()
        elif opcion == "4":
            print("\n[!] Saliendo del sistema. ¡Hasta luego!\n")
            break
        else:
            print("\n[!] Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
