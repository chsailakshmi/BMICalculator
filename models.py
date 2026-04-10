from pydantic import BaseModel, Field

class BMIRequest(BaseModel):
    height: float = Field(..., gt=0, description="Height in meters")
    weight: float = Field(..., gt=0, description="Weight in kg")

class BMIResponse(BaseModel):
    bmi: float
    category: str
