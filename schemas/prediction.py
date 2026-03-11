from pydantic import BaseModel


class Prediction(BaseModel):
    comment: str
    request: dict
    prediction: int
    time_duration: float
