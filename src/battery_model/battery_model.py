import math

from .battery import Battery
from .event import Event

MIN_EVENTS = 10


class BatteryModel:
    def __init__(self, battery: Battery, alpha: float, delta: float) -> None:
        self.battery = battery
        self.alpha = alpha
        self.delta = delta

    def simulate(self, events: list[Event]) -> float:
        avg = 0
        stdd = 0  # standard deviation

        profit = 0
        for i, event in enumerate(events):
            if i >= MIN_EVENTS:
                max_discharge = self.battery.get_max_discharge_val()
                max_charge = self.battery.get_max_charge_val()

                if event.price >= avg + self.delta * stdd and max_discharge > 0:
                    # discharge
                    delivered = self.battery.discharge(max_discharge)
                    profit += delivered * event.price
                elif event.price <= avg - self.delta * stdd and max_charge > 0:
                    # charge
                    self.battery.charge(max_charge)
                    profit -= max_charge * event.price

            old_avg = avg
            avg = (1 - self.alpha) * avg + self.alpha * event.price

            stdd = (1 - self.alpha) * stdd * stdd + self.alpha * (event.price - avg) * (
                event.price - old_avg
            )
            stdd = math.sqrt(stdd)

        return profit
