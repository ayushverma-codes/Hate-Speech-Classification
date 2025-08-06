import os
import re
import sys
import string
import pandas as pd
import nltk
from nltk.corpus import stopwords
nltk.download('stopwords')

from sklearn.utils import resample
from logger import logging 
from exception import CustomException
from entity.config_entity import DataTransformationConfig
from entity.artifact_entity import DataIngestionArtifacts, DataTransformationArtifacts


class DataTransformation:
    def __init__(self, data_transformation_config: DataTransformationConfig, data_ingestion_artifacts: DataIngestionArtifacts):
        self.data_transformation_config = data_transformation_config
        self.data_ingestion_artifacts = data_ingestion_artifacts

    def raw_data_cleaning(self):
        try:
            logging.info("Reading raw CSV data...")

            csv_files = [f for f in os.listdir(self.data_ingestion_artifacts.data_file_path) if f.endswith('.csv')]
            if not csv_files:
                raise CustomException(f"No CSV files found in {self.data_ingestion_artifacts.data_file_path}", sys)
            
            csv_path = os.path.join(self.data_ingestion_artifacts.data_file_path, csv_files[0])
            raw_data = pd.read_csv(csv_path)

            logging.info(f"Initial shape: {raw_data.shape}. Dropping unused columns...")

            # Drop unnecessary columns
            raw_data.drop(self.data_transformation_config.DROP_COLUMNS, axis=self.data_transformation_config.AXIS,
                          inplace=self.data_transformation_config.INPLACE)


            # Optional: clean class values (if needed)
            raw_data["class"] = raw_data["class"].replace({0: 1, 2: 0})  # ✅ safer syntax, no inplace

            # Rename 'class' → 'label'
            # raw_data.rename(columns={self.data_transformation_config.CLASS: self.data_transformation_config.LABEL}, inplace=True)

            logging.info(f"Cleaned data shape: {raw_data.shape}")
            return raw_data

        except Exception as e:
            raise CustomException(e, sys) from e

    def data_cleaning(self, text):
        try:
            stemmer = nltk.SnowballStemmer("english")
            stopword_set = set(stopwords.words('english'))

            text = str(text).lower()
            text = re.sub(r'\[.*?\]', '', text)
            text = re.sub(r'https?://\S+|www\.\S+', '', text)
            text = re.sub(r'<.*?>+', '', text)
            text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
            text = re.sub(r'\n', '', text)
            text = re.sub(r'\w*\d\w*', '', text)

            # Corrected stopword removal
            words = [word for word in text.split() if word not in stopword_set]
            text = " ".join(words)

            # Stemming
            words = [stemmer.stem(word) for word in text.split()]
            text = " ".join(words)

            return text

        except Exception as e:
            raise CustomException(e, sys) from e

    def balance_data(self, df: pd.DataFrame) -> pd.DataFrame:
        try:
            logging.info("Balancing data...")

            majority_class = df[df[self.data_transformation_config.CLASS] == 1]
            minority_class = df[df[self.data_transformation_config.CLASS] == 0]

            majority_downsampled = resample(
                majority_class,
                replace=False,
                n_samples=len(minority_class) + 500,
                random_state=42
            )

            balanced_df = pd.concat([minority_class, majority_downsampled])
            balanced_df = balanced_df.sample(frac=1, random_state=42).reset_index(drop=True)

            logging.info(f"Balanced data shape: {balanced_df.shape}")
            return balanced_df

        except Exception as e:
            raise CustomException(e, sys) from e

    def initiate_data_transformation(self) -> DataTransformationArtifacts:
        try:
            logging.info("Initiating data transformation...")

            df = self.raw_data_cleaning()
            df = self.balance_data(df)

            logging.info("Applying cleaning to 'tweet' column...")
            df[self.data_transformation_config.TWEET] = df[self.data_transformation_config.TWEET].apply(self.data_cleaning)

            df.dropna(subset=[self.data_transformation_config.TWEET], inplace=True)

            os.makedirs(self.data_transformation_config.DATA_TRANSFORMATION_ARTIFACTS_DIR, exist_ok=True)
            df.to_csv(self.data_transformation_config.TRANSFORMED_FILE_PATH, index=False)

            logging.info(f"Saved transformed CSV to {self.data_transformation_config.TRANSFORMED_FILE_PATH}")

            return DataTransformationArtifacts(
                transformed_data_path=self.data_transformation_config.TRANSFORMED_FILE_PATH
            )

        except Exception as e:
            raise CustomException(e, sys) from e
