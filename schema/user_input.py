from pydantic import BaseModel, Field, computed_field 
from typing import Literal, Annotated, Optional
from city import tier_1_cities, tier_2_cities


# Creating pydantic model to validate incoming data 
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the user")] 
    weight: Annotated[float, Field(..., gt=0, description="Weight of the user")]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description="Height of the user")]
    income_lpa: Annotated[float, Field(..., gt=0, description="Annual salary of the user in lpa")]
    smoker: Annotated[bool, Field(...,description="Is user a smoker?")]
    city: Annotated[str, Field(..., max_length=250, description="City of the user")]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description="Occupation of the user")]
    
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight/(self.height **2)

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "High"
        elif self.smoker or self.bmi > 27:
            return "Medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 12:
            return "Child"
        elif self.age < 19:
            return "Teen"
        elif self.age < 60:
            return "Adult"
        else:
            return "Senior"
        
    @computed_field 
    @property
    def city_tier(self) -> str:
        if self.city.capitalize() in tier_1_cities:
            return "1"
        elif self.city in tier_2_cities:
            return "2"
        else:
            return "3"