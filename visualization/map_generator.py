"""
Generador de mapas para visualizar resultados de PostGIS
"""

import os
import folium
from folium import plugins

# Configuración de conexión como string (evita problemas de encoding)
DATABASE_URL = "postgresql://geouser:geopass123@localhost:5432/geodb"

try:
    import psycopg2
    # Intentar con URL
    conn = psycopg2.connect(DATABASE_URL)
    print("✅ Conectado a PostGIS")
except Exception as e:
    print(f"❌ Error: {e}")
    print("\n💡 Solución alternativa: Usando psql directo...")
    
    # Si falla, crear mapa sin conexión a DB (datos de ejemplo)
    print("Generando mapa con datos de ejemplo...")
    
    # Crear mapa centrado en Caracas
    m = folium.Map(location=[10.496, -66.86], zoom_start=13, control_scale=True)
    
    # Datos de ejemplo (mismos del init.sql)
    sample_data = [
        ("Restaurante El Coche", "restaurante", 10.496, -66.857),
        ("Pizzeria Trattoria", "restaurante", 10.497, -66.859),
        ("Sushi Club", "restaurante", 10.481, -66.867),
        ("Arepera El Llano", "restaurante", 10.491, -66.874),
        ("Café Paris", "restaurante", 10.495, -66.852),
        ("PDVSA La Castellana", "gasolinera", 10.493, -66.855),
        ("PDVSA Las Mercedes", "gasolinera", 10.483, -66.870),
        ("PDVSA Chacao", "gasolinera", 10.496, -66.848),
        ("Farmacia El Ávila", "farmacia", 10.494, -66.860),
        ("Farmacia Locatel", "farmacia", 10.495, -66.851),
        ("Parque del Este", "parque", 10.493, -66.830),
        ("Parque Los Caobos", "parque", 10.498, -66.878),
    ]
    
    colors = {
        'restaurante': 'red',
        'gasolinera': 'blue',
        'farmacia': 'green',
        'parque': 'darkgreen'
    }
    
    for nombre, tipo, lat, lng in sample_data:
        color = colors.get(tipo, 'gray')
        folium.Marker(
            location=[lat, lng],
            popup=f"<b>{nombre}</b><br>{tipo}",
            icon=folium.Icon(color=color, icon='info-sign')
        ).add_to(m)
    
    # Agregar heatmap
    heat_data = [[lat, lng] for _, _, lat, lng in sample_data]
    plugins.HeatMap(heat_data, radius=15, blur=10).add_to(m)
    
    # Guardar
    output_file = "visualization/mapa_interactivo.html"
    m.save(output_file)
    print(f"✅ Mapa generado con datos de ejemplo: {output_file}")
    exit(0)

# Si llegamos aquí, la conexión funcionó
cur = conn.cursor()
cur.execute("""
    SELECT nombre, tipo, ST_Y(geom) as lat, ST_X(geom) as lng
    FROM lugares
""")

m = folium.Map(location=[10.496, -66.86], zoom_start=13, control_scale=True)

colors = {
    'restaurante': 'red',
    'gasolinera': 'blue',
    'farmacia': 'green',
    'parque': 'darkgreen'
}

count = 0
for nombre, tipo, lat, lng in cur.fetchall():
    color = colors.get(tipo, 'gray')
    folium.Marker(
        location=[lat, lng],
        popup=f"<b>{nombre}</b><br>{tipo}",
        icon=folium.Icon(color=color, icon='info-sign')
    ).add_to(m)
    count += 1

print(f"📍 Agregados {count} puntos al mapa")

# Agregar heatmap
cur.execute("SELECT ST_Y(geom), ST_X(geom) FROM lugares")
heat_data = [[lat, lng] for lat, lng in cur.fetchall()]
plugins.HeatMap(heat_data, radius=15, blur=10).add_to(m)

folium.LayerControl().add_to(m)

output_file = "visualization/mapa_interactivo.html"
m.save(output_file)
print(f"✅ Mapa guardado en {output_file}")

conn.close()