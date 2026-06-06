"""
Conexión simple a PostGIS - Prueba
"""

import subprocess
import json

# Opción 1: Usar psql para exportar datos (sin psycopg2)
def get_data_from_psql():
    """Obtiene datos usando el comando psql"""
    cmd = [
        'docker', 'exec', 'postgis_playground', 'psql', '-U', 'geouser', '-d', 'geodb',
        '-t', '-A', '-F', ',',
        '-c', "SELECT nombre, tipo, ST_Y(geom), ST_X(geom) FROM lugares;"
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return []
    
    data = []
    for line in result.stdout.strip().split('\n'):
        if line:
            parts = line.split(',')
            if len(parts) >= 4:
                data.append({
                    'nombre': parts[0],
                    'tipo': parts[1],
                    'lat': float(parts[2]),
                    'lng': float(parts[3])
                })
    return data

if __name__ == "__main__":
    datos = get_data_from_psql()
    print(f"✅ {len(datos)} lugares encontrados")
    for d in datos[:5]:
        print(f"  - {d['nombre']} ({d['tipo']}): {d['lat']}, {d['lng']}")