from datetime import date
from decimal import Decimal
import pytest

from tests.tools import fridge


def test_add_single_good(fridge):
    fridge.add('Яйца', Decimal('10'), '2023-9-30')

    assert fridge.goods == {
        'яйца': [
            {'amount': Decimal('10'), 'expiration_date': date(2023, 9, 30)}
        ]
    }


def test_add_second_batch_same_goods(fridge):
    """Test adding a second batch of the same product with different expiration date."""
    # First add
    fridge.add('Яйца', Decimal('10'), '2023-9-30')
    # Second add
    fridge.add('Яйца', Decimal('3'), '2023-10-15')

    assert fridge.goods == {
        'яйца': [
            {'amount': Decimal('10'), 'expiration_date': date(2023, 9, 30)},
            {'amount': Decimal('3'), 'expiration_date': date(2023, 10, 15)},
        ]
    }


def test_add_different_goods(fridge):
    """Test adding an item without expiration date (should be None)."""
    fridge.add('Яйца', Decimal('10'), '2023-9-30')
    fridge.add('Яйца', Decimal('3'), '2023-10-15')
    fridge.add('Вода', Decimal('2.5'),'2025-9-21')

    assert fridge.goods == {
        'яйца': [
            {'amount': Decimal('10'), 'expiration_date': date(2023, 9, 30)},
            {'amount': Decimal('3'), 'expiration_date': date(2023, 10, 15)},
        ],
        'вода': [
            {'amount': Decimal('2.5'), 'expiration_date': date(2025, 9, 21)},
        ],
    }


def test_add_good_without_expiration_date(fridge):
    """Test adding an item without expiration date (should be None)."""
    fridge.add('Вода', Decimal('2.5'))  # No expiration date provided

    assert fridge.goods == {
        'вода': [
            {'amount': Decimal('2.5'), 'expiration_date': None}
        ],
    }
