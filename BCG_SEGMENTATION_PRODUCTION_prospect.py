"""
BCG Customer Segmentation - Prospect Module

This module scores Prospect customers using ensemble machine learning models
to predict BCG segments.

Prospect customers are those who are not part of the active, inactive, or
lapsed cohorts - either identified customers or those who transacted before
the lapsed timeframe.
"""

import pandas as pd
from pathlib import Path
from typing import Tuple, List
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from imblearn.over_sampling import SMOTE

import config


class BCGProspectSegmentationModel:
    """
    BCG Customer Segmentation Model for Prospect customers.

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

    def prepare_data(
        self,
        data: pd.DataFrame,
        include_segments: bool = True
    ) -> pd.DataFrame:
        """
        Prepare data by selecting required features.

        Args:
            data: Raw input data
            include_segments: Whether to include SEGMENTS column

        Returns:
            Processed data with selected features
        """
        if include_segments:
            features = config.PROSPECT_FEATURES
        else:
            features = [f for f in config.PROSPECT_FEATURES if f != 'SEGMENTS']

        return data[features].drop_duplicates()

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

        # Impute numeric features with specific columns
        for col in config.IMPUTATION_COLUMNS:
            if col in data.columns:
                data[col] = data[col].fillna(config.DEFAULT_NUMERIC_IMPUTATION)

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

        # Encode AGE_DISTRO
        if 'AGE_DISTRO' in train_data.columns:
            encoder = LabelEncoder().fit(train_data['AGE_DISTRO'])
            self.label_encoders['AGE_DISTRO'] = encoder
            train_data['AGE_DISTRO'] = encoder.transform(train_data['AGE_DISTRO'])

            if 'AGE_DISTRO' in test_data.columns:
                test_data['AGE_DISTRO'] = encoder.transform(test_data['AGE_DISTRO'])

        # Encode SEGMENTS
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
                n_estimators=config.ET_PROSPECT_N_ESTIMATORS,
                min_samples_split=config.ET_PROSPECT_MIN_SAMPLES_SPLIT,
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
                n_estimators=config.ET_PROSPECT_N_ESTIMATORS,
                min_samples_split=config.ET_PROSPECT_MIN_SAMPLES_SPLIT,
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

    def process_prospects(self, test_file_name: str) -> None:
        """
        Process prospect customers.

        Args:
            test_file_name: Name of the test file (without path)
        """
        print(f"\nProcessing prospect customers from {test_file_name}...")

        # Load data
        training_file_1 = config.TRAINING_DATA_FILE
        training_file_2 = config.PROSPECT_TRAINING_FILE
        testing_file = config.DATA_DIR / f"{test_file_name}.txt"

        if not training_file_1.exists():
            raise FileNotFoundError(f"Training file not found: {training_file_1}")
        if not training_file_2.exists():
            raise FileNotFoundError(f"Prospect training file not found: {training_file_2}")
        if not testing_file.exists():
            raise FileNotFoundError(f"Testing file not found: {testing_file}")

        # Load training data from both sources
        train_raw_1 = self.load_data(training_file_1)
        train_raw_2 = self.load_data(training_file_2)
        test_raw = self.load_data(testing_file)

        # Prepare data
        train_data_1 = self.prepare_data(train_raw_1, include_segments=True)
        train_data_2 = self.prepare_data(train_raw_2, include_segments=True)
        test_data = self.prepare_data(test_raw, include_segments=False)

        # Combine training data
        train_data = pd.concat([train_data_1, train_data_2])

        # Impute missing values
        train_data = self.impute_missing_values(train_data)
        test_data = self.impute_missing_values(test_data)

        # Encode categorical features
        train_data, test_data = self.encode_categorical_features(train_data, test_data)

        # Train and predict
        predictions = self.train_and_predict(train_data, test_data)

        # Save results
        output_file = config.RESULTS_DIR / f"{test_file_name}_preds.txt"
        predictions.to_csv(
            output_file,
            sep=config.FILE_SEPARATOR,
            index=False
        )
        print(f"Predictions saved to: {output_file}")


def main():
    """Main execution function."""
    model = BCGProspectSegmentationModel()

    # Process prospects
    try:
        model.process_prospects('bcg_prospects_9')
        print("\nProspect segmentation process completed successfully!")
    except Exception as e:
        print(f"Error processing prospects: {str(e)}")
        raise


if __name__ == "__main__":
    main()
