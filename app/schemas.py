from pydantic import BaseModel, Field


class HouseRequest(BaseModel):
    area: float = Field(
        ...,
        gt=0,
        description="Area in square feet"
    )

    bedrooms: int = Field(
        ...,
        gt=0,
        description="Number of bedrooms"
    )


class PredictionResponse(BaseModel):
    predicted_price: float