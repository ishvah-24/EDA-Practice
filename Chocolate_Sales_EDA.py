import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#EDA
# Load data
df = pd.read_csv('Chocolate Sales (2).csv')
print(df.head())

# Understanding the data
print("df shape: ", df.shape ,"\n")
print("df columns: ", df.columns, "\n")
print("Describe: ", df.describe(),"\n")
print("Data types: \n", df.dtypes,"\n")

# Cleaning the dataframe
print("Total Duplicate rows: ", df.duplicated().sum())
print("Total Null value rows: ", df.isna().sum(), "\n")

# Transforming data
# Converting Date columns from string to dateTime
df['Date'] = pd.to_datetime(
                             df['Date'].astype(str).
                             str.strip()
                            ,dayfirst=True, errors='coerce'
                            )

# Converting Amount column from string to numeric format
df['Amount'] = pd.to_numeric(
                            df['Amount'].astype(str).
                            #Removing the string values from the amount column
                            str.replace(',', '')
                            .str.replace('$', '')
                            ,errors='coerce'
                            )

# Gathering more information about the numerical data

# Understanding the distribution of the amount column
ax = df['Amount'].plot(kind='hist', bins= 50)
ax.set_title("Distribution of financial data")
plt.xlabel("Amount in $")
plt.ylabel("Frequency of amounts")
plt.show()

# Boxes Shipped distribution
ax = df['Boxes Shipped'].plot(kind='kde')
ax.set_title("Distribution of Boxes Shipped")
plt.xlabel("Boxes Shipped")
plt.xlabel("Frequency of Boxes Shipped")
plt.show()

# Identifying the relationship between boxes shipped and the amount
plot = sns.scatterplot(data = df,
                       x='Boxes Shipped',
                       y='Amount',
                       hue='Product',
                       )
plt.show()


#Extracting insights to the data
revenue_per_country = (
    df
    .groupby('Country', as_index=False)['Amount']
    .sum()
)

print("Revenue: \n" ,revenue_per_country, "\n")

revenue_per_product =(df.groupby('Product', as_index=False)['Amount'].sum())

revenue_per_year = (df.groupby(pd.Grouper(key='Date', freq='ME'))['Amount'].sum())

product_popularity = df.groupby('Product', as_index=False)['Boxes Shipped'].sum()

sales_person_performance = df.groupby('Sales Person', as_index=False)['Amount'].sum()

country_shipped = df.groupby('Country', as_index=False)['Boxes Shipped'].sum()
print(country_shipped)

revenue_per_product_date = (df.groupby(['Date', 'Product'], as_index=False)['Amount'].sum())

highest_selling_product_per_country = (
    df
    .groupby(['Country', 'Product'], as_index=False)['Amount']
    .sum()
    .loc[
        lambda x: x.groupby('Country')['Amount'].idxmax()
    ]
)

#================PLOTS======================#
# 1. Revenue per country bar plot
plot = sns.barplot(data = revenue_per_country,
                   x='Country',
                   y='Amount',
                   hue = 'Country',
                   palette = 'flare',
                   legend=True
                )
plot.set_facecolor('pink')
plot.set_title('Revenue Per Country')
plot.set_xlabel('Country')
plot.set_ylabel('Revenue')
plot.ticklabel_format(style='plain', axis='y')
plt.tight_layout
plt.show()

# 2. Revenue per product bar plot
plot = sns.barplot(data = revenue_per_product,
                   x='Product',
                   y='Amount',
                   hue = 'Product',
                   palette = 'flare',
                   legend=True
                )

plot.set_facecolor('black')
plot.set_title('Top 5 Products')
plot.set_xlabel('Product')
plot.set_ylabel('Revenue')
plot.tick_params(axis='x', labelrotation=45)
plot.ticklabel_format(style='plain', axis='y')
plt.xticks(ha='right')
plt.show()


# 3. Revenue Per Year plot
plot = sns.lineplot(data = revenue_per_year.reset_index(),
                   x='Date',
                   y='Amount',
                )
plot.set_title('Revenue Per Year')
plot.set_xlabel('Date')
plot.set_ylabel('Revenue')
plot.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()

# 4. Sales Person Performance based on revenue made
plot = sns.barplot(data = sales_person_performance,
                   x='Sales Person',
                   y='Amount',
                   hue = 'Sales Person',
                   palette = 'coolwarm',
                   legend=False
                )
plot.set_facecolor('black')
plot.set_title('Revenue per Sales Person')
plot.set_xlabel('Sales Person')
plot.set_ylabel('Revenue')
plot.tick_params(axis='x', labelrotation=45)
plt.xticks(ha='right')
plot.ticklabel_format(style='plain', axis='y')
plt.show()

# 5. Popular Products for each reason

ax = sns.barplot(
    data=highest_selling_product_per_country,
    x='Country',
    y='Amount',
    hue='Product'
)
plt.show()

#===============KEY INSIGHTS===============#
# 1. The revenue that was generated, increased by a steady rate per year indicating growth in this sector
# 2. Many countries export rate where made up by a majority of a specific product showing dependence on those products
# 3. There peak periods of times throughout the year, where sales increase indicating a sudden demand
# 4. 3 salesman make up for the majority of the profit
# 5. Majority of the orders made where between $0 - $10000