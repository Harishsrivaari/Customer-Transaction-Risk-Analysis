-- ============================================
-- Customer Transaction Risk Analysis
-- SQL Analysis Queries
-- Author: Harish Srivaari M
-- ============================================

-- 1. Top Spending Categories
SELECT
    category,
    ROUND(SUM(amt),2) AS total_amount
FROM transactions
GROUP BY category
ORDER BY total_amount DESC
LIMIT 10;

-------------------------------------------------

-- 2. Fraud vs Normal Transactions
SELECT
    risk_status,
    COUNT(*) AS total_transactions
FROM transactions
GROUP BY risk_status;

-------------------------------------------------

-- 3. Top 10 Customers by Spending
SELECT
    customer_name,
    ROUND(SUM(amt),2) AS spending
FROM transactions
GROUP BY customer_name
ORDER BY spending DESC
LIMIT 10;

-------------------------------------------------

-- 4. Monthly Revenue Trend
SELECT
    transaction_month,
    ROUND(SUM(amt),2) AS revenue
FROM transactions
GROUP BY transaction_month
ORDER BY transaction_month;

-------------------------------------------------

-- 5. Revenue by Gender
SELECT
    gender,
    ROUND(SUM(amt),2) AS revenue
FROM transactions
GROUP BY gender
ORDER BY revenue DESC;

-------------------------------------------------

-- 6. Average Transaction Value
SELECT
    ROUND(AVG(amt),2) AS average_transaction
FROM transactions;

-------------------------------------------------

-- 7. High Risk Transaction Amount
SELECT
    ROUND(SUM(amt),2) AS high_risk_amount
FROM transactions
WHERE risk_status='High Risk';

-------------------------------------------------

-- 8. Total Revenue
SELECT
    ROUND(SUM(amt),2) AS total_revenue
FROM transactions;

-------------------------------------------------

-- 9. Total Customers
SELECT
    COUNT(DISTINCT customer_name) AS total_customers
FROM transactions;

-------------------------------------------------

-- 10. Fraud Rate
SELECT
    ROUND(
        100.0 *
        SUM(CASE WHEN risk_status='High Risk' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS fraud_rate_percentage
FROM transactions;