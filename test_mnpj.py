import pytest
from energy_monitor import calculate_energy_financials


def test_no_discount():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 10000,
            "status": "Normal"
        }
    ]

    assert calculate_energy_financials(devices) == (
        10000,
        0,
        30000000
    )


def test_discount_boundary():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 50000,
            "status": "Normal"
        }
    ]

    assert calculate_energy_financials(devices) == (
        50000,
        3,
        145500000
    )


def test_discount_above_boundary():
    devices = [
        {
            "id": "M01",
            "location": "A",
            "old_index": 0,
            "new_index": 60000,
            "status": "Normal"
        }
    ]

    assert calculate_energy_financials(devices) == (
        60000,
        3,
        174600000
    )