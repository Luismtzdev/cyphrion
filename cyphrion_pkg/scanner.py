import requests

def consultar_osv(paquete, version):
    """Consulta la API de OSV por vulnerabilidades conocidas en un paquete y version"""
    url = "https://api.osv.dev/v1/query"
    payload = {
        "package": {
            "name": paquete,
            "ecosystem": "PyPI"
        },
        "version": version
    }
    respuesta = requests.post(url, json=payload)
    datos = respuesta.json()
    return datos.get("vulns", [])

def leer_dependencias(ruta_archivo):
    """Lee un requirements.txt y devuelve una lista de (paquete, version)"""
    dependencias = []
    with open(ruta_archivo, 'r') as f:
        for linea in f:
            linea = linea.strip()
            if not linea or linea.startswith('#'):
                continue
            if '==' in linea:
                paquete, version = linea.split('==')
                dependencias.append((paquete.strip(), version.strip()))
    return dependencias
