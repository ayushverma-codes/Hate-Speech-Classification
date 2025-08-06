import os
import sys
import pandas as pd
from zipfile import ZipFile
from logger import logging
from exception import CustomException
from entity.config_entity import DataIngestionConfig
from entity.artifact_entity import DataIngestionArtifacts

class DataIngestion:
    def __init__(self, data_ingestion_config: DataIngestionConfig):
        self.data_ingestion_config = data_ingestion_config

    def unzip_dataset(self) -> DataIngestionArtifacts:
        try:
            logging.info("Starting unzip_dataset")

            zip_path = self.data_ingestion_config.DATA_INGESTION_DATASET
            unzip_dir = self.data_ingestion_config.DATA_INGESTION_ARTIFACTS_DIR

            os.makedirs(unzip_dir, exist_ok=True)

            with ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(unzip_dir)
                logging.info(f"Extracted '{zip_path}' to '{unzip_dir}'")

            logging.info("Completed unzip_dataset")

            return DataIngestionArtifacts(data_file_path=unzip_dir)

        except Exception as e:
            logging.error(f"Exception occurred while unzipping data: {e}")
            raise CustomException(e, sys) from e

    def verify_data(self, data_dir: str) -> None:
        """
        Verify if the extracted data files contain the required columns.

        Args:
            data_dir (str): Directory where files are extracted.

        Raises:
            CustomException: If required columns are missing.
        """
        try:
            logging.info(f"Verifying data in directory: {data_dir}")

            # Assuming there is one CSV file in the directory; adjust if multiple
            csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]

            if not csv_files:
                raise CustomException(f"No CSV files found in {data_dir}", sys)

            # For simplicity, verify the first CSV file found
            csv_path = os.path.join(data_dir, csv_files[0])
            df = pd.read_csv(csv_path)

            missing_cols = [col for col in self.data_ingestion_config.REQUIRED_COLUMNS if col not in df.columns]

            if missing_cols:
                raise CustomException(f"Missing required columns: {missing_cols}", sys)

            logging.info(f"All required columns are present in {csv_path}")

        except Exception as e:
            logging.error(f"Data verification failed: {e}")
            raise CustomException(e, sys) from e

    def initiate_data_ingestion(self) -> DataIngestionArtifacts:
        try:
            logging.info("Starting data ingestion process")

            artifacts = self.unzip_dataset()

            self.verify_data(artifacts.data_file_path)

            logging.info(f"Data ingestion completed with artifacts: {artifacts}")

            return artifacts

        except Exception as e:
            logging.error(f"Exception in initiate_data_ingestion: {e}")
            raise CustomException(e, sys) from e