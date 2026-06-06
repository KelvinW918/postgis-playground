-- ============================================
-- QUERY 6: BUFFER Y ZONAS DE INFLUENCIA
-- ============================================

-- 6.1 Crear buffer de 500m alrededor de gasolineras
SELECT 
    nombre,
    ST_Buffer(geom, 0.0045) as buffer_500m  -- 0.0045 grados ~ 500m
FROM lugares
WHERE tipo = 'gasolinera';

-- 6.2 Restaurantes dentro de 500m de gasolineras
SELECT DISTINCT
    g.nombre as gasolinera,
    r.nombre as restaurante_cercano,
    ST_Distance(g.geom, r.geom) * 111320 as distancia_mts
FROM lugares g, lugares r
WHERE g.tipo = 'gasolinera' 
    AND r.tipo = 'restaurante'
    AND ST_DWithin(g.geom, r.geom, 0.0045)  -- 500m
ORDER BY g.nombre, distancia_mts;