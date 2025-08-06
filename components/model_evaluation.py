import os
import sys
import pickle
import numpy as np
import pandas as pd
import keras
from tensorflow.keras.utils import pad_sequences
from sklearn.metrics import accuracy_score, confusion_matrix

from logger import logging
from exception import CustomException
from constants import *
from entity.artifact_entity import ModelEvaluationArtifacts, ModelTrainerArtifacts, DataTransformationArtifacts
from entity.config_entity import ModelEvaluationConfig


class ModelEvaluation:
    def __init__(self, model_evaluation_config: ModelEvaluationConfig,
                 model_trainer_artifacts: ModelTrainerArtifacts,
                 data_transformation_artifacts: DataTransformationArtifacts):

        self.model_evaluation_config = model_evaluation_config
        self.model_trainer_artifacts = model_trainer_artifacts
        self.data_transformation_artifacts = data_transformation_artifacts

    def evaluate_model(self, model_path, tokenizer, x_test, y_test):
        try:
            logging.info(f"Evaluating model at path: {model_path}")
            model = keras.models.load_model(model_path)

            x_test_sequences = tokenizer.texts_to_sequences(x_test.astype(str))
            x_test_padded = pad_sequences(x_test_sequences, maxlen=MAX_LEN)

            predictions = model.predict(x_test_padded)
            predicted_labels = (predictions > 0.5).astype(int).flatten()

            accuracy = accuracy_score(y_test, predicted_labels)
            logging.info(f"Model at {model_path} achieved accuracy: {accuracy}")
            logging.info(f"Confusion matrix:\n{confusion_matrix(y_test, predicted_labels)}")
            return accuracy
        except Exception as e:
            raise CustomException(e, sys)

    def initiate_model_evaluation(self) -> ModelEvaluationArtifacts:
        try:
            logging.info("Initiating model evaluation...")

            # Load test data
            x_test = pd.read_csv(self.model_trainer_artifacts.x_test_path, index_col=0)
            y_test = pd.read_csv(self.model_trainer_artifacts.y_test_path, index_col=0)

            x_test = x_test.squeeze()
            y_test = y_test.squeeze()

            # Load tokenizer
            with open('tokenizer.pickle', 'rb') as handle:
                tokenizer = pickle.load(handle)

            # Evaluate the currently trained model
            current_model_path = self.model_trainer_artifacts.trained_model_path
            current_model_accuracy = self.evaluate_model(current_model_path, tokenizer, x_test, y_test)

            # Assume it's the best model for now
            best_model_path = current_model_path
            best_model_name = os.path.basename(current_model_path)
            is_model_accepted = True

            # Save the best model path to file
            os.makedirs(self.model_evaluation_config.MODEL_EVALUATION_MODEL_DIR, exist_ok=True)
            with open(self.model_evaluation_config.MODEL_EVALUATION_ARTIFACTS_FILE_PATH, 'w') as f:
                f.write(best_model_path)

            logging.info(f"Best model selected: {best_model_name} with accuracy: {current_model_accuracy}")

            return is_model_accepted


        except Exception as e:
            raise CustomException(e, sys)
