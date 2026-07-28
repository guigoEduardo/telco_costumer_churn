SELECT 
    Contract AS Service_Profile,
    ROUND(AVG(probabilidade_churn) * 100, 2) AS Average_Churn_Rate,
    COUNT(*) AS Total_costumers
FROM customers_com_previsoes
GROUP BY Contract
ORDER BY Average_Churn_Rate DESC;