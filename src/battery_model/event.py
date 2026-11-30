from datetime import datetime


class Event:
    def __init__(self, date: datetime, price: float) -> None:
        self.date = date
        self.price = price

    def __repr__(self) -> str:
        return "(" + str(self.date) + "," + str(self.price) + ")"
