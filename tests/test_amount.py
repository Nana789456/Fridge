from datetime import date
from decimal import Decimal
import pytest

from tests.tools import fridge, fridge_with_goods


def test_amount_zero(fridge):
    goods_item_count = fridge.amount('Яйца')
    assert goods_item_count == Decimal('0')


def test_amount(fridge_with_goods):
    goods_item_count = fridge_with_goods.amount('Яйца')
    assert goods_item_count == Decimal('10')
        