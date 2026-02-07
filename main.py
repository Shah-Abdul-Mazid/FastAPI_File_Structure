from fastapi import FastAPI

from api.v1.api import api_router as api_v1


app = FastAPI(title="Versioned FastAPI Example")

app.include_router(api_v1, prefix="/api/v1")


