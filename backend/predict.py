from pathlib import Path
import os
import logging
from joblib import load
# from dotenv import load_dotenv

import pandas as pd


try:
        # load_dotenv()
        PROJECT_ROOT = Path(__file__).resolve().parent    
        BASE_DIR = Path(__file__).resolve().parent
        MODEL_PATH = BASE_DIR / "models" / "diabetes_model.joblib" 
        LOG_DIR=PROJECT_ROOT / "logs"
        LOG_DIR.parent.mkdir(parents=True,exist_ok=True)
        LOG_PATH = LOG_DIR / "app.log"
        print(LOG_PATH)
        logging.basicConfig(
                            level=logging.INFO,
                            format="%(asctime)s | %(levelname)s | %(message)s",
                            handlers=[
                                logging.StreamHandler(),
                                logging.FileHandler(LOG_PATH)
                            ]
                        )
        logging.info("Prediction script strated ")

        model=load(MODEL_PATH)
        logging.info("Model loaded ")
        
        def predicted(input_data:dict):
            df=pd.DataFrame([input_data])
            prediction=int(model.predict(df)[0])
            probability = float(
                model.predict_proba(df)[0][1]
                )

            return {
                "prediction": prediction,
                "probability": probability
            }
        
        # diabetes_input = {
        #          "Pregnancies": 6,
        #         "Glucose": 148,
        #         "BloodPressure": 72,
        #         "SkinThickness": 35,
        #         "Insulin": 0.0,
        #         "BMI": 33.6,
        #         "DiabetesPedigreeFunction": 0.627,
        #         "Age": 50
        #     }
        # prediction=predicted(diabetes_input)
        # if prediction == 1:
        #     print("Model prediction : diabetes")
        #     logging.info("Prediction result is : diabetes")
        # else :
        #     print("Model prediction : No diabetes")
        #     logging.info("Prediction result is : No diabetes")
            
        # logging.info("Prediction script finsihed ")
               
except Exception as e:
        print(f"Predction is failed {e}")
        logging.exception(" Predction script failed :",e)
        raise
 
 