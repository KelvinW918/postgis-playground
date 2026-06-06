-- ============================================
-- QUERY 1: PROXIMIDAD (ST_DWithin, ST_Distance)
-- ============================================

-- 1.1 Restaurantes a menos de 1km de un punto
SELECT 
    nombre,
    tipo,
    ST_Distance(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326)) * 111320 as distancia_mts
FROM lugares
WHERE tipo = 'restaurante'
    AND ST_DWithin(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326), 0.01) -- ~1km
ORDER BY distancia_mts;

-- 1.2 Usando la función creada
SELECT * FROM lugares_cerca(10.495, -66.86, 2000);

-- 1.3 Los 3 lugares más cercanos a un punto
SELECT 
    nombre,
    tipo,
    ST_Distance(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326)) * 111320 as distancia_mts
FROM lugares
ORDER BY geom <-> ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326)
LIMIT 3;