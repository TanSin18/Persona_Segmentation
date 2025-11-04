"""
Configuration module for BCG Customer Segmentation.

This module contains all configuration parameters and constants
used throughout the segmentation process.
"""

from pathlib import Path
from typing import List

# Directories
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "Data"
RESULTS_DIR = BASE_DIR / "Results"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# File paths
TRAINING_DATA_FILE = DATA_DIR / "Active_Customers.txt"
PROSPECT_TRAINING_FILE = DATA_DIR / "prospect_data.txt"

# Data processing parameters
FILE_SEPARATOR = '|'
FILE_ENCODING = 'latin'

# Model parameters
RANDOM_STATE = 42
DEFAULT_IMPUTATION_VALUE = 0
DEFAULT_CATEGORICAL_IMPUTATION = 'UNKNOWN'
DEFAULT_NUMERIC_IMPUTATION = 11

# Random Forest parameters
RF_N_ESTIMATORS = 400
RF_CRITERION = 'entropy'
RF_MIN_SAMPLES_SPLIT = 15
RF_MIN_SAMPLES_LEAF = 5
RF_MAX_FEATURES = 'sqrt'
RF_MAX_DEPTH = 15
RF_BOOTSTRAP = False

# Extra Trees parameters (Active/Inactive/Lapsed)
ET_N_ESTIMATORS = 250
ET_MAX_DEPTH = 25

# Extra Trees parameters (Prospects)
ET_PROSPECT_N_ESTIMATORS = 500
ET_PROSPECT_MIN_SAMPLES_SPLIT = 25

# Segment mappings
FIRST_MODEL_SEGMENTS = [4, 7]
SECOND_MODEL_SEGMENTS = [0, 1, 2, 3, 5, 6, 8]
ALL_SEGMENTS = list(range(9))

# Feature lists for Active/Inactive/Lapsed customers
ACTIVE_FEATURES: List[str] = [
    'A_A8600N_ADT_AGE_45_54_YES',
    'A_A8600N_ADT_AGE_FMLE_45_54_YES',
    'A_A8600N_ADT_AGE_MALE_45_54_YES',
    'ECOM_ORDER_SOURCE_CD',
    'A_A8600N_ADT_AGE_25_34_YES',
    'PH_CREDEEM730D',
    'A_A8600N_ADT_AGE_MALE_25_34_YES',
    'PH_CREDEEM548D',
    'PH_MREDEEM730D_PERC',
    'PH_MREDEEM730D',
    'PH_REDEEM730D',
    'PH_MREDEEM548D_PERC',
    'PH_MREDEEM548D',
    'PH_REDEEM548D',
    'PH_CREDEEM365D',
    'PCT_SALES_ON_TXN_DOL_COUPON',
    'PH_MREDEEM365D_PERC',
    'PCT_TXN_DOL_COUPON_DEPTH',
    'PH_MCPSALE730D',
    'PH_MREDEEM365D',
    'PCT_ITEMS_ON_TXN_DOL_COUPON',
    'PH_REDEEM365D',
    'PH_MCPSALE548D',
    'PCT_TXNS_ON_TXN_DOL_COUPON',
    'PH_REDEEM182D',
    'PH_MREDEEM182D_PERC',
    'PH_CREDEEM182D',
    'PH_MREDEEM182D',
    'PCT_ANY_SAVINGS_DEPTH',
    'AGE_DISTRO',
    'A_AAP000447N_ASET_PRPN_DIS_INC',
    'BBB_MOST_SHOP_STR_DIST',
    'NET_MARGIN_PCT',
    'AVG_UNIT_PRICE',
    'MARGIN_PCT',
    'HOME_STORE_DISTANCE_NBR',
    'NET_AVG_UNIT_PRICE',
    'Total_purchase',
    'SUB_DEPARTMENT_NAME_priced_SKU',
    'A_A8600N_ADT_AGE_65_74_YES',
    'BBB_INSTORE_M_2Y',
    'PCT_ANY_COUPON_DEPTH',
    'AVG_SALES_PER_TXN',
    'AVG_NET_SALES_PER_TXN',
    'NET_MARGIN_AMT',
    'AVG_PURCHASE_CYCLE',
    'RECENCY',
    'AVG_TOTAL_ITEMS_PER_TXN',
    'A_A6686N_RFM_TOT_OFF_DLR_AMT',
    'A_A8588N_HM_SQR_FT',
    'SUB_DEPARTMENT_NAME_max_spent',
    'DEPARTMENT_NAME_priced_SKU',
    'PCT_SALES_ON_ANY_COUPON',
    'MARGIN_AMT',
    'BBB_R',
    'CUSTOMER_ID',
    'SEGMENTS'
]

