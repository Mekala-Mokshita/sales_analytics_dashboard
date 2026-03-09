import pandas as pd
df=pd.read_csv("data/sales_data.csv")
print(df.head())

#Clean the Data
df=df.dropna() #missing values
df=df.drop_duplicates() #duplicate rows
print(df.info())

#convert Date Column
df["Date"]=pd.to_datetime(df["Date"])  #to understand the date format  or it considered as text

#analyze the Data
#--Total Sales
total_sales=df["Sales"].sum()
print("Total Sales:",total_sales)

#--Sales by Region
sales_region=df.groupby("Region")["Sales"].sum()
print(sales_region)


#--Sales by Product
sales_product=df.groupby("Product")["Sales"].sum()
print(sales_product)

#Create Graphs
import matplotlib.pyplot as plt
sales_region.plot(kind="bar")
plt.title("Sales by Region")
plt.show()

#command used to execute is python analysis.py