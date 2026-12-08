from fastapi import FastAPI
from pydantic import BaseModel
from predict import predicted

# How to build a server with FastApi 
# create fastapi application
app = FastAPI(title="FastAPI Basic Demo")
    
# ML Prediction endpoint 

class PredictionInput(BaseModel):
    Pregnancies:int
    Glucose:int
    BloodPressure:int
    SkinThickness:int
    Insulin:float
    BMI:float
    DiabetesPedigreeFunction:float
    Age:int
    
@app.post("/predict")
def Predict_diabetes(input_data:PredictionInput):
    input_data=input_data.model_dump()
    results=predicted(input_data=input_data)
    return {
        "prediction":  int(results["prediction"]) ,
        "probability": float(results["probability"])
        
    }       