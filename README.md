# Customer Segmentation System

## Overview

This repository contains a production-ready customer segmentation system that classifies customers into distinct segments using machine learning. The system processes transactional, demographic, and behavioral data to assign customers to one of 9 distinct segments, which are further consolidated into 7 business personas.

## Project Description

This implementation uses an in-house machine learning model trained on ~5,000 customer-segment mappings as the ground truth. The model replicates segmentation analysis originally based on customer survey responses.

### Customer Cohorts

The model scores customers across four distinct cohorts:

* **Active** - Customers who transacted in the last 365 days
* **Inactive** - Customers who transacted 365 days before the active timeframe (but not in active cohort)
* **Lapsed** - Customers who transacted 730 days before the inactive timeframe (but not in active or inactive cohorts)
* **Prospect** - Identified customers who transacted before the lapsed timeframe (not in other cohorts)

### Segment to Persona Mapping

The 9 customer segments are consolidated into 7 business personas:

| Customer Segment | Business Persona |
|-----------------|------------------|
| INNOVATOR | EXPERIENCE ENTHUSIAST |
| TRANSIENT MILLENNIAL, SOPHISTICATED MILLENNIAL | CREATIVE |
| PRAGMATIC HOMEMAKER | JUGGLER |
| EFFORT MINIMIZER | MINIMIZER |
| PRAGMATIC PROBLEM SOLVER, TIMELESS DECORATOR | NESTER |
| DELIGHT SEEKER | DELIGHT SEEKER |
| THOUGHTFUL APPRECIATOR | THOUGHTFUL APPRECIATOR |

## Technical Architecture

### Model Approach

The system uses a two-stage ensemble learning approach:

1. **Stage 1**: Binary Random Forest classifier separates segments 4 and 7 from other segments
2. **Stage 2**: Specialized Extra Trees classifiers predict specific segments within each group
3. **Class Balancing**: SMOTE (Synthetic Minority Over-sampling Technique) handles class imbalance
4. **Feature Engineering**: Transactional aggregations, department preferences, and behavioral metrics

### Repository Structure

```
.
├── config.py                                       # Configuration and parameters
├── CUSTOMER_SEGMENTATION_PRODUCTION.py             # Main script for Active/Inactive/Lapsed customers
├── CUSTOMER_SEGMENTATION_PRODUCTION_prospect.py    # Script for Prospect customers
├── prospect_data.txt                               # Training data for prospects
├── Data/
│   ├── Active_Customers.txt                        # Training data (ground truth)
│   ├── Actives.txt                                 # Active customers to score
│   ├── Inactives.txt                               # Inactive customers to score
│   ├── Lapsed.txt                                  # Lapsed customers to score
│   └── bcg_prospects_9.txt                         # Prospect customers to score
└── Results/
    ├── Actives_preds.txt                           # Active customer predictions
    ├── Inactives_preds.txt                         # Inactive customer predictions
    ├── Lapsed_preds.txt                            # Lapsed customer predictions
    └── bcg_prospects_9_preds.txt                   # Prospect customer predictions
```

## Business Stakeholders

* **Marketing Team** - Uses segmentation for targeted campaigns and personalization
* **Strategy and Transformation Team** - Uses segmentation for reporting and strategic insights

## Output

The model runs on a monthly cadence (since 2020P06) and stores results in BigQuery.

### Output Table

**Table Name**: `dw-bq-data-p00.ANALYTICAL.customer_segmentation_history`

### Output Columns

| Column | Description |
|--------|-------------|
| `customer_id` | Unique customer identifier |
| `group_name` | Customer cohort (Active/Inactive/Lapsed/Prospects) |
| `persona` | Business persona (primary business use) |
| `predicted_label` | Specific customer segment |
| `scoring_year_and_period` | Fiscal month when model was executed |
| `record_source` | Indicates if record is newly scored or carried over |

## Usage

### Prerequisites

```bash
pip install pandas scikit-learn imbalanced-learn
```

### Running the Model

**For Active, Inactive, and Lapsed customers:**
```bash
python CUSTOMER_SEGMENTATION_PRODUCTION.py
```

**For Prospect customers:**
```bash
python CUSTOMER_SEGMENTATION_PRODUCTION_prospect.py
```

### Configuration

All model parameters and file paths can be configured in `config.py`:

- Model hyperparameters (Random Forest, Extra Trees)
- File paths and directories
- Feature lists
- Imputation strategies

## Key Files

* **config.py** - Centralized configuration management
* **CUSTOMER_SEGMENTATION_PRODUCTION.py** - Production scoring for Active/Inactive/Lapsed cohorts
* **CUSTOMER_SEGMENTATION_PRODUCTION_prospect.py** - Production scoring for Prospect cohort
* **prospect_data.txt** - Training data for prospect model
* **Data/Active_Customers.txt** - Ground truth training data (5K labeled customers)

## Model Performance

The model uses:
- **Random Forest**: 400 estimators for first-stage classification
- **Extra Trees**: 250-500 estimators for second-stage segment prediction
- **SMOTE**: Handles class imbalance in training data
- **Cross-validation**: Ensures robust predictions across segments

## Development

### Code Quality

- Object-oriented design with clear class hierarchies
- Type hints for better code clarity
- Comprehensive docstrings
- Centralized configuration management
- Error handling and logging
- Modular, reusable components

### Future Enhancements

- Model performance monitoring
- A/B testing framework
- Real-time scoring capability
- Feature importance analysis
- Automated retraining pipeline

## Author

**Tanmay**

## License

Internal use only. All rights reserved.
