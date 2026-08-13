import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

plt.rcParams["grid.color"] = "gray"

# ============================================================
# 1. LOAD DATA
# ============================================================

data = pd.read_csv(
    "/Users/a2251/Documents/Data_sci_project/"
    "customer-shopping-analysis/data/"
    "shopping_trends_updated.csv"
)


# ============================================================
# 2. BASIC DATA INSPECTION
# ============================================================

print("First 10 rows of data:")
print(data.head(10))

print("\nShape of data:")
print(data.shape)

print("\nColumns in data:")
print(data.columns)

print("\nInformation about the data:")
data.info()

print("\nDuplicate rows:", data.duplicated().sum())

print("Unique Customer IDs:", data["Customer ID"].nunique())

print("Total rows:", len(data))

print("\nSummary statistics:")
print(data.describe())

print("\nMissing values:")
print(data.isnull().sum())


# ============================================================
# 3. CATEGORICAL DATA INSPECTION
# ============================================================

print("\nGender:")
print(data["Gender"].value_counts())

print("\nCategory:")
print(data["Category"].value_counts())

print("\nSubscription Status:")
print(data["Subscription Status"].value_counts())

print("\nFrequency of Purchases:")
print(data["Frequency of Purchases"].value_counts())


# Check whether the Discount Applied and Promo Code Used
# columns contain exactly the same information.
print(
    "\nDiscount and Promo Code columns identical:",
    data["Discount Applied"].equals(data["Promo Code Used"])
)


# ============================================================
# 4. CUSTOMER DEMOGRAPHICS
# ============================================================

# -------------------- Age Analysis --------------------

print("\nAge Statistics:")
print("Mean:", data["Age"].mean())
print("Median:", data["Age"].median())
print("Standard deviation:", data["Age"].std())
print("Minimum:", data["Age"].min())
print("Maximum:", data["Age"].max())


# Divide customers into age groups.
bins = [17, 25, 35, 45, 55, 70]
labels = ["18-25", "26-35", "36-45", "46-55", "56-70"]

data["Age Group"] = pd.cut(
    data["Age"],
    bins=bins,
    labels=labels
)

age_counts = data["Age Group"].value_counts().sort_index()

print("\nCustomers by Age Group:")
print(age_counts)


# Visualize the distribution of customers by age group.
plt.figure(figsize=(8, 5))

bars = plt.bar(
    age_counts.index,
    age_counts.values
)

plt.xlabel("Age Group")
plt.ylabel("Number of Customers")
plt.title("Customer Distribution by Age Group")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        str(int(bar.get_height())),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/age_group_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# -------------------- Gender Analysis --------------------

gender_percentage = (
    data["Gender"].value_counts(normalize=True) * 100
)

print("\nGender Percentage:")
print(gender_percentage)


# Show the proportion of customers by gender.
plt.figure(figsize=(6, 6))

