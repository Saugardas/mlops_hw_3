import os
from fastapi import FastAPI
from app.ml.model import predict, load_artifacts

# import sys
# from pathlib import Path
# sys.path.insert(0, str(Path(__file__).parent))

app = FastAPI()
load_artifacts()

@app.get("/health")
async def health():
    return {"status": "ok", 'version': os.getenv('MODEL_VERSION', 'v1.0.0')}

@app.get("/predict")
async def predict_handler(sepal_length: float, sepal_width: float):
    prediction = predict(sepal_length, sepal_width)
    return {"prediction": prediction}
