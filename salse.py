import pandas as pd 

from google.colab import files
uploaded = files.upload()

df =pd.read_excel('/content/Cleaned_salse.xlsx')

df.head()

df['Sales_Amount'] = df['Sales_Amount'].fillna(df['Sales_Amount'].median())

df['Discount'] = df['Discount'].fillna(df['Discount'].median())

highest_discount_price = df['discountprice'].max()

df['discountprice'] = df['discountprice'].fillna(df['discountprice'].median())

df['Customer_Gender'] = df['Customer_Gender'].fillna(df['Customer_Gender'].median())

df['higest_discountprice']=df['discountprice']*(df['Discount']/100)

df['highest_sales_region']= df.groupby('Sales_Region')['Sales_Amount'].sum().idxmax()

df['average_age']= df['Customer_Age'].mean()

df['highest_sales_category']= df.groupby('Product_Category')['Sales_Amount'].sum().idxmax()

df.to_excel('Cleaned_salse package.xlsx', index=False)

from google.colab import files
files.download('Cleaned_salse package.xlsx')
