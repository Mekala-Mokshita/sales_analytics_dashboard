import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("data/sales_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])   #converting string to datetime format

# -----------------------------
# Dashboard Title
# -----------------------------
st.title("Sales Analytics Dashboard")  #lager heading

# -----------------------------
# KPI Metrics:-Key Performance Indicator
# -----------------------------
total_sales = df["Sales"].sum()  #adding all values in sales column
avg_sales = df["Sales"].mean()   #average of values
total_products = df["Product"].nunique() #count of no.of unique products

col1, col2, col3 = st.columns(3)   #we r creating layout for below sum,avg,count

col1.metric("Total Sales", f"${total_sales:,.0f}") #metric show imp summary
col2.metric("Average Sales", f"${avg_sales:,.2f}")
col3.metric("Total Products", total_products)

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("Dataset Preview") #small heading
st.dataframe(df.head())       #top part of dataset

# -----------------------------
# Sales by Region
# -----------------------------
st.subheader("Sales by Region")

sales_region = df.groupby("Region")["Sales"].sum()  #groupby region and sum in each region

st.bar_chart(sales_region)

# -----------------------------
# Region Filter
# -----------------------------
st.subheader("Product Sales by Selected Region")

region = st.selectbox("Select Region", df["Region"].unique()) #dropdown of unique regions

filtered = df[df["Region"] == region]  #filter rows acc to selected region

product_sales = filtered.groupby("Product")["Sales"].sum() #group by product ,sum by sales 

st.bar_chart(product_sales)

# -----------------------------
# Monthly Sales Trend
# -----------------------------
st.subheader("Sales Trend Over Time")

monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum() #extract month,grp by month,sum sales (here month becomes index)
monthly_sales.index = monthly_sales.index.astype(str) #month index to string format

st.line_chart(monthly_sales)

# -----------------------------
# Top 5 Products
# -----------------------------
st.subheader("Top 5 Selling Products")

top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5) #groupby product,sum /total sales,sort_values highest at first

st.bar_chart(top_products)

# -----------------------------
# Sales by Category (Bar Chart)
# -----------------------------
st.subheader("Sales by Category")

category_sales = df.groupby("Category")["Sales"].sum() #group by category and sales total

st.bar_chart(category_sales)

# -----------------------------
# Category Distribution (Pie Chart - Matplotlib)
# -----------------------------
st.subheader("Sales Distribution by Category")

fig1, ax1 = plt.subplots()  #fig : the whole chart area ; ax : the plotting area inside the chart 

ax1.pie(     #creates pie chart
    category_sales,
    labels=category_sales.index,   #category names
    autopct="%1.1f%%",             #shows percentage
    startangle=90                  #rotate chart
)

ax1.axis("equal")                 #ensures pie cahrt is perfecr circle

st.pyplot(fig1)                   #displays in dashboard way

# -----------------------------
# Correlation Heatmap (Seaborn)
# -----------------------------
st.subheader("Correlation Heatmap")

corr = df.corr(numeric_only=True)     #correlation btw numeric columns

fig2, ax2 = plt.subplots()

sns.heatmap(
    corr,
    annot=True,                #shows numbers
    cmap="coolwarm",           #color style
    ax=ax2
)

st.pyplot(fig2)

# -----------------------------
# Download Dataset Button
# -----------------------------
st.subheader("Download Data")

st.download_button(
    label="Download Dataset",
    data=df.to_csv(index=False),   #dataframe into csv file
    file_name="sales_data.csv",
    mime="text/csv"
)