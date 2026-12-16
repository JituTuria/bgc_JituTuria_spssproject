"""Reproduces the three SPSS Modeler branches (Distinct, Aggregate, SetToFlag) in pandas.
Use the printed row counts and sample rows to check the Modeler Table node outputs.
Run from the repo root:  python scripts/reproduce_outputs.py
"""
import pandas as pd

cust = pd.read_csv("data/telco_x_customer_data.csv")
prod = pd.read_csv("data/telco_x_products.csv")

# Branch 1: Distinct on customer_id (keep first record in each group)
cust_distinct = cust.drop_duplicates(subset="customer_id", keep="first")

# Branch 2: Aggregate by customer_id -> gadgets_bought (record count) and revenues_Sum
agg = (prod.groupby("customer_id")
           .agg(revenues_Sum=("revenues", "sum"), gadgets_bought=("gadget", "size"))
           .reset_index())

# Branch 3: SetToFlag on gadget with aggregate key customer_id -> T/F columns
flags = (pd.crosstab(prod["customer_id"], prod["gadget"]) > 0)
flags = flags.replace({True: "T", False: "F"})
flags.columns = [f"gadget_{c}" for c in flags.columns]
flags = flags.reset_index()

print("Customers before Distinct :", len(cust))
print("Customers after Distinct  :", len(cust_distinct), "(removed", len(cust) - len(cust_distinct), ")")
print("Aggregate output rows     :", len(agg))
print("SetToFlag output rows     :", len(flags))
print("Customers with no purchase:", len(set(cust_distinct.customer_id) - set(agg.customer_id)))

cust_distinct.to_csv("output/01_customers_after_distinct.csv", index=False)
agg.to_csv("output/02_aggregate_gadgets_and_revenue.csv", index=False)
flags.to_csv("output/03_settoflag_gadget_flags.csv", index=False)
