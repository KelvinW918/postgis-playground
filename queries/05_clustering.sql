-- ============================================
-- QUERY 5: CLUSTERING Y AGRUPACIÓN
-- ============================================

-- 5.1 Agrupar lugares usando K-Means (en 4 clusters)
SELECT 
    ST_ClusterKMeans(geom, 4) OVER() as cluster_id,
    COUNT(*) as puntos_por_cluster,
    string_agg(nombre, ', ') as lugares
FROM lugares
GROUP BY cluster_id
ORDER BY cluster_id;

-- 5.2 Centro de cada cluster
SELECT 
    cluster_id,
    ST_Centroid(ST_Collect(geom)) as centro_cluster
FROM (
    SELECT 
        ST_ClusterKMeans(geom, 4) OVER() as cluster_id,
        geom
    FROM lugares
) clusters
GROUP BY cluster_id;

-- 5.3 Calcular el convex hull de cada cluster
SELECT 
    cluster_id,
    ST_ConvexHull(ST_Collect(geom)) as area_minima
FROM (
    SELECT 
        ST_ClusterKMeans(geom, 4) OVER() as cluster_id,
        geom
    FROM lugares
) clusters
GROUP BY cluster_id;