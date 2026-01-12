Pandas / Numpy / Matplotlib / Seaborn Data Manipulation Methods Cheat Sheet

---

# Import Statements

import pandas as pd  # import pandas
import numpy as np  # import numpy
import matplotlib.pyplot as plt  # plotting library
import seaborn as sns  # statistical plots

---

# 1. Core Data Structures

* Series  # 1D labeled array
* DataFrame  # 2D table

# 2. Reading / Writing Data

* pd.read_csv()  # read CSV file
* pd.read_excel()  # read Excel file
* pd.read_json()  # read JSON file
* df.to_csv()  # save to CSV
* df.to_excel()  # save to Excel

# 3. Inspecting Data

* df.head()  # first 5 rows
* df.tail()  # last 5 rows
* df.info()  # data types info
* df.describe()  # summary stats
* df.shape  # rows x columns
* df.columns  # column names
* df.dtypes  # data types

# 4. Selecting Columns / Rows

* df['Column']  # single column
* df[['Col1','Col2']]  # multiple columns
* df.iloc[]  # row by position
* df.loc[]  # row by label

# 5. Filtering / Conditional Selection

* df[df['Age']>30]  # age > 30
* df[(df['Age']>30) & (df['Gender']=='M')]  # multiple conditions
* df['Name'].str.contains('John')  # string filter

# 6. Creating / Modifying Columns

* df['TotalPrice'] = df['Quantity']*df['PricePerUnit']  # calculate column
* df['AgeGroup'] = df['Age'].apply(segment_by_age)  # custom function
* df['Category'] = df['ProductName'].map({'Apple':'Fruit'})  # map values
* df['NewCol'] = np.where(df['Col']>100,'High','Low')  # conditional column

# 7. Handling Missing Values

* df.isnull().sum()  # count missing
* df.dropna()  # drop missing rows
* df.fillna(0)  # fill missing
* df['Col'].fillna(df['Col'].mean(), inplace=True)  # fill with mean

# 8. Aggregation & Grouping

* df.groupby('Col')['OtherCol'].sum()  # sum by group
* df.groupby(['Col1','Col2'])['Col3'].sum()  # multi-group sum
* df.groupby('Col').agg({'Col2':'sum','Col3':'mean'})  # multiple agg
* sum(), mean(), count(), max(), min(), median(), std(), nunique()  # stats

# 9. Sorting

* df.sort_values('Col')  # ascending sort
* df.sort_values('Col', ascending=False)  # descending sort
* df.sort_values(['Col1','Col2'], ascending=[True,False])  # multi-sort

# 10. Removing Duplicates

* df.drop_duplicates()  # remove duplicates
* df.drop_duplicates(subset=['Col1','Col2'])  # subset duplicates

# 11. Merging / Joining / Concatenating

* pd.merge(df1, df2, on='Key', how='inner')  # merge tables
* pd.concat([df1, df2])  # vertical concat
* pd.concat([df1, df2], axis=1)  # horizontal concat

# 12. Reshaping Data

* df.pivot(index='Age', columns='Month', values='TotalPrice')  # pivot table
* df.pivot_table(index='AgeGroup', columns='Month', values='TotalPrice', aggfunc='sum', fill_value=0)  # pivot with agg
* df.melt(id_vars=['ID'], value_vars=['Q1','Q2'])  # wide to long

# 13. Applying Functions

* df['Col'].apply(lambda x: x*2)  # element-wise apply
* df['Col'].map({'A':1,'B':2})  # map values
* df.apply(np.sqrt)  # apply to DataFrame

# 14. String Operations

* df['Col'].str.lower()  # lowercase
* df['Col'].str.upper()  # uppercase
* df['Col'].str.strip()  # remove spaces
* df['Col'].str.replace('old','new')  # replace text
* df['Col'].str.contains('text')  # search text

# 15. Date / Time Operations

* df['Date'] = pd.to_datetime(df['Date'])  # convert datetime
* df['Year'] = df['Date'].dt.year  # extract year
* df['Month'] = df['Date'].dt.month  # extract month
* df['Day'] = df['Date'].dt.day  # extract day
* df['Weekday'] = df['Date'].dt.day_name()  # day name

# 16. Visualization

## Matplotlib

* plt.plot()  # line plot
* plt.bar()  # bar chart
* plt.hist()  # histogram
* plt.scatter()  # scatter plot
* plt.show()  # display plot

## Seaborn

* sns.lineplot()  # line plot
* sns.barplot()  # bar chart
* sns.scatterplot()  # scatter plot
* sns.boxplot()  # box plot
* sns.heatmap()  # correlation heatmap

# 17. Statistical Operations

* df['Col'].mean()  # mean value
* df['Col'].median()  # median value
* df['Col'].std()  # standard deviation
* df['Col'].min()  # minimum value
* df['Col'].max()  # maximum value
* df['Col'].quantile(0.25)  # percentile

# 18. Sampling / Shuffling

* df.sample(5)  # random rows
* df.sample(frac=0.1)  # random fraction
* df.sample(frac=1).reset_index(drop=True)  # shuffle all

# 19. Conditional / Lambda based new column

* df['HighPrice'] = df['PricePerUnit'].apply(lambda x: 'Yes' if x>100 else 'No')  # condition

# 20. Export / Save

* df.to_csv()  # save CSV
* df.to_excel()  # save Excel
* df.to_json()  # save JSON

# Extra Useful Techniques

* df.value_counts()  # count unique
* df.nunique()  # number unique
* df.corr()  # correlation
* df.duplicated()  # check duplicates
* df.reset_index()  # reset index
* df.set_index('Column')  # set index
* df.astype()  # change type
* np.where()  # conditional values
* df.query()  # filter with string