plt.pie(
    gender_percentage,
    labels=gender_percentage.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Gender Distribution of Customers")

plt.tight_layout()

plt.savefig(
    "charts/gender_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# Compare average purchase amount between genders.
gender_spending = data.groupby(
    "Gender"
)["Purchase Amount (USD)"].mean()

print("\nAverage Purchase Amount by Gender:")
print(gender_spending)


plt.figure(figsize=(7, 5))

bars = plt.bar(
    gender_spending.index,
    gender_spending.values
)

plt.xlabel("Gender")
plt.ylabel("Average Purchase Amount (USD)")
plt.title("Average Purchase Amount by Gender")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"${bar.get_height():.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/purchase_amount_by_gender.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# Compare the distribution of purchase amounts between genders.
plt.figure(figsize=(7, 5))

plt.boxplot(
    [
        data[data["Gender"] == "Female"]["Purchase Amount (USD)"],
        data[data["Gender"] == "Male"]["Purchase Amount (USD)"]
    ],
    tick_labels=["Female", "Male"]
)

plt.title("Purchase Amount Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Purchase Amount (USD)")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "charts/purchase_distribution_by_gender.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# 5. PRODUCT PERFORMANCE
# ============================================================

# -------------------- Category Analysis --------------------

category_counts = data["Category"].value_counts()

print("\nNumber of Purchases by Category:")
print(category_counts)


# Calculate total revenue generated by each category.
category_revenue = data.groupby(
    "Category"
)["Purchase Amount (USD)"].sum()

print("\nTotal Revenue by Category:")
print(category_revenue)


# Calculate average purchase amount for each category.
category_average = data.groupby(
    "Category"
)["Purchase Amount (USD)"].mean()

print("\nAverage Purchase Amount by Category:")
print(category_average)


# Visualize the number of purchases by category.
plt.figure(figsize=(8, 5))

bars = plt.bar(
    category_counts.index,
    category_counts.values
)

plt.xlabel("Category")
plt.ylabel("Number of Purchases")
plt.title("Number of Purchases by Category")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        str(int(bar.get_height())),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/purchases_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# Visualize total revenue generated by each category.
plt.figure(figsize=(8, 5))

bars = plt.bar(
    category_revenue.index,
    category_revenue.values
)

plt.xlabel("Category")
plt.ylabel("Total Revenue (USD)")
plt.title("Total Revenue by Category")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"${int(bar.get_height()):,}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/revenue_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# -------------------- Individual Product Analysis --------------------

item_counts = data["Item Purchased"].value_counts()

print("\nNumber of Purchases by Item:")
print(item_counts)


# Calculate total revenue generated by each product.
item_revenue = data.groupby(
    "Item Purchased"
)["Purchase Amount (USD)"].sum()

print("\nTotal Revenue by Item:")
print(item_revenue.sort_values(ascending=False))


# Select the ten products with the highest revenue.
top_items = item_revenue.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(9, 6))

bars = plt.barh(
    top_items.index[::-1],
    top_items.values[::-1]
)

plt.xlabel("Total Revenue (USD)")
plt.ylabel("Item")
plt.title("Top 10 Products by Revenue")

plt.grid(axis="x", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_width(),
        bar.get_y() + bar.get_height() / 2,
        f" ${int(bar.get_width()):,}",
        va="center"
    )

plt.tight_layout()

plt.savefig(
    "charts/top_10_products_by_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# 6. CUSTOMER SPENDING
# ============================================================

# Compare average purchase amount between subscribers
# and non-subscribers.
subscription_spending = data.groupby(
    "Subscription Status"
)["Purchase Amount (USD)"].mean()

print("\nAverage Purchase Amount by Subscription Status:")
print(subscription_spending)


plt.figure(figsize=(7, 5))

bars = plt.bar(
    subscription_spending.index,
    subscription_spending.values
)

plt.xlabel("Subscription Status")
plt.ylabel("Average Purchase Amount (USD)")
plt.title("Average Purchase Amount by Subscription Status")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"${bar.get_height():.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/purchase_by_subscription.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# Compare average purchase amount between customers
# who received a discount and those who did not.
discount_spending = data.groupby(
    "Discount Applied"
)["Purchase Amount (USD)"].mean()

print("\nAverage Purchase Amount by Discount:")
print(discount_spending)


plt.figure(figsize=(7, 5))

bars = plt.bar(
    discount_spending.index,
    discount_spending.values
)

plt.xlabel("Discount Applied")
plt.ylabel("Average Purchase Amount (USD)")
plt.title("Average Purchase Amount by Discount")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"${bar.get_height():.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/purchase_by_discount.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# 7. CUSTOMER LOYALTY
# ============================================================

# Calculate the percentage of customers with and without
# a subscription.
subscription_percentage = (
    data["Subscription Status"].value_counts(normalize=True) * 100
)

print("\nSubscription Status Percentage:")
print(subscription_percentage)


# Compare purchase frequency between subscribers
# and non-subscribers.
frequency_subscription = pd.crosstab(
    data["Subscription Status"],
    data["Frequency of Purchases"]
)

print("\nPurchase Frequency by Subscription Status:")
print(frequency_subscription)


# Convert counts into percentages within each subscription group.
frequency_percentage = pd.crosstab(
    data["Subscription Status"],
    data["Frequency of Purchases"],
    normalize="index"
) * 100

print("\nPurchase Frequency Percentage by Subscription Status:")
print(frequency_percentage.round(2))


# Visualize purchase frequency by subscription status.
plt.figure(figsize=(10, 6))

frequency_percentage.T.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.xlabel("Frequency of Purchases")
plt.ylabel("Percentage of Customers")
plt.title("Purchase Frequency by Subscription Status")

plt.xticks(rotation=45)

plt.grid(axis="y", alpha=0.3)

plt.legend(title="Subscription Status")

plt.tight_layout()

plt.savefig(
    "charts/purchase_frequency_by_subscription.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# 8. CUSTOMER SATISFACTION
# ============================================================

# -------------------- Review Rating Analysis --------------------

print("\nReview Rating Statistics:")
print("Mean:", data["Review Rating"].mean())
print("Median:", data["Review Rating"].median())
print("Minimum:", data["Review Rating"].min())
print("Maximum:", data["Review Rating"].max())


# Count customers for each review rating.
rating_counts = data["Review Rating"].value_counts().sort_index()

print("\nReview Rating Distribution:")
print(rating_counts)


# Visualize review rating distribution.
plt.figure(figsize=(8, 5))

bars = plt.bar(
    rating_counts.index.astype(str),
    rating_counts.values
)

plt.xlabel("Review Rating")
plt.ylabel("Number of Customers")
plt.title("Distribution of Review Ratings")

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        str(int(bar.get_height())),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/review_rating_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# -------------------- Average Rating by Category --------------------

category_rating = data.groupby(
    "Category"
)["Review Rating"].mean()

print("\nAverage Review Rating by Category:")
print(category_rating)


plt.figure(figsize=(8, 5))

bars = plt.bar(
    category_rating.index,
    category_rating.values
)

plt.xlabel("Category")
plt.ylabel("Average Review Rating")
plt.title("Average Review Rating by Category")

plt.ylim(0, 5)

plt.grid(axis="y", alpha=0.3)

for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{bar.get_height():.2f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "charts/average_rating_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ============================================================
# 9. FINAL PROJECT SUMMARY
# ============================================================

print("\n============================================================")
print("PROJECT SUMMARY")
print("============================================================")

print("\nCustomer Demographics:")
print("- The dataset contains 3,900 customers.")
print("- The average customer age is approximately 44 years.")
print("- Male customers make up approximately 68% of the dataset.")
print("- Female customers make up approximately 32% of the dataset.")

print("\nProduct Performance:")
print("- Clothing is the most frequently purchased category.")
print("- Clothing generates the highest total revenue.")
print("- Footwear has the highest average purchase amount among categories.")
print("- Blouse is the highest-revenue individual product.")

print("\nCustomer Spending:")
print("- Average purchase amounts are very similar between male and female customers.")
print("- Subscribers and non-subscribers have very similar average purchase amounts.")
print("- Customers without discounts have a slightly higher average purchase amount.")

print("\nCustomer Loyalty:")
print("- Approximately 27% of customers have a subscription.")
print("- Purchase frequency varies between subscribers and non-subscribers.")

print("\nCustomer Satisfaction:")
print("- The average review rating is approximately 3.75 out of 5.")
print("- Review ratings range from 2.5 to 5.0.")
print("- Average review ratings are similar across product categories.")

print("\nAnalysis completed.")

