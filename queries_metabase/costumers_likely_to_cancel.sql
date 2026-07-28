SELECT COUNT(*) AS total_clientes_risco 
FROM customers_com_previsoes 
WHERE probabilidade_churn > 0.7;