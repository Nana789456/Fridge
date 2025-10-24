from datetime import date
from decimal import Decimal
import pytest

from main import Fridge


@pytest.fixture
def fridge():
    return Fridge('Холодильник1', 5, {})

@pytest.fixture
def fridge_with_goods():
    return Fridge('Холодильник1', 5, {
        'яйца': [
            {'amount': Decimal('10'), 'expiration_date': date(2023, 9, 30)}
        ]
    })