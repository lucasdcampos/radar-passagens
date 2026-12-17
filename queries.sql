-- menor preço e preço médio
SELECT 
    r.origem,
    r.destino,
    ROUND(MIN(p.preco), 2) AS menor_preco,
    ROUND(AVG(p.preco), 2) AS preco_medio
FROM precos p
JOIN voos v ON p.voo_id = v.id
JOIN rotas r ON v.rota_id = r.id
GROUP BY r.id, r.origem, r.destino
ORDER BY preco_medio ASC;

-- tendencia
WITH ref AS (
    SELECT MAX(data) AS ultima_data FROM precos
),
medias AS (
    SELECT
        r.origem,
        r.destino,
        AVG(CASE WHEN p.data > date(ref.ultima_data, '-15 days') THEN p.preco END) AS media_recente,
        AVG(CASE WHEN p.data <= date(ref.ultima_data, '-15 days') AND p.data > date(ref.ultima_data, '-30 days') THEN p.preco END) AS media_anterior
    FROM precos p
    JOIN voos v ON p.voo_id = v.id
    JOIN rotas r ON v.rota_id = r.id
    CROSS JOIN ref
    GROUP BY r.id, r.origem, r.destino
)
SELECT
    origem,
    destino,
    ROUND(media_anterior, 2) AS media_15d_anterior,
    ROUND(media_recente, 2) AS media_15d_recente,
    CASE
        WHEN media_recente < media_anterior * 0.97 THEN 'Caindo'
        WHEN media_recente > media_anterior * 1.03 THEN 'Subindo'
        ELSE 'Estável'
    END AS tendencia
FROM medias;

-- analise do preço
-- preço considerado bom quando o menor valor na data mais recente está pelo menos 10% abaixo da média dos últimos 30 dias daquela rota.
WITH ref AS (
    SELECT MAX(data) AS ultima_data FROM precos
),
media_30d AS (
    SELECT
        r.id AS rota_id,
        r.origem,
        r.destino,
        AVG(p.preco) AS media_30d
    FROM precos p
    JOIN voos v ON p.voo_id = v.id
    JOIN rotas r ON v.rota_id = r.id
    CROSS JOIN ref
    WHERE p.data >= date(ref.ultima_data, '-30 days')
    GROUP BY r.id, r.origem, r.destino
),
preco_atual AS (
    SELECT
        r.id AS rota_id,
        MIN(p.preco) AS menor_preco_atual
    FROM precos p
    JOIN voos v ON p.voo_id = v.id
    JOIN rotas r ON v.rota_id = r.id
    CROSS JOIN ref
    WHERE p.data = ref.ultima_data
    GROUP BY r.id
)
SELECT
    m.origem,
    m.destino,
    ROUND(a.menor_preco_atual, 2) AS preco_atual,
    ROUND(m.media_30d, 2) AS media_30d,
    ROUND(((a.menor_preco_atual - m.media_30d) / m.media_30d) * 100, 1) AS diferenca_pct,
    CASE
        WHEN a.menor_preco_atual <= m.media_30d * 0.90 THEN 'Bom preço'
        ELSE 'Preço normal'
    END AS status
FROM media_30d m
JOIN preco_atual a ON m.rota_id = a.rota_id;