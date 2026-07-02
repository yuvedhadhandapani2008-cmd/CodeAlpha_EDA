# ============================================================
# CodeAlpha Data Analytics Internship
# Task 2 - Exploratory Data Analysis (EDA)
# Dataset: books.csv
# Author: Yuvedha Dhandapani
# ============================================================

# ==========================
# IMPORT LIBRARIES
# ==========================

import pandas as pd
import matplotlib.pyplot as plt

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv("books.csv")

# ==========================
# DATA EXPLORATION
# ==========================

print("="*60)
print("DATASET")
print("="*60)
print(df)

print("\n")

print("="*60)
print("FIRST 5 ROWS")
print("="*60)
print(df.head())

print("\n")

print("="*60)
print("LAST 5 ROWS")
print("="*60)
print(df.tail())

print("\n")

print("="*60)
print("DATASET SHAPE")
print("="*60)
print(df.shape)

print("\n")

print("="*60)
print("COLUMN NAMES")
print("="*60)
print(df.columns)

print("\n")

print("="*60)
print("DATA TYPES")
print("="*60)
print(df.dtypes)

print("\n")

print("="*60)
print("DATASET INFORMATION")
print("="*60)
df.info()

# ==========================
# DATA QUALITY CHECK
# ==========================

print("\n")

print("="*60)
print("MISSING VALUES")
print("="*60)
print(df.isnull().sum())

print("\n")

print("="*60)
print("DUPLICATE ROWS")
print("="*60)
print(df.duplicated().sum())

# ==========================
# DESCRIPTIVE STATISTICS
# ==========================

print("\n")

print("="*60)
print("STATISTICAL SUMMARY")
print("="*60)
print(df.describe())

# ==========================
# QUESTIONS FOR ANALYSIS
# ==========================

print("\n")

print("="*60)
print("MEANINGFUL QUESTIONS")
print("="*60)

questions = [
    "1. How many books are in the dataset?",
    "2. What is the average price of books?",
    "3. Which is the most expensive book?",
    "4. Which is the cheapest book?",
    "5. Which rating appears most frequently?",
    "6. Are all books available?",
    "7. Does rating affect price?",
    "8. How are book prices distributed?",
    "9. Are there any outliers in book prices?",
    "10. Which rating has the highest average price?"
]

for question in questions:
    print(question)

# ============================================================
# UNIVARIATE ANALYSIS
# ============================================================

# --------------------------
# Histogram - Price
# --------------------------

plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=8)

plt.title("Distribution of Book Prices")

plt.xlabel("Price (£)")

plt.ylabel("Number of Books")

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()

plt.savefig("price_distribution.png", dpi=300)

plt.show()

# --------------------------
# Bar Chart - Rating
# --------------------------

rating_counts = df["Rating"].value_counts()

plt.figure(figsize=(8,5))

plt.bar(rating_counts.index, rating_counts.values)

plt.title("Book Rating Distribution")

plt.xlabel("Rating")

plt.ylabel("Number of Books")

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()

plt.savefig("rating_distribution.png", dpi=300)

plt.show()

# --------------------------
# Pie Chart - Availability
# --------------------------

availability = df["Availability"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    availability.values,
    labels=availability.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Book Availability")

plt.savefig("availability_piechart.png", dpi=300)

plt.show()

# ============================================================
# BIVARIATE ANALYSIS
# ============================================================

# --------------------------
# Average Price by Rating
# --------------------------

average_price = df.groupby("Rating")["Price"].mean()

print("\n")

print("="*60)
print("AVERAGE PRICE BY RATING")
print("="*60)

print(average_price)

plt.figure(figsize=(8,5))

average_price.plot(kind="bar")

plt.title("Average Book Price by Rating")

plt.xlabel("Rating")

plt.ylabel("Average Price (£)")

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()

plt.savefig("average_price_by_rating.png", dpi=300)

plt.show()

# ============================================================
# OUTLIER DETECTION
# ============================================================

plt.figure(figsize=(8,5))

plt.boxplot(df["Price"])

plt.title("Box Plot of Book Prices")

plt.ylabel("Price (£)")

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()

plt.savefig("boxplot_price.png", dpi=300)

plt.show()

# ============================================================
# CORRELATION ANALYSIS
# ============================================================

print("\n")

print("="*60)
print("CORRELATION ANALYSIS")
print("="*60)

numeric_columns = df.select_dtypes(include="number")

if numeric_columns.shape[1] > 1:

    print(numeric_columns.corr())

else:

    print("Only one numeric column (Price) is available.")
    print("Correlation analysis cannot be performed.")

# ============================================================
# ANSWERS TO QUESTIONS
# ============================================================

print("\n")

print("="*60)
print("KEY INSIGHTS")
print("="*60)

print("Total Books :", len(df))

print("Average Price :", round(df["Price"].mean(),2))

print("Highest Price :", df["Price"].max())

print("Lowest Price :", df["Price"].min())

print("Most Common Rating :", df["Rating"].value_counts().idxmax())

print("\nAvailability :")

print(df["Availability"].value_counts())

print("\nMissing Values :", df.isnull().sum().sum())

print("Duplicate Rows :", df.duplicated().sum())

# Most Expensive Book

print("\nMost Expensive Book")

print(df[df["Price"]==df["Price"].max()])

# Cheapest Book

print("\nCheapest Book")

print(df[df["Price"]==df["Price"].min()])

# ============================================================
# CONCLUSION
# ============================================================

print("\n")

print("="*60)
print("CONCLUSION")
print("="*60)

print("""
EDA was successfully performed on the Books dataset.

Major Findings :

- The dataset contains no missing values.

- No duplicate records were found.

- Prices vary across books.

- Rating distribution is uneven.

- Most books are currently available.

- Visualizations helped identify the distribution of prices.

- Box plot was used to check for outliers.

- Average prices were compared across ratings.

This Exploratory Data Analysis provides useful insights
that can support future business decisions and predictive analysis.
""")