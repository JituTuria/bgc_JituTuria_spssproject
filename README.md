# Telco X: Defining the Unit of Analysis in IBM SPSS Modeler (Practical 5)

## Project Overview
A telecommunications firm (Telco X) keeps customer details in one file and gadget purchases in another. Before the two can be merged, the customer file must contain one record per customer, and the purchase (transactional) file must be reshaped to one record per customer. This practical builds that preparation as an **IBM SPSS Modeler** stream using the **Distinct**, **Aggregate** and **SetToFlag** nodes.

## Objectives
1. Remove duplicate records from the customer dataset (**Distinct**).
2. Get the number of gadgets bought and the total revenue per customer (**Aggregate**).
3. Expand the `gadget` field into a series of flag fields with one record per customer (**SetToFlag**).

## Repository Structure
```
telco_x_practical5_unit_of_analysis/
├── data/
│   ├── telco_x_customer_data.csv       # customer attributes (31,781 rows, 12 columns)
│   └── telco_x_products.csv            # gadget purchases (150,211 rows)
├── stream/
│   └── Practical5.str                  # IBM SPSS Modeler stream file
├── screenshots/
│   ├── 01_stream_canvas.png
│   ├── 02_customers_before_distinct.png
│   ├── 03_customers_after_distinct.png
│   ├── 04_aggregate_output.png
│   └── 05_settoflag_output.png
├── output/
│   ├── 01_customers_after_distinct.csv
│   ├── 02_aggregate_gadgets_and_revenue.csv
│   └── 03_settoflag_gadget_flags.csv
├── docs/
│   └── Step_by_Step.md                 # node-by-node procedure
├── scripts/
│   └── reproduce_outputs.py            # pandas check of the expected results
└── README.md
```

## Datasets
| File | Rows | Unit of analysis | Notes |
|---|---|---|---|
| `telco_x_customer_data.csv` | 31,781 | 1 row per customer (after Distinct) | 12 exact duplicate rows (31,769 unique `customer_id`). Also 54 `gender` values in non-standard case and 15 rows with `age = -1`. |
| `telco_x_products.csv` | 150,211 | 1 row per gadget purchase | Fields: `customer_id`, `gadget` (A to L), `revenues`. 30,590 distinct customers; no duplicates or missing values. |

## Stream Design
![Modeler stream](screenshots/01_stream_canvas.png)

- **Branch 1 (Customers):** `Var. File` (comma-delimited) → `Distinct` (key: `customer_id`, include first record in each group) → `Table`
- **Branch 2 (Aggregate):** `Var. File` → `Aggregate` (key: `customer_id`; `revenues` = Sum; record count saved as `gadgets_bought`) → `Table`
- **Branch 3 (SetToFlag):** same `Var. File` → `SetToFlag` (set field: `gadget`, values A to L; true `T`, false `F`; aggregate keys: `customer_id`) → `Table`

## Step 1: Remove duplicate customers (Distinct)
Before Distinct: **31,781** rows.

![Before Distinct](screenshots/02_customers_before_distinct.png)

After Distinct: **31,769** rows, so 12 duplicate records were removed.

![After Distinct](screenshots/03_customers_after_distinct.png)

## Step 2: Gadgets bought and total revenue (Aggregate)
The Aggregate node groups the 150,211 purchase rows by `customer_id`, giving one row per customer with `revenues_Sum` and `gadgets_bought`: **30,590** rows.

![Aggregate output](screenshots/04_aggregate_output.png)

Example check: customer `K100010` bought 4 gadgets with total revenue 250 (28 + 52 + 61 + 109).

## Step 3: Product flags (SetToFlag)
The SetToFlag node expands `gadget` into 12 flag fields (`gadget_A` to `gadget_L`, values `T`/`F`), with **Aggregate keys** set to `customer_id`: **30,590** rows.

![SetToFlag output](screenshots/05_settoflag_output.png)

## Results
| Step | Rows |
|---|---|
| Customers before Distinct | 31,781 |
| Customers after Distinct | **31,769** (12 duplicates removed) |
| Aggregate output | **30,590** (one per purchasing customer) |
| SetToFlag output | **30,590** (12 flag columns) |

- Gadgets bought per customer: 1 to 12 (mean about 4.9).
- Total revenue per customer: 5 to 796 (mean about 311.6).
- 1,179 customers have no purchases, so a later merge should use a partial outer join that keeps the customer side.

## How to Reproduce
1. Open IBM SPSS Modeler and load `stream/Practical5.str`.
2. Update the file paths in the two `Var. File` nodes to point to your local `data/` folder (comma delimiter, "Read field names from file", and "Line delimiter is newline character" ticked).
3. Run each `Table` node and compare with the files in `output/`.
4. Optional: run `python scripts/reproduce_outputs.py` (needs `pandas`) to regenerate the expected outputs.

## Conclusion
After these three nodes, both datasets have the same unit of analysis (one record per customer), so they can be merged on `customer_id` in the next practical.

## Author
**Your Name** — Your course, Your institution
