from datetime import date, timedelta

def edd_from_lmp(lmp: date) -> date:
    return lmp + timedelta(days=280)

def gestational_age(lmp: date, on: date = None):
    on = on or date.today()
    days = (on - lmp).days
    return days // 7, days % 7

def bmi(weight_kg: float, height_m: float) -> float:
    return round(weight_kg / (height_m ** 2), 1)
