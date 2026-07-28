SELECT 
    CASE 
        WHEN probabilidade_churn < 0.3 THEN 'Baixo Risco'
        WHEN probabilidade_churn BETWEEN 0.3 AND 0.7 THEN 'Médio Risco'
        ELSE 'Alto Risco'
    END AS faixa_risco,
    COUNT(*) AS total_clientes
FROM customers_com_previsoes
GROUP BY faixa_risco;