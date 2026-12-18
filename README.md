# diabetes-prediction-app
This a small ML app code for diabetes Prediction 

**steps of project**
 - Build enviornement
 - load dataset
 - EDA 
 - Preporcessing
 - Train model 
 - Evaluate model 
 - save model 
 - Use model to predict 
 - Build server local  using FASTAPI unicorn main:app --realod
 - run app -> streamlit run app.py 

**Build the docker image** -> docker compose build .

**run the containers** -> docker run -p 8000:8000 diabetes-backend
                       -> docker run -p 8501:8501 diabetes-frontend

**Docker Compose** use to manage both services frontend and backend.

                    Build the backend image.
                    Install backend dependencies.
                    Build the frontend image.
                    Install frontend dependencies.
                    Start both containers

***docker compose up -d*** -> to start project 
***docker compose down*** -> to stop everything  
***docker images*** -> list images 
***docker rmi -f iamge_name*** -> to remove image 


https://github.com/medvallmeyaba/diabetes-prediction-app.git