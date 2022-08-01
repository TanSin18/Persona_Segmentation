# BBBY-Segmentation

# Process
BBBY customer Segmentation (BCG Segments) **(In Production)**

# Description
BCG had performed couple of surveys and built a segmentaiton model based on the survey responses. Objective of this process is to build an inhouse segmentation model that helps to segment the our BBBY customers into BCG segments (9 segments). BCG provided ~5k customer-segment mapping which is our single source of truth. We use transactional, demographic and model factory variables to build the model to mimic the segmentation that BCG has performed. We score the customers based on the following timeframe with the same training data, 

* **Active** --> Customers who transacted in the last 365 days
* **Inactive** --> Customers who transacted 365 days before the actives timeframe and are not part of the active cohort
* **Lapsed** --> Customers who transacted 730 days before the inactives timeframe and are not part of the actives and inactives cohort
* **Prospect** --> Customers who are not part of the actives, inactives and lapsed cohort. Identified customers or transacted before the lapsed timeframe

Business condensed the segemnts into 7 personas based on rules,

* **EXPERIENCE ENTHUSIAST** --> INNOVATOR
* **TRANSIENT MILLENNIAL, SOPHISTICATED MILLENNIAL** --> CREATIVE
* **PRAGMATIC HOMEMAKER** --> JUGGLER
* **EFFORT MINIMIZER** --> MINIMIZER
* **PRAGMATIC PROBLEM SOLVER, TIMELESS DECORATOR** --> NESTER
* **DELIGHT SEEKER** --> DELIGHT SEEKER
* **THOUGHTFUL APPRECIATOR** --> THOUGHTFUL APPRECIATOR

# Business Stakeholders
* **Marketing Team** --> Uses this information for campaigns when needed
* **Strategy and Transformation Team** --> Uses this information for reporting

# Output
We run the model on a monthly cadence since 2020P06 and store it in BQ. Some of the historical tables are also scored for Lei Dong's analysis
* Table Name: `dw-bq-data-p00.ANALYTICAL.bcg_history` 
# Columns
* **customer_id:** Customer's ID
* **group_name:** Active/Inactive/Lapsed/Prospects
* **persona:** BCG persona (this is what we use)
* **predicted_label:** BCG segments
* **scoring_year_and_period:** Fiscal month when the model is run
* **record_source:** Indicates if the record is scored or carried over from the previous run


# Productionalized by
Sanjaya Ganjam-nagabhushan

# Github files
* **Active_Customers.zip** --> Training file (Single source of truth)
* **prospect_data.txt** --> Training file (prospect data)
* **BCG_SEGMENTATION_PRODUCTION.py** --> Python Code for scoring the active, inactive and lapsed customers
* **BCG_SEGMENTATION_PRODUCTION_prospect.py** --> Python Code for scoring prospect customers
* **bcg_actives_prod.sql** --> SQL code for extracting Active, Inactive and lapsed customers who will be scored by the model
* **bcg_prospect_prod.sql** --> SQL code for extracting prospect customers who will be scored by the model
* **BCG_Segmentation_v2.pptx** --> Information about how the model was built
* **Topline Segment Data.pptx** --> BBBY segment information based on market and inhouse variables










