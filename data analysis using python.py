import pandas as pd
#df = pd.read_csv("C:/Users/princ/OneDrive/Documents/AI DATA/Sales_Data.csv")
df = pd.read_csv("C:/Users/princ/OneDrive/Documents/AI DATA/Data sets/cleaned_sales.csv")
'''


#display fierst 5 row
#print(df.tail())

#display number of rows and columns
print(df.shape)

#display column names
print(df.columns)

#display dataset info
print(df.info())


#selecting columns
print(df["Quantity"])

#selecting multiple columns
print(df[["Quantity","Category"]])


#filtering data
high_quantity = df[df["Quantity"] > 2]

print(high_quantity)


##BASIC STATISTICS

#DISPLAY BASIC STATISTICS
print(df.describe())


#Missing values
print(df.isnull().sum())

#Average quantity sold
print(df["UnitPrice"].mean())


#Maximum values
#Highest quantity sold
print(df["Quantity"].max())

#Highest sales
print(df["SalesAmount"].max())

# Count Records
print(df["UnitPrice"].count())

# Unique Values
print(df["Product"].unique())


#Most sold payment methods
print(df["PaymentMethod"].value_counts())

#Most popular regions
print(df["Region"].value_counts())

#Most popular Product
print(df["Product"].value_counts())



#Sorting Data

#HANDLING MISSING VALUES

#Finding missing value

# Find missing value
print(df.isnull())

# Count missing values
print(df.isnull().sum())


'''
# Replace missing Values with zero
df["UnitPrice"] = df["UnitPrice"].fillna(0)

df["Discount"] = df["Discount"].fillna(0)

df["PaymentMethod"] = df["PaymentMethod"].fillna(0)

df.to_csv("C:/Users/princ/OneDrive/Documents/AI DATA/Data sets/cleaned_sales.csv", index=False) # specifying the directory you want the file to be stored in

df["TotalCost"] = df["UnitPrice"] * df["Quantity"]

print(df)
'''
# do for all the columns with missing values
# SAVE THE CLEANED DATA
df.to_csv("cleaned_sales.csv", index=False)

#df.to_.csv("C:/Users/princ/OneDrive/Documents/AI DATA/Data sets/cleaned_sales.csv", index=False) # specifying the directory you want the file to be stored in


#df = pd.read_csv("C:/Users/princ/OneDrive/Documents/AI DATA/Data sets/cleaned_sales.csv")

##CREATE A NEW COLUMN
#df["TotalCost"] = df["UnitPrice"] * df["Quantity"]
#print(df)
'''