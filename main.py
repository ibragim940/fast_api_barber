from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./barbershop.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass

app = FastAPI()

barbers = [
    {"id": 1, "name": "Аскар", "city": "Кызылорда"},
    {"id": 2, "name": "Данияр", "city": "Кызылорда"},
    {"id": 3, "name": "Тимур", "city": "Астана"},
]


@app.get("/barbers")
def get_barbers(city: str | None = None):
    if city is None:
        return barbers
    return [b for b in barbers if b["city"] == city]


@app.get("/barbers/{barber_id}")
def get_barber(barber_id: int):
    for barber in barbers:
        if barber["id"] == barber_id:
            return barber
    return {"error": "Барбер не найден"}

services = [
    {"id": 1, "name": "Стрижка", "price": 3000},
    {"id": 2, "name": "Борода", "price": 2000},
    {"id": 3, "name": "Стрижка + борода", "price": 4500},
]

@app.get("/services/{services_id}")
def get_services(services_id: int, price: int):
    for service in services:
        if service["id"] == services_id and price > 3000:
            return service
    return {"error": "Барбер не найден"}