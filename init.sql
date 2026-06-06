-- ============================================
-- POSTGIS PLAYGROUND - Inicialización
-- ============================================

-- Extensión PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;

-- ============================================
-- TABLA: lugares (puntos de interés)
-- ============================================

CREATE TABLE lugares (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    tipo VARCHAR(50),
    direccion VARCHAR(200),
    geom GEOMETRY(Point, 4326) -- SRID 4326 = WGS84 (lat/lon)
);

-- Índice espacial GIST
CREATE INDEX idx_lugares_geom ON lugares USING GIST (geom);

-- ============================================
-- DATOS DE EJEMPLO (Caracas, Venezuela)
-- ============================================

-- Restaurantes
INSERT INTO lugares (nombre, tipo, direccion, geom) VALUES
('Restaurante El Coche', 'restaurante', 'Av. Francisco de Miranda', ST_SetSRID(ST_MakePoint(-66.857, 10.496), 4326)),
('Pizzeria Trattoria', 'restaurante', 'La Castellana', ST_SetSRID(ST_MakePoint(-66.859, 10.497), 4326)),
('Sushi Club', 'restaurante', 'Las Mercedes', ST_SetSRID(ST_MakePoint(-66.867, 10.481), 4326)),
('Arepera El Llano', 'restaurante', 'Sabana Grande', ST_SetSRID(ST_MakePoint(-66.874, 10.491), 4326)),
('Café Paris', 'restaurante', 'Chacao', ST_SetSRID(ST_MakePoint(-66.852, 10.495), 4326));

-- Gasolineras
INSERT INTO lugares (nombre, tipo, direccion, geom) VALUES
('PDVSA La Castellana', 'gasolinera', 'La Castellana', ST_SetSRID(ST_MakePoint(-66.855, 10.493), 4326)),
('PDVSA Las Mercedes', 'gasolinera', 'Las Mercedes', ST_SetSRID(ST_MakePoint(-66.870, 10.483), 4326)),
('PDVSA Chacao', 'gasolinera', 'Chacao', ST_SetSRID(ST_MakePoint(-66.848, 10.496), 4326));

-- Farmacias
INSERT INTO lugares (nombre, tipo, direccion, geom) VALUES
('Farmacia El Ávila', 'farmacia', 'La Castellana', ST_SetSRID(ST_MakePoint(-66.860, 10.494), 4326)),
('Farmacia Locatel', 'farmacia', 'Chacao', ST_SetSRID(ST_MakePoint(-66.851, 10.495), 4326));

-- Parques
INSERT INTO lugares (nombre, tipo, direccion, geom) VALUES
('Parque del Este', 'parque', 'Los Dos Caminos', ST_SetSRID(ST_MakePoint(-66.830, 10.493), 4326)),
('Parque Los Caobos', 'parque', 'Sabana Grande', ST_SetSRID(ST_MakePoint(-66.878, 10.498), 4326));

-- ============================================
-- TABLA: zonas (polígonos de distritos)
-- ============================================

CREATE TABLE zonas (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50),
    geom GEOMETRY(Polygon, 4326)
);

CREATE INDEX idx_zonas_geom ON zonas USING GIST (geom);

-- Distritos como polígonos aproximados
INSERT INTO zonas (nombre, geom) VALUES
('La Castellana', ST_SetSRID(ST_GeomFromText('POLYGON((-66.865 10.490, -66.855 10.490, -66.855 10.500, -66.865 10.500, -66.865 10.490))'), 4326)),
('Las Mercedes', ST_SetSRID(ST_GeomFromText('POLYGON((-66.875 10.478, -66.865 10.478, -66.865 10.488, -66.875 10.488, -66.875 10.478))'), 4326)),
('Chacao', ST_SetSRID(ST_GeomFromText('POLYGON((-66.855 10.492, -66.845 10.492, -66.845 10.502, -66.855 10.502, -66.855 10.492))'), 4326));

-- ============================================
-- VISTAS ÚTILES
-- ============================================

-- Vista de todos los puntos con coordenadas legibles
CREATE VIEW v_lugares_coords AS
SELECT 
    id, nombre, tipo,
    ST_X(geom) as longitud,
    ST_Y(geom) as latitud,
    geom
FROM lugares;

-- ============================================
-- FUNCIONES DEMOSTRATIVAS
-- ============================================

-- Función para encontrar lugares cerca de un punto
CREATE OR REPLACE function lugares_cerca(
    lat float, 
    lng float, 
    radio_mts int DEFAULT 1000
)
RETURNS TABLE (
    nombre VARCHAR(100),
    tipo VARCHAR(50),
    distancia_mts float
) AS $$
BEGIN
    RETURN QUERY
    SELECT 
        l.nombre,
        l.tipo,
        ST_Distance(l.geom, ST_SetSRID(ST_MakePoint(lng, lat), 4326)) * 111320 as distancia_mts
    FROM lugares l
    WHERE ST_DWithin(l.geom, ST_SetSRID(ST_MakePoint(lng, lat), 4326), radio_mts / 111320)
    ORDER BY distancia_mts;
END;
$$ LANGUAGE plpgsql;