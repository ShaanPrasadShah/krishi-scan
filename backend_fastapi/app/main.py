# app/main.py
from fastapi import FastAPI
from app.predict import router as predict_router

# Create FastAPI app instance
app = FastAPI(
    title="Krishi-Scan Plant Disease API",
    description="API for predicting plant diseases using a trained CNN model",
    version="1.0.0"
)

# Include routes
app.include_router(predict_router, prefix="/api")

# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Krishi-Scan API. Use /api/predict to get predictions."}
