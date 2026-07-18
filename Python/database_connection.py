import pandas as pd
import sqlite3


connection = sqlite3.connect(
    "../SQL/transactions.db"
)


print("\n===== TOP SPENDING CATEGORIES =====")


query1 = """

SELECT 
category,
ROUND(SUM(amt),2) AS total_amount

FROM transactions

GROUP BY category

ORDER BY total_amount DESC

LIMIT 10;

"""


result1 = pd.read_sql(
    query1,
    connection
)


print(result1)




print("\n===== FRAUD TRANSACTIONS =====")


query2 = """

SELECT
risk_status,
COUNT(*) AS total_transactions

FROM transactions

GROUP BY risk_status;

"""


result2 = pd.read_sql(
    query2,
    connection
)


print(result2)




print("\n===== TOP CUSTOMERS =====")


query3 = """

SELECT

customer_name,
ROUND(SUM(amt),2) AS spending

FROM transactions

GROUP BY customer_name

ORDER BY spending DESC

LIMIT 10;

"""


result3 = pd.read_sql(
    query3,
    connection
)


print(result3)



print("\n===== MONTHLY REVENUE =====")


query4 = """

SELECT

transaction_month,
ROUND(SUM(amt),2) AS revenue

FROM transactions

GROUP BY transaction_month

ORDER BY transaction_month;

"""


result4 = pd.read_sql(
    query4,
    connection
)


print(result4)


connection.close()


print(
    "\nSQL Analysis Completed Successfully"
)