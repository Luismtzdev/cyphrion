from cyphrion_pkg.scanner import leer_dependencias, consultar_osv

def main():
    dependencias = leer_dependencias("requirements.txt")
    print(f"Escaneando {len(dependencias)} dependencias...\n")

    for paquete, version in dependencias:
        vulnerabilidades = consultar_osv(paquete, version)
        if vulnerabilidades:
            print(f"[!] {paquete} {version} — {len(vulnerabilidades)} vulnerabilidad(es) encontrada(s)")
            for v in vulnerabilidades:
                print(f"    - {v.get('id')}: {v.get('summary', 'Sin descripción')}")
        else:
            print(f"[OK] {paquete} {version} — sin vulnerabilidades conocidas")

if __name__ == "__main__":
    main()
