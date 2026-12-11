SELECT category, sub_category,
       COUNT(DISTINCT order_id) AS orders,
       SUM(quantity)            AS units,
       ROUND(SUM(sales), 0)     AS gmv,
       ROUND(SUM(profit), 0)    AS gross_profit,
       ROUND(AVG(discount), 2)  AS avg_discount
FROM superstore
GROUP BY category, sub_category
ORDER BY gmv DESC;