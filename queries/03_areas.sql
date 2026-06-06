-- ============================================
-- QUERY 3: ÁREAS, PERÍMETROS Y CENTROIDES
-- ============================================

-- 3.1 Calcular área y perímetro de cada zona
SELECT 
    nombre,
    ST_Area(geom::geography) as area_m2,
    ST_Area(geom::geography) / 10000 as area_hectareas,
    ST_Perimeter(geom::geography) as perimetro_mts,
    ST_Centroid(geom) as centro
FROM zonas;

-- 3.2 Encontrar zona que contiene un punto
SELECT z.nombre
FROM zonas z
WHERE ST_Contains(z.geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326));

-- 3.3 Puntos dentro de una zona
SELECT l.nombre, l.tipo
FROM lugares l, zonas z
WHERE z.nombre = 'La Castellana'
    AND ST_Contains(z.geom, l.geom);