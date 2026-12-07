# 🐍 Python Basics Practice Project — Kenya Retail Sales

A beginner-friendly project to practise the **basics of Python**: reading a CSV
file, loops, conditions, functions, lists, and dictionaries. No advanced
libraries required — just plain Python (an optional pandas version is mentioned
at the end).

---

## 📦 The Dataset

**File:** [`data/kenya_retail_sales.csv`](./data/kenya_retail_sales.csv)
— 300 rows of (synthetic) sales from a small Kenyan shop, Jan–Jun 2024.

| Column | Description |
|---|---|
| `order_id` | Unique order code (e.g. `ORD0001`) |
| `order_date` | Date of the sale (`YYYY-MM-DD`) |
| `customer_name` | Customer full name |
| `county` | Kenyan county |
| `product` | Item bought (e.g. `Maize Flour 2kg`) |
| `category` | Product category (Groceries, Electronics, Clothing, …) |
| `quantity` | Number of units bought |
| `unit_price` | Price per unit in **KES** |
| `payment_method` | M-Pesa, Cash, Card, Airtel Money |

> **Tip:** A single order's total value = `quantity × unit_price`.

---

## 🎯 What You Will Practise

- Opening and reading a CSV file
- `for` loops and `if / elif / else`
- Variables, counters, and running totals
- Lists, sets, and dictionaries
- Writing and calling your own functions
- Basic string work (splitting dates)

---

## 🚀 Getting Started

Create a file called `analysis.py` in the project folder and start with:

```python
import csv

with open("data/kenya_retail_sales.csv", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)   # a list of dictionaries, one per order

print("Total orders:", len(rows))
print("First order:", rows[0])
```

Each row is a dictionary like:
```python
{'order_id': 'ORD0001', 'order_date': '2024-01-13', 'customer_name': 'Achieng Wanjala',
 'county': 'Kiambu', 'product': 'Exercise Book', 'category': 'Stationery',
 'quantity': '1', 'unit_price': '55', 'payment_method': 'M-Pesa'}
```

> ⚠️ Remember: values read from CSV are **strings**. Convert with `int(...)`
> or `float(...)` before doing maths (e.g. `int(row["quantity"])`).

---

## 📝 The 15 Practice Questions

Work through these in order — they get slightly harder. Print a clear answer
for each.

**Reading & counting**
1. How many orders are in the dataset?
2. Print the column names (the keys of the first row).
3. How many **unique** counties appear in the data?
4. List all the distinct product categories.

**Loops, totals & conditions**
5. What is the **total revenue** (sum of `quantity × unit_price`) for all orders?
6. What is the **average order value**?
7. How many orders were paid with **M-Pesa**?
8. How many orders had a quantity of **5 or more**?
9. What is the **most expensive single order** (by total value), and who made it?

**Dictionaries / grouping**
10. Count the number of orders **per county**. (Hint: use a dictionary.)
11. Count the number of orders **per payment method**.
12. What is the **total revenue per category**?
13. Which **product** was sold the most times (by number of orders)?

**Functions & dates**
14. Write a function `revenue_for_category(rows, category)` that returns the total
    revenue for any category you pass in. Test it with `"Groceries"`.
15. Count the number of orders **per month** (use the `YYYY-MM` part of
    `order_date`). Which month had the most orders?

---

## 📌 Deliverables

1. A Python file `analysis.py` that prints an answer for each of the 15 questions.
2. Comment your code so each answer is clearly labelled (e.g. `# Q5: total revenue`).
3. Push your project to GitHub — see **[GITHUB_GUIDE.md](./GITHUB_GUIDE.md)**.

---

## 💡 Optional Challenge (pandas)

If you have `pandas` installed, try re-doing Questions 5, 10 and 12 using it:

```python
import pandas as pd
df = pd.read_csv("data/kenya_retail_sales.csv")
df["total"] = df["quantity"] * df["unit_price"]
print(df["total"].sum())                       # Q5
print(df["county"].value_counts())             # Q10
print(df.groupby("category")["total"].sum())   # Q12
```
