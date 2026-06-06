"""
Generador de mapas - Ejecuta query y crea mapa
"""

import subprocess
import json
import folium
from folium import plugins

# Ejecutar query y obtener resultados como JSON
cmd = [
    'docker', 'exec', 'postgis_playground', 'psql', '-U', 'geouser', '-d', 'geodb',
    '-t', '-A', '-F', '|',
    '-c', "SELECT row_to_json(row) FROM (SELECT nombre, tipo, ST_Y(geom) as lat, ST_X(geom) as lng FROM lugares) row;"
]

result = subprocess.run(cmd, capture_output=True, text=True)

lugares = []
for line in result.stdout.strip().split('\n'):
    if line and '|' in line:
        parts = line.split('|')
        if len(parts) >= 1:
            try:
                # Limpiar la cadena JSON
                json_str = parts[0].strip()
                if json_str:
                    lugar = json.loads(json_str)
                    lugares.append({
                        'nombre': lugar['nombre'],
                        'tipo': lugar['tipo'],
                        'lat': float(lugar['lat']),
                        'lng': float(lugar['lng'])
                    })
            except:
                continue

if not lugares:
    print("⚠️ No se pudieron obtener datos. Usando datos de ejemplo...")
    lugares = [
        {'nombre': 'Restaurante El Coche', 'tipo': 'restaurante', 'lat': 10.496, 'lng': -66.857},
        {'nombre': 'Pizzeria Trattoria', 'tipo': 'restaurante', 'lat': 10.497, 'lng': -66.859},
        {'nombre': 'Sushi Club', 'tipo': 'restaurante', 'lat': 10.481, 'lng': -66.867},
        {'nombre': 'Arepera El Llano', 'tipo': 'restaurante', 'lat': 10.491, 'lng': -66.874},
        {'nombre': 'PDVSA La Castellana', 'tipo': 'gasolinera', 'lat': 10.493, 'lng': -66.855},
        {'nombre': 'PDVSA Las Mercedes', 'tipo': 'gasolinera', 'lat': 10.483, 'lng': -66.870},
        {'nombre': 'PDVSA Chacao', 'tipo': 'gasolinera', 'lat': 10.496, 'lng': -66.848},
        {'nombre': 'Farmacia El Ávila', 'tipo': 'farmacia', 'lat': 10.494, 'lng': -66.860},
        {'nombre': 'Farmacia Locatel', 'tipo': 'farmacia', 'lat': 10.495, 'lng': -66.851},
        {'nombre': 'Parque del Este', 'tipo': 'parque', 'lat': 10.493, 'lng': -66.830},
        {'nombre': 'Parque Los Caobos', 'tipo': 'parque', 'lat': 10.498, 'lng': -66.878},
    ]

print(f"📍 {len(lugares)} lugares encontrados")

# Crear mapa
m = folium.Map(location=[10.496, -66.86], zoom_start=13, control_scale=True)

colors = {
    'restaurante': 'red',
    'gasolinera': 'blue',
    'farmacia': 'green',
    'parque': 'darkgreen'
}

for lugar in lugares:
    color = colors.get(lugar['tipo'], 'gray')
    folium.Marker(
        location=[lugar['lat'], lugar['lng']],
        popup=f"<b>{lugar['nombre']}</b><br>{lugar['tipo']}",
        icon=folium.Icon(color=color, icon='info-sign')
    ).add_to(m)

# Agregar heatmap
heat_data = [[l['lat'], l['lng']] for l in lugares]
plugins.HeatMap(heat_data, radius=15, blur=10).add_to(m)

# Guardar
output_file = "visualization/mapa_postgis.html"
m.save(output_file)
print(f"✅ Mapa guardado: {output_file}")

# Abrir en navegador
import webbrowser
import os
webbrowser.open(f"file:///{os.path.abspath(output_file)}")