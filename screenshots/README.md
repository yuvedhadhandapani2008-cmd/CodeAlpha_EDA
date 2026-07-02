#  Exploratory Data Analysis (EDA) on Books Dataset

##  Project Overview

This project was completed as part of the **CodeAlpha Data Analytics Internship**.

The objective of this project is to perform **Exploratory Data Analysis (EDA)** on a books dataset to understand its structure, identify patterns, detect data quality issues, and extract meaningful insights through statistical analysis and data visualization.

The dataset contains information about book titles, prices, ratings, and availability. Various EDA techniques were applied using **Python, Pandas, and Matplotlib** to gain valuable insights from the data.

---

##  Objectives

- Explore the dataset structure and variables.
- Check for missing values and duplicate records.
- Perform descriptive statistical analysis.
- Analyze the distribution of book prices and ratings.
- Detect outliers using box plots.
- Compare average prices across different rating categories.
- Generate meaningful insights through visualizations.

---

##  Technologies Used

- Python
- Pandas
- Matplotlib

---

##  Dataset

The dataset contains the following columns:

| Column       | Description               |
|--------------|---------------------------|
| Title        | Name of the book          |
| Price        | Price of the book (£)     |
| Rating       | Book rating (One to Five) |
| Availability | Stock availability status |

---

##  Exploratory Data Analysis Performed

###  Data Exploration

- Loaded the dataset using Pandas.
- Displayed the first and last five records.
- Checked dataset dimensions.
- Viewed column names and data types.
- Examined dataset information.

###  Data Quality Checks

- Identified missing values.
- Checked for duplicate records.

###  Descriptive Statistics

Calculated:

- Count
- Mean
- Standard Deviation
- Minimum Value
- Maximum Value
- Quartiles

###  Univariate Analysis

Created visualizations for individual variables:

-  Price Distribution ![Price Distribution](price_distribution.png)
-  Rating Distribution ![Rating Distribution](rating_distribution.png)
-  Availability Distribution ![Availability Distribution](availability_piechart.png)

###  Bivariate Analysis

Compared:

- Average Price by Rating ![Average Price by Rating](average_price_by_rating.png)

###  Outlier Detection

- Box Plot for Book Prices ![Box Plot](boxplot_price.png)

###  Insight Generation

Answered important questions such as:

- Total number of books
- Average book price
- Most expensive book
- Cheapest book
- Most common rating
- Availability status
- Missing values
- Duplicate records

---

##  Visualizations

The project generates the following charts:

- `price_distribution.png`
- `rating_distribution.png`
- `availability_piechart.png`
- `average_price_by_rating.png`
- `boxplot_price.png`

---

##  How to Run the Project

###  Clone the Repository

git clone https://github.com/yuvedhadhandapani2008-cmd/CodeAlpha_EDA.git

###  Navigate to the Project Folder

cd CodeAlpha_EDA

###  Install Required Libraries

pip install -r requirements.txt

###  Run the Program

python eda.py

---

##  Requirements

Install the following Python libraries:

- pandas
- matplotlib

Or install using:

pip install -r requirements.txt

---

##  Key Insights

- The dataset contains book information including title, price, rating, and availability.
- No missing values were found.
- No duplicate records were identified.
- Book prices vary across the dataset.
- Ratings are distributed unevenly among books.
- Most books are available in stock.
- Average prices differ across rating categories.
- Box plot helps identify potential price outliers.

---

##  Learning Outcomes

Through this project, I learned:

- Data exploration using Pandas
- Data cleaning techniques
- Descriptive statistical analysis
- Data visualization with Matplotlib
- Identifying trends and patterns
- Detecting outliers
- Drawing meaningful insights from data

---

##  Conclusion

This Exploratory Data Analysis project successfully examined the books dataset and provided valuable insights into pricing, ratings, and availability. The analysis demonstrated how EDA helps in understanding data quality, identifying trends, and supporting data-driven decision making before applying advanced analytics or machine learning techniques.

---

##  Author

**Yuvedha Dhandapani**

Data Analytics Intern — CodeAlpha

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!