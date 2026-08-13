# Customer Shopping Analysis

A beginner-level Data Science project that explores customer shopping behavior using Python, Pandas, and Matplotlib.

The project focuses on understanding customer demographics, product performance, spending behavior, customer loyalty, and customer satisfaction through Exploratory Data Analysis (EDA).

This project was created as a beginner/freshman Data Science portfolio project and intentionally uses simple and understandable techniques rather than advanced machine learning or complex frameworks.

---

## Project Objective

The main objective of this project is to answer questions such as:

- Who are the customers in the dataset?
- What are the most popular product categories?
- Which categories generate the most revenue?
- Which individual products perform best?
- Do male and female customers spend differently?
- Does subscription status affect purchase amount?
- Do discounts affect average purchase amount?
- How does purchasing frequency differ between subscribers and non-subscribers?
- How satisfied are customers based on their review ratings?

---

## Dataset

The dataset contains customer shopping information with:

- **3,900 customer records**
- **18 original columns**

The dataset contains information about customer demographics, purchases, products, reviews, subscriptions, discounts, and purchasing behavior.

### Main Columns

| Column | Description |
|---|---|
| Customer ID | Unique identifier for each customer |
| Age | Age of the customer |
| Gender | Gender of the customer |
| Item Purchased | Product purchased |
| Category | Product category |
| Purchase Amount (USD) | Amount spent on the purchase |
| Location | Customer location |
| Size | Product size |
| Color | Product color |
| Season | Season of purchase |
| Review Rating | Customer review rating |
| Subscription Status | Whether the customer has a subscription |
| Shipping Type | Shipping method |
| Discount Applied | Whether a discount was applied |
| Promo Code Used | Whether a promo code was used |
| Previous Purchases | Number of previous purchases |
| Payment Method | Payment method used |
| Frequency of Purchases | How frequently the customer purchases |

---

## Technologies Used

- Python
- Pandas
- Matplotlib

### Python Concepts Used

- DataFrames
- Data inspection
- Descriptive statistics
- `value_counts()`
- `groupby()`
- `pd.crosstab()`
- `pd.cut()`
- Percentages
- Data aggregation
- Data visualization

The project was developed using an IDE rather than a Jupyter Notebook.

---

# Project Structure

```text
customer-shopping-analysis/
│
├── data/
│   └── shopping_trends_updated.csv
│
├── charts/
│   ├── age_group_distribution.png
│   ├── gender_distribution.png
│   ├── purchase_amount_by_gender.png
│   ├── purchase_distribution_by_gender.png
│   ├── purchases_by_category.png
│   ├── revenue_by_category.png
│   ├── top_10_products_by_revenue.png
│   ├── purchase_by_subscription.png
│   ├── purchase_by_discount.png
│   ├── purchase_frequency_by_subscription.png
│   ├── review_rating_distribution.png
│   └── average_rating_by_category.png
│
├── main.py
└── README.md