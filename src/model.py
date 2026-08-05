# ==========================================
# LoanLens AI - Loan Prediction Model
# ==========================================

import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


class LoanPredictionModel:

    def __init__(self, data_path="data/cleaned/cleaned_dataset.csv"):

        self.data_path = data_path
        self.model_path = "models/loan_prediction_model.pkl"

        self.df = None
        self.model = None


    # =============================
    # Load Data
    # =============================
    def load_data(self):

        print("\nLoading Clean Dataset...")

        if not os.path.exists(self.data_path):
            raise FileNotFoundError(
                f"Dataset not found: {self.data_path}"
            )

        self.df = pd.read_csv(self.data_path)

        print("✅ Dataset Loaded")
        print("Dataset Shape:", self.df.shape)

    # =============================
    # Data Preprocessing
    # =============================
    def preprocess(self):

        print("\n========== PREPROCESSING ==========")

        self.load_data()

        print("Before Processing:")
        print(self.df.head())

        # Fill missing values

        for col in self.df.columns:

            if self.df[col].dtype == "object":

                self.df[col] = self.df[col].fillna(
                    self.df[col].mode()[0]
                )

            else:

                self.df[col] = self.df[col].fillna(
                    self.df[col].median()
                )


        print("\n✅ Missing Values Handled")


        # Save processed data

        os.makedirs(
            "data/cleaned",
            exist_ok=True
        )


        self.df.to_csv(
            "data/cleaned/processed_dataset.csv",
            index=False
        )


        print(
            "✅ Processed Dataset Saved"
        )

    # =============================
    # Train Model
    # =============================
    def train(self):

        self.load_data()


        print("\n========== MODEL DEBUG ==========")
        print(self.df.head())
        print("\nColumns:")
        print(self.df.columns.tolist())
        print("================================")


        target = "Current_loan_status"


        if target not in self.df.columns:
            raise Exception(
                "Target column Current_loan_status not found"
            )


        # Remove missing target

        self.df.dropna(
            subset=[target],
            inplace=True
        )


        X = self.df.drop(
            target,
            axis=1
        )

        y = self.df[target]


        print("\nFeatures Shape:", X.shape)
        print("Target Shape:", y.shape)



        categorical_features = X.select_dtypes(
            include=["object"]
        ).columns


        numerical_features = X.select_dtypes(
            exclude=["object"]
        ).columns



        preprocessor = ColumnTransformer(

            transformers=[

                (
                    "categorical",
                    OneHotEncoder(
                        handle_unknown="ignore"
                    ),
                    categorical_features
                )

            ],

            remainder="passthrough"

        )



        self.model = Pipeline(

            steps=[

                (
                    "preprocessor",
                    preprocessor
                ),

                (
                    "classifier",
                    RandomForestClassifier(
                        n_estimators=200,
                        random_state=42
                    )
                )

            ]

        )



        X_train, X_test, y_train, y_test = train_test_split(

            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y

        )



        print("\nTraining Model...")

        self.model.fit(
            X_train,
            y_train
        )



        y_pred = self.model.predict(
            X_test
        )


        accuracy = accuracy_score(
            y_test,
            y_pred
        )


        print("\n========== MODEL PERFORMANCE ==========")

        print(
            "Accuracy:",
            round(accuracy * 100, 2),
            "%"
        )


        print("\nClassification Report:")
        print(
            classification_report(
                y_test,
                y_pred
            )
        )


        print("\nConfusion Matrix:")
        print(
            confusion_matrix(
                y_test,
                y_pred
            )
        )



        self.save_model()



    # =============================
    # Save Model
    # =============================
    def save_model(self):

        os.makedirs(
            "models",
            exist_ok=True
        )


        joblib.dump(
            self.model,
            self.model_path
        )


        print(
            "\n✅ Model Saved Successfully"
        )

        print(
            "Path:",
            self.model_path
        )