
import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("StudentsPerformance.csv")

# Display first 5 records
print("STUDENT MARKS DATASET")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)


# Step 3: Check missing values

print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 4: Remove missing values

df = df.dropna()

print("\nAfter Cleaning:")
print("Total Rows:", len(df))

print("\nData Cleaning Completed!")


# Step 5: Calculate Average Marks

print("\nAVERAGE MARKS")
average = df[["math score", "reading score",
              "writing score"]].mean()

print(average)

# Step 6: Calculate Maximum Marks

print("\nMAXIMUM MARKS")
maximum = df[["math score", "reading score",
              "writing score"]].max()

print(maximum)

# Step 7: Calculate Minimum Marks

print("\nMINIMUM MARKS")
minimum = df[["math score", "reading score",
              "writing score"]].min()

print(minimum)


# Step 8: Calculate individual student average

df["Average"] = df[
    ["math score", "reading score", "writing score"]
].mean(axis=1)

# Display first 10 students
print("\nSTUDENT PERFORMANCE RESULTS")

print(df[[
    "gender",
    "math score",
    "reading score",
    "writing score",
    "Average"
]].head(10))

# Step 9: Save cleaned dataset

df.to_csv("Cleaned_Student_Marks.csv", index=False)

print("\nCleaned dataset saved successfully!")
