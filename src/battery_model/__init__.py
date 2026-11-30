import pandas as pd

from .event import Event
from .battery import new_battery
from .battery_model import BatteryModel

ALPHA = 0.01
DELTA = 0.5


def main() -> None:
    events = get_events()

    battery = new_battery()
    model = BatteryModel(battery, ALPHA, DELTA)

    profit = model.simulate(events)

    print("profit =", profit)


def get_events() -> list[Event]:
    df = pd.read_excel("./data/market.xlsx", skiprows=1, header=None)

    events: list[Event] = []
    for row in df.itertuples(index=False):
        date = row[0]
        price = float(row[1])
        events.append(Event(date, price))

    return events
