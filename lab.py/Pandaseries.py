# import pandas as pd
# import numpy as np

# np.random.seed(0)
# s1 = pd.Series(np.random.randint(0,10,5), index=list('abcde'))
# s2 = pd.Series({'a':1,'b':2,'c':3,'f':99})
# print(s1+s2, "\n")
# print((s1+s2).fillna(0), "\n")

# np.random.seed(1)
# df = pd.DataFrame(np.random.randint(0,20,(4,3)), columns=['apples','bananas','pears'])
# df['total']=df.sum(1)
# print(df, "\n")
# print(df.describe(),"\n")

# np.random.seed(2)
# df2 = pd.DataFrame({"Team":["A","A","B","B","B","C"],
# "Player":["Alice","Bob","Charlie","David","Eve","Frank"],
# "Points":[10,15,8,20,12,7],"Assists":[5,7,2,6,3,1]})

# print(df2.groupby("Team").sum(),"\n")
# print(df2.groupby("Team").mean(numeric_only=True))










import pandas as pd

# ---------------------------------------
# 1. Creating Series
# ---------------------------------------

print("\n--- Creating Series ---")

# Series from a list
s1 = pd.Series([10, 20, 30, 40, 50])
print("Series s1:\n", s1)

# Series with custom index
s2 = pd.Series([5, 10, 15, 20], index=['a','b','c','d'])
print("\nSeries s2 (custom index):\n", s2)

# Basic operations on Series
print("\n--- Series Operations ---")
print("s1[0] =", s1[0])              # Accessing element
print("s2['b'] =", s2['b'])          # Accessing using label
print("s1 + 5:\n", s1 + 5)           # Arithmetic operation
print("s1 + s2[:4]:\n", s1[:4] + s2) # Series addition (index-wise)

# ---------------------------------------
# 2. Creating DataFrame
# ---------------------------------------

print("\n--- Creating DataFrame ---")

data = {
    'Name': ['Aman', 'Rahul', 'Priya', 'Kiran'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 78, 92, 88]
}

df = pd.DataFrame(data)
print("DataFrame df:\n", df)

# ---------------------------------------
# 3. DataFrame Basic Operations
# ---------------------------------------

print("\n--- DataFrame Operations ---")

print("\nFirst 2 rows:\n", df.head(2))     # head()
print("\nLast 2 rows:\n", df.tail(2))      # tail()
print("\nDescribe():\n", df.describe())    # describe()

print("\nSelecting a column (Age):\n", df['Age'])
print("\nSelecting multiple columns:\n", df[['Name', 'Marks']])

print("\nSelecting row using loc:\n", df.loc[1])  # using index label
print("\nSelecting row using iloc:\n", df.iloc[2])  # using index number

# Adding a new column
df['Result'] = ['Pass', 'Pass', 'Pass', 'Pass']
print("\nAfter adding new column:\n", df)

# Filtering data
print("\nStudents with Marks > 85:\n", df[df['Marks'] > 85])

