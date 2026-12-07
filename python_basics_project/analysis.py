"""

Riecelle Wati - Python Basics Project
===================================================

"""

import csv

with open("data/kenya_retail_sales.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))   


def order_total(row):
    return int(row["quantity"]) * float(row["unit_price"])


# Q1: How many orders are in the dataset?
print("Q1: Number of orders:", len(rows))
print()

# Q2: Print the column names (the keys of the first row).
columns = list(rows[0].keys())
print("Q2: Column names:", columns)
print()

# Q3: How many UNIQUE counties appear in the data?
counties = set()
for row in rows:
    counties.add(row["county"])
print("Q3: Number of unique counties:", len(counties))
print()

# Q4: List all the distinct product categories.
categories = []
for row in rows:
    if row["category"] not in categories:
        categories.append(row["category"])
categories.sort()
print("Q4: Distinct product categories:", categories)
print()

# Q5: What is the TOTAL REVENUE (sum of quantity * unit_price) for all orders?
total_revenue = 0
for row in rows:
    total_revenue = total_revenue + order_total(row)
print(f"Q5: Total revenue: KES {total_revenue:,.2f}")
print()

# Q6: What is the AVERAGE order value?
average_order_value = total_revenue / len(rows)
print(f"Q6: Average order value: KES {average_order_value:,.2f}")
print()

# Q7: How many orders were paid with M-Pesa?
mpesa_count = 0
for row in rows:
    if row["payment_method"] == "M-Pesa":
        mpesa_count = mpesa_count + 1
print("Q7: Orders paid with M-Pesa:", mpesa_count)
print()

# Q8: How many orders had a quantity of 5 or more?
big_quantity_count = 0
for row in rows:
    if int(row["quantity"]) >= 5:
        big_quantity_count = big_quantity_count + 1
print("Q8: Orders with quantity of 5 or more:", big_quantity_count)
print()

# Q9: What is the most expensive single order (by total value), and who made it?
most_expensive = rows[0]
for row in rows:
    if order_total(row) > order_total(most_expensive):
        most_expensive = row
print("Q9: Most expensive single order:")
print("    Order ID:", most_expensive["order_id"])
print("    Customer:", most_expensive["customer_name"])
print("    Product: ", most_expensive["product"],
      f"({most_expensive['quantity']} x KES {float(most_expensive['unit_price']):,.2f})")
print(f"    Total:    KES {order_total(most_expensive):,.2f}")
print()

# Q10: Count the number of orders PER COUNTY. (Hint: use a dictionary.)
orders_per_county = {}
for row in rows:
    county = row["county"]
    if county in orders_per_county:
        orders_per_county[county] = orders_per_county[county] + 1
    else:
        orders_per_county[county] = 1
print("Q10: Orders per county:")
for county in sorted(orders_per_county, key=orders_per_county.get, reverse=True):
    print(f"    {county}: {orders_per_county[county]}")
print()

# Q11: Count the number of orders PER PAYMENT METHOD.
orders_per_payment = {}
for row in rows:
    method = row["payment_method"]
    orders_per_payment[method] = orders_per_payment.get(method, 0) + 1
print("Q11: Orders per payment method:")
for method in sorted(orders_per_payment, key=orders_per_payment.get, reverse=True):
    print(f"    {method}: {orders_per_payment[method]}")
print()

# Q12: What is the TOTAL REVENUE PER CATEGORY?
revenue_per_category = {}
for row in rows:
    category = row["category"]
    revenue_per_category[category] = revenue_per_category.get(category, 0) + order_total(row)
print("Q12: Total revenue per category:")
for category in sorted(revenue_per_category, key=revenue_per_category.get, reverse=True):
    print(f"    {category}: KES {revenue_per_category[category]:,.2f}")
print()

# Q13: Which PRODUCT was sold the most times (by number of orders)?
orders_per_product = {}
for row in rows:
    product = row["product"]
    orders_per_product[product] = orders_per_product.get(product, 0) + 1
highest_count = max(orders_per_product.values())
top_products = []
for product, count in orders_per_product.items():
    if count == highest_count:
        top_products.append(product)          
print("Q13: Product(s) sold the most times:", ", ".join(top_products),
      f"({highest_count} orders)")
print()


# Q14: Write a function revenue_for_category(rows, category) that returns the
#      total revenue for any category. Test it with "Groceries".
def revenue_for_category(rows, category):
    """Return the total revenue (quantity x unit_price) for one category."""
    total = 0
    for row in rows:
        if row["category"] == category:
            total = total + order_total(row)
    return total


groceries_revenue = revenue_for_category(rows, "Groceries")
print(f"Q14: Revenue for Groceries: KES {groceries_revenue:,.2f}")
print()

# Q15: Count the number of orders PER MONTH (use the 'YYYY-MM' part of
#      order_date). Which month had the most orders?
orders_per_month = {}
for row in rows:
    month = row["order_date"][:7]             
    orders_per_month[month] = orders_per_month.get(month, 0) + 1
print("Q15: Orders per month:")
for month in sorted(orders_per_month):
    print(f"    {month}: {orders_per_month[month]}")
busiest_count = max(orders_per_month.values())
busiest_months = []
for month, count in orders_per_month.items():
    if count == busiest_count:
        busiest_months.append(month)
print("     Month(s) with the most orders:", ", ".join(sorted(busiest_months)),
      f"({busiest_count} orders)")
