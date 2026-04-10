from fastapi import APIRouter
from models import BMIRequest, BMIResponse
from services.bmi_service import calculate_bmi

router = APIRouter(prefix="/bmi", tags=["BMI"])

@router.post("/", response_model=BMIResponse)
async def get_bmi(data: BMIRequest):
    bmi, category = calculate_bmi(data.height, data.weight)

    return {
        "bmi": bmi,
        "category": category
    }
