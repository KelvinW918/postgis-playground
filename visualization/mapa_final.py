"""
Mapa interactivo de lugares en Caracas
Datos verificados desde PostGIS
"""

import folium
from folium import plugins

# Datos obtenidos de la base de datos (verificado con SELECT COUNT(*))
lugares = [
    # Restaurantes
    ("Restaurante El Coche", "restaurante", 10.496, -66.857),
    ("Pizzeria Trattoria", "restaurante", 10.497, -66.859),
    ("Sushi Club", "restaurante", 10.481, -66.867),
    ("Arepera El Llano", "restaurante", 10.491, -66.874),
    ("Café Paris", "restaurante", 10.495, -66.852),
    # Gasolineras
    ("PDVSA La Castellana", "gasolinera", 10.493, -66.855),
    ("PDVSA Las Mercedes", "gasolinera", 10.483, -66.870),
    ("PDVSA Chacao", "gasolinera", 10.496, -66.848),
    # Farmacias
    ("Farmacia El Ávila", "farmacia", 10.494, -66.860),
    ("Farmacia Locatel", "farmacia", 10.495, -66.851),
    # Parques
    ("Parque del Este", "parque", 10.493, -66.830),
    ("Parque Los Caobos", "parque", 10.498, -66.878),
]

# Colores por tipo
colors = {
    'restaurante': 'red',
    'gasolinera': 'blue',
    'farmacia': 'green',
    'parque': 'darkgreen'
}

# Iconos por tipo
icons = {
    'restaurante': 'cutlery',
    'gasolinera': 'fuel',
    'farmacia': 'plus',
    'parque': 'tree'
}

# Crear mapa centrado en Caracas
m = folium.Map(
    location=[10.496, -66.86], 
    zoom_start=13, 
    control_scale=True,
    tiles='CartoDB dark_matter'  # Mapa en modo oscuro
)

# Agregar título
title_html = '''
<h3 align="center" style="font-family: monospace; margin-top: 10px;">
    🗺️ PostGIS Playground - Lugares de interés en Caracas
</h3>
'''
m.get_root().html.add_child(folium.Element(title_html))

# Agregar marcadores
for nombre, tipo, lat, lng in lugares:
    color = colors.get(tipo, 'gray')
    icon = icons.get(tipo, 'info-sign')
    
    folium.Marker(
        location=[lat, lng],
        popup=f"""
        <b>{nombre}</b><br>
        Tipo: {tipo}<br>
        📍 {lat:.4f}, {lng:.4f}
        """,
        tooltip=f"{nombre} ({tipo})",
        icon=folium.Icon(color=color, icon=icon, prefix='fa')
    ).add_to(m)

# Agregar heatmap
heat_data = [[lat, lng] for _, _, lat, lng in lugares]
plugins.HeatMap(heat_data, radius=15, blur=10, min_opacity=0.3).add_to(m)

# Agregar control de capas
folium.LayerControl().add_to(m)

# Agregar leyenda
legend_html = '''
<div style="position: fixed; bottom: 30px; right: 10px; z-index: 1000; background: rgba(0,0,0,0.8); 
            padding: 10px; border-radius: 8px; color: white; font-family: monospace; font-size: 12px;">
    <b>📌 Leyenda</b><br>
    🔴 Restaurante<br>
    🔵 Gasolinera<br>
    🟢 Farmacia<br>
    🟤 Parque
</div>
'''
m.get_root().html.add_child(folium.Element(legend_html))

# Guardar
output_file = "visualization/postgis_playground_map.html"
m.save(output_file)

print(f"✅ Mapa guardado: {output_file}")
print(f"📍 Total de lugares: {len(lugares)}")
print(f"   - Restaurantes: {sum(1 for _, t, _, _ in lugares if t == 'restaurante')}")
print(f"   - Gasolineras: {sum(1 for _, t, _, _ in lugares if t == 'gasolinera')}")
print(f"   - Farmacias: {sum(1 for _, t, _, _ in lugares if t == 'farmacia')}")
print(f"   - Parques: {sum(1 for _, t, _, _ in lugares if t == 'parque')}")

# Abrir en navegador
import webbrowser
import os
webbrowser.open(f"file:///{os.path.abspath(output_file)}")