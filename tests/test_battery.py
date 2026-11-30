import pytest
from battery_model.battery import Battery, MAX_CYCLES


@pytest.fixture
def end_of_life_battery() -> Battery:
    return Battery(cur_charge=0.0, capacity=10.0, cycle_percentage=0.0, cycles=float(MAX_CYCLES))


class TestBatteryCharge:
    def test_charge(self) -> None:
        battery = Battery(0.0, 100.0, 0.99, 0.99)
        charge_val = 100.0

        battery.charge(charge_val)
        assert battery.cur_charge == pytest.approx(95.0)
        assert battery.capacity == pytest.approx(100.0)
        assert battery.cycle_percentage == pytest.approx(0.99)
        assert battery.cycles == pytest.approx(0.99)


class TestBatteryDischarge:
    def test_discharge(self) -> None:
        battery = Battery(100.0, 100.0, 0.99, 0.99)
        discharge_val = 100.0

        transmitted = battery.discharge(discharge_val)
        assert transmitted == pytest.approx(95)
        assert battery.cur_charge == pytest.approx(0)
        assert battery.capacity == pytest.approx(99.999)
        assert battery.cycle_percentage == pytest.approx(0.99)
        assert battery.cycles == pytest.approx(1.99)


class TestGetMaxChargeVal:
    def test_get_max_charge_val_when_current_charge_is_large(self) -> None:
        battery = Battery(cur_charge=9.9, capacity=10.0, cycle_percentage=0.0, cycles=0.0)
        assert battery.get_max_charge_val() == pytest.approx(0.1)

    def test_get_max_charge_val_when_current_charge_is_small(self) -> None:
        bat = Battery(cur_charge=0.0, capacity=10.0, cycle_percentage=0.0, cycles=0.0)
        assert bat.get_max_charge_val() == pytest.approx(1)

    def test_get_max_charge_val_when_battery_has_too_many_cycles(self, end_of_life_battery: Battery) -> None:
        assert end_of_life_battery.get_max_charge_val() == 0


class TestGetMaxDischargeVal:
    def test_get_max_discharge_val_when_current_charge_is_large(self) -> None:
        battery = Battery(cur_charge=10.0, capacity=10.0, cycle_percentage=0.0, cycles=0.0)
        assert battery.get_max_discharge_val() == pytest.approx(1.0)

    def test_get_max_discharge_val_when_current_charge_is_small(self) -> None:
        bat = Battery(cur_charge=0.5, capacity=10.0, cycle_percentage=0.0, cycles=0.0)
        assert bat.get_max_discharge_val() == pytest.approx(0.5)

    def test_get_max_discharge_val_when_battery_has_too_many_cycles(self, end_of_life_battery: Battery) -> None:
        assert end_of_life_battery.get_max_discharge_val() == 0
