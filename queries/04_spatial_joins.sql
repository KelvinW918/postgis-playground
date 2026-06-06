-- ============================================
-- QUERY 4: JOINS ESPACIALES
-- ============================================

-- 4.1 Contar lugares por zona
SELECT 
    z.nombre as zona,
    l.tipo,
    COUNT(*) as cantidad
FROM zonas z
JOIN lugares l ON ST_Contains(z.geom, l.geom)
GROUP BY z.nombre, l.tipo
ORDER BY z.nombre, cantidad DESC;

-- 4.2 Encontrar zonas que se intersectan (si tuvieramos más)
SELECT 
    a.nombre as zona1,
    b.nombre as zona2,
    ST_Area(ST_Intersection(a.geom, b.geom)) as interseccion_area
FROM zonas a, zonas b
WHERE a.id < b.id 
    AND ST_Intersects(a.geom, b.geom);