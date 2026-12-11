SELECT 
    date_format(trans_date, '%Y-%m') as month, 
    country, 
    count(*) AS trans_count, 
    sum(amount) AS trans_total_amount, 
    count(if(state = 'approved', 1, NULL)) AS approved_count,
    sum(if(state = 'approved', amount, 0)) AS approved_total_amount
FROM transactions
GROUP BY month, country