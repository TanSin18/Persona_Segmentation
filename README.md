# Customer Segmentation System

## What Does This Project Do? (The Simple Version)

Imagine you have a big box of crayons, and you want to sort them into groups - all the reds together, all the blues together, and so on. That's exactly what this project does, but instead of crayons, we sort **people who shop at our store**!

### The Sorting Game

Our computer is like a super smart helper that looks at how people shop:
- What do they buy?
- How often do they visit?
- How much do they spend?

Then it puts each person into a special group so we can be better friends with them!

### The 7 Types of Shoppers

Just like there are different types of kids at a playground, we have 7 types of shoppers:

| Type | What They're Like |
|------|-------------------|
| **Experience Enthusiast** | Loves trying new and exciting things! |
| **Creative** | Young and likes cool, trendy stuff |
| **Juggler** | Busy taking care of their home and family |
| **Minimizer** | Wants shopping to be quick and easy |
| **Nester** | Loves making their home cozy and beautiful |
| **Delight Seeker** | Shops to find things that make them happy |
| **Thoughtful Appreciator** | Takes time to pick the perfect thing |

### How Do We Know Who's Who?

The computer learned from 5,000 people we already knew about. It's like:
1. Showing pictures of cats and dogs to someone
2. Telling them "this is a cat, this is a dog"
3. Now they can tell cats from dogs on their own!

Our computer learned to recognize shopping patterns the same way!

---

## The Technical Stuff (For Grown-Ups)

### Overview

Production customer segmentation system using ensemble machine learning to classify customers into 9 segments consolidated into 7 business personas.

### Customer Groups We Sort

| Group | Description |
|-------|-------------|
| **Active** | Shopped in the last year |
| **Inactive** | Shopped 1-2 years ago |
| **Lapsed** | Shopped 2+ years ago |
| **Prospect** | Identified but haven't shopped recently |

### How The Magic Works

```
Step 1: Gather shopping data (what, when, how much)
     |
     v
Step 2: Clean up the data (fill in missing pieces)
     |
     v
Step 3: Two-step sorting:
        - First sort: Split into 2 big groups
        - Second sort: Split each group into smaller ones
     |
     v
Step 4: Assign each person their "shopper type"
     |
     v
Step 5: Save results to the database
```

### Project Files

```
.
├── config.py                    # Settings and options
├── CUSTOMER_SEGMENTATION_PRODUCTION.py    # Main sorting program
├── CUSTOMER_SEGMENTATION_PRODUCTION_prospect.py    # Sorting for prospects
├── Data/                        # Input: People to sort
│   ├── Active_Customers.txt     # Our 5,000 examples to learn from
│   ├── Actives.txt
│   ├── Inactives.txt
│   └── Lapsed.txt
└── Results/                     # Output: Sorted people
    ├── Actives_preds.txt
    ├── Inactives_preds.txt
    └── Lapsed_preds.txt
```

### Quick Start

```bash
# Install what you need
pip install pandas scikit-learn imbalanced-learn

# Sort active, inactive, and lapsed customers
python CUSTOMER_SEGMENTATION_PRODUCTION.py

# Sort prospect customers
python CUSTOMER_SEGMENTATION_PRODUCTION_prospect.py
```

### What Comes Out

Results go to BigQuery table: `dw-bq-data-p00.ANALYTICAL.customer_segmentation_history`

| Column | What It Means |
|--------|---------------|
| `customer_id` | The person's ID number |
| `group_name` | Active, Inactive, Lapsed, or Prospect |
| `persona` | Their shopper type (like "Nester") |
| `predicted_label` | The specific segment (0-8) |
| `scoring_year_and_period` | When we sorted them |

### The Smart Computer Stuff

- **Random Forest** (400 trees): Does the first big sort
- **Extra Trees** (250-500 trees): Does the detailed sorting
- **SMOTE**: Makes sure we learn equally from all types
- Runs every month since 2020

---

## Who Uses This?

- **Marketing Team**: Sends the right messages to the right people
- **Strategy Team**: Understands our shoppers better

## Author

**Tanmay**

## License

Internal use only.
