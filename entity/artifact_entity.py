from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class LoggerArtifacts:
    LOG_FILE_PATH: str

@dataclass
class DataIngestionArtifacts:
    data_file_path: str


@dataclass
class DataTransformationArtifacts:
    transformed_data_path: str

@dataclass
class ModelTrainerArtifacts: 
    trained_model_path:str
    x_test_path: list
    y_test_path: list

@dataclass
class ModelEvaluationArtifacts:
    is_model_accepted: bool  
    best_model_path: str


