#!/bin/bash
# Creating directory 
mkdir -p dataset
mkdir -p artifacts
mkdir -p constants
mkdir -p components
mkdir -p entity
mkdir -p exception
mkdir -p notebook
mkdir -p logger
mkdir -p pipelines
mkdir -p ml


# Creating files
touch constants/__init__.py

touch components/__init__.py
touch components/data_ingestion.py
touch components/data_transformation.py
touch components/model_evaluation.py
touch components/model_pusher.py
touch components/model_trainer.py

touch entity/__init__.py
touch entity/artifact_entity.py
touch entity/config_entity.py

touch exception/__init__.py

touch notebook/trials.ipynb

touch logger/__init__.py

touch pipelines/__init__.py
touch pipelines/prediction_pipeline.py
touch pipelines/train_pipeline.py

touch ml/__init__.py
touch ml/model.py



touch requirements.txt
touch setup.py
touch Readme.md
touch .env
touch app.py

touch Dockerfile

echo "Directory and files created successfully!."