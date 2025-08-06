import os
import sys
import pickle
import keras
from tensorflow.keras.utils import pad_sequences

from logger import logging
from constants import *
from exception import CustomException
from components.data_transformation import DataTransformation
from entity.config_entity import DataTransformationConfig
from entity.artifact_entity import DataIngestionArtifacts


class PredictionPipeline:
    def __init__(self):
        # Dummy DataIngestionArtifacts just to initialize DataTransformation
        self.data_transformation = DataTransformation(data_transformation_config= DataTransformationConfig,data_ingestion_artifacts=DataIngestionArtifacts)

    def get_best_model_path(self) -> str:
        """
        Reads the best model path from MODEL_EVALUATION_ARTIFACTS_FILE.
        """
        try:
            logging.info("Reading best model path from MODEL_EVALUATION_ARTIFACTS_FILE")
            evaluation_file_path = os.path.join(
                os.getcwd(),
                ARTIFACTS_DIR,
                MODEL_EVALUATION_ARTIFACTS_DIR,
                MODEL_EVALUATION_ARTIFACTS_FILE
            )
            with open(evaluation_file_path, "r") as file:
                best_model_path = file.read().strip()
            
            if not os.path.exists(best_model_path):
                raise FileNotFoundError(f"Model not found at {best_model_path}")
            
            logging.info(f"Best model path found: {best_model_path}")
            return best_model_path

        except Exception as e:
            raise CustomException(e, sys) from e

    def predict(self, best_model_path: str, text: str) -> str:
        """
        Loads model and tokenizer, cleans and encodes text, returns prediction.
        """
        logging.info("Running the predict function")
        try:
            model = keras.models.load_model(best_model_path)

            with open('tokenizer.pickle', 'rb') as handle:
                tokenizer = pickle.load(handle)

            cleaned_text = self.data_transformation.data_cleaning(text)
            text_seq = tokenizer.texts_to_sequences([cleaned_text])
            padded_seq = pad_sequences(text_seq, maxlen=MAX_LEN)

            prediction = model.predict(padded_seq)
            logging.info(f"Prediction confidence: {prediction[0][0]}")

            if prediction > 0.3:
                return "hate"
            else:
                return "no hate"

        except Exception as e:
            raise CustomException(e, sys) from e

    def run_pipeline(self, text: str) -> str:
        """
        Complete prediction pipeline.
        """
        logging.info("Entered the run_pipeline method of PredictionPipeline class")
        try:
            best_model_path = self.get_best_model_path()
            prediction_result = self.predict(best_model_path, text)
            logging.info("Exited the run_pipeline method of PredictionPipeline class")
            return prediction_result
        except Exception as e:
            raise CustomException(e, sys) from e

if __name__ == "__main__":
    sample_text = "Your sample input text here"  # <-- Replace this with actual input
    pipeline = PredictionPipeline()
    result = pipeline.run_pipeline(sample_text)
    print(f"Prediction: {result}")