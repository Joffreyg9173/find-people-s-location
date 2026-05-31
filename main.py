from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Coordinates(BaseModel):
    latitude: float
    longitude: float


@app.post("/location")
def receive_location(coords: Coordinates):
    print(f"Received coordinates: lat={coords.latitude}, lon={coords.longitude}")
    return {"status": "ok", "latitude": coords.latitude, "longitude": coords.longitude}     


app.mount("/", StaticFiles(directory=".", html=True), name="static")