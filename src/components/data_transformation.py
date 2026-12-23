import sys
import os

import pandas as pd
import numpy as np

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer


class DataTransformationConfig:
    preprocessor_obj_file_path = os.path.join("artifacts", "preprocessor.pkl")

class DataTransformation:
    def __init__(self):
        self.get_data_transform_Config = DataTransformationConfig()

    def get_data_transformation_object(self):
        try:
            numerical_columns = ["writing_score", "reading_score"]
            categorical_columns = [
                "gender",
                "race_ethnicity",
                "parental_level_of_education",
                "lunch",
                "test_preparation_course",
            ]

            numeric_pipeline = Pipeline(
                steps=[
                ('imputer', SimpleImputer(strategy="median")),
                ('standardscaler', StandardScaler())
                ]
            )
            logging.info("numerical pipeline initiated")

            categorical_pipeline = Pipeline(
                steps=[
                    ('imputer', SimpleImputer(strategy="most_frequent")),
                    ("onehotencoder", OneHotEncoder(sparse_output=False, handle_unknown="ignore")),
                ]
            )
            logging.info('categorical pipeline initiated')

            preprocessor = ColumnTransformer(
                [
                    ("numerical_pipeling", numeric_pipeline, numerical_columns),
                    ("categorical_pipeline", categorical_pipeline, categorical_columns),
                ]
            )
            logging.info("preprocessor built successfully")
            return preprocessor
        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_transform(self, train_path, test_path):
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)
            logging.info('data read successfully')

            preprocessor_obj = self.get_data_transformation_object()
            target_col = "math_score"
            numerical_cols = ["writing_score", "reading_score"]

            input_x_train = train_df.drop(columns=[target_col])
            input_x_test = test_df.drop(columns=[target_col])
            target_x_train = train_df[target_col]
            target_x_test = test_df[target_col]

            transformed_train = preprocessor_obj.fit_transform(input_x_train)
            transformed_test = preprocessor_obj.transform(input_x_test)
            logging.info("transformation applied for train and test data")
            train_arr = np.c_[
                transformed_train, np.array(target_x_train)
            ]
            test_arr = np.c_[
                transformed_test, target_x_test
            ]
            logging.info("saved preprocessor data")
            save_object(
                file_path=self.get_data_transform_Config.preprocessor_obj_file_path,
                obj=preprocessor_obj
            )
            return (
                train_arr,
                test_arr,
                self.get_data_transform_Config.preprocessor_obj_file_path
            )
        except Exception as e:
            raise CustomException(e, sys)