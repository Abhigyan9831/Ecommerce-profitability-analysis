# E-commerce Profit Analysis

I looked at a store's sales data to find which product groups bring in a lot of money but keep very little profit, and whether big discounts are part of the reason.

## Tableau Dashboard
**[View the interactive dashboard](https://public.tableau.com/views/ecommerce-gmv-profitabilty-dashboard/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)**

<p align="center">
  <img src="tableau/Dashboard_main.png" width="1080" height="1920">  
</p>

## Why I Did This
Selling more does not always mean earning more. If prices are cut too far, a product can sell well and still lose money. I wanted to find where this store is losing profit.

## What I Wanted to Find Out
1. How much did each category and sub-category sell, and how much profit did it make?
2. What is the profit margin for each one? (Margin = profit divided by sales.)
3. Which sub-categories have high sales but low profit?
4. Do those same sub-categories give the biggest discounts?

## The Data
Sample Superstore, a public store dataset with 9,994 order lines. I used the columns for category, sub-category, sales, quantity, discount and profit. I treated "sales" as the total value of goods sold, after discounts. All money is in dollars.

The raw file is not in this repo. Download Sample Superstore from Kaggle and save it as `data/raw/Sample_Superstore.csv`.

## What I Found

### The big picture
The store sold about $2.30M and made about $286K in profit, a margin of about 12.5%.

| Category | Sales | Profit | Margin |
|---|---|---|---|
| Technology | $836,154 | $145,455 | 17.4% |
| Furniture | $742,000 | $18,451 | 2.5% |
| Office Supplies | $719,047 | $122,491 | 17.0% |

**Furniture sold more than Office Supplies, but kept only 2.5% of its sales as profit.** The other two kept about 17%.

### Sub-categories that lose money
| Sub-category | Sales | Profit | Margin | Avg discount |
|---|---|---|---|---|
| Tables | $206,966 | -$17,725 | -8.6% | 26.1% |
| Bookcases | $114,880 | -$3,473 | -3.0% | 21.1% |
| Supplies | $46,674 | -$1,189 | -2.5% | 7.7% |

Tables are the biggest problem. They lost $17,725 on over $200K of sales. For comparison, Furniture's total profit is only $18,451. If Tables had just broken even, Furniture's profit would be about twice as high (a rough what-if, since sales would likely change too).

### High sales but low profit
I marked a sub-category as a problem when its sales were at or above the middle of all 17 sub-categories (about $114,880) and its margin was under 10%. Five were marked:

| Sub-category | Sales | Margin | Avg discount |
|---|---|---|---|
| Chairs | $328,449 | 8.1% | 17.0% |
| Storage | $223,844 | 9.5% | 7.5% |
| Tables | $206,966 | -8.6% | 26.1% |
| Machines | $189,239 | 1.8% | 30.6% |
| Bookcases | $114,880 | -3.0% | 21.1% |

Bookcases sit exactly at the sales cutoff, so they only just make this list.

### Do discounts explain it?
Partly. Four of the five problem sub-categories (Tables, Machines, Bookcases, Chairs) give average discounts of 17% or more. The best earners give small discounts: Paper (7.5% discount, 43.4% margin), Labels (6.9%, 44.4%) and Accessories (7.8%, 25.1%). Machines show it best: a 30.6% discount and only a 1.8% margin on $189K of sales.

Across all 17 sub-categories, higher discounts tend to go with lower margins, but the link is only medium strength (about -0.5), not strong.

### What does not fit
- **Storage** is on the problem list, but its discount is low (7.5%). Its low profit is probably about costs, not discounts.
- **Binders** give the biggest discount of all (37.2%) but still keep a 14.9% margin.
- **Copiers** give a 16.2% discount and still keep a 37.2% margin.
- **Supplies** lose money but are not on the list, because its sales are small.

So discounts look like part of the story, not the whole story.

### All 17 sub-categories (lowest margin first)
| Category | Sub-category | Sales | Profit | Margin | Avg discount |
|---|---|---|---|---|---|
| Furniture | Tables | $206,966 | -$17,725 | -8.6% | 26.1% |
| Furniture | Bookcases | $114,880 | -$3,473 | -3.0% | 21.1% |
| Office Supplies | Supplies | $46,674 | -$1,189 | -2.5% | 7.7% |
| Technology | Machines | $189,239 | $3,385 | 1.8% | 30.6% |
| Furniture | Chairs | $328,449 | $26,590 | 8.1% | 17.0% |
| Office Supplies | Storage | $223,844 | $21,279 | 9.5% | 7.5% |
| Technology | Phones | $330,007 | $44,516 | 13.5% | 15.5% |
| Furniture | Furnishings | $91,705 | $13,059 | 14.2% | 13.8% |
| Office Supplies | Binders | $203,413 | $30,222 | 14.9% | 37.2% |
| Office Supplies | Appliances | $107,532 | $18,138 | 16.9% | 16.7% |
| Office Supplies | Art | $27,119 | $6,528 | 24.1% | 7.5% |
| Technology | Accessories | $167,380 | $41,937 | 25.1% | 7.8% |
| Office Supplies | Fasteners | $3,024 | $950 | 31.4% | 8.2% |
| Technology | Copiers | $149,528 | $55,618 | 37.2% | 16.2% |
| Office Supplies | Envelopes | $16,476 | $6,964 | 42.3% | 8.0% |
| Office Supplies | Paper | $78,479 | $34,054 | 43.4% | 7.5% |
| Office Supplies | Labels | $12,486 | $5,546 | 44.4% | 6.9% |

## What I Would Suggest
- Check the prices and discount rules for Tables, Bookcases and Machines first.
- Look at the product costs for Chairs and Storage, because discounts do not fully explain their low margins.
- Find out why Binders and Copiers stay profitable with big discounts, and see if that can be copied.

## What Could Be Better
- **Test discounts more directly.** Group individual orders by discount size (none, small, large) and compare profit. This would show the link more clearly than sub-category averages.
- **Use product costs.** This data has no cost or supplier details, so I cannot say why Storage and Chairs earn so little.
- **Look at time and region.** I did not check whether the problems are getting better or worse, or whether they differ by place.
- **Weigh discounts by sales.** My average discount treats every order line equally, so big orders do not count extra.

## Limits
- This is a public practice dataset, not real company data. The project shows how I work.
- The cutoffs (middle sales, 10% margin) are my own choice and can be changed.
- I showed that discounts and low profit appear together. I did not prove that discounts cause it.

## How I Did It
1. **SQL:** added up sales, profit and discounts for each category and sub-category
2. **Python (Pandas):** worked out margins and marked the problem sub-categories
3. **Tableau:** built charts for margin, sales vs margin, and discount vs margin

## Project Files
```
data/processed/category_profitability.csv   Final results used in Tableau
sql_queries/                                SQL for adding up sales and profit
src/db_loader.py                            Loads the data into a database
src/analysis.py                             Works out margins and marks problems
tableau/                                    Dashboard screenshot
```

## How to Run
```bash
pip install -r requirements.txt
python src/db_loader.py
python src/analysis.py
```

