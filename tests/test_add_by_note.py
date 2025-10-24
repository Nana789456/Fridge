from datetime import date
from decimal import Decimal
import pytest

from tests.tools import fridge


def test_add_by_note(fridge):

    fridge.add_by_note('Яйца супер гусиные 4 2023-07-15')

    assert fridge.goods == {
        'яйца супер гусиные': [
            {'amount': Decimal('4'), 'expiration_date': date(2023, 7, 15)}
        ]
    }
     

