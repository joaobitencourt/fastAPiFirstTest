from fastapi import FastAPI
from fast_car_api.routers import router as cars_router

app = FastAPI(
    title="Car API",
    description="Car API",
    version="1.0",
)

#implementando
app.include_router(cars_router)

@app.get("/")
def read_root():
    return {"STATUS": "OK LEGAL"}