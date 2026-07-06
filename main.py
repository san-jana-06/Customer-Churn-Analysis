#import libaraies
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3 # store data in database

df=pd.read_csv(r"C:\Users\Lenovo\Downloads\archive\Customer-Churn-Records.csv")
# print(df.duplicated().sum())
# print(df.head())
# print(df.columns)
#import database
conn=sqlite3.connect("customer_churn.db")
# store csv files into database
df.to_sql(
    "customer_churn",conn,
    if_exists="replace",
    index=False
)
# check table

sql_query="""
SELECT*
FROM  customer_churn;
"""
tables=pd.read_sql(sql_query,conn)
# print(tables)

# start data analysis
# basic information
# tables.info()
# missing values
# tables.isnull().sum()
# churn distribution
churn=tables["Exited"].value_counts()
plt.pie(churn,labels=["Stayed","Churned"],autopct="%1.1f%%")
plt.title("Customer Churn Distribution")
# plt.show()

df=pd.read_sql("""
SELECT * FROM customer_churn;""",conn)
# print(df.columns)
# print(df.info())
# print(df.shape)


sns.countplot(x="Exited",data=df)
plt.title("Customer Churn Distribution")
# plt.show()

sns.kdeplot(data=df,x="Balance",Fill=True)
plt.title("Balance Distribution")
tables=pd.read_sql("""
SELECT COUNT(*) AS Total_Customers 
                  FROM customer_churn;""",conn)
# print(tables)
tables=pd.read_sql("""
SELECT COUNT(*) AS churned
                   FROM customer_churn
                   WHERE Exited=1;""",conn)

pd.read_sql("""SELECT Gender,COUNT(*) AS Customers,
                   SUM(Exited) AS Churned
                   FROM customer_churn
                   GROUP BY Gender;""",conn)


table=pd.read_sql("""
SELECT Geography,COUNT(*) AS Customer,
                  SUM(Exited) AS Churned 
                   FROM customer_churn
                   GROUP BY Geography;""",conn)
# print(table)
plt.figure(figsize=(6,6))
sns.barplot(x="Geography",y="Churned",data=table)
plt.title("Geograpgy-wise Churn")

# plt.show()

pd.read_sql("""
SELECT AVG(CreditScore) AS Avg_CreditScore
            FROM customer_churn;""",conn)


Active_table=pd.read_sql("""
SELECT IsActiveMember,COUNT(*) AS Customers
                          FROM customer_churn 
                         GROUP BY IsActiveMEmber;""",conn)
# print(Active_table)
plt.figure(figsize=(8,8))
sns.barplot(data=Active_table,x="IsActiveMember",y="Customers")
plt.title("Active vs Inactive Members")
# plt.show()

tab=pd.read_sql("""
SELECT Surname,Balance 
            FROM customer_churn 
            ORDER BY  Balance DESC
            LIMIT 10;""",conn)
# print(tab)
salary_df=pd.read_sql("""
SELECT Geography,AVG(EstimatedSalary) AS AvgSalary
                      FROM customer_churn
                      GROUP BY Geography;""",conn)
# print(salary_df)

product_table=pd.read_sql("""
SELECT NumOfProducts,COUNT(*) AS Customers,
                          SUM(Exited) AS Churned 
                   FROM customer_churn
                   GROUP BY NumOfProducts; """,conn)
plt.figure(figsize=(6,7))
sns.barplot(data=product_table,x="NumOfProducts",y="Churned")
plt.title("NUM OF PRODUCTS")
# plt.show()

credit_table=pd.read_sql("""
SELECT
                          CASE
                          WHEN CreditScore<500 THEN "Poor"
                          WHEN CreditScore BETWEEN 500 AND 700 THEN 'Average'
                          ELSE 'Good'
                          END AS Credit_Category,
                          COUNT(*) AS Customers,
                          SUM(Exited) AS Churned
                          FROM customer_churn
                          GROUP BY Credit_Category;""",conn)
# print(creadit_table)
plt.figure(figsize=(6,8))
sns.barplot(data=credit_table,x="Credit_Category",y="Churned")
plt.title("Credit Score Category vs Churn")
# plt.show()


plt.figure(figsize=(10,8))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")
plt.title("Correlation. Matrix")
# plt.show()

