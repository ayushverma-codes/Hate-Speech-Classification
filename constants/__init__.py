import os
from datetime import datetime

# Common constants
ARTIFACTS_DIR = r"D:\Projects\Hate Speech Classification\artifacts"

# Log constants
LOG_DIR = "Log"
LOG_FILE_NAME = "app.log"

# Data Ingestion constants
FILE_PATH = r"D:\Projects\Hate Speech Classification\dataset\labeled_data.csv.zip"
DATA_INGESTION_ARTIFACTS_DIR = "DataIngestionArtifacts"
REQUIRED_COLUMNS = [
    "Unnamed: 0", "count", "hate_speech", "offensive_language", 
    "neither", "class", "tweet"
]

# Data transformation constants 
DATA_TRANSFORMATION_ARTIFACTS_DIR = 'DataTransformationArtifacts'
TRANSFORMED_FILE_NAME = "final.csv"
DATA_DIR = "data"
ID = 'id'
AXIS = 1
INPLACE = True
DROP_COLUMNS = ['Unnamed: 0','count','hate_speech','offensive_language','neither']
CLASS = 'class'
TWEET = 'tweet'

# Model training constants
MODEL_TRAINER_ARTIFACTS_DIR = 'ModelTrainerArtifacts'
TRAINED_MODEL_DIR = 'trained_model'
TRAINED_MODEL_NAME = 'model.h5'
X_TEST_FILE_NAME = 'x_test.csv'
Y_TEST_FILE_NAME = 'y_test.csv'

X_TRAIN_FILE_NAME = 'x_train.csv'

RANDOM_STATE = 42
EPOCH = 2
BATCH_SIZE = 128
VALIDATION_SPLIT = 0.2

MAX_WORDS = 11000
MAX_LEN = 300
LOSS = 'binary_crossentropy'
METRICS = ['accuracy']
ACTIVATION = 'sigmoid'

# Model  Evaluation constants
MODEL_EVALUATION_ARTIFACTS_DIR = 'ModelEvaluationArtifacts'
MODEL_EVALUATION_ARTIFACTS_FILE = 'BestModel.txt'
BEST_MODEL_DIR = "best_Model"
MODEL_EVALUATION_FILE_NAME = 'loss.csv'
