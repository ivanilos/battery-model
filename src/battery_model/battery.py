MAX_CHARGE_RATE_IN_MW = 2
MAX_DISCHARGE_RATE_IN_MW = 2
CHARGE_LOSS = 0.05
DISCHARGE_LOSS = 0.05
STORAGE_DEGRADATION = 0.001 * 0.01
MAX_CAPACITY_IN_MW = 4

CHARGE_DELTA_IN_MW = 0.1

MAX_CYCLES = 5000


class Battery:
    def __init__(
        self, cur_charge: float, capacity: float, cycle_percentage: float, cycles: float
    ) -> None:
        self.cur_charge = cur_charge
        self.capacity = capacity
        self.cycle_percentage = cycle_percentage
        self.cycles = cycles

    def __repr__(self) -> str:
        return (
            "("
            + str(self.cur_charge)
            + ","
            + str(self.capacity)
            + ","
            + str(self.cycle_percentage)
            + ","
            + str(self.cycles)
            + ")"
        )

    def charge(self, val: float) -> None:
        val *= 1.0 - CHARGE_LOSS

        self.cur_charge += val
        self.cur_charge = min(self.cur_charge, self.capacity)

    def discharge(self, val: float) -> float:
        ratio = val / self.capacity
        self.cycle_percentage += ratio
        self.cycles += ratio

        if self.cycle_percentage >= 1.0:
            self.cycle_percentage -= 1.0
            self.capacity *= 1.0 - STORAGE_DEGRADATION

        self.cur_charge -= val
        self.cur_charge = min(self.cur_charge, self.capacity)

        return val * (1.0 - DISCHARGE_LOSS)

    def get_max_charge_val(self) -> float:
        if self.cycles >= MAX_CYCLES:
            return 0
        # for 0.5h
        return min(self.capacity - self.cur_charge, MAX_CHARGE_RATE_IN_MW / 2)

    def get_max_discharge_val(self) -> float:
        if self.cycles >= MAX_CYCLES:
            return 0
        # for 0.5h
        return min(self.cur_charge, MAX_DISCHARGE_RATE_IN_MW / 2)


def new_battery() -> Battery:
    return Battery(0, MAX_CAPACITY_IN_MW, 0, 0)
