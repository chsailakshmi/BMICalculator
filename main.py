from fastapi import FastAPI
from routes.bmi import router as bmi_router

app = FastAPI(title="BMI Calculator API")

# Include routes
app.include_router(bmi_router)
