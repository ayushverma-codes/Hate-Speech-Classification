from pipelines.train_pipeline import TrainPipeline
from fastapi import FastAPI
import uvicorn
import sys
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse
from fastapi.responses import Response
from pipelines.prediction_pipeline import PredictionPipeline
from exception import CustomException
from constants import *


text:str = "What is machine learing?"

app = FastAPI()

@app.get("/")
async def index():
    return RedirectResponse(url="/docs")


@app.get("/train")
async def training():
    try:
        train_pipeline = TrainPipeline()

        train_pipeline.run_pipeline()

        return Response("Training successful !!")

    except Exception as e:
        return Response(f"Error Occurred! {e}")


@app.post("/predict")
async def predict_route(text):
    try:

        obj = PredictionPipeline()
        text = obj.run_pipeline(text)
        return text
    except Exception as e:
        raise CustomException(e, sys) from e

if __name__ == "__main__":
    APP_HOST = "127.0.0.1"
    APP_PORT = 8000
    uvicorn.run("app:app", host=APP_HOST, port=APP_PORT, reload=False)
