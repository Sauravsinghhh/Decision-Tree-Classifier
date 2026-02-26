from fastapi import FastAPI
from pydantic import BaseModel
from model_utils import classifier
import uvicorn

app = FastAPI(title="Fruit Scanner API")

class PredictionRequest(BaseModel):
    texture: str
    color: str

@app.post("/predict")
async def predict(req: PredictionRequest):
    result = classifier.predict(req.texture, req.color)
    return {
        "status": "success",
        "input": {"texture": req.texture, "color": req.color},
        "prediction": result
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
