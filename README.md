# 🗺️ PostGIS Playground

<div align="center">

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql)
![PostGIS](https://img.shields.io/badge/PostGIS-3.4-3DA639?style=for-the-badge&logo=postgresql)
![Docker](https://img.shields.io/badge/Docker-28.0-2496ED?style=for-the-badge&logo=docker)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![Folium](https://img.shields.io/badge/Folium-Map-77B829?style=for-the-badge)

**Laboratorio interactivo de consultas geoespaciales con PostGIS**

</div>

## 🎯 ¿Qué es este proyecto?

Un **laboratorio práctico** para aprender y demostrar funcionalidades geoespaciales con PostGIS, incluyendo:

| Módulo | Descripción |
|--------|-------------|
| 📍 **Proximidad** | Encontrar puntos cercanos con `ST_DWithin` y `ST_Distance` |
| 🗺️ **Áreas** | Calcular áreas, perímetros y centroides |
| 🔍 **Índices** | Comparativa GIST vs B-Tree |
| 📊 **Clustering** | Agrupación espacial con K-Means |
| 🔄 **Joins** | Relaciones espaciales entre tablas |
| 📈 **Buffer** | Zonas de influencia y análisis |

## 🗺️ Mapa interactivo

![Mapa](visualization/postgis_playground_map.png)

*Mapa generado con Folium mostrando lugares de interés en Caracas*

## 📊 Datos de ejemplo

| Tipo | Cantidad |
|------|----------|
| 🍽️ Restaurantes | 5 |
| ⛽ Gasolineras | 3 |
| 💊 Farmacias | 2 |
| 🌳 Parques | 2 |

## 🛠️ Stack tecnológico

| Componente | Tecnología |
|-----------|-----------|
| **Base de datos** | PostgreSQL 16 + PostGIS 3.4 |
| **Orquestación** | Docker Compose |
| **Queries** | SQL espacial |
| **Visualización** | Folium + Leaflet |

## 🚀 Ejecutar localmente

### Requisitos
- Docker Desktop
- Python 3.11+

### Paso a paso

```bash
# 1. Clonar
git clone https://github.com/KelvinW918/postgis-playground.git
cd postgis-playground

# 2. Levantar PostGIS
docker-compose up -d

# 3. Verificar datos
docker exec -it postgis_playground psql -U geouser -d geodb -c "SELECT COUNT(*) FROM lugares;"

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Generar mapa
python visualization/mapa_final.py

📝 Queries demostrativas
Proximidad (lugares a menos de 1km)
sql
SELECT nombre, tipo, 
       ST_Distance(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326)) * 111320 as distancia_mts
FROM lugares
WHERE ST_DWithin(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326), 0.01)
ORDER BY distancia_mts;
Clustering espacial
sql
SELECT ST_ClusterKMeans(geom, 4) OVER() as cluster_id, COUNT(*), string_agg(nombre, ', ')
FROM lugares
GROUP BY cluster_id;
Zonas de influencia (Buffer)
sql
SELECT nombre, ST_Buffer(geom, 0.0045) as buffer_500m
FROM lugares
WHERE tipo = 'gasolinera';
📁 Estructura
text
postgis-playground/
├── docker-compose.yml      # PostGIS + pgAdmin
├── init.sql                # Tablas, datos, funciones
├── queries/
│   ├── 01_proximity.sql
│   ├── 02_indexes.sql
│   ├── 03_areas.sql
│   ├── 04_spatial_joins.sql
│   ├── 05_clustering.sql
│   └── 06_buffer_analysis.sql
├── visualization/
│   └── mapa_final.py       # Generador de mapas
└── README.md
👤 Autor
Kelvin W.
Systems Engineer · Geospatial Specialist

https://img.shields.io/badge/GitHub-KelvinW918-181717?style=flat-square&logo=github
https://img.shields.io/badge/LinkedIn-kelvin--williams-0A66C2?style=flat-square&logo=linkedin

📄 Licencia
MIT