import pandas as pd
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Car:
    plate: str
    rrp: float
    manufacturing_date: str
    engine_power: float
    c_drag:  float

DATA_DIR = Path(__file__).parent / "data"
MS_TO_MPH = 2.23694


car_file = DATA_DIR / "cars.csv"

cars = pd.read_csv(car_file, parse_dates=["Manufacture Date"]).to_dict(orient="records")

for car in cars:
    Car(plate=car['Plate'], rrp="RRP",manufacturing_date="Manufacture Date", engine_power="Engine Power", c_drag="Drag Coefficient")