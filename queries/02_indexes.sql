-- ============================================
-- QUERY 2: COMPARATIVA DE ÍNDICES
-- ============================================

-- 2.1 Explicar plan de ejecución sin índice (solo para entender)
EXPLAIN ANALYZE
SELECT * FROM lugares
WHERE ST_DWithin(geom, ST_SetSRID(ST_MakePoint(-66.86, 10.495), 4326), 0.01);

-- 2.2 Ver índices existentes
SELECT indexname, indexdef 
FROM pg_indexes 
WHERE tablename = 'lugares';

-- 2.3 Mostrar tamaño de índices
SELECT 
    pg_size_pretty(pg_indexes_size('lugares')) as indice_tamaño,
    pg_size_pretty(pg_relation_size('lugares')) as tabla_tamaño;