# Feature lists for Prospect customers
PROSPECT_FEATURES: List[str] = [
    'A_A8600N_ADT_AGE_45_54_YES',
    'A_A8600N_ADT_AGE_FMLE_45_54_YES',
    'PH_CREDEEM365D',
    'PH_CREDEEM548D',
    'PH_CREDEEM182D',
    'A_A8600N_ADT_AGE_25_34_YES',
    'A_A8600N_ADT_AGE_MALE_45_54_YES',
    'PH_CREDEEM730D',
    'PH_MREDEEM365D_PERC',
    'A_A8600N_ADT_AGE_MALE_25_34_YES',
    'PH_REDEEM365D',
    'PH_REDEEM182D',
    'PH_MREDEEM365D',
    'PH_MREDEEM182D',
    'BABY_ECOM_R',
    'PH_MREDEEM730D_PERC',
    'BABY_ECOM_R_DECILE',
    'NUM_DEPARTMENTS',
    'COUPON_TXN_DOLL_OFF_AMT',
    'PH_REDEEM548D',
    'BABY_R_DECILE',
    'PH_MREDEEM548D',
    'BABY_R',
    'PH_MREDEEM548D_PERC',
    'PH_MREDEEM730D',
    'COUPON_TXN_DOLL_OFF_TXNS',
    'PH_REDEEM730D',
    'COUPON_ITEM_PCT_OFF_ITEMS',
    'PH_MREDEEM182D_PERC',
    'BABY_INSTORE_F_2Y',
    'NUM_CLASSES',
    'BABY_OFFCOUPON_R_DECILE_2Y',
    'NUM_ITEM_CATEGORIES',
    'BABY_OFFCOUPON_R_2Y',
    'COUPON_TXN_DOLL_OFF_ITEMS',
    'PH_MCPSALE730D',
    'MKD_DISC_TXNS',
    'PH_MCPSALE365D',
    'COUPON_ITEM_PCT_OFF_TXNS',
    'PH_MCPSALE548D',
    'BABY_ECOM_RFM_DECILE',
    'BABY_ONCOUPON_F',
    'PCT_TXNS_ON_TXN_PCT_COUPON',
    'BABY_ONCOUPON_R_DECILE',
    'A_A8479N_NET_WORTH_10K_25K',
    'BABY_ONCOUPON_R',
    'CTS_ONCOUPON_M_2Y',
    'BBB_RFM_DECILE',
    'BBB_INSTORE_F_DECILE_2Y',
    'BBB_F_DECILE',
    'BBB_R',
    'PH_PREDEEM182D',
    'BABY_ECOM_F_DECILE',
    'CUSTOMER_ID',
    'SEGMENTS',
    'AGE_DISTRO'
]

# Columns that need specific imputation values
IMPUTATION_COLUMNS = [
    'BBB_R',
    'BBB_INSTORE_M_2Y',
    'BABY_ECOM_R',
    'BABY_ECOM_R_DECILE',
    'BABY_R_DECILE',
    'BABY_R',
    'BABY_INSTORE_F_2Y',
    'BABY_OFFCOUPON_R_DECILE_2Y',
    'BABY_OFFCOUPON_R_2Y',
    'BABY_ECOM_RFM_DECILE',
    'BABY_ONCOUPON_F',
    'BABY_ONCOUPON_R_DECILE',
    'BABY_ONCOUPON_R',
    'CTS_ONCOUPON_M_2Y',
    'BBB_RFM_DECILE',
    'BBB_INSTORE_F_DECILE_2Y',
    'BBB_F_DECILE',
    'BABY_ECOM_F_DECILE'
]
