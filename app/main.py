from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(
    title="API de ejemplo para CI/CD",
    description="Proyecto educativo para probar GitHub Actions.",
    version="1.0.0"
)


class PredictRequest(BaseModel):
    input: str = Field(
        ...,
        min_length=1,
        description="Texto que se desea consultar",
        examples=["becas"]
    )


class PredictResponse(BaseModel):
    result: str


@app.get("/")
def root():
    return {
        "message": "API funcionando",
        "documentacion": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    return {
        "result": f"Procesado: {payload.input}"
    }