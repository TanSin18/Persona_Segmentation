"""
Customer Segmentation - Production Module

This module scores Active, Inactive, and Lapsed customers using
ensemble machine learning models to predict customer segments.

The segmentation model uses transactional, demographic, and model factory
variables to classify customers into 9 distinct segments.
"""

import pandas as pd
from pathlib import Path
from typing import Tuple, List
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from imblearn.over_sampling import SMOTE

import config


class CustomerSegmentationModel:
    """
    Customer Segmentation Model for Active, Inactive, and Lapsed customers.

    This model uses a two-stage classification approach:
    1. First classifier separates segments 4,7 from others
    2. Second stage uses specialized classifiers for each group
    """

    def __init__(self):
        """Initialize the segmentation model with encoders and parameters."""
        self.label_encoders = {}
        self.smote = SMOTE(random_state=config.RANDOM_STATE)

    def load_data(self, file_path: Path) -> pd.DataFrame:
        """
        Load data from file.

        Args:
            file_path: Path to the data file

        Returns:
            DataFrame containing the loaded data
        """
        return pd.read_csv(
            file_path,
            sep=config.FILE_SEPARATOR,
            encoding=config.FILE_ENCODING
        )

    def prepare_training_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Prepare training data with feature engineering.

        Args:
            data: Raw training data

        Returns:
            Processed training data with engineered features
        """
        # Calculate max spent sub-department
        sub_dept_sales = data.groupby(
            ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME']
        )['GROSS_SALES'].sum().rename('Total_purchase').reset_index()

        sub_dept_sales['Max_purchase'] = sub_dept_sales.groupby(
            'CUSTOMER_ID'
        )['Total_purchase'].transform('max')

        max_spent_dept = sub_dept_sales[
            sub_dept_sales['Total_purchase'] == sub_dept_sales['Max_purchase']
        ].sort_values('Max_purchase').groupby('CUSTOMER_ID').first().reset_index()

        max_spent_dept = max_spent_dept[['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME']]
        max_spent_dept.columns = ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME_max_spent']

        # Calculate total purchase amount
        total_purchase = data.groupby(
            'CUSTOMER_ID'
        )['GROSS_SALES'].sum().rename('Total_purchase').reset_index()

        # Get highest priced SKU department info
        data['Max_purchase'] = data.groupby(
            'CUSTOMER_ID'
        )['GROSS_SALES'].transform('max')

        priced_sku = data[data['GROSS_SALES'] == data['Max_purchase']].sort_values(
            'GROSS_SALES'
        ).groupby('CUSTOMER_ID').first().reset_index()

        priced_sku = priced_sku[[
            'CUSTOMER_ID', 'DEPARTMENT_NAME', 'SUB_DEPARTMENT_NAME'
        ]].drop_duplicates()
        priced_sku.columns = [
            'CUSTOMER_ID',
            'DEPARTMENT_NAME_priced_SKU',
            'SUB_DEPARTMENT_NAME_priced_SKU'
        ]

        # Drop unnecessary columns and merge engineered features
        columns_to_drop = [
            'LAST_PURCHASE', 'LAST_PURCHASE_MONTH', 'HOUSEHOLD_EFFECTIVE_DATE',
            'LAST_PURCHASE_DATE', 'POS_ITEM_SKU_NUM', 'CLASS_NAME',
            'ITEM_CATEGORY_DESC', 'DEPARTMENT_NAME', 'SUB_DEPARTMENT_NAME',
            'GROSS_SALES', 'EMAIL_ADDRESS_ID', 'ADDRESS_ID', 'Max_purchase'
        ]

        processed_data = data.drop(columns=columns_to_drop, errors='ignore')
        processed_data = processed_data.merge(max_spent_dept, on='CUSTOMER_ID')
        processed_data = processed_data.merge(priced_sku, on='CUSTOMER_ID')
        processed_data = processed_data.merge(total_purchase, on='CUSTOMER_ID')

        return processed_data.drop_duplicates()

    def prepare_testing_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Prepare testing data with feature engineering.

        Args:
            data: Raw testing data

        Returns:
            Processed testing data with engineered features
        """
        # Calculate max spent sub-department
        sub_dept_sales = data.groupby(
            ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME']
        )['GROSS_SALES'].sum().rename('Total_purchase').reset_index()

        sub_dept_sales['Max_purchase'] = sub_dept_sales.groupby(
            'CUSTOMER_ID'
        )['Total_purchase'].transform('max')

        max_spent_dept = sub_dept_sales[
            sub_dept_sales['Total_purchase'] == sub_dept_sales['Max_purchase']
        ].sort_values('Max_purchase').groupby('CUSTOMER_ID').first().reset_index()

        max_spent_dept = max_spent_dept[['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME']]
        max_spent_dept.columns = ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME_max_spent']

        # Calculate total purchase amount
        total_purchase = data.groupby(
            'CUSTOMER_ID'
        )['GROSS_SALES'].sum().rename('Total_purchase').reset_index()

        # Get highest priced SKU department info
        data['Max_purchase'] = data.groupby(
            'CUSTOMER_ID'
        )['GROSS_SALES'].transform('max')

        priced_sku = data[data['GROSS_SALES'] == data['Max_purchase']].sort_values(
            'GROSS_SALES'
        ).groupby('CUSTOMER_ID').first().reset_index()

        priced_sku = priced_sku[[
            'CUSTOMER_ID', 'DEPARTMENT_NAME', 'SUB_DEPARTMENT_NAME'
        ]].drop_duplicates()
        priced_sku.columns = [
            'CUSTOMER_ID',
            'DEPARTMENT_NAME_priced_SKU',
            'SUB_DEPARTMENT_NAME_priced_SKU'
        ]

        # Drop unnecessary columns and merge engineered features
        columns_to_drop = [
            'POS_ITEM_SKU_NUM', 'CLASS_NAME', 'ITEM_CATEGORY_DESC',
            'DEPARTMENT_NAME', 'SUB_DEPARTMENT_NAME', 'GROSS_SALES',
            'ADDRESS_ID', 'Max_purchase'
        ]

        processed_data = data.drop(columns=columns_to_drop, errors='ignore')
        processed_data = processed_data.merge(max_spent_dept, on='CUSTOMER_ID')
        processed_data = processed_data.merge(priced_sku, on='CUSTOMER_ID')
        processed_data = processed_data.merge(total_purchase, on='CUSTOMER_ID')

        return processed_data.drop_duplicates()

    def impute_missing_values(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Impute missing values in the dataset.

        Args:
            data: DataFrame with missing values

        Returns:
            DataFrame with imputed values
        """
        data = data.copy()

        # Impute categorical features
        data['AGE_DISTRO'] = data['AGE_DISTRO'].fillna(
            config.DEFAULT_CATEGORICAL_IMPUTATION
        )

        # Impute numeric features
        data['BBB_R'] = data['BBB_R'].fillna(config.DEFAULT_NUMERIC_IMPUTATION)
        data['BBB_INSTORE_M_2Y'] = data['BBB_INSTORE_M_2Y'].fillna(
            config.DEFAULT_NUMERIC_IMPUTATION
        )

        # Fill remaining missing values with 0
        data = data.fillna(config.DEFAULT_IMPUTATION_VALUE)

        return data

    def encode_categorical_features(
        self,
        train_data: pd.DataFrame,
        test_data: pd.DataFrame
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Encode categorical features using LabelEncoder.

        Args:
            train_data: Training data
            test_data: Testing data

        Returns:
            Tuple of (encoded_train_data, encoded_test_data)
        """
        train_data = train_data.copy()
        test_data = test_data.copy()

        # Categorical columns that appear in both train and test
        shared_categorical_cols = [
            'ECOM_ORDER_SOURCE_CD',
            'SUB_DEPARTMENT_NAME_max_spent',
            'DEPARTMENT_NAME_priced_SKU',
            'SUB_DEPARTMENT_NAME_priced_SKU'
        ]

        # Encode shared categorical features
        for col in shared_categorical_cols:
            if col in train_data.columns and col in test_data.columns:
                combined_values = list(set(
                    list(train_data[col]) + list(test_data[col])
                ))
                encoder = LabelEncoder().fit(combined_values)
                self.label_encoders[col] = encoder
                train_data[col] = encoder.transform(train_data[col])
                test_data[col] = encoder.transform(test_data[col])

        # Encode training-only categorical features
        if 'AGE_DISTRO' in train_data.columns:
            encoder = LabelEncoder().fit(train_data['AGE_DISTRO'])
            self.label_encoders['AGE_DISTRO'] = encoder
            train_data['AGE_DISTRO'] = encoder.transform(train_data['AGE_DISTRO'])

            if 'AGE_DISTRO' in test_data.columns:
                test_data['AGE_DISTRO'] = encoder.transform(test_data['AGE_DISTRO'])

        if 'SEGMENTS' in train_data.columns:
            encoder = LabelEncoder().fit(train_data['SEGMENTS'])
            self.label_encoders['SEGMENTS'] = encoder
            train_data['SEGMENTS'] = encoder.transform(train_data['SEGMENTS'])

        return train_data, test_data

    def train_and_predict(
        self,
        train_data: pd.DataFrame,
        test_data: pd.DataFrame
    ) -> pd.DataFrame:
        """
        Train the two-stage model and generate predictions.

        Args:
            train_data: Training data with SEGMENTS column
            test_data: Testing data without SEGMENTS column

        Returns:
            DataFrame with predictions
        """
        # Stage 1: Binary classification to separate segment groups
        train_data['FirstTarget'] = train_data['SEGMENTS'].apply(
            lambda x: 1 if x in config.FIRST_MODEL_SEGMENTS else 0
        )

        X_train = train_data.drop(['CUSTOMER_ID', 'SEGMENTS', 'FirstTarget'], axis=1)
        y_train = train_data['FirstTarget']

        # Apply SMOTE for class balance
        X_train_balanced, y_train_balanced = self.smote.fit_resample(X_train, y_train)

        # Train first-stage Random Forest classifier
        rf_classifier = RandomForestClassifier(
            n_estimators=config.RF_N_ESTIMATORS,
            criterion=config.RF_CRITERION,
            min_samples_split=config.RF_MIN_SAMPLES_SPLIT,
            min_samples_leaf=config.RF_MIN_SAMPLES_LEAF,
            max_features=config.RF_MAX_FEATURES,
            max_depth=config.RF_MAX_DEPTH,
            bootstrap=config.RF_BOOTSTRAP,
            random_state=config.RANDOM_STATE
        )
        rf_classifier.fit(X_train_balanced, y_train_balanced)

        # Predict on test data
        X_test = test_data.drop(['CUSTOMER_ID'], axis=1)
        first_stage_predictions = rf_classifier.predict(X_test)

        # Split test data based on first-stage predictions
        X_test['Predictions_first_model'] = first_stage_predictions
        first_model_indices = X_test[X_test['Predictions_first_model'] == 1].index
        second_model_indices = X_test[X_test['Predictions_first_model'] == 0].index

        test_first_model = test_data[test_data.index.isin(first_model_indices)]
        test_second_model = test_data[test_data.index.isin(second_model_indices)]

        X_first = test_first_model.drop(['CUSTOMER_ID'], axis=1)
        X_second = test_second_model.drop(['CUSTOMER_ID'], axis=1)

        print(f'Total test data shape: {X_test.shape}')
        print(f'First model data: {X_first.shape}')
        print(f'Second model data: {X_second.shape}')

        # Stage 2a: Train classifiers for segments 4 and 7
        train_first_group = train_data[
            train_data['SEGMENTS'].isin(config.FIRST_MODEL_SEGMENTS)
        ]
        X_first_group = train_first_group.drop(
            ['CUSTOMER_ID', 'SEGMENTS', 'FirstTarget'], axis=1
        )
        y_first_group = train_first_group['SEGMENTS']

        X_first_balanced, y_first_balanced = self.smote.fit_resample(
            X_first_group, y_first_group
        )
        y_first_dummies = pd.get_dummies(y_first_balanced, prefix='Segments')

        predictions_first = pd.DataFrame()
        for segment in config.FIRST_MODEL_SEGMENTS:
            et_classifier = ExtraTreesClassifier(
                n_estimators=config.ET_N_ESTIMATORS,
                max_depth=config.ET_MAX_DEPTH,
                random_state=config.RANDOM_STATE
            )
            et_classifier.fit(X_first_balanced, y_first_dummies[f'Segments_{segment}'])
            predictions_first[f'Segments_{segment}'] = list(
                et_classifier.predict_proba(X_first)
            )

        print(f'First group predictions: {predictions_first.shape}')

        # Stage 2b: Train classifiers for remaining segments
        train_second_group = train_data[
            train_data['SEGMENTS'].isin(config.SECOND_MODEL_SEGMENTS)
        ]
        X_second_group = train_second_group.drop(
            ['CUSTOMER_ID', 'SEGMENTS', 'FirstTarget'], axis=1
        )
        y_second_group = train_second_group['SEGMENTS']

        X_second_balanced, y_second_balanced = self.smote.fit_resample(
            X_second_group, y_second_group
        )
        y_second_dummies = pd.get_dummies(y_second_balanced, prefix='Segments')

        predictions_second = pd.DataFrame()
        for segment in config.SECOND_MODEL_SEGMENTS:
            et_classifier = ExtraTreesClassifier(
                n_estimators=config.ET_N_ESTIMATORS,
                max_depth=config.ET_MAX_DEPTH,
                random_state=config.RANDOM_STATE
            )
            et_classifier.fit(X_second_balanced, y_second_dummies[f'Segments_{segment}'])
            predictions_second[f'Segments_{segment}'] = list(
                et_classifier.predict_proba(X_second)
            )

        print(f'Second group predictions: {predictions_second.shape}')

        # Combine predictions
        final_predictions = pd.concat([predictions_first, predictions_second])
        final_predictions = final_predictions.fillna('[0.0,0.0]')

        # Extract probabilities
        for segment in config.ALL_SEGMENTS:
            if f'Segments_{segment}' in final_predictions.columns:
                final_predictions[f'Segments_{segment}'] = final_predictions[
                    f'Segments_{segment}'
                ].apply(lambda x: x[1]).astype('float')

        # Get final predictions
        final_predictions['Predicted_Label_enc'] = final_predictions.drop(
            columns=['CUSTOMER_ID'], errors='ignore'
        ).idxmax(axis=1).str[-1]

        final_predictions['Max_Probability'] = final_predictions.drop(
            ['Predicted_Label_enc'], axis=1
        ).max(axis=1)

        # Decode segment labels
        final_predictions['Predicted_Label'] = list(
            self.label_encoders['SEGMENTS'].inverse_transform(
                list(final_predictions['Predicted_Label_enc'].astype(int))
            )
        )

        # Add customer IDs
        final_predictions['CUSTOMER_ID'] = list(
            test_first_model['CUSTOMER_ID']
        ) + list(test_second_model['CUSTOMER_ID'])

        return final_predictions[['CUSTOMER_ID', 'Predicted_Label']]

    def process_customer_group(self, group_name: str) -> None:
        """
        Process a specific customer group (Actives, Inactives, or Lapsed).

        Args:
            group_name: Name of the customer group to process
        """
        print(f"\nProcessing {group_name} customers...")

        # Load data
        training_file = config.TRAINING_DATA_FILE
        testing_file = config.DATA_DIR / f"{group_name}.txt"

        if not training_file.exists():
            raise FileNotFoundError(f"Training file not found: {training_file}")
        if not testing_file.exists():
            raise FileNotFoundError(f"Testing file not found: {testing_file}")

        train_raw = self.load_data(training_file)
        test_raw = self.load_data(testing_file)

        # Feature engineering
        train_processed = self.prepare_training_features(train_raw)
        test_processed = self.prepare_testing_features(test_raw)

        # Select required features
        train_data = train_processed[config.ACTIVE_FEATURES].copy()
        test_features = [f for f in config.ACTIVE_FEATURES if f != 'SEGMENTS']
        test_data = test_processed[test_features].copy()

        # Impute missing values
        train_data = self.impute_missing_values(train_data)
        test_data = self.impute_missing_values(test_data)

        # Encode categorical features
        train_data, test_data = self.encode_categorical_features(train_data, test_data)

        # Train and predict
        predictions = self.train_and_predict(train_data, test_data)

        # Save results
        output_file = config.RESULTS_DIR / f"{group_name}_preds.txt"
        predictions.to_csv(
            output_file,
            sep=config.FILE_SEPARATOR,
            index=False
        )
        print(f"Predictions saved to: {output_file}")


def main():
    """Main execution function."""
    model = CustomerSegmentationModel()

    # Process each customer group
    customer_groups = ['Actives', 'Inactives', 'Lapsed']

    for group in customer_groups:
        try:
            model.process_customer_group(group)
        except Exception as e:
            print(f"Error processing {group}: {str(e)}")
            continue

    print("\nSegmentation process completed successfully!")


if __name__ == "__main__":
    main()